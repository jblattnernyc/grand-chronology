#!/usr/bin/env python3

import unittest

from check_committed_credentials import (
    APPROVED_FALSE_POSITIVE_SHA256,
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
        self.assertEqual(len(APPROVED_FALSE_POSITIVE_SHA256), 5)
        self.assertTrue(
            all(
                len(value) == 64
                and set(value) <= set("0123456789abcdef")
                for value in APPROVED_FALSE_POSITIVE_SHA256
            )
        )


if __name__ == "__main__":
    unittest.main()
