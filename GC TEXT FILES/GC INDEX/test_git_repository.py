#!/usr/bin/env python3

import unittest
import contextlib
import hashlib
import io
import os
import tempfile
import subprocess
from pathlib import Path
from unittest.mock import patch

import check_git_repository as guard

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


class IndexTestEnvironmentTests(unittest.TestCase):
    def _assert_suite_blocked(self, git_response):
        makefile = Path(__file__).resolve().with_name("Makefile")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            git = root / "git"
            git.write_text(
                '#!/bin/sh\n'
                'printf "%s\\n" "$@" > "$HOME/git-args"\n'
                f'{git_response}\n',
                encoding="utf-8",
            )
            git.chmod(0o700)
            probe = root / "probe"
            probe.write_text('#!/bin/sh\n: > "$HOME/launched"\n', encoding="utf-8")
            probe.chmod(0o700)
            result = subprocess.run(
                ["make", "-f", str(makefile), "test", f"PYTHON={probe}"],
                cwd=root, capture_output=True, text=True,
                env={"HOME": str(root), "PATH": f"{root}{os.pathsep}{os.environ['PATH']}"},
            )
            self.assertEqual(
                (root / "git-args").read_text().splitlines(),
                ["rev-parse", "--local-env-vars"],
            )
            self.assertGreater(result.returncode, 0, result.stderr)
            self.assertFalse((root / "launched").exists(), "Test suite was launched")

    def test_failed_git_variable_discovery_blocks_suite(self):
        # Partial output must not mask a failed command.
        self._assert_suite_blocked("echo GIT_DIR\nexit 1")

    def test_empty_git_variable_list_blocks_suite(self):
        self._assert_suite_blocked("exit 0")

    def test_failed_variable_removal_blocks_suite(self):
        # PPID is read-only in the Makefile's zsh shell.
        self._assert_suite_blocked("echo PPID")

    def test_linked_worktree_settings_do_not_reach_git_fixtures(self):
        makefile = Path(__file__).resolve().with_name("Makefile")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            repo, linked, fixture = (root / name for name in ("repo", "linked", "fixture"))
            env = {"PATH": os.environ["PATH"], "HOME": str(root), "GIT_CONFIG_NOSYSTEM": "1"}

            def git(cwd, *args):
                return subprocess.check_output(
                    ["git", *args], cwd=cwd, env=env, text=True
                ).strip()

            git(root, "init", "-q", str(repo))
            git(root, "init", "-q", str(fixture))
            git(repo, "config", "user.name", "Owner")
            git(repo, "config", "user.email", "owner@example.invalid")
            git(repo, "commit", "-q", "--allow-empty", "-m", "Baseline")
            git(repo, "worktree", "add", "-q", "--detach", str(linked))
            admin = Path(git(linked, "rev-parse", "--absolute-git-dir"))
            paths = [repo / ".git" / "config", admin / "HEAD", admin / "index"]
            before = {p: p.read_bytes() for p in paths}
            commit = git(linked, "rev-parse", "HEAD")

            # Exercise the real recipe without recursively launching unittest.
            probe = root / "probe"
            probe.write_text(
                '#!/bin/sh\nset -eu\n'
                'git -C "$FIXTURE" config --local user.name Fixture\n'
                'test -z "${GIT_DIR+x}${GIT_INDEX_FILE+x}${GIT_PREFIX+x}"\n',
                encoding="utf-8",
            )
            probe.chmod(0o700)
            result = subprocess.run(
                ["make", "-f", str(makefile), "test", f"PYTHON={probe}"],
                cwd=linked, capture_output=True, text=True,
                env=dict(env, FIXTURE=str(fixture), GIT_DIR=str(admin),
                         GIT_INDEX_FILE=str(admin / "index"), GIT_PREFIX=""),
            )
            for path, original in before.items():
                self.assertEqual(path.read_bytes(), original, str(path))
            self.assertEqual(git(linked, "rev-parse", "HEAD"), commit)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(git(fixture, "config", "--local", "user.name"), "Fixture")


