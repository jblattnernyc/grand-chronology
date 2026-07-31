#!/usr/bin/env python3
"""Synthetic regression tests for the closed GPT-5.6 transition validator."""

from __future__ import annotations

import copy
import hashlib
import json
import os
import subprocess
import tempfile
import unittest
import zipfile
from contextlib import contextmanager, redirect_stderr, redirect_stdout
from io import BytesIO, StringIO
from pathlib import Path
from unittest.mock import patch
from xml.sax.saxutils import escape

from check_git_repository import check_immutability, check_immutability_or_transition
from validate_gpt56_transition import (
    POPULATION,
    TRANSITION_SCOPE,
    TransitionValidationError,
    _validate_manifest,
    validate_transition,
)


MANIFEST_PATH = (
    "GC ARCHIVE/GC 2026/"
    "GC GPT-5.6 MARK ZHAO TRANSITION EVENT MANIFEST - 2026-08-01.json"
)
AUTHORIZATION_ID = "OWNER-AUTHORIZATION-2026-08-01"
AUTHORIZATION_PATH = "GC ARCHIVE/GC 2026/SYNTHETIC OWNER AUTHORIZATION.md"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def xlsx_bytes(rows: dict[int, tuple[str, str]], extra: str = "") -> bytes:
    cells = []
    for row, (filename, notes) in sorted(rows.items()):
        cells.append(
            f'<row r="{row}"><c r="A{row}" t="inlineStr"><is><t>{escape(filename)}</t></is></c>'
            f'<c r="B{row}" t="inlineStr"><is><t>{escape(notes)}</t></is></c></row>'
        )
    if extra:
        cells.append(f'<row r="99"><c r="C99" t="inlineStr"><is><t>{escape(extra)}</t></is></c></row>')
    parts = {
        "[Content_Types].xml": b'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>',
        "xl/workbook.xml": (
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<sheets><sheet name="Sessions" sheetId="1" r:id="rId1"/></sheets></workbook>'
        ).encode(),
        "xl/_rels/workbook.xml.rels": (
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Target="worksheets/sheet1.xml" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet"/>'
            '</Relationships>'
        ).encode(),
        "xl/worksheets/sheet1.xml": (
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            f'<sheetData>{"".join(cells)}</sheetData></worksheet>'
        ).encode(),
    }
    output = BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in parts.items():
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, data)
    return output.getvalue()


def run(repo: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return completed.stdout.strip()


def write(repo: Path, path: str, data: bytes) -> None:
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)


def commit(repo: Path, message: str) -> str:
    run(repo, "add", "-A")
    run(
        repo,
        "-c",
        "user.name=Grand Chronology Test",
        "-c",
        "user.email=test@example.invalid",
        "commit",
        "-m",
        message,
    )
    return run(repo, "rev-parse", "HEAD")


@contextmanager
def working_directory(path: Path):
    original = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(original)


