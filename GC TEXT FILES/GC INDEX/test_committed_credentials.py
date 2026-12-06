#!/usr/bin/env python3

import contextlib
import hashlib
import io
from unittest.mock import patch
import check_committed_credentials as guard
import re
import unittest

from check_committed_credentials import (
    APPROVED_FALSE_POSITIVE_SHA256,
    CREDENTIAL_PATTERN,
    Match,
    evaluate_matches,
    match_sha256,
    parse_git_grep_output,
)


class CommittedCredentialGuardTests(unittest.TestCase):
    def test_unapproved_match_is_rejected_without_exposing_value(self):
        value = "sk-" + "example-value-that-is-not-approved"
        match = Match("example.txt", value)
        violations, approved = evaluate_matches([match])
        self.assertEqual(violations, ["example.txt"])
        self.assertEqual(approved, 0)

    def test_exact_digest_allowlist_is_supported(self):
        value = "sk-" + "reviewed-false-positive-example"
        allowed = {match_sha256(value)}
        violations, approved = evaluate_matches(
            [Match("report.json", value)],
            allowed_hashes=allowed,
        )
        self.assertEqual(violations, [])
        self.assertEqual(approved, 1)

    def test_near_match_is_not_covered_by_digest_allowlist(self):
        value = "sk-" + "reviewed-false-positive-example"
        allowed = {match_sha256(value)}
        violations, approved = evaluate_matches(
            [Match("report.json", value + "x")],
            allowed_hashes=allowed,
        )
        self.assertEqual(violations, ["report.json"])
        self.assertEqual(approved, 0)

    def test_git_grep_parser_preserves_colons_in_paths(self):
        value = "sk-" + "example-value-that-is-not-approved"
        output = f"HEAD:GC ARCHIVE/GC 2026/GC AI:ML/report.json:{value}\n"
        self.assertEqual(
            parse_git_grep_output(output, tree="HEAD"),
            [
                Match(
                    "GC ARCHIVE/GC 2026/GC AI:ML/report.json",
                    value,
                )
            ],
        )

    def test_production_allowlist_contains_only_reviewed_digests(self):
        self.assertEqual(len(APPROVED_FALSE_POSITIVE_SHA256), 13)
        self.assertTrue(
            all(
                len(value) == 64
                and set(value) <= set("0123456789abcdef")
                for value in APPROVED_FALSE_POSITIVE_SHA256
            )
        )

    def test_reviewed_nist_resources_path_is_accepted(self):
        fragment = "sk-" + "management-framework-resources"
        self.assertEqual(
            match_sha256(fragment),
            "1445c62b3f9a20b022e5ffc2a21ede9235165d1653bbd781398909407822f773",
        )
        url = "https://www.nist.gov/itl/ai-ri" + fragment
        values = [match.group(0) for match in re.finditer(CREDENTIAL_PATTERN, url)]
        self.assertEqual(values, [fragment])
        self.assertEqual(
            evaluate_matches([Match("preserved.md", value) for value in values]),
            ([], 1),
        )

    def test_nist_resources_exception_does_not_accept_other_values(self):
        fragment = "sk-" + "management-framework-resources"
        for value in (fragment + "x", fragment[:-1], "sk-" + "unreviewed-example-value"):
            with self.subTest(digest=match_sha256(value)):
                url = "https://www.nist.gov/itl/ai-ri" + value
                values = [match.group(0) for match in re.finditer(CREDENTIAL_PATTERN, url)]
                self.assertEqual(values, [value])
                self.assertEqual(
                    evaluate_matches([Match("preserved.md", match) for match in values]),
                    (["preserved.md"], 0),
                )

    def test_smithsonian_exception_is_exact(self):
        fragment = "sk-" + "university-library-congress-coahoma-county-study-1941-1942-john"
        self.assertEqual(
            match_sha256(fragment),
            "ffd40f91f2cd7e501b305170a8a35d6501c09d89587a5ecfd4b09d7170791992",
        )
        for value, expected in (
            (fragment, ([], 1)),
            (fragment + "x", (["preserved.md"], 0)),
            (fragment[:-1], (["preserved.md"], 0)),
            ("sk-" + "unreviewed-example-value", (["preserved.md"], 0)),
        ):
            with self.subTest(digest=match_sha256(value)):
                url = "https://www.si.edu/object/lost-delta-found-rediscovering-fi" + value
                url += "%3Asiris_sil_772530?utm_source=chatgpt.com"
                matches = [m.group(0) for m in re.finditer(CREDENTIAL_PATTERN, url)]
                self.assertEqual(matches, [value])
                self.assertEqual(
                    evaluate_matches([Match("preserved.md", match) for match in matches]),
                    expected,
                )


class HistoricalEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.path = "GC ARCHIVE/GC 2026/synthetic/targets.json"
        self.value = "AKIA" + "0" * 16
        self.body = ("synthetic historical URL metadata " + self.value).encode()
        self.exception = guard.HistoricalException(
            self.path, hashlib.sha256(self.body).hexdigest(), match_sha256(self.value))

    def evaluate(self, matches=None, body=None):
        return guard.evaluate_scan(
            matches if matches is not None else [Match(self.path, self.value)],
            lambda path: self.body if body is None else body,
            allowed_hashes=set(), exceptions=(self.exception,))

    def test_exact_historical_tuple_passes(self):
        self.assertEqual(self.evaluate(), ([], 0, 1))

    def test_changed_bytes_and_different_paths_fail(self):
        for body in (self.body + b" ", self.body[:-1], b"different"):
            self.assertEqual(self.evaluate(body=body), ([self.path], 0, 0))
        for path in (self.path + ".copy", self.path.lower(), "elsewhere.json"):
            self.assertEqual(self.evaluate([Match(path, self.value)]), ([path], 0, 0))

    def test_other_identifiers_and_additional_credentials_fail(self):
        other = "AKIA" + "1" * 16
        self.assertEqual(self.evaluate([Match(self.path, other)]), ([self.path], 0, 0))
        # Even a fixture-approved blob never exempts unapproved matches in that blob.
        self.assertEqual(self.evaluate([Match(self.path, self.value), Match(self.path, other)]),
                         ([self.path], 0, 1))
        self.assertEqual(self.evaluate(body=self.body + other.encode()), ([self.path], 0, 0))

    def test_missing_blob_fails_closed(self):
        def missing(path):
            raise RuntimeError("synthetic failure")
        with self.assertRaises(RuntimeError):
            guard.evaluate_scan([Match(self.path, self.value)], missing,
                                exceptions=(self.exception,))

    def test_production_historical_configuration_is_exact(self):
        self.assertEqual(len(guard.HISTORICAL_EXCEPTIONS), 2)
        entry = guard.HISTORICAL_EXCEPTIONS[0]
        self.assertEqual(entry.path, "GC ARCHIVE/GC 2026/GC GPT-6 RESPONSE VERSION AUDIT - 2026-10-24/ACCOUNT EXPORT BRANCH EXAMINATION - 2026-10-26/targets.json")
        self.assertEqual(entry.file_sha256, "b3b856b40d3ef9aec3f74a2eb4fb2105e3d286e764ee2fead57b15692491634b")
        self.assertEqual(entry.identifier_sha256, "49c1dfd2687d4324487d996f59063cc7c4fc98f4d4a1bdccf47c9ba6a8f34b9b")
        self.assertNotIn(entry.identifier_sha256, APPROVED_FALSE_POSITIVE_SHA256)

    def test_postmodern_music_exception_is_exact(self):
        entry = guard.HISTORICAL_EXCEPTIONS[1]
        self.assertEqual(entry.path, (
            "GC TEXT FILES/GC GPT-6.2/GC MUSIC - GENRES/"
            "20261206-0016-ChatGPT-Postmodern Music Explained.md"
        ))
        self.assertEqual(entry.file_sha256, "87f03ba76843ac96262d41c545e90629f3a7f92eb06e3c709d32717569e836cf")
        self.assertEqual(entry.identifier_sha256, "f9ffba75644722ce79123f83e594d09361955a6dae88c3fc47eb5c5e6b61cdfa")
        self.assertNotIn(entry.identifier_sha256, APPROVED_FALSE_POSITIVE_SHA256)

    def test_tree_scan_uses_resolved_tree_blob(self):
        oid = "a" * 40
        original = guard.evaluate_scan
        def evaluate(matches, reader):
            return original(matches, reader, allowed_hashes=set(), exceptions=(self.exception,))
        with patch.object(guard, "git_bytes", side_effect=[oid.encode(), self.body]) as git, \
             patch.object(guard, "git_grep", return_value=[Match(self.path, self.value)]) as grep, \
             patch.object(guard, "evaluate_scan", side_effect=evaluate):
            self.assertEqual(guard.scan_source(tree="HEAD", staged=False), ([], 0, 1))
            grep.assert_called_once_with(tree=oid, staged=False)
            self.assertEqual(git.call_args_list[-1].args[0], ["cat-file", "blob", oid + ":" + self.path])

    def test_staged_scan_uses_index_blob_not_working_copy(self):
        oid = "b" * 40
        snapshot = ("100644 " + oid + " 0\t" + self.path + "\0").encode()
        original = guard.evaluate_scan
        def evaluate(matches, reader):
            return original(matches, reader, allowed_hashes=set(), exceptions=(self.exception,))
        for body, result in [(self.body, ([], 0, 1)), (self.body + b"changed", ([self.path], 0, 0))]:
            with patch.object(guard, "git_bytes", side_effect=[snapshot, body, snapshot]) as git, \
                 patch.object(guard, "git_grep", return_value=[Match(self.path, self.value)]), \
                 patch.object(guard, "evaluate_scan", side_effect=evaluate):
                self.assertEqual(guard.scan_source(tree=None, staged=True), result)
                self.assertEqual(git.call_args_list[1].args[0], ["cat-file", "blob", oid])

    def test_changed_index_and_unmerged_entries_fail(self):
        with patch.object(guard, "git_bytes", side_effect=[b"", b"changed"]), \
             patch.object(guard, "git_grep", return_value=[]):
            with self.assertRaises(RuntimeError):
                guard.scan_source(tree=None, staged=True)
        with self.assertRaises(ValueError):
            guard.staged_blob_ids(b"100644 abc 2\tfile\0")
        self.assertEqual(guard.staged_blob_ids(b"120000 abc 0\tlink\0"), {})

    def test_diagnostics_never_print_values(self):
        for failure in (RuntimeError(self.value), OSError(self.value), ValueError(self.value)):
            output = io.StringIO()
            with patch.object(guard, "scan_source", side_effect=failure), contextlib.redirect_stderr(output):
                self.assertEqual(guard.main(["--staged"]), 2)
            self.assertNotIn(self.value, output.getvalue())
        output = io.StringIO()
        with patch.object(guard, "scan_source", return_value=([self.path], 0, 0)), contextlib.redirect_stderr(output):
            self.assertEqual(guard.main(["--staged"]), 1)
        self.assertNotIn(self.value, output.getvalue())

    def test_git_reader_failure_does_not_echo_stderr(self):
        import subprocess
        failure = subprocess.CompletedProcess([], 1, b"", self.value.encode())
        with patch.object(guard.subprocess, "run", return_value=failure):
            with self.assertRaises(RuntimeError) as caught:
                guard.git_bytes(["cat-file", "blob", "missing"])
            self.assertNotIn(self.value, str(caught.exception))

    def test_six_new_false_positive_fragments_and_near_matches(self):
        fixtures = {'949f6f27cb8f470b0f1c0373837ed82eed8ab72039f71bcba35abaa51aa2a9dc': 'sk-documentary-alex-gibney', 'f1a15ba6ad44beaf99fce2f094fcf2cf79d2023f6fddb27c9ee013a8f0d10855': 'sk-and-artificial-zuckerberg-musk-and-altman-movies-tech', 'ad21fef15311b73a76d3b8554f0b047f4f718d373f4f892797df0d45cc40de1b': 'sk-management-framework-faqs', '0a86a8a0dd804770e50ddc70e09930dc27183774f4b629bb4ab26a1e2b960403': 'sk-management-artificial', 'b18ee25c465f3fa9df51f8b9617b7c89270d43f64eeb9ed8445d457cc5521d2b': 'sk-management-framework-aims-improve-trustworthiness-artificial', 'a6d32527610e847dcfde7aad9ac95aa9d2c472c31585f209a065d68ede32133e': 'sk-management-framework-ai-rmf-10-launch'}
        self.assertEqual(len(fixtures), 6)
        for digest, value in fixtures.items():
            with self.subTest(digest=digest):
                self.assertEqual(match_sha256(value), digest)
                self.assertIn(digest, APPROVED_FALSE_POSITIVE_SHA256)
                self.assertEqual(evaluate_matches([Match("synthetic.json", value)]), ([], 1))
                for altered in (value + "x", value[:-1]):
                    self.assertEqual(evaluate_matches([Match("synthetic.json", altered)]), (["synthetic.json"], 0))


if __name__ == "__main__":
    unittest.main()