class RtfRelocationTests(unittest.TestCase):
    def setUp(self):
        self.source, (self.destination, _) = next(iter(guard.AUTHORIZED_RTF_RELOCATIONS.items()))
        self.content = b"synthetic unused template"
        self.digest = hashlib.sha256(self.content).hexdigest()
        self.before = {self.source: ("100644", "old")}
        self.after = {self.destination: ("100644", "new")}
        self.rename = [Change("R100", self.source, self.destination)]
        self.pair = [Change("D", self.source, None), Change("A", None, self.destination)]

    def evaluate(self, changes=None, before=None, after=None, blob=None):
        with patch.object(guard, "AUTHORIZED_RTF_RELOCATIONS", {
            self.source: (self.destination, self.digest)
        }), patch.object(guard, "run_git", return_value=self.content if blob is None else blob):
            return preservation_violations(guard.validate_relocations(
                self.rename if changes is None else changes,
                self.before if before is None else before,
                self.after if after is None else after,
            ))[0]

    def test_exact_rename_and_delete_add_pass(self):
        self.assertEqual(self.evaluate(), [])
        self.assertEqual(self.evaluate(self.pair), [])

    def test_changed_bytes_at_both_endpoints_fail(self):
        self.assertTrue(self.evaluate(blob=b"changed identically"))

    def test_each_endpoint_digest_is_checked(self):
        for changed_oid in ("old", "new"):
            with self.subTest(changed_oid=changed_oid), patch.object(
                guard, "AUTHORIZED_RTF_RELOCATIONS",
                {self.source: (self.destination, self.digest)}
            ), patch.object(guard, "run_git", side_effect=lambda args:
                            b"changed" if args[-1] == changed_oid else self.content):
                result = guard.validate_relocations(self.rename, self.before, self.after)
                self.assertTrue(preservation_violations(result)[0])

    def test_changed_index_or_head_fails_closed(self):
        for index_changed in (True, False):
            with self.subTest(index_changed=index_changed):
                values = ([b"tree", b"index", b"", b"changed"] if index_changed
                          else [b"tree", b"index", b"", b"index", b"newtree"])
                with patch.object(guard, "run_git", side_effect=values), \
                     patch.object(guard, "relocation_entries", return_value={}):
                    with self.assertRaisesRegex(RuntimeError, "inputs changed"):
                        guard.staged_changes()

    def test_unmerged_index_entry_fails_closed(self):
        record = f"100644 {'a' * 40} 2\t{self.source}\0".encode()
        with patch.object(guard, "run_git", return_value=record):
            with self.assertRaisesRegex(RuntimeError, "stage-0"):
                guard.relocation_entries(None)

    def test_modes_and_symlinks_fail(self):
        for old, new in [("100644", "100755"), ("120000", "120000"), ("100644", "120000")]:
            with self.subTest(old=old, new=new):
                self.assertTrue(self.evaluate(before={self.source: (old, "old")},
                                             after={self.destination: (new, "new")}))

    def test_missing_destination_retained_source_existing_destination_fail(self):
        self.assertTrue(self.evaluate(after={}))
        self.assertTrue(self.evaluate(after=self.before | self.after))
        self.assertTrue(self.evaluate(before=self.before | self.after))
        self.assertTrue(self.evaluate([self.pair[0]], after={}))
        self.assertTrue(self.evaluate(self.pair, before={}))
        self.assertTrue(self.evaluate([Change("D", self.source + ".other", None),
                                      self.pair[1]], before={}))

    def test_other_paths_case_copy_and_partial_rename_fail(self):
        cases = [Change("R100", self.source, self.destination + ".other"),
                 Change("R100", self.source + ".other", self.destination),
                 Change("R100", self.source.lower(), self.destination),
                 Change("R100", self.source, self.destination.lower()),
                 Change("C100", self.source, self.destination),
                 Change("R099", self.source, self.destination)]
        for change in cases:
            with self.subTest(change=change):
                self.assertTrue(self.evaluate([change]))

    def test_later_archive_changes_and_other_records_remain_blocked(self):
        for change in [Change("M", None, self.destination),
                       Change("D", self.destination, None),
                       Change("R100", self.destination, self.destination + ".moved"),
                       Change("M", None, "GC TEXT FILES/GC GPT-6/session.md"),
                       Change("M", None, "GC ARCHIVE/GC 2026/other.md")]:
            with self.subTest(change=change):
                self.assertTrue(self.evaluate([change], before=self.after))

    def test_unreadable_blob_fails_closed(self):
        with patch.object(guard, "run_git", side_effect=RuntimeError("unreadable")):
            with self.assertRaises(RuntimeError):
                guard.validate_relocations(self.rename, self.before, self.after)

    def test_both_production_mappings_are_fixed(self):
        self.assertEqual(len(guard.AUTHORIZED_RTF_RELOCATIONS), 2)
        self.assertEqual({h for _, h in guard.AUTHORIZED_RTF_RELOCATIONS.values()}, {
            "d9b7b9109341bd68065036dcc397cebfc34699d6eacfc4703c35c87299e5939e",
            "df3f37d52f4d9f344ac72c11c1623abbe51831ebce56445ecde4c5d94d588b67"})

    def test_real_staged_and_range_checks_for_both_mappings(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            def git(*args):
                return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.DEVNULL)
            git("init", "-q")
            git("config", "user.name", "Synthetic Test")
            git("config", "user.email", "test@example.invalid")
            mapping = {}
            for source, (destination, _) in guard.AUTHORIZED_RTF_RELOCATIONS.items():
                content = self.content + source.encode()
                mapping[source] = (destination, hashlib.sha256(content).hexdigest())
                path = root / source
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            git("add", ".")
            git("commit", "-qm", "before")
            base = git("rev-parse", "HEAD").decode().strip()
            for source, (destination, _) in mapping.items():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                (root / source).rename(target)
            git("add", "-A")
            with patch.object(guard, "repository_root", return_value=root), \
                 patch.object(guard, "AUTHORIZED_RTF_RELOCATIONS", mapping):
                self.assertEqual(preservation_violations(guard.staged_changes())[0], [])
                git("commit", "-qm", "after")
                self.assertEqual(preservation_violations(guard.ranged_changes(base, "HEAD"))[0], [])
                for _, (destination, _) in mapping.items():
                    (root / destination).write_bytes(b"changed")
                git("add", "-A")
                self.assertEqual(len(preservation_violations(guard.staged_changes())[0]), 2)