class SyntheticTransition:
    def __init__(self, *, order: tuple[int, ...] = (1, 2, 3, 4), combine_first_two: bool = False):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        run(self.repo, "init", "-b", "main")
        self.authorization = b"Synthetic owner authorization; not operational evidence.\n"
        write(self.repo, AUTHORIZATION_PATH, self.authorization)
        self.source_data: dict[int, bytes] = {}
        self.mark_data: dict[int, bytes] = {}
        self.mark_paths: dict[int, str] = {}
        self.before_rows: dict[str, dict[int, tuple[str, str]]] = {}
        self.after_rows: dict[str, dict[int, tuple[str, str]]] = {}
        workbook_row_counts: dict[str, int] = {}
        for expected in POPULATION:
            number = expected["order"]
            source = f"Synthetic immutable Superpower record {number}.\n".encode()
            mark = (
                f"# Synthetic Mark Export {number}\n\n"
                "**Link:** [Conversation](https://chatgpt.com/c/"
                f"{expected['conversation_id']})\n\n"
                "## Prompt:\n1/1/2026, 1:00:00 PM\nSynthetic prompt.\n\n"
                "## Response:\n1/1/2026, 1:00:01 PM\nSynthetic response.\n"
            ).encode()
            filename = f"Synthetic Mark Export {number}.md"
            mark_path = f"{expected['active_directory']}/{filename}"
            self.source_data[number] = source
            self.mark_data[number] = mark
            self.mark_paths[number] = mark_path
            write(self.repo, expected["source_path"], source)
            workbook = expected["workbook_path"]
            row = workbook_row_counts.get(workbook, 0) + 1
            workbook_row_counts[workbook] = row
            self.before_rows.setdefault(workbook, {})[row] = (
                Path(expected["source_path"]).name,
                f"Synthetic pre-transition note {number}",
            )
            self.after_rows.setdefault(workbook, {})[row] = (
                filename,
                f"Archived at {expected['archive_path']}; replaced by Mark Zhao 6.8.1.",
            )
        self.before_workbooks = {
            path: xlsx_bytes(rows) for path, rows in self.before_rows.items()
        }
        self.after_workbooks = {
            path: xlsx_bytes(rows) for path, rows in self.after_rows.items()
        }
        self.current_rows = copy.deepcopy(self.before_rows)
        for path, data in self.before_workbooks.items():
            write(self.repo, path, data)
        self.base = commit(self.repo, "Synthetic protected base")
        self.manifest = self._manifest()
        pending: list[int] = []
        for number in order:
            pending.append(number)
            if combine_first_two and pending == [1] and len(order) > 1:
                continue
            for event_number in pending:
                self._apply_event(event_number)
            pending.clear()
            if number == 4:
                write(
                    self.repo,
                    MANIFEST_PATH,
                    (json.dumps(self.manifest, indent=2, sort_keys=True) + "\n").encode(),
                )
                message = (
                    "Synthetic transition 4\n\n"
                    f"Grand-Chronology-Transition-Manifest: {MANIFEST_PATH}\n"
                    f"Grand-Chronology-Transition-Authorization: {AUTHORIZATION_ID}"
                )
            else:
                message = f"Synthetic transition {number}"
            commit(self.repo, message)
        if pending:
            for event_number in pending:
                self._apply_event(event_number)
            commit(self.repo, "Synthetic combined transition")
        self.head = run(self.repo, "rev-parse", "HEAD")

    def _manifest(self) -> dict:
        entries = []
        row_counts: dict[str, int] = {}
        for expected in POPULATION:
            number = expected["order"]
            workbook_path = expected["workbook_path"]
            row = row_counts.get(workbook_path, 0) + 1
            row_counts[workbook_path] = row
            source = self.source_data[number]
            mark = self.mark_data[number]
            filename = Path(self.mark_paths[number]).name
            before_filename, before_notes = self.before_rows[workbook_path][row]
            after_filename, after_notes = self.after_rows[workbook_path][row]
            entries.append(
                {
                    "order": number,
                    "event_id": f"synthetic-event-{number}",
                    "event_complete": True,
                    "classification": expected["classification"],
                    "source": {
                        "path": expected["source_path"],
                        "byte_count": len(source),
                        "sha256": digest(source),
                    },
                    "archive": {
                        "path": expected["archive_path"],
                        "byte_count": len(source),
                        "sha256": digest(source),
                    },
                    "mark": {
                        "path": self.mark_paths[number],
                        "filename": filename,
                        "byte_count": len(mark),
                        "sha256": digest(mark),
                        "exporter": "Mark Zhao / ChatGPTExporter.com",
                        "exporter_version": "6.8.1",
                        "workflow_filename_preserved": True,
                    },
                    "source_identity": {
                        "conversation_id": expected["conversation_id"],
                        "branch_id": f"synthetic-branch-{number}",
                        "branch_evidence_sha256": "1" * 64,
                        "source_and_branch_verified": True,
                    },
                    "fidelity_review": {
                        "complete": True,
                        "source_compared_directly": True,
                        "reviewer": "Synthetic Reviewer",
                        "completed_at": "2026-08-01T12:00:00Z",
                        "review_evidence_sha256": "2" * 64,
                    },
                    "workbook": {
                        "path": workbook_path,
                        "before_sha256": digest(self.before_workbooks[workbook_path]),
                        "after_sha256": digest(self.after_workbooks[workbook_path]),
                        "sheet_name": "Sessions",
                        "row_number": row,
                        "filename_cell": f"A{row}",
                        "notes_cell": f"B{row}",
                        "filename_before": before_filename,
                        "filename_after": after_filename,
                        "notes_before": before_notes,
                        "notes_after": after_notes,
                    },
                }
            )
        return {
            "schema_version": "1",
            "manifest_type": "grand_chronology_gpt56_mark_zhao_transition",
            "manifest_path": MANIFEST_PATH,
            "authorization": {
                "owner": "John Blattner",
                "authorization_id": AUTHORIZATION_ID,
                "authorization_date": "2026-08-01",
                "record_path": AUTHORIZATION_PATH,
                "record_sha256": digest(self.authorization),
                "scope": TRANSITION_SCOPE,
                "operational_migration_authorized": True,
            },
            "repository": {"base_revision": self.base, "target_branch": "main"},
            "entries": entries,
        }

    def _apply_event(self, number: int) -> None:
        expected = POPULATION[number - 1]
        (self.repo / expected["source_path"]).unlink()
        write(self.repo, expected["archive_path"], self.source_data[number])
        write(self.repo, self.mark_paths[number], self.mark_data[number])
        workbook_path = expected["workbook_path"]
        row_counts: dict[str, int] = {}
        row = 0
        for candidate in POPULATION:
            candidate_workbook = candidate["workbook_path"]
            row_counts[candidate_workbook] = row_counts.get(candidate_workbook, 0) + 1
            if candidate["order"] == number:
                row = row_counts[candidate_workbook]
                break
        self.current_rows[workbook_path][row] = self.after_rows[workbook_path][row]
        write(self.repo, workbook_path, xlsx_bytes(self.current_rows[workbook_path]))

    def rewrite_manifest(self) -> None:
        write(
            self.repo,
            MANIFEST_PATH,
            (json.dumps(self.manifest, indent=2, sort_keys=True) + "\n").encode(),
        )
        self.head = commit(self.repo, "Synthetic manifest mutation")

    def close(self) -> None:
        self.temp.cleanup()


