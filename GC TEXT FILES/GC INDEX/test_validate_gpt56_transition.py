#!/usr/bin/env python3
"""Synthetic regression tests for the closed GPT-5.6 transition validator."""

from __future__ import annotations

import copy
import hashlib
import json
import os
import sqlite3
import subprocess
import tempfile
import unittest
import zipfile
from contextlib import closing, contextmanager, redirect_stderr, redirect_stdout
from io import BytesIO, StringIO
from pathlib import Path
from unittest.mock import patch
from xml.sax.saxutils import escape

from check_git_repository import check_immutability, check_immutability_or_transition
from validate_gpt56_transition import (
    POPULATION,
    PUSH_PREPARATION_AUTHORIZATION_PATH,
    PUSH_PREPARATION_CHANGES,
    PUSH_PREPARATION_SUBJECT,
    TRANSITION_SCOPE,
    TransitionValidationError,
    _validate_controlled_workbook_cells,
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


def xlsx_bytes(
    sheet_name: str,
    rows: dict[int, tuple[str, str]],
    extra: str = "",
    structure_extra: str = "",
) -> bytes:
    cells = []
    for row, (filename, notes) in sorted(rows.items()):
        row_cells = (
            f'<c r="E{row}" t="inlineStr"><is><t>{escape(filename)}</t></is></c>'
        )
        if notes:
            row_cells += (
                f'<c r="F{row}" t="inlineStr"><is><t>{escape(notes)}</t></is></c>'
            )
        cells.append(f'<row r="{row}">{row_cells}</row>')
    if extra:
        cells.append(f'<row r="99"><c r="C99" t="inlineStr"><is><t>{escape(extra)}</t></is></c></row>')
    parts = {
        "[Content_Types].xml": b'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>',
        "xl/workbook.xml": (
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<sheets><sheet name="{escape(sheet_name)}" sheetId="1" r:id="rId1"/></sheets></workbook>'
        ).encode(),
        "xl/_rels/workbook.xml.rels": (
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Target="worksheets/sheet1.xml" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet"/>'
            '</Relationships>'
        ).encode(),
        "xl/worksheets/sheet1.xml": (
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            f'{structure_extra}<sheetData>{"".join(cells)}</sheetData></worksheet>'
        ).encode(),
    }
    output = BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in parts.items():
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, data)
    return output.getvalue()