class ModernistRelocationTests(unittest.TestCase):
    def test_exact_paths_and_contents(self):
        name = "20261202-0031-ChatGPT-Modernist Music Explained.md"
        source = "GC TEXT FILES/GC GPT-6.2/GC MUSIC/" + name
        dest = "GC TEXT FILES/GC GPT-6.2/GC MUSIC - GENRES/" + name
        self.assertEqual(guard.authorized_relocations()[source], (
            dest, "c0fccdf44c3ef4930a54116d418c036bc43a3fde80511db99331e8ab19bd25c4"))
        before = {source: ("100644", "original")}
        after = {dest: ("100644", "relocated")}
        rename = [Change("R100", source, dest)]
        delete = Change("D", source, None)
        add = Change("A", None, dest)
        content = b"approved fixture"
        cases = [
            ("rename", rename, before, after, {}, True),
            ("delete/add", [delete, add], before, after, {}, True),
            ("add/delete", [add, delete], before, after, {}, True),
            ("altered source", rename, before, after, {"original": b"changed"}, False),
            ("altered destination", [delete, add], before, after, {"relocated": b"changed"}, False),
            ("different destination", [Change("R100", source, dest + ".other")],
             before, {dest + ".other": after[dest]}, {}, False),
            ("deletion alone", [delete], before, {}, {}, False),
            ("destination already existed", rename, before | after, after, {}, False),
            ("mode change", rename, before, {dest: ("100755", "relocated")}, {}, False),
            ("later edit", [Change("M", None, dest)], after, after, {}, False),
            ("original accession", [Change("A", None, source)], {}, before, {}, True),
        ]
        for label, changes, old, new, overrides, allowed in cases:
            with self.subTest(label=label), patch.object(
                guard, "MODERNIST_SHA256", hashlib.sha256(content).hexdigest()
            ), patch.object(guard, "run_git", side_effect=lambda args: overrides.get(args[-1], content)):
                checked = guard.validate_relocations(changes, old, new)
                self.assertEqual(not preservation_violations(checked)[0], allowed)


class HistoricalSizeExceptionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.path = "GC ARCHIVE/GC 2026/synthetic/evidence.json"
        self.content = b"synthetic preserved evidence"
        self.file = self.root / self.path
        self.file.parent.mkdir(parents=True)
        self.file.write_bytes(self.content)
        self.oid = "a" * 40
        self.records = [f"100644 {self.oid} 0\t{self.path}"]
        self.blob = self.content
        self.paths = [self.path]
        self.exceptions = {self.path: (len(self.content), hashlib.sha256(self.content).hexdigest())}

    def run_scope(self, limit=1):
        def git(args):
            if args == ["ls-files", "-z"]:
                return ("\0".join(self.paths) + "\0").encode()
            if args == ["ls-files", "--stage", "-z"]:
                return ("\0".join(self.records) + "\0").encode()
            if args == ["cat-file", "blob", self.oid]:
                if isinstance(self.blob, Exception):
                    raise self.blob
                return self.blob
            self.fail(f"Unexpected Git call: {args}")
        with patch.object(guard, "repository_root", return_value=self.root), \
             patch.object(guard, "run_git", side_effect=git), \
             patch.object(guard, "HISTORICAL_SIZE_EXCEPTIONS", self.exceptions), \
             contextlib.redirect_stdout(io.StringIO()), \
             contextlib.redirect_stderr(io.StringIO()):
            return guard.check_scope(limit)

    def test_exact_working_and_staged_bytes_pass(self):
        self.assertEqual(self.run_scope(), 0)

    def test_changed_working_size_fails_even_below_limit(self):
        self.file.write_bytes(b"x")
        self.assertEqual(self.run_scope(100), 1)

    def test_same_size_working_corruption_fails(self):
        self.file.write_bytes(b"x" * len(self.content))
        self.assertEqual(self.run_scope(), 1)

    def test_staged_size_and_digest_are_independently_checked(self):
        for blob in (b"x", b"x" * len(self.content)):
            with self.subTest(blob=blob):
                self.blob = blob
                self.assertEqual(self.run_scope(), 1)

    def test_missing_working_file_fails(self):
        self.file.unlink()
        self.assertEqual(self.run_scope(), 1)

    def test_missing_conflicted_and_nonregular_stage_entries_fail(self):
        for records in ([], [f"100644 {self.oid} 1\t{self.path}"],
                        self.records * 2, [f"120000 {self.oid} 0\t{self.path}"],
                        [f"160000 {self.oid} 0\t{self.path}"],
                        [f"100644 invalid 0\t{self.path}"]):
            with self.subTest(records=records):
                self.records = records
                self.assertEqual(self.run_scope(), 1)

    def test_unavailable_staged_blob_fails(self):
        self.blob = RuntimeError("synthetic unavailable blob")
        self.assertEqual(self.run_scope(), 1)

    def test_working_file_symlink_fails(self):
        target = self.root / "target"
        target.write_bytes(self.content)
        self.file.unlink()
        self.file.symlink_to(target)
        self.assertEqual(self.run_scope(), 1)

    def test_parent_symlink_fails(self):
        parent = self.file.parent
        moved = parent.with_name("moved")
        parent.rename(moved)
        parent.symlink_to(moved, target_is_directory=True)
        self.assertEqual(self.run_scope(), 1)

    def test_unlisted_oversized_path_fails(self):
        self.exceptions = {}
        self.assertEqual(self.run_scope(), 1)
        self.assertEqual(self.run_scope(100), 0)

    def test_same_bytes_at_different_path_do_not_qualify(self):
        self.paths = [self.path.replace("evidence.json", "copy.json")]
        (self.root / self.paths[0]).write_bytes(self.content)
        self.assertEqual(self.run_scope(), 1)

    def test_exception_does_not_bypass_case_collisions(self):
        self.paths.append(self.path.upper())
        self.assertEqual(self.run_scope(), 1)

    def test_changing_input_fails(self):
        original_fstat = guard.os.fstat
        calls = 0
        def changing_fstat(fd):
            nonlocal calls
            calls += 1
            if calls == 2:
                self.file.write_bytes(b"changed while reading")
            return original_fstat(fd)
        with patch.object(guard.os, "fstat", side_effect=changing_fstat):
            self.assertEqual(self.run_scope(), 1)

    def test_exception_does_not_bypass_forbidden_paths(self):
        with patch.object(guard, "scope_violation", return_value="synthetic forbidden path"):
            self.assertEqual(self.run_scope(), 1)

    def test_ordinary_limit_and_approved_population_remain_fixed(self):
        self.assertEqual(guard.DEFAULT_MAX_FILE_BYTES, 25 * 1024 * 1024)
        self.assertEqual(len(guard.HISTORICAL_SIZE_EXCEPTIONS), 7)
        self.assertEqual(sum(size for size, _ in guard.HISTORICAL_SIZE_EXCEPTIONS.values()), 508694371)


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
