#!/usr/bin/env python3

import unittest

from check_git_repository import (
    Change,
    case_only_collisions,
    is_active_project_workspace_path,
    is_historical_archive_path,
    is_transcript_path,
    parse_name_status,
    preservation_violations,
    scope_violation,
    special_stage_entries,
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
        violations, transcript_additions, archive_additions, draft_runner_relocations = preservation_violations(
            [
                Change("A", None, "GC TEXT FILES/GC GPT-5.6/new.md"),
                Change("M", None, "GC TEXT FILES/GC GPT-5.5/existing.md"),
                Change("M", None, "GC TEXT FILES/GC INDEX/README.md"),
            ]
        )
        self.assertEqual(transcript_additions, 1)
        self.assertEqual(archive_additions, 0)
        self.assertEqual(draft_runner_relocations, 0)
        self.assertEqual(violations, ["M\tGC TEXT FILES/GC GPT-5.5/existing.md"])

    def test_historical_archive_is_append_only(self):
        self.assertTrue(is_historical_archive_path("GC ARCHIVE/GC 2026/report.md"))
        violations, transcript_additions, archive_additions, draft_runner_relocations = preservation_violations(
            [
                Change("A", None, "GC ARCHIVE/GC 2026/new-report.md"),
                Change("M", None, "GC ARCHIVE/GC 2025/existing-report.md"),
                Change("D", "GC ARCHIVE/GC 2024/old-report.md", None),
            ]
        )
        self.assertEqual(transcript_additions, 0)
        self.assertEqual(archive_additions, 1)
        self.assertEqual(draft_runner_relocations, 0)
        self.assertEqual(
            violations,
            [
                "M\tGC ARCHIVE/GC 2025/existing-report.md",
                "D\tGC ARCHIVE/GC 2024/old-report.md",
            ],
        )

    def test_active_root_level_gc_workspaces_cannot_be_tracked(self):
        self.assertTrue(
            is_active_project_workspace_path(
                "GC INDEX QUALITY ASSESSMENT/FINAL_REPORT.md"
            )
        )
        self.assertIsNotNone(
            scope_violation("GC INDEX QUALITY ASSESSMENT/FINAL_REPORT.md")
        )
        self.assertFalse(
            is_active_project_workspace_path("GC APPS/GC RUNNER/gc_runner.py")
        )
        self.assertFalse(
            is_active_project_workspace_path("GC ARCHIVE/GC 2026/report.md")
        )
        self.assertFalse(
            is_active_project_workspace_path("GC TEXT FILES/GC GPT-5.6/example.md")
        )

    def test_archive_accessions_require_year_directory_and_exclude_disposables(self):
        self.assertIsNone(
            scope_violation(
                "GC ARCHIVE/GC 2026/GC INDEX QUALITY ASSESSMENT/FINAL_REPORT.md"
            )
        )
        self.assertIsNotNone(
            scope_violation("GC ARCHIVE/GC INDEX QUALITY ASSESSMENT/FINAL_REPORT.md")
        )
        self.assertIsNotNone(
            scope_violation(
                "GC ARCHIVE/GC 2026/GC INDEX QUALITY ASSESSMENT/node_modules/pkg/index.js"
            )
        )
        self.assertIsNotNone(
            scope_violation(
                "GC ARCHIVE/GC 2026/GC INDEX QUALITY ASSESSMENT/release/app.dmg"
            )
        )

    def test_scope_detects_case_only_collisions(self):
        self.assertEqual(
            case_only_collisions(
                [
                    "GC ARCHIVE/GC 2026/GC PROJECT/README.md",
                    "GC ARCHIVE/GC 2026/gc project/readme.md",
                    "AGENTS.md",
                ]
            ),
            [
                (
                    "GC ARCHIVE/GC 2026/GC PROJECT/README.md",
                    "GC ARCHIVE/GC 2026/gc project/readme.md",
                )
            ],
        )

    def test_scope_rejects_archive_symlinks_and_all_gitlinks(self):
        gitlink_record = (
            "160000 aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa 0\tvendor/repository"
        )
        archive_symlink_record = (
            "120000 bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb 0\t"
            "GC ARCHIVE/GC 2026/GC PROJECT/link"
        )
        gitlinks, archive_symlinks = special_stage_entries(
            [
                gitlink_record,
                archive_symlink_record,
                "120000 cccccccccccccccccccccccccccccccccccccccc 0\tGC APPS/local-link",
                "100644 dddddddddddddddddddddddddddddddddddddddd 0\tGC ARCHIVE/GC 2026/report.md",
            ]
        )
        self.assertEqual(gitlinks, [gitlink_record])
        self.assertEqual(archive_symlinks, [archive_symlink_record])

    def test_owner_authorized_draft_runner_relocation_is_exact(self):
        draft_source = "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/gc_draft_runner.py"
        draft_readme = "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/README.md"
        draft_changelog = "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/CHANGELOG.md"
        active_root = "GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/"
        violations, transcript_additions, archive_additions, draft_runner_relocations = preservation_violations(
            [
                Change("R100", draft_source, f"{active_root}gc_draft_runner.py"),
                Change("R100", draft_readme, f"{active_root}README.md"),
                Change("R100", draft_changelog, f"{active_root}CHANGELOG.md"),
                Change("D", draft_readme, None),
                Change("R100", draft_source, f"{draft_source}.moved"),
                Change(
                    "M",
                    None,
                    "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/unapproved-helper.py",
                ),
                Change("M", None, "GC ARCHIVE/GC 2026/other-record.md"),
            ]
        )
        self.assertEqual(transcript_additions, 0)
        self.assertEqual(archive_additions, 0)
        self.assertEqual(draft_runner_relocations, 3)
        self.assertEqual(
            violations,
            [
                f"D\t{draft_readme}",
                f"R100\t{draft_source}.moved",
                "M\tGC ARCHIVE/GC 2026/GC DRAFT RUNNER/unapproved-helper.py",
                "M\tGC ARCHIVE/GC 2026/other-record.md",
            ],
        )

    def test_scope_accepts_historical_archive_and_rejects_disposables(self):
        self.assertIsNone(scope_violation("GC ARCHIVE/GC 2026/audit_summary.json"))
        self.assertIsNone(scope_violation("GC ARCHIVE/GC 2025/prototype.sqlite"))
        self.assertIsNotNone(scope_violation("GC ARCHIVE/.DS_Store"))
        self.assertIsNotNone(
            scope_violation("GC ARCHIVE/GC 2026/__pycache__/report.pyc")
        )

    def test_scope_rejects_private_and_generated_paths(self):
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