def reserialized_xlsx(
    filename: str,
    *,
    excel_variant: bool,
    changed_style: bool = False,
) -> bytes:
    main = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    office_rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    package_rel = "http://schemas.openxmlformats.org/package/2006/relationships"
    workbook_rel_id = "rId9" if excel_variant else "rId1"
    style_rel_id = "rId8" if excel_variant else "rId2"
    style_index = "1"
    if excel_variant:
        shared = (
            f'<sst xmlns="{main}" count="2" uniqueCount="2">'
            '<si><t>Unchanged</t></si>'
            f'<si><t>{escape(filename)}</t></si></sst>'
        )
        cells = (
            '<c r="A1" t="s"><v>0</v></c>'
            f'<c r="E3" s="{style_index}" t="s"><v>1</v></c>'
        )
        shared_override = (
            '<Override PartName="/xl/sharedStrings.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
        )
        shared_relationship = (
            f'<Relationship Id="rId7" Type="{office_rel}/sharedStrings" '
            'Target="sharedStrings.xml"/>'
        )
        metadata_overrides = (
            '<Override PartName="/docProps/core.xml" '
            'ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
            '<Override PartName="/docProps/app.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
        )
        metadata_relationships = (
            f'<Relationship Id="rId2" Type="{package_rel}/metadata/core-properties" '
            'Target="docProps/core.xml"/>'
            f'<Relationship Id="rId3" Type="{office_rel}/extended-properties" '
            'Target="docProps/app.xml"/>'
        )
        workbook_prefix = (
            '<fileVersion appName="xl" lastEdited="7"/>'
            '<workbookPr defaultThemeVersion="166925"/>'
            '<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
            '<mc:Choice Requires="x15"><x15:absPath xmlns:x15="urn:volatile" url="/volatile/path/"/>'
            '</mc:Choice></mc:AlternateContent>'
            '<revisionPtr xmlns="http://schemas.microsoft.com/office/spreadsheetml/2014/revision" uid="volatile"/>'
            '<bookViews><workbookView xWindow="120" activeTab="0"/></bookViews>'
        )
        workbook_suffix = '<calcPr calcId="191029" fullCalcOnLoad="1"/>'
        worksheet_prefix = (
            '<dimension ref="A1:E3"/><sheetViews><sheetView showGridLines="0" '
            'tabSelected="1" workbookViewId="0"><selection activeCell="E3" sqref="E3"/>'
            '</sheetView></sheetViews>'
        )
        row_attributes = ' spans="1:5" xmlns:x14ac="urn:descent" x14ac:dyDescent="0.15"'
        xml_default = "application/xml"
        workbook_override = (
            '<Override PartName="/xl/workbook.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        )
        font_family = '<family val="2"/>'
        border_extra = "<diagonal/>"
        num_fmt_id = "164"
        num_fmt_code = r"yyyy\-mm\-dd"
        alignment_flag = ' applyAlignment="1"'
        theme_extra = "<a:objectDefaults/><a:extraClrSchemeLst/>"
    else:
        shared = ""
        cells = (
            '<c r="A1" t="inlineStr"><is><t>Unchanged</t></is></c>'
            f'<c r="E3" s="{style_index}" t="inlineStr"><is><t>{escape(filename)}</t></is></c>'
        )
        shared_override = ""
        shared_relationship = ""
        metadata_overrides = ""
        metadata_relationships = ""
        workbook_prefix = '<workbookPr/>'
        workbook_suffix = '<calcPr calcId="0"/>'
        worksheet_prefix = (
            '<sheetViews><sheetView showGridLines="0" workbookViewId="0">'
            '<selection activeCell="A1" sqref="A1"/></sheetView></sheetViews>'
        )
        row_attributes = ""
        xml_default = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"
        workbook_override = ""
        font_family = ""
        border_extra = ""
        num_fmt_id = "200"
        num_fmt_code = "yyyy-mm-dd"
        alignment_flag = ""
        theme_extra = ""

    font_name = "Calibri" if changed_style else "Arial"
    parts: dict[str, bytes] = {
        "[Content_Types].xml": (
            f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            f'<Default Extension="xml" ContentType="{xml_default}"/>'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            f'{workbook_override}'
            '<Override PartName="/xl/worksheets/sheet1.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            '<Override PartName="/xl/styles.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
            '<Override PartName="/xl/theme/theme1.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
            f'{shared_override}{metadata_overrides}</Types>'
        ).encode(),
        "_rels/.rels": (
            f'<Relationships xmlns="{package_rel}">'
            f'<Relationship Id="rId1" Type="{office_rel}/officeDocument" Target="xl/workbook.xml"/>'
            f'{metadata_relationships}</Relationships>'
        ).encode(),
        "xl/workbook.xml": (
            f'<workbook xmlns="{main}" xmlns:r="{office_rel}">'
            f'{workbook_prefix}<sheets><sheet name="Semantic Sheet" sheetId="1" '
            f'r:id="{workbook_rel_id}"/></sheets>{workbook_suffix}</workbook>'
        ).encode(),
        "xl/_rels/workbook.xml.rels": (
            f'<Relationships xmlns="{package_rel}">'
            f'<Relationship Id="{style_rel_id}" Type="{office_rel}/styles" Target="styles.xml"/>'
            f'<Relationship Id="rId6" Type="{office_rel}/theme" Target="theme/theme1.xml"/>'
            f'<Relationship Id="{workbook_rel_id}" Type="{office_rel}/worksheet" '
            f'Target="worksheets/sheet1.xml"/>{shared_relationship}</Relationships>'
        ).encode(),
        "xl/styles.xml": (
            f'<styleSheet xmlns="{main}"><numFmts count="1"><numFmt numFmtId="{num_fmt_id}" '
            f'formatCode="{num_fmt_code}"/></numFmts><fonts count="2"><font/><font>'
            f'<name val="{font_name}"/>{font_family}<sz val="11"/></font></fonts>'
            '<fills count="1"><fill/></fills><borders count="2"><border/><border>'
            f'<left style="thin"><color rgb="FF000000"/></left>{border_extra}</border></borders>'
            '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0">'
            '<alignment horizontal="center"/></xf></cellStyleXfs><cellXfs count="2">'
            '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
            f'<xf numFmtId="{num_fmt_id}" fontId="1" fillId="0" borderId="1" xfId="0" '
            f'applyFont="1" applyBorder="1" applyNumberFormat="1"{alignment_flag}>'
            '<alignment horizontal="center"/></xf></cellXfs></styleSheet>'
        ).encode(),
        "xl/theme/theme1.xml": (
            '<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Semantic">'
            f'<a:themeElements/>{theme_extra}</a:theme>'
        ).encode(),
        "xl/worksheets/sheet1.xml": (
            f'<worksheet xmlns="{main}">{worksheet_prefix}<sheetData>'
            f'<row r="1"{row_attributes}>{cells[:cells.find("</c>") + 4]}</row>'
            f'<row r="3"{row_attributes}>{cells[cells.find("</c>") + 4:]}</row>'
            '</sheetData></worksheet>'
        ).encode(),
    }
    if excel_variant:
        parts["xl/sharedStrings.xml"] = shared.encode()
        parts["docProps/core.xml"] = (
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties">'
            '<cp:lastModifiedBy>Excel</cp:lastModifiedBy></cp:coreProperties>'
        ).encode()
        parts["docProps/app.xml"] = b'<Properties xmlns="urn:extended"><Application>Excel</Application></Properties>'
    output = BytesIO()
    order = list(reversed(parts)) if excel_variant else list(parts)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED if excel_variant else zipfile.ZIP_DEFLATED) as archive:
        for name in order:
            info = zipfile.ZipInfo(name, (2026, 8, 2, 12, 0, 0) if excel_variant else (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED if excel_variant else zipfile.ZIP_DEFLATED
            archive.writestr(info, parts[name])
    return output.getvalue()


def replace_xlsx_member(data: bytes, name: str, old: bytes, new: bytes) -> bytes:
    with zipfile.ZipFile(BytesIO(data)) as source:
        parts = {member: source.read(member) for member in source.namelist()}
    if name not in parts or old not in parts[name]:
        raise AssertionError(f"synthetic XLSX mutation target was not found: {name}")
    parts[name] = parts[name].replace(old, new, 1)
    output = BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for member, member_data in parts.items():
            archive.writestr(member, member_data)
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
    def __init__(
        self,
        *,
        split_commits: bool = False,
        push_preparation: bool = False,
        preparation_subject: str = PUSH_PREPARATION_SUBJECT,
        preparation_extra: bool = False,
    ):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        run(self.repo, "init", "-b", "main")
        write(
            self.repo,
            ".gitignore",
            b"GC TEXT FILES/GC INDEX/gc_text_files.sqlite\n",
        )
        self.authorization = b"Synthetic owner authorization; not operational evidence.\n"
        self.authorization_path = (
            PUSH_PREPARATION_AUTHORIZATION_PATH
            if push_preparation
            else AUTHORIZATION_PATH
        )
        if not push_preparation:
            write(self.repo, self.authorization_path, self.authorization)
        else:
            for path, status in PUSH_PREPARATION_CHANGES.items():
                if status == "M":
                    write(self.repo, path, f"Synthetic pre-preparation {path}\n".encode())
        self.source_data: dict[int, bytes] = {}
        self.mark_data: dict[int, bytes] = {}
        self.mark_paths: dict[int, str] = {}
        self.before_rows: dict[str, dict[int, tuple[str, str]]] = {}
        self.after_rows: dict[str, dict[int, tuple[str, str]]] = {}
        self.sheet_names: dict[str, str] = {}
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
            row = expected["workbook_row"]
            self.sheet_names[workbook] = expected["workbook_sheet"]
            self.before_rows.setdefault(workbook, {})[row] = (
                Path(expected["source_path"]).name,
                f"Synthetic pre-transition note {number}",
            )
            self.after_rows.setdefault(workbook, {})[row] = (
                filename,
                f"Synthetic pre-transition note {number}",
            )
        self.before_workbooks = {
            path: xlsx_bytes(self.sheet_names[path], rows)
            for path, rows in self.before_rows.items()
        }
        self.event_workbooks: dict[int, tuple[bytes, bytes]] = {}
        self.after_workbooks = {
            path: xlsx_bytes(self.sheet_names[path], rows)
            for path, rows in self.after_rows.items()
        }
        for expected in POPULATION:
            number = expected["order"]
            path = expected["workbook_path"]
            self.event_workbooks[number] = (
                self.before_workbooks[path],
                self.after_workbooks[path],
            )
        self.current_rows = copy.deepcopy(self.before_rows)
        for path, data in self.before_workbooks.items():
            write(self.repo, path, data)
        initial_base = commit(self.repo, "Synthetic protected base")
        self.push_base = initial_base
        if push_preparation:
            write(self.repo, self.authorization_path, self.authorization)
            for path, status in PUSH_PREPARATION_CHANGES.items():
                if status == "M":
                    write(self.repo, path, f"Synthetic prepared {path}\n".encode())
            if preparation_extra:
                write(self.repo, "UNLISTED-PREPARATION.txt", b"unrelated preparation\n")
            self.base = commit(self.repo, preparation_subject)
        else:
            self.base = initial_base
        self.manifest = self._manifest()
        if split_commits:
            self._apply_event(1)
            commit(self.repo, "Synthetic partial transition")
            remaining = (2, 3, 4)
        else:
            remaining = (1, 2, 3, 4)
        for number in remaining:
            self._apply_event(number)
        write(
            self.repo,
            MANIFEST_PATH,
            (json.dumps(self.manifest, indent=2, sort_keys=True) + "\n").encode(),
        )
        message = (
            "Synthetic consolidated transition\n\n"
            f"Grand-Chronology-Transition-Manifest: {MANIFEST_PATH}\n"
            f"Grand-Chronology-Transition-Authorization: {AUTHORIZATION_ID}"
        )
        commit(self.repo, message)
        self.head = run(self.repo, "rev-parse", "HEAD")
        self._write_database()

    def _manifest(self) -> dict:
        entries = []
        for expected in POPULATION:
            number = expected["order"]
            workbook_path = expected["workbook_path"]
            row = expected["workbook_row"]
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
                        "before_sha256": digest(self.event_workbooks[number][0]),
                        "after_sha256": digest(self.event_workbooks[number][1]),
                        "sheet_name": expected["workbook_sheet"],
                        "row_number": row,
                        "filename_cell": expected["filename_cell"],
                        "filename_before": before_filename,
                        "filename_after": after_filename,
                        "updated_by_owner": True,
                    },
                }
            )
        return {
            "schema_version": "2",
            "manifest_type": "grand_chronology_gpt56_mark_zhao_transition",
            "manifest_path": MANIFEST_PATH,
            "authorization": {
                "owner": "John Blattner",
                "authorization_id": AUTHORIZATION_ID,
                "authorization_date": "2026-08-01",
                "record_path": self.authorization_path,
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
        row = expected["workbook_row"]
        self.current_rows[workbook_path][row] = self.after_rows[workbook_path][row]
        write(
            self.repo,
            workbook_path,
            xlsx_bytes(self.sheet_names[workbook_path], self.current_rows[workbook_path]),
        )

    def _write_database(self) -> None:
        database = self.repo / "GC TEXT FILES/GC INDEX/gc_text_files.sqlite"
        database.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(database)) as connection, connection:
            connection.execute(
                "CREATE TABLE sessions (relative_path TEXT NOT NULL, sha256 TEXT NOT NULL)"
            )
            connection.execute(
                "CREATE TABLE index_metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL)"
            )
            rows = []
            for path in run(self.repo, "ls-tree", "-r", "--name-only", "HEAD").splitlines():
                if (
                    path.startswith("GC TEXT FILES/")
                    and not path.startswith("GC TEXT FILES/GC INDEX/")
                    and Path(path).suffix.lower() in {".md", ".txt"}
                ):
                    data = (self.repo / path).read_bytes()
                    rows.append((path.removeprefix("GC TEXT FILES/"), digest(data)))
            connection.executemany(
                "INSERT INTO sessions(relative_path, sha256) VALUES (?, ?)", rows
            )
            connection.execute(
                "INSERT INTO index_metadata(key, value) VALUES ('session_file_count', ?)",
                (str(len(rows)),),
            )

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
                expected_session_count=4,
            )
        if phrase:
            self.assertIn(phrase, str(context.exception))

    def test_exact_four_entry_consolidated_transition_passes(self):
        fixture = self.make_transition()
        validate_transition(
            fixture.repo,
            MANIFEST_PATH,
            AUTHORIZATION_ID,
            fixture.base,
            fixture.head,
            "main",
            expected_session_count=4,
        )

    def test_exact_preparation_and_transition_can_pass_together_in_one_push(self):
        fixture = self.make_transition(push_preparation=True)
        validate_transition(
            fixture.repo,
            MANIFEST_PATH,
            AUTHORIZATION_ID,
            fixture.push_base,
            fixture.head,
            "main",
            expected_session_count=4,
        )
        with working_directory(fixture.repo):
            output = StringIO()
            with redirect_stdout(output), redirect_stderr(output), patch(
                "validate_gpt56_transition.EXPECTED_ACTIVE_SESSION_POPULATION",
                4,
            ):
                self.assertEqual(
                    check_immutability_or_transition(
                        fixture.push_base,
                        fixture.head,
                        "main",
                    ),
                    0,
                )

    def test_single_push_preparation_is_closed_to_exact_subject_and_paths(self):
        wrong_subject = self.make_transition(
            push_preparation=True,
            preparation_subject="Unapproved preparation",
        )
        with self.assertRaisesRegex(TransitionValidationError, "subject"):
            validate_transition(
                wrong_subject.repo,
                MANIFEST_PATH,
                AUTHORIZATION_ID,
                wrong_subject.push_base,
                wrong_subject.head,
                "main",
                expected_session_count=4,
            )

        unrelated = self.make_transition(
            push_preparation=True,
            preparation_extra=True,
        )
        with self.assertRaisesRegex(TransitionValidationError, "unrelated"):
            validate_transition(
                unrelated.repo,
                MANIFEST_PATH,
                AUTHORIZATION_ID,
                unrelated.push_base,
                unrelated.head,
                "main",
                expected_session_count=4,
            )

    def test_ordinary_guard_is_still_default_and_transition_path_needs_trailers(self):
        fixture = self.make_transition()
        with working_directory(fixture.repo):
            output = StringIO()
            with redirect_stdout(output), redirect_stderr(output):
                self.assertEqual(check_immutability(fixture.base, fixture.head), 1)
                with patch(
                    "validate_gpt56_transition.EXPECTED_ACTIVE_SESSION_POPULATION",
                    4,
                ):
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
        manifest_file.write_text('{"schema_version":"2","schema_version":"2"}', encoding="utf-8")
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
            ("workbook", "updated_by_owner", False),
            ("workbook", "filename_cell", "E99"),
        )
        for section, field, value in mutations:
            manifest = copy.deepcopy(fixture.manifest)
            manifest["entries"][0][section][field] = value
            with self.subTest(section=section, field=field):
                if section == "workbook" and field == "filename_cell":
                    altered = self.make_transition()
                    altered.manifest["entries"][0][section][field] = value
                    altered.rewrite_manifest()
                    self.assert_rejected(altered, "not approved")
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
        self.assert_rejected(fixture, "exactly one")

        fixture = self.make_transition()
        write(fixture.repo, "SYNTHETIC-NET-ZERO.txt", b"unrelated history\n")
        commit(fixture.repo, "Synthetic unrelated addition")
        (fixture.repo / "SYNTHETIC-NET-ZERO.txt").unlink()
        fixture.head = commit(fixture.repo, "Synthetic unrelated deletion")
        self.assert_rejected(fixture, "exactly one")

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
        entry = fixture.manifest["entries"][1]
        path = entry["workbook"]["path"]
        before = fixture.event_workbooks[2][0]
        changed = xlsx_bytes(
            fixture.sheet_names[path],
            fixture.after_rows[path],
            extra="unauthorized cell",
        )
        with self.assertRaisesRegex(TransitionValidationError, "semantic structure"):
            _validate_controlled_workbook_cells(
                before, changed, path, [entry["workbook"]]
            )

    def test_ordinary_excel_reserialization_is_semantically_accepted(self):
        spec = {
            "sheet_name": "Semantic Sheet",
            "row_number": 3,
            "filename_cell": "E3",
            "filename_before": "Original Superpower.md",
            "filename_after": "ChatGPT-Exact Mark Filename.md",
        }
        before = reserialized_xlsx(spec["filename_before"], excel_variant=False)
        after = reserialized_xlsx(spec["filename_after"], excel_variant=True)
        _validate_controlled_workbook_cells(before, after, "semantic.xlsx", [spec])

        changed_style = reserialized_xlsx(
            spec["filename_after"],
            excel_variant=True,
            changed_style=True,
        )
        with self.assertRaisesRegex(TransitionValidationError, "style"):
            _validate_controlled_workbook_cells(
                before,
                changed_style,
                "semantic.xlsx",
                [spec],
            )

    def test_excel_equivalences_do_not_hide_genuine_semantic_changes(self):
        spec = {
            "sheet_name": "Semantic Sheet",
            "row_number": 3,
            "filename_cell": "E3",
            "filename_before": "Original Superpower.md",
            "filename_after": "ChatGPT-Exact Mark Filename.md",
        }
        before = reserialized_xlsx(spec["filename_before"], excel_variant=False)
        after = reserialized_xlsx(spec["filename_after"], excel_variant=True)
        mutations = (
            (
                "visible border",
                "xl/styles.xml",
                b'color rgb="FF000000"',
                b'color rgb="FFFF0000"',
            ),
            (
                "number format",
                "xl/styles.xml",
                b'formatCode="yyyy\\-mm\\-dd"',
                b'formatCode="mm/dd/yyyy"',
            ),
            (
                "nonempty theme defaults",
                "xl/theme/theme1.xml",
                b"<a:objectDefaults/>",
                b"<a:objectDefaults><a:spDef/></a:objectDefaults>",
            ),
            (
                "content type",
                "[Content_Types].xml",
                b"application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml",
                b"application/xml",
            ),
            (
                "relationship",
                "xl/_rels/workbook.xml.rels",
                b'Target="worksheets/sheet1.xml"',
                b'Target="worksheets/missing.xml"',
            ),
            (
                "formula",
                "xl/worksheets/sheet1.xml",
                b'<c r="E3" s="1" t="s"><v>1</v></c>',
                b'<c r="E3" s="1"><f>1+1</f><v>2</v></c>',
            ),
        )
        for label, member, old, new in mutations:
            with self.subTest(change=label), self.assertRaises(TransitionValidationError):
                changed = replace_xlsx_member(after, member, old, new)
                _validate_controlled_workbook_cells(
                    before,
                    changed,
                    "semantic.xlsx",
                    [spec],
                )

    def test_notes_and_workbook_structure_changes_are_rejected(self):
        fixture = self.make_transition()
        entry = fixture.manifest["entries"][1]
        path = entry["workbook"]["path"]
        row = POPULATION[1]["workbook_row"]
        before = fixture.event_workbooks[2][0]
        notes_changed_rows = copy.deepcopy(fixture.before_rows[path])
        notes_changed_rows[row] = (
            fixture.after_rows[path][row][0],
            "Unauthorized replacement note",
        )
        notes_changed = xlsx_bytes(fixture.sheet_names[path], notes_changed_rows)
        with self.assertRaisesRegex(TransitionValidationError, "unlisted logical cell"):
            _validate_controlled_workbook_cells(
                before, notes_changed, path, [entry["workbook"]]
            )

        structure_changed = xlsx_bytes(
            fixture.sheet_names[path],
            fixture.after_rows[path],
            structure_extra='<sheetViews><sheetView workbookViewId="0"/></sheetViews>',
        )
        with self.assertRaisesRegex(TransitionValidationError, "semantic structure"):
            _validate_controlled_workbook_cells(
                before, structure_changed, path, [entry["workbook"]]
            )

    def test_sqlite_integrity_population_and_source_agreement_are_required(self):
        fixture = self.make_transition()
        database = fixture.repo / "GC TEXT FILES/GC INDEX/gc_text_files.sqlite"
        with closing(sqlite3.connect(database)) as connection, connection:
            connection.execute("UPDATE sessions SET sha256 = ? WHERE rowid = 1", ("0" * 64,))
        self.assert_rejected(fixture, "disagrees with source transcripts")

        fixture = self.make_transition()
        database = fixture.repo / "GC TEXT FILES/GC INDEX/gc_text_files.sqlite"
        with closing(sqlite3.connect(database)) as connection, connection:
            connection.execute("DELETE FROM sessions WHERE rowid = 1")
            connection.execute(
                "UPDATE index_metadata SET value = '3' WHERE key = 'session_file_count'"
            )
        self.assert_rejected(fixture, "active-session population mismatch")

        fixture = self.make_transition()
        database = fixture.repo / "GC TEXT FILES/GC INDEX/gc_text_files.sqlite"
        database.write_bytes(b"not a SQLite database")
        self.assert_rejected(fixture, "SQLite validation failed")

    def test_multiple_transition_commits_are_rejected(self):
        split = self.make_transition(split_commits=True)
        self.assert_rejected(split, "exactly one")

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
                expected_session_count=4,
            )
        with self.assertRaises(TransitionValidationError):
            validate_transition(
                fixture.repo,
                MANIFEST_PATH,
                AUTHORIZATION_ID,
                fixture.head,
                fixture.head,
                "main",
                expected_session_count=4,
            )
        fixture.manifest["authorization"]["record_sha256"] = "0" * 64
        fixture.rewrite_manifest()
        self.assert_rejected(fixture, "authorization record checksum")


if __name__ == "__main__":
    unittest.main()