class TransitionValidatorTests(unittest.TestCase):
    def make_transition(self, **kwargs) -> SyntheticTransition:
        fixture = SyntheticTransition(**kwargs)
        self.addCleanup(fixture.close)
        return fixture

    def assert_rejected(self, fixture: SyntheticTransition, phrase: str | None = None) -> None:
        with self.assertRaises(TransitionValidationError) as context:
            validate_transition(
                fixture.repo,
                MANIFEST_PATH,
                AUTHORIZATION_ID,
                fixture.base,
                fixture.head,
                "main",
            )
        if phrase:
            self.assertIn(phrase, str(context.exception))

    def test_exact_four_entry_event_passes(self):
        fixture = self.make_transition()
        validate_transition(
            fixture.repo,
            MANIFEST_PATH,
            AUTHORIZATION_ID,
            fixture.base,
            fixture.head,
            "main",
        )

    def test_ordinary_guard_is_still_default_and_transition_path_needs_trailers(self):
        fixture = self.make_transition()
        with working_directory(fixture.repo):
            output = StringIO()
            with redirect_stdout(output), redirect_stderr(output):
                self.assertEqual(check_immutability(fixture.base, fixture.head), 1)
                self.assertEqual(
                    check_immutability_or_transition(fixture.base, fixture.head, "main"),
                    0,
                )
            write(fixture.repo, "synthetic-no-trailer.txt", b"no trailer\n")
            no_trailer = commit(fixture.repo, "Remove exceptional trailers from HEAD")
            with redirect_stdout(output), redirect_stderr(output):
                self.assertEqual(
                    check_immutability_or_transition(fixture.base, no_trailer, "main"),
                    1,
                )

    def test_closed_manifest_schema_rejects_missing_extra_and_duplicate_keys(self):
        fixture = self.make_transition()
        missing = copy.deepcopy(fixture.manifest)
        del missing["authorization"]
        with self.assertRaises(TransitionValidationError):
            _validate_manifest(missing, MANIFEST_PATH, AUTHORIZATION_ID, fixture.base, "main")
        extra = copy.deepcopy(fixture.manifest)
        extra["bypass"] = True
        with self.assertRaises(TransitionValidationError):
            _validate_manifest(extra, MANIFEST_PATH, AUTHORIZATION_ID, fixture.base, "main")
        manifest_file = fixture.repo / MANIFEST_PATH
        manifest_file.write_text('{"schema_version":"1","schema_version":"1"}', encoding="utf-8")
        fixture.head = commit(fixture.repo, "Duplicate manifest key")
        self.assert_rejected(fixture, "duplicate JSON key")

    def test_authorization_base_branch_and_population_are_exact(self):
        fixture = self.make_transition()
        cases = []
        wrong_owner = copy.deepcopy(fixture.manifest)
        wrong_owner["authorization"]["owner"] = "Someone Else"
        cases.append(wrong_owner)
        no_authority = copy.deepcopy(fixture.manifest)
        no_authority["authorization"]["operational_migration_authorized"] = False
        cases.append(no_authority)
        wrong_base = copy.deepcopy(fixture.manifest)
        wrong_base["repository"]["base_revision"] = "0" * 40
        cases.append(wrong_base)
        wrong_branch = copy.deepcopy(fixture.manifest)
        wrong_branch["repository"]["target_branch"] = "feature"
        cases.append(wrong_branch)
        wrong_order = copy.deepcopy(fixture.manifest)
        wrong_order["entries"][0], wrong_order["entries"][1] = (
            wrong_order["entries"][1],
            wrong_order["entries"][0],
        )
        cases.append(wrong_order)
        fewer = copy.deepcopy(fixture.manifest)
        fewer["entries"].pop()
        cases.append(fewer)
        for manifest in cases:
            with self.subTest(case=len(cases)):
                with self.assertRaises(TransitionValidationError):
                    _validate_manifest(manifest, MANIFEST_PATH, AUTHORIZATION_ID, fixture.base, "main")

    def test_unlisted_escaped_and_wrong_active_paths_are_rejected(self):
        fixture = self.make_transition()
        for value in (
            "../escape.md",
            "GC TEXT FILES//GC GPT-5.6/escape.md",
            "GC TEXT FILES/GC GPT-5.6/GC AI/unlisted.md",
        ):
            manifest = copy.deepcopy(fixture.manifest)
            manifest["entries"][0]["mark"]["path"] = value
            with self.subTest(path=value):
                with self.assertRaises(TransitionValidationError):
                    _validate_manifest(manifest, MANIFEST_PATH, AUTHORIZATION_ID, fixture.base, "main")

    def test_checksum_identity_branch_review_and_completion_refusals(self):
        fixture = self.make_transition()
        mutations = (
            ("source", "sha256", "0" * 64),
            ("archive", "sha256", "0" * 64),
            ("mark", "sha256", "0" * 64),
            ("source_identity", "conversation_id", "00000000-0000-0000-0000-000000000000"),
            ("source_identity", "source_and_branch_verified", False),
            ("source_identity", "branch_id", "UNRESOLVED"),
            ("fidelity_review", "complete", False),
            ("fidelity_review", "source_compared_directly", False),
        )
        for section, field, value in mutations:
            manifest = copy.deepcopy(fixture.manifest)
            manifest["entries"][0][section][field] = value
            with self.subTest(section=section, field=field):
                if section == "mark" and field == "sha256":
                    altered = self.make_transition()
                    altered.manifest["entries"][0][section][field] = value
                    altered.rewrite_manifest()
                    self.assert_rejected(altered, "checksum")
                else:
                    with self.assertRaises(TransitionValidationError):
                        _validate_manifest(manifest, MANIFEST_PATH, AUTHORIZATION_ID, fixture.base, "main")
        incomplete = copy.deepcopy(fixture.manifest)
        incomplete["entries"][0]["event_complete"] = False
        with self.assertRaises(TransitionValidationError):
            _validate_manifest(incomplete, MANIFEST_PATH, AUTHORIZATION_ID, fixture.base, "main")

    def test_exporter_filename_and_workbook_evidence_refusals(self):
        fixture = self.make_transition()
        mutations = (
            ("mark", "filename", "renamed.md"),
            ("mark", "exporter_version", "6.8.2"),
            ("mark", "workflow_filename_preserved", False),
            ("workbook", "filename_after", "normalized.md"),
            ("workbook", "notes_after", "Insufficient transition note"),
            ("workbook", "filename_cell", "A99"),
        )
        for section, field, value in mutations:
            manifest = copy.deepcopy(fixture.manifest)
            manifest["entries"][0][section][field] = value
            with self.subTest(section=section, field=field):
                if section == "workbook" and field == "filename_cell":
                    altered = self.make_transition()
                    altered.manifest["entries"][0][section][field] = value
                    altered.rewrite_manifest()
                    self.assert_rejected(altered, "declared row")
                else:
                    with self.assertRaises(TransitionValidationError):
                        _validate_manifest(manifest, MANIFEST_PATH, AUTHORIZATION_ID, fixture.base, "main")

    def test_unrelated_change_and_incomplete_event_are_rejected(self):
        fixture = self.make_transition()
        write(fixture.repo, "UNLISTED.txt", b"unrelated\n")
        fixture.head = commit(fixture.repo, "Unrelated change")
        self.assert_rejected(fixture, "unrelated")

        fixture = self.make_transition()
        (fixture.repo / fixture.mark_paths[2]).unlink()
        fixture.head = commit(fixture.repo, "Remove required successor")
        self.assert_rejected(fixture, "incomplete")

        fixture = self.make_transition()
        fixture.manifest["entries"][0]["event_id"] = "synthetic-event-1-rewritten"
        fixture.rewrite_manifest()
        self.assert_rejected(fixture, "exactly four")

        fixture = self.make_transition()
        write(fixture.repo, "SYNTHETIC-NET-ZERO.txt", b"unrelated history\n")
        commit(fixture.repo, "Synthetic unrelated addition")
        (fixture.repo / "SYNTHETIC-NET-ZERO.txt").unlink()
        fixture.head = commit(fixture.repo, "Synthetic unrelated deletion")
        self.assert_rejected(fixture, "exactly four")

    def test_reserved_manifest_cannot_pass_as_an_ordinary_archive_addition(self):
        fixture = self.make_transition()
        run(fixture.repo, "checkout", "--detach", fixture.base)
        write(
            fixture.repo,
            MANIFEST_PATH,
            (json.dumps(fixture.manifest, indent=2, sort_keys=True) + "\n").encode(),
        )
        incomplete_head = commit(fixture.repo, "Synthetic incomplete manifest addition")
        with working_directory(fixture.repo):
            output = StringIO()
            with redirect_stdout(output), redirect_stderr(output):
                self.assertEqual(
                    check_immutability_or_transition(fixture.base, incomplete_head, "main"),
                    1,
                )

    def test_collision_case_ambiguity_symlink_and_mode_change_are_rejected(self):
        fixture = self.make_transition()
        import validate_gpt56_transition as validator

        original_paths = validator._paths

        def ambiguous_paths(repo, revision):
            paths = original_paths(repo, revision)
            if revision == fixture.head:
                paths.append(fixture.mark_paths[1].swapcase())
            return paths

        with patch("validate_gpt56_transition._paths", side_effect=ambiguous_paths):
            self.assert_rejected(fixture, "case-only")

        original_blob = validator._blob

        def colliding_blob(repo, revision, path, required=True):
            if revision == fixture.base and path == fixture.mark_paths[1]:
                return b"preexisting collision"
            return original_blob(repo, revision, path, required=required)

        with patch("validate_gpt56_transition._blob", side_effect=colliding_blob):
            self.assert_rejected(fixture, "collision")

        fixture = self.make_transition()
        mark = fixture.repo / fixture.mark_paths[1]
        mark.chmod(0o755)
        fixture.head = commit(fixture.repo, "Executable successor")
        self.assert_rejected(fixture, "mode")

        fixture = self.make_transition()
        mark = fixture.repo / fixture.mark_paths[2]
        mark.unlink()
        mark.symlink_to("synthetic-target")
        fixture.manifest["entries"][1]["mark"]["byte_count"] = len(b"synthetic-target")
        fixture.manifest["entries"][1]["mark"]["sha256"] = digest(b"synthetic-target")
        fixture.rewrite_manifest()
        self.assert_rejected(fixture, "mode")

    def test_archive_mismatch_and_unlisted_workbook_cell_are_rejected(self):
        fixture = self.make_transition()
        archive = fixture.repo / POPULATION[0]["archive_path"]
        archive.write_bytes(b"not the original\n")
        fixture.manifest["entries"][0]["archive"]["byte_count"] = len(b"not the original\n")
        fixture.manifest["entries"][0]["archive"]["sha256"] = digest(b"not the original\n")
        fixture.rewrite_manifest()
        self.assert_rejected(fixture)

        fixture = self.make_transition()
        path = POPULATION[1]["workbook_path"]
        changed = xlsx_bytes(fixture.after_rows[path], extra="unauthorized cell")
        write(fixture.repo, path, changed)
        for entry in fixture.manifest["entries"]:
            if entry["workbook"]["path"] == path:
                entry["workbook"]["after_sha256"] = digest(changed)
        fixture.rewrite_manifest()
        self.assert_rejected(fixture, "unlisted cell")

    def test_multiple_events_in_one_commit_and_wrong_order_are_rejected(self):
        combined = self.make_transition(combine_first_two=True)
        self.assert_rejected(combined)

        reversed_events = self.make_transition(order=(2, 1, 3, 4))
        self.assert_rejected(reversed_events, "out of order")

    def test_wrong_base_manifest_path_and_authorization_checksum_are_rejected(self):
        fixture = self.make_transition()
        with self.assertRaises(TransitionValidationError):
            validate_transition(
                fixture.repo,
                "GC ARCHIVE/GC 2026/unapproved.json",
                AUTHORIZATION_ID,
                fixture.base,
                fixture.head,
                "main",
            )
        with self.assertRaises(TransitionValidationError):
            validate_transition(
                fixture.repo,
                MANIFEST_PATH,
                AUTHORIZATION_ID,
                fixture.head,
                fixture.head,
                "main",
            )
        fixture.manifest["authorization"]["record_sha256"] = "0" * 64
        fixture.rewrite_manifest()
        self.assert_rejected(fixture, "authorization record checksum")


if __name__ == "__main__":
    unittest.main()
