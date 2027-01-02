#!/usr/bin/env python3

import contextlib
import json
import sqlite3
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from run_git_recovery_test import (
    RecoveryError,
    build_parser,
    changed_historical_archive_paths,
    changed_transcript_paths,
    compare_manifests,
    find_present_excluded_paths,
    historical_archive_manifest,
    recovery_workspace,
    redact_credentials,
    transcript_manifest,
    validate_database,
    validate_repository_url,
    verify_github_state,
)


class GitRecoveryTests(unittest.TestCase):
    def test_visibility_defaults_to_public_and_accepts_private(self):
        parser = build_parser()
        self.assertEqual(parser.parse_args([]).expected_visibility, "public")
        options = parser.parse_args(["--expected-visibility", "private", "--allow-source-changes"])
        self.assertEqual(options.expected_visibility, "private")
        self.assertTrue(options.allow_source_changes)

    def test_visibility_fields_must_match_expected_state(self):
        run = {"headSha": "abc", "status": "completed", "conclusion": "success", "url": "run-url"}
        for expected in ("private", "public"):
            for actual in ("PRIVATE", "PUBLIC", "INTERNAL", None):
                for private_flag in (True, False, None, "false"):
                    with self.subTest(expected=expected, actual=actual, private_flag=private_flag):
                        repo = {"defaultBranchRef": {"name": "main"}}
                        if actual is not None:
                            repo["visibility"] = actual
                        if private_flag is not None:
                            repo["isPrivate"] = private_flag
                        responses = [
                            subprocess.CompletedProcess([], 0, stdout=json.dumps(data))
                            for data in (None, repo, [run])
                        ]
                        with patch("run_git_recovery_test.run_command", side_effect=responses) as command:
                            if actual == expected.upper() and private_flag is (expected == "private"):
                                result = verify_github_state("owner/repo", "abc", "check.yml", expected)
                                self.assertEqual(result, (actual, "run-url"))
                            else:
                                with self.assertRaisesRegex(RecoveryError, "visibility"):
                                    verify_github_state("owner/repo", "abc", "check.yml", expected)
                                self.assertEqual(command.call_count, 2)

    def test_recovery_workspace_is_removed_after_success(self):
        with tempfile.TemporaryDirectory() as parent:
            marker = Path(parent) / "preserve-parent.txt"
            marker.write_text("preserve\n", encoding="utf-8")
            recovered_path = None
            with recovery_workspace(parent=Path(parent)) as workspace:
                recovered_path = workspace
                self.assertTrue(workspace.is_dir())
            self.assertIsNotNone(recovered_path)
            self.assertFalse(recovered_path.exists())
            self.assertEqual(marker.read_text(encoding="utf-8"), "preserve\n")

    def test_recovery_workspace_is_removed_after_failure(self):
        with tempfile.TemporaryDirectory() as parent:
            recovered_path = None
            with self.assertRaisesRegex(RuntimeError, "simulated"):
                with recovery_workspace(parent=Path(parent)) as workspace:
                    recovered_path = workspace
                    raise RuntimeError("simulated failure")
            self.assertIsNotNone(recovered_path)
            self.assertFalse(recovered_path.exists())

    def test_repository_url_accepts_only_configured_canonical_https(self):
        validate_repository_url(
            "https://github.com/jblattnernyc/grand-chronology.git",
            "jblattnernyc/grand-chronology",
        )
        with self.assertRaises(RecoveryError):
            validate_repository_url(
                "https://example.com/jblattnernyc/grand-chronology.git",
                "jblattnernyc/grand-chronology",
            )

    def test_repository_url_rejects_embedded_credentials(self):
        with self.assertRaises(RecoveryError):
            validate_repository_url(
                "https://token@github.com/jblattnernyc/grand-chronology.git",
                "jblattnernyc/grand-chronology",
            )

    def test_diagnostics_redact_embedded_credentials(self):
        value = redact_credentials(
            "fatal: https://secret-value@github.com/jblattnernyc/repository.git"
        )
        self.assertNotIn("secret-value", value)
        self.assertIn("[REDACTED]", value)

    def test_manifest_comparison_detects_missing_and_altered_files(self):
        with self.assertRaisesRegex(RecoveryError, "missing=1, altered=1"):
            compare_manifests(
                {"one.md": "aaa", "two.md": "bbb"},
                {"one.md": "ccc"},
                label="test",
            )

    def test_excluded_path_detection_is_dynamic(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertEqual(find_present_excluded_paths(root), [])
            (root / "GC PUBLIC EDITION").mkdir()
            self.assertEqual(
                find_present_excluded_paths(root), ["GC PUBLIC EDITION"]
            )

    @contextlib.contextmanager
    def _expect_connection_closed(self, database):
        # Keep a real connection alive so garbage collection cannot mask a missing close.
        with contextlib.closing(sqlite3.connect(database)) as connection:
            with patch.object(sqlite3, "connect", return_value=connection) as connect:
                yield
            connect.assert_called_once_with(database)
            with self.assertRaisesRegex(sqlite3.ProgrammingError, "closed"):
                connection.cursor()

    @staticmethod
    def _create_recovery_database(database):
        with contextlib.closing(sqlite3.connect(database)) as connection, connection:
            connection.executescript(
                """
                CREATE TABLE index_metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                CREATE TABLE sessions (relative_path TEXT NOT NULL, sha256 TEXT NOT NULL);
                INSERT INTO index_metadata VALUES ('schema_version', '4');
                INSERT INTO index_metadata VALUES ('extraction_rules_version', 'test');
                INSERT INTO index_metadata VALUES ('session_file_count', '1');
                INSERT INTO sessions VALUES ('GC GPT-5.6/example.md', 'abc');
                """
            )

    def test_database_fixture_closes_connection(self):
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "index.sqlite"
            with self._expect_connection_closed(database):
                self._create_recovery_database(database)

    def test_database_validation_uses_manifest_count_and_hashes(self):
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "index.sqlite"
            self._create_recovery_database(database)
            manifest = {"GC TEXT FILES/GC GPT-5.6/example.md": "abc"}
            with self._expect_connection_closed(database):
                self.assertEqual(validate_database(database, manifest), 1)

    def test_database_validation_rejects_dynamic_count_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "index.sqlite"
            self._create_recovery_database(database)
            with self._expect_connection_closed(database):
                with self.assertRaisesRegex(RecoveryError, "manifest"):
                    validate_database(database, {})

    def test_database_validation_rejects_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "index.sqlite"
            self._create_recovery_database(database)
            manifest = {"GC TEXT FILES/GC GPT-5.6/example.md": "different"}
            with self._expect_connection_closed(database):
                with self.assertRaisesRegex(RecoveryError, "altered=1"):
                    validate_database(database, manifest)

    def test_database_validation_rejects_non_database_file(self):
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "index.sqlite"
            database.write_text("not a SQLite database", encoding="utf-8")
            with self._expect_connection_closed(database):
                with self.assertRaisesRegex(RecoveryError, "SQLite validation failed"):
                    validate_database(database, {})

    def test_transcript_manifest_and_change_detection_exclude_index_docs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            transcript = root / "GC TEXT FILES/GC GPT-5.6/example.md"
            index_doc = root / "GC TEXT FILES/GC INDEX/README.md"
            transcript.parent.mkdir(parents=True)
            index_doc.parent.mkdir(parents=True)
            transcript.write_text("archived transcript\n", encoding="utf-8")
            index_doc.write_text("index documentation\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                [
                    "git",
                    "-c",
                    "user.name=Test User",
                    "-c",
                    "user.email=test@example.invalid",
                    "commit",
                    "-q",
                    "-m",
                    "fixture",
                ],
                cwd=root,
                check=True,
            )
            self.assertEqual(len(transcript_manifest(root)), 1)
            index_doc.write_text("updated documentation\n", encoding="utf-8")
            self.assertEqual(changed_transcript_paths(root), [])
            transcript.write_text("changed transcript\n", encoding="utf-8")
            self.assertEqual(
                changed_transcript_paths(root),
                ["GC TEXT FILES/GC GPT-5.6/example.md"],
            )

    def test_untracked_transcript_is_detected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            readme = root / "README.md"
            readme.write_text("fixture\n", encoding="utf-8")
            subprocess.run(["git", "add", "README.md"], cwd=root, check=True)
            subprocess.run(
                [
                    "git",
                    "-c",
                    "user.name=Test User",
                    "-c",
                    "user.email=test@example.invalid",
                    "commit",
                    "-q",
                    "-m",
                    "fixture",
                ],
                cwd=root,
                check=True,
            )
            transcript = root / "GC TEXT FILES/GC GPT-5.6/new.md"
            transcript.parent.mkdir(parents=True)
            transcript.write_text("new transcript\n", encoding="utf-8")
            self.assertEqual(
                changed_transcript_paths(root),
                ["GC TEXT FILES/GC GPT-5.6/new.md"],
            )

    def test_historical_archive_manifest_and_change_detection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            archive_file = root / "GC ARCHIVE/GC 2026/report.md"
            archive_file.parent.mkdir(parents=True)
            archive_file.write_text("historical report\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                [
                    "git",
                    "-c",
                    "user.name=Test User",
                    "-c",
                    "user.email=test@example.invalid",
                    "commit",
                    "-q",
                    "-m",
                    "fixture",
                ],
                cwd=root,
                check=True,
            )
            manifest = historical_archive_manifest(root)
            self.assertEqual(list(manifest), ["GC ARCHIVE/GC 2026/report.md"])
            self.assertEqual(changed_historical_archive_paths(root), [])
            archive_file.write_text("changed report\n", encoding="utf-8")
            self.assertEqual(
                changed_historical_archive_paths(root),
                ["GC ARCHIVE/GC 2026/report.md"],
            )


if __name__ == "__main__":
    unittest.main()
