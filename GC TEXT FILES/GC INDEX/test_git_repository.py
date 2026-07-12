#!/usr/bin/env python3

import unittest

from check_git_repository import (
    Change,
    is_transcript_path,
    parse_name_status,
    scope_violation,
    transcript_violations,
)


class GitRepositoryGuardTests(unittest.TestCase):
    def test_transcript_path_excludes_index_package(self):
        self.assertTrue(is_transcript_path("GC TEXT FILES/GC GPT-5.6/GC AI/example.md"))
        self.assertTrue(is_transcript_path("GC TEXT FILES/GC GPT-4/example.txt"))
        self.assertFalse(is_transcript_path("GC TEXT FILES/GC INDEX/README.md"))
        self.assertFalse(is_transcript_path("README.md"))

    def test_parse_name_status_supports_renames(self):
        changes = parse_name_status(
            b"A\0GC TEXT FILES/new.md\0R100\0GC TEXT FILES/old.md\0GC TEXT FILES/moved.md\0"
        )
        self.assertEqual(
            changes,
            [
                Change("A", None, "GC TEXT FILES/new.md"),
                Change("R100", "GC TEXT FILES/old.md", "GC TEXT FILES/moved.md"),
            ],
        )

    def test_only_new_transcript_additions_are_permitted(self):
        violations, additions = transcript_violations(
            [
                Change("A", None, "GC TEXT FILES/GC GPT-5.6/new.md"),
                Change("M", None, "GC TEXT FILES/GC GPT-5.5/existing.md"),
                Change("M", None, "GC TEXT FILES/GC INDEX/README.md"),
            ]
        )
        self.assertEqual(additions, 1)
        self.assertEqual(violations, ["M\tGC TEXT FILES/GC GPT-5.5/existing.md"])

    def test_scope_rejects_private_and_generated_paths(self):
        self.assertIsNotNone(scope_violation("GC ARCHIVE/example.pdf"))
        self.assertIsNotNone(scope_violation("GC PUBLIC EDITION/README.md"))
        self.assertIsNotNone(
            scope_violation(
                "GC APPS/GC RUNNER/docs/GC AUTORUNNER/example/outputs/runs/state.json"
            )
        )
        self.assertIsNotNone(scope_violation("GC TEXT FILES/GC INDEX/gc_text_files.sqlite"))
        self.assertIsNotNone(
            scope_violation(
                "GC APPS/GC RUNNER/GC RUNNER BUILDER/dist/Grand Chronology Runner.app/Contents/Info.plist"
            )
        )
        self.assertIsNotNone(
            scope_violation(
                "GC APPS/GC VERIFIER/GC VERIFIER BUILDER/build/Grand Chronology Verifier/Analysis-00.toc"
            )
        )
        self.assertIsNone(scope_violation("GC TEXT FILES/GC GPT-5.6/GC AI/new.md"))
        self.assertIsNone(
            scope_violation(
                "GC APPS/GC RUNNER/GC RUNNER BUILDER/build_all.sh"
            )
        )
        self.assertIsNone(
            scope_violation(
                "GC APPS/GC VERIFIER/GC VERIFIER BUILDER/build_all.sh"
            )
        )


if __name__ == "__main__":
    unittest.main()
