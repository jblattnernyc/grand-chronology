#!/usr/bin/env python3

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
        self.assertEqual(len(APPROVED_FALSE_POSITIVE_SHA256), 7)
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


if __name__ == "__main__":
    unittest.main()
