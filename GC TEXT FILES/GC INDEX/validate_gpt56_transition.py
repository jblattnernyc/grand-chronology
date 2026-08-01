#!/usr/bin/env python3
"""Fail-closed validation for the exact four-file GPT-5.6 exporter transition."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sqlite3
import subprocess
import sys
import zipfile
from contextlib import closing
from pathlib import Path, PurePosixPath
from typing import Any
from xml.etree import ElementTree as ET


MANIFEST_TYPE = "grand_chronology_gpt56_mark_zhao_transition"
MANIFEST_SCHEMA_VERSION = "2"
TRANSITION_SCOPE = "GPT-5.6 four-file Mark Zhao 6.8.1 transition"
DATABASE_PATH = "GC TEXT FILES/GC INDEX/gc_text_files.sqlite"
EXPECTED_ACTIVE_SESSION_POPULATION = 432
MANIFEST_PATH_RE = re.compile(
    r"^GC ARCHIVE/GC 2026/GC GPT-5\.6 MARK ZHAO TRANSITION EVENT MANIFEST - \d{4}-\d{2}-\d{2}\.json$"
)
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
REVISION_RE = re.compile(r"^[0-9a-f]{40}$")
UUID_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    re.IGNORECASE,
)
ISO_Z_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
CELL_RE = re.compile(r"^[A-Z]{1,3}([1-9][0-9]*)$")

POPULATION = (
    {
        "order": 1,
        "source_path": "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/2026-7-11 15-15-47-Big_Bang_Explanation.md",
        "conversation_id": "6a529656-9908-83ea-9cc3-b15ee3efdb05",
        "archive_path": "GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC COSMOLOGY/2026-7-11 15-15-47-Big_Bang_Explanation.md",
        "active_directory": "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY",
        "workbook_path": "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx",
        "workbook_sheet": "Sheet 1 - GRAND CHRONOLOGY - CO",
        "workbook_row": 3,
        "filename_cell": "E3",
        "classification": "official",
    },
    {
        "order": 2,
        "source_path": "GC TEXT FILES/GC GPT-5.6/GC MUSIC/2026-7-17 22-20-4-Musical_Protolanguage_Theory.md",
        "conversation_id": "6a5ae2cb-6884-83ea-963a-30f9786df86b",
        "archive_path": "GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC MUSIC/2026-7-17 22-20-4-Musical_Protolanguage_Theory.md",
        "active_directory": "GC TEXT FILES/GC GPT-5.6/GC MUSIC",
        "workbook_path": "GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx",
        "workbook_sheet": "Sheet 1 - GRAND CHRONOLOGY - MU",
        "workbook_row": 3,
        "filename_cell": "E3",
        "classification": "official",
    },
    {
        "order": 3,
        "source_path": "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/2026-7-16 14-53-4-Planck_Epoch_Explanation.md",
        "conversation_id": "6a592882-c6d4-83ea-8f4e-9676cbe94212",
        "archive_path": "GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC COSMOLOGY/2026-7-16 14-53-4-Planck_Epoch_Explanation.md",
        "active_directory": "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY",
        "workbook_path": "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx",
        "workbook_sheet": "Sheet 1 - GRAND CHRONOLOGY - CO",
        "workbook_row": 4,
        "filename_cell": "E4",
        "classification": "official",
    },
    {
        "order": 4,
        "source_path": "GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md",
        "conversation_id": "6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908",
        "archive_path": "GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md",
        "active_directory": "GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS",
        "workbook_path": "GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx",
        "workbook_sheet": "Sheet 1 - GRAND CHRONOLOGY - DR",
        "workbook_row": 3,
        "filename_cell": "E3",
        "classification": "draft",
    },
)

TOP_LEVEL_KEYS = {"schema_version", "manifest_type", "manifest_path", "authorization", "repository", "entries"}
AUTHORIZATION_KEYS = {
    "owner",
    "authorization_id",
    "authorization_date",
    "record_path",
    "record_sha256",
    "scope",
    "operational_migration_authorized",
}
REPOSITORY_KEYS = {"base_revision", "target_branch"}
ENTRY_KEYS = {
    "order",
    "event_id",
    "event_complete",
    "classification",
    "source",
    "archive",
    "mark",
    "source_identity",
    "fidelity_review",
    "workbook",
}
FILE_KEYS = {"path", "byte_count", "sha256"}
MARK_KEYS = FILE_KEYS | {"filename", "exporter", "exporter_version", "workflow_filename_preserved"}
SOURCE_IDENTITY_KEYS = {
    "conversation_id",
    "branch_id",
    "branch_evidence_sha256",
    "source_and_branch_verified",
}
FIDELITY_KEYS = {
    "complete",
    "source_compared_directly",
    "reviewer",
    "completed_at",
    "review_evidence_sha256",
}
WORKBOOK_KEYS = {
    "path",
    "before_sha256",
    "after_sha256",
    "sheet_name",
    "row_number",
    "filename_cell",
    "filename_before",
    "filename_after",
    "updated_by_owner",
}


class TransitionValidationError(RuntimeError):
    """Raised when any exceptional-transition requirement is not proven."""


def _fail(message: str) -> None:
    raise TransitionValidationError(message)


def _git(repo: Path, *args: str, check: bool = True) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and result.returncode != 0:
        _fail(result.stderr.decode("utf-8", errors="replace").strip() or f"git {' '.join(args)} failed")
    return result.stdout


def _safe_path(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value or "\\" in value or "//" in value:
        _fail(f"{label} is not a nonempty repository-relative POSIX path")
    pure = PurePosixPath(value)
    if pure.is_absolute() or any(part in {"", ".", ".."} for part in pure.parts):
        _fail(f"{label} escapes or ambiguously addresses the repository")
    return value


def _exact_keys(value: Any, expected: set[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        _fail(f"{label} must be an object")
    keys = set(value)
    if keys != expected:
        _fail(f"{label} keys differ from the closed schema: {sorted(keys ^ expected)}")
    return value


def _sha(value: Any, label: str) -> str:
    if not isinstance(value, str) or not SHA256_RE.fullmatch(value):
        _fail(f"{label} must be a lowercase 64-character SHA-256")
    return value


def _byte_count(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        _fail(f"{label} must be a nonnegative integer")
    return value


def _json_no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            _fail(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _blob(repo: Path, revision: str, path: str, *, required: bool = True) -> bytes | None:
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{revision}:{path}"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        if required:
            _fail(f"required Git blob is missing at {revision}:{path}")
        return None
    return result.stdout


def _mode(repo: Path, revision: str, path: str) -> str | None:
    output = _git(repo, "ls-tree", revision, "--", path).decode("utf-8", errors="replace").strip()
    if not output:
        return None
    return output.split(None, 1)[0]


def _paths(repo: Path, revision: str) -> list[str]:
    data = _git(repo, "ls-tree", "-r", "--name-only", "-z", revision)
    return [part.decode("utf-8", errors="surrogateescape") for part in data.split(b"\0") if part]


def _name_status(repo: Path, base: str, head: str) -> dict[str, str]:
    data = _git(repo, "diff", "--name-status", "--no-renames", "-z", base, head)
    parts = [part.decode("utf-8", errors="surrogateescape") for part in data.split(b"\0") if part]
    if len(parts) % 2:
        _fail("Git returned an incomplete name-status record")
    changes: dict[str, str] = {}
    for index in range(0, len(parts), 2):
        status, path = parts[index], parts[index + 1]
        if path in changes:
            _fail(f"Git returned duplicate change records for {path}")
        changes[path] = status
    return changes


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _validate_blob(data: bytes, spec: dict[str, Any], label: str) -> None:
    if len(data) != _byte_count(spec["byte_count"], f"{label}.byte_count"):
        _fail(f"{label} byte-count mismatch")
    if _digest(data) != _sha(spec["sha256"], f"{label}.sha256"):
        _fail(f"{label} checksum mismatch")


def _xml_projection(node: ET.Element, *, omit_cells: bool = False) -> tuple[Any, ...]:
    children = []
    for child in node:
        if omit_cells and child.tag.endswith("}c"):
            continue
        children.append(_xml_projection(child, omit_cells=omit_cells))
    return (
        node.tag,
        tuple(sorted(node.attrib.items())),
        (node.text or "").strip(),
        tuple(children),
    )


def _xlsx_snapshot(
    data: bytes,
) -> tuple[
    dict[tuple[str, str], tuple[Any, ...]],
    tuple[Any, ...],
]:
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except (zipfile.BadZipFile, OSError) as exc:
        _fail(f"workbook is not a readable XLSX ZIP package: {exc}")
    with archive:
        member_names = archive.namelist()
        if len(member_names) != len(set(member_names)):
            _fail("workbook contains duplicate XLSX package members")
        names = set(member_names)
        required = {"xl/workbook.xml", "xl/_rels/workbook.xml.rels"}
        if not required.issubset(names):
            _fail("workbook lacks required XLSX relationship parts")
        shared: list[tuple[str, tuple[Any, ...]]] = []
        if "xl/sharedStrings.xml" in names:
            try:
                root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            except ET.ParseError as exc:
                _fail(f"workbook shared-string XML is malformed: {exc}")
            shared = [
                (
                    "".join(
                        child.text or ""
                        for child in item.iter()
                        if child.tag.endswith("}t")
                    ),
                    _xml_projection(item),
                )
                for item in root
            ]
        try:
            workbook = ET.fromstring(archive.read("xl/workbook.xml"))
            rels_root = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        except ET.ParseError as exc:
            _fail(f"workbook relationship XML is malformed: {exc}")
        relationships = {node.attrib["Id"]: node.attrib["Target"] for node in rels_root}
        sheets: list[tuple[str, str]] = []
        for node in workbook.iter():
            if not node.tag.endswith("}sheet"):
                continue
            rel_id = next((value for key, value in node.attrib.items() if key.endswith("}id")), None)
            if not rel_id or rel_id not in relationships:
                _fail("workbook sheet relationship is incomplete")
            target = relationships[rel_id].lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            normalized_parts: list[str] = []
            for part in PurePosixPath(target).parts:
                if part == "..":
                    if not normalized_parts:
                        _fail("workbook relationship escapes the XLSX package")
                    normalized_parts.pop()
                elif part != ".":
                    normalized_parts.append(part)
            target = "/".join(normalized_parts)
            sheets.append((node.attrib.get("name", ""), target))
        if len({name for name, _target in sheets}) != len(sheets):
            _fail("workbook contains duplicate worksheet names")
        cells: dict[tuple[str, str], tuple[Any, ...]] = {}
        for sheet_name, target in sheets:
            if target not in names:
                _fail(f"workbook sheet part is missing: {target}")
            try:
                sheet = ET.fromstring(archive.read(target))
            except ET.ParseError as exc:
                _fail(f"workbook worksheet XML is malformed at {target}: {exc}")
            for cell in (node for node in sheet.iter() if node.tag.endswith("}c")):
                coordinate = cell.attrib.get("r")
                if not coordinate:
                    continue
                key = (sheet_name, coordinate)
                if key in cells:
                    _fail(f"workbook contains duplicate cell coordinates at {sheet_name}!{coordinate}")
                style = cell.attrib.get("s", "")
                formula_node = next((node for node in cell if node.tag.endswith("}f")), None)
                formula = _xml_projection(formula_node) if formula_node is not None else None
                value_node = next((node for node in cell if node.tag.endswith("}v")), None)
                value = value_node.text or "" if value_node is not None else ""
                cell_type = cell.attrib.get("t", "")
                payload: tuple[Any, ...] | str | None = value
                if cell_type == "s" and value:
                    try:
                        value, payload = shared[int(value)]
                    except (IndexError, ValueError):
                        _fail(f"workbook shared-string reference is invalid at {sheet_name}!{coordinate}")
                elif cell_type == "inlineStr":
                    inline = next((node for node in cell if node.tag.endswith("}is")), None)
                    value = "".join(node.text or "" for node in cell.iter() if node.tag.endswith("}t"))
                    payload = _xml_projection(inline) if inline is not None else None
                other_attributes = tuple(
                    sorted(
                        (key, value)
                        for key, value in cell.attrib.items()
                        if key not in {"r", "s", "t"}
                    )
                )
                cells[key] = (
                    style,
                    formula,
                    value,
                    cell_type,
                    other_attributes,
                    payload,
                )

        structural_parts: list[tuple[str, Any]] = []
        for name in sorted(names):
            if name == "xl/sharedStrings.xml":
                continue
            raw = archive.read(name)
            if name.endswith((".xml", ".rels")):
                try:
                    root = ET.fromstring(raw)
                except ET.ParseError as exc:
                    _fail(f"workbook XML package member is malformed at {name}: {exc}")
                omit_cells = name.startswith("xl/worksheets/") and name.endswith(".xml")
                projection = _xml_projection(root, omit_cells=omit_cells)
                if name == "docProps/core.xml":
                    volatile = {
                        "lastModifiedBy",
                        "modified",
                        "revision",
                    }
                    projection = (
                        projection[0],
                        projection[1],
                        projection[2],
                        tuple(
                            child
                            for child in projection[3]
                            if child[0].rsplit("}", 1)[-1] not in volatile
                        ),
                    )
                structural_parts.append((name, projection))
            else:
                structural_parts.append((name, _digest(raw)))
        structure = (
            tuple(sorted(names)),
            tuple(sheets),
            tuple(structural_parts),
        )
        return cells, structure


def _validate_controlled_workbook_cells(
    before_data: bytes,
    after_data: bytes,
    path: str,
    specs: list[dict[str, Any]],
) -> None:
    before_cells, before_structure = _xlsx_snapshot(before_data)
    after_cells, after_structure = _xlsx_snapshot(after_data)
    if before_structure != after_structure:
        _fail(f"workbook schema or unrelated package structure changed: {path}")
    allowed: set[tuple[str, str]] = set()
    for spec in specs:
        coordinate = spec["filename_cell"]
        match = CELL_RE.fullmatch(coordinate) if isinstance(coordinate, str) else None
        if not match or int(match.group(1)) != spec["row_number"]:
            _fail("workbook filename_cell does not match the declared row")
        filename_key = (spec["sheet_name"], spec["filename_cell"])
        if filename_key in allowed:
            _fail(f"duplicate controlled workbook cell: {path}:{filename_key}")
        allowed.add(filename_key)
        if filename_key not in before_cells or filename_key not in after_cells:
            _fail(f"controlled filename cell does not already exist: {path}:{filename_key}")
        before_filename = before_cells[filename_key]
        after_filename = after_cells[filename_key]
        if before_filename[2] != spec["filename_before"] or after_filename[2] != spec["filename_after"]:
            _fail(f"controlled filename update does not match {path}:{filename_key}")
        if before_filename[0:2] != after_filename[0:2] or before_filename[1] is not None:
            _fail(f"controlled filename cell changed style or formula at {path}")
    changed = {key for key in set(before_cells) | set(after_cells) if before_cells.get(key) != after_cells.get(key)}
    if changed != allowed:
        _fail(f"workbook contains unlisted cell changes: {path}")


def _transcript_manifest(repo: Path, revision: str) -> dict[str, str]:
    manifest: dict[str, str] = {}
    prefix = "GC TEXT FILES/"
    index_prefix = "GC TEXT FILES/GC INDEX/"
    for path in _paths(repo, revision):
        if (
            not path.startswith(prefix)
            or path.startswith(index_prefix)
            or PurePosixPath(path).suffix.lower() not in {".md", ".txt"}
        ):
            continue
        data = _blob(repo, revision, path)
        relative_path = path[len(prefix) :]
        manifest[relative_path] = _digest(data or b"")
    return manifest


def _validate_sqlite_catalog(
    repo: Path,
    revision: str,
    expected_session_count: int,
) -> None:
    database = repo / DATABASE_PATH
    if not database.is_file() or database.is_symlink():
        _fail("generated SQLite catalog is missing or is not a regular file")
    try:
        uri = f"{database.resolve().as_uri()}?mode=ro&immutable=1"
        with closing(sqlite3.connect(uri, uri=True)) as connection:
            integrity = [row[0] for row in connection.execute("PRAGMA integrity_check")]
            if integrity != ["ok"]:
                _fail(f"SQLite integrity check failed: {integrity!r}")
            session_count = int(
                connection.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]
            )
            metadata = dict(connection.execute("SELECT key, value FROM index_metadata"))
            if metadata.get("session_file_count") != str(session_count):
                _fail("SQLite metadata session count does not match the sessions table")
            if session_count != expected_session_count:
                _fail(
                    "SQLite active-session population mismatch: "
                    f"expected {expected_session_count}, observed {session_count}"
                )
            rows = list(connection.execute("SELECT relative_path, sha256 FROM sessions"))
    except sqlite3.DatabaseError as exc:
        _fail(f"SQLite validation failed: {exc}")
    database_manifest = {relative_path: sha256 for relative_path, sha256 in rows}
    if len(database_manifest) != len(rows):
        _fail("SQLite catalog contains duplicate transcript paths")
    source_manifest = _transcript_manifest(repo, revision)
    if database_manifest != source_manifest:
        missing = sorted(set(source_manifest) - set(database_manifest))
        extra = sorted(set(database_manifest) - set(source_manifest))
        altered = sorted(
            path
            for path in set(source_manifest) & set(database_manifest)
            if source_manifest[path] != database_manifest[path]
        )
        _fail(
            "SQLite catalog disagrees with source transcripts "
            f"(missing={len(missing)}, extra={len(extra)}, altered={len(altered)})"
        )


def _validate_manifest(data: Any, manifest_path: str, authorization_id: str, base: str, branch: str) -> list[dict[str, Any]]:
    manifest = _exact_keys(data, TOP_LEVEL_KEYS, "manifest")
    if manifest["schema_version"] != MANIFEST_SCHEMA_VERSION or manifest["manifest_type"] != MANIFEST_TYPE:
        _fail("manifest type or schema version is not approved")
    if manifest["manifest_path"] != manifest_path:
        _fail("manifest_path does not match the invoked central manifest")
    authorization = _exact_keys(manifest["authorization"], AUTHORIZATION_KEYS, "authorization")
    if authorization["owner"] != "John Blattner":
        _fail("owner authorization identity is not John Blattner")
    if authorization["authorization_id"] != authorization_id or not authorization_id.strip():
        _fail("owner authorization identifier is missing or mismatched")
    if authorization["scope"] != TRANSITION_SCOPE or authorization["operational_migration_authorized"] is not True:
        _fail("owner authorization does not explicitly cover the exact operational transition")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(authorization["authorization_date"])):
        _fail("owner authorization date is malformed")
    _safe_path(authorization["record_path"], "authorization.record_path")
    if not authorization["record_path"].startswith("GC ARCHIVE/GC 2026/"):
        _fail("owner authorization record must be preserved under GC ARCHIVE/GC 2026")
    _sha(authorization["record_sha256"], "authorization.record_sha256")
    repository = _exact_keys(manifest["repository"], REPOSITORY_KEYS, "repository")
    if repository["base_revision"] != base or not REVISION_RE.fullmatch(str(repository["base_revision"])):
        _fail("manifest base revision does not match the validated transition base")
    if repository["target_branch"] != branch or branch != "main":
        _fail("transition target branch must be exactly main")
    entries = manifest["entries"]
    if not isinstance(entries, list) or len(entries) != 4:
        _fail("central manifest must contain exactly four entries")
    for expected, raw_entry in zip(POPULATION, entries):
        entry = _exact_keys(raw_entry, ENTRY_KEYS, f"entry {expected['order']}")
        if entry["order"] != expected["order"] or entry["classification"] != expected["classification"]:
            _fail(f"entry {expected['order']} order or classification differs from policy")
        if entry["event_complete"] is not True or not isinstance(entry["event_id"], str) or not entry["event_id"].strip():
            _fail(f"entry {expected['order']} is incomplete")
        source = _exact_keys(entry["source"], FILE_KEYS, f"entry {expected['order']}.source")
        archive = _exact_keys(entry["archive"], FILE_KEYS, f"entry {expected['order']}.archive")
        mark = _exact_keys(entry["mark"], MARK_KEYS, f"entry {expected['order']}.mark")
        identity = _exact_keys(entry["source_identity"], SOURCE_IDENTITY_KEYS, f"entry {expected['order']}.source_identity")
        review = _exact_keys(entry["fidelity_review"], FIDELITY_KEYS, f"entry {expected['order']}.fidelity_review")
        workbook = _exact_keys(entry["workbook"], WORKBOOK_KEYS, f"entry {expected['order']}.workbook")
        if source["path"] != expected["source_path"] or archive["path"] != expected["archive_path"]:
            _fail(f"entry {expected['order']} source/archive relationship is not approved")
        if workbook["path"] != expected["workbook_path"]:
            _fail(f"entry {expected['order']} workbook path is not approved")
        for label, file_spec in (("source", source), ("archive", archive), ("mark", mark)):
            _safe_path(file_spec["path"], f"entry {expected['order']}.{label}.path")
            _byte_count(file_spec["byte_count"], f"entry {expected['order']}.{label}.byte_count")
            _sha(file_spec["sha256"], f"entry {expected['order']}.{label}.sha256")
        if source["sha256"] != archive["sha256"] or source["byte_count"] != archive["byte_count"]:
            _fail(f"entry {expected['order']} archive bytes do not exactly preserve the source")
        filename = mark["filename"]
        if not isinstance(filename, str) or PurePosixPath(filename).name != filename or not filename.endswith(".md"):
            _fail(f"entry {expected['order']} Mark filename is unsafe")
        expected_mark_path = f"{expected['active_directory']}/{filename}"
        if mark["path"] != expected_mark_path:
            _fail(f"entry {expected['order']} Mark path leaves the approved active directory")
        if mark["exporter"] != "Mark Zhao / ChatGPTExporter.com" or mark["exporter_version"] != "6.8.1":
            _fail(f"entry {expected['order']} exporter identity/version is not approved")
        if mark["workflow_filename_preserved"] is not True:
            _fail(f"entry {expected['order']} does not preserve the exact workflow-emitted filename")
        if identity["conversation_id"] != expected["conversation_id"] or not UUID_RE.fullmatch(identity["conversation_id"]):
            _fail(f"entry {expected['order']} source conversation identity is wrong")
        if identity["source_and_branch_verified"] is not True:
            _fail(f"entry {expected['order']} source and branch identity is unresolved")
        branch_id = identity["branch_id"]
        if not isinstance(branch_id, str) or len(branch_id.strip()) < 8 or branch_id.upper() in {"UNKNOWN", "UNRESOLVED"}:
            _fail(f"entry {expected['order']} source branch identity is missing")
        _sha(identity["branch_evidence_sha256"], f"entry {expected['order']}.branch_evidence_sha256")
        if review["complete"] is not True or review["source_compared_directly"] is not True:
            _fail(f"entry {expected['order']} fidelity review is incomplete")
        if not isinstance(review["reviewer"], str) or not review["reviewer"].strip() or not ISO_Z_RE.fullmatch(str(review["completed_at"])):
            _fail(f"entry {expected['order']} fidelity-review identity/time is incomplete")
        _sha(review["review_evidence_sha256"], f"entry {expected['order']}.review_evidence_sha256")
        if workbook["filename_before"] != PurePosixPath(source["path"]).name or workbook["filename_after"] != filename:
            _fail(f"entry {expected['order']} workbook filename transition is incorrect")
        if (
            workbook["sheet_name"] != expected["workbook_sheet"]
            or workbook["row_number"] != expected["workbook_row"]
            or workbook["filename_cell"] != expected["filename_cell"]
        ):
            _fail(f"entry {expected['order']} workbook sheet, row, or filename cell is not approved")
        if workbook["updated_by_owner"] is not True:
            _fail(f"entry {expected['order']} lacks owner-authored workbook evidence")
        _sha(workbook["before_sha256"], f"entry {expected['order']}.workbook.before_sha256")
        _sha(workbook["after_sha256"], f"entry {expected['order']}.workbook.after_sha256")
    return entries


def validate_transition(
    repo: Path,
    manifest_path: str,
    authorization_id: str,
    base: str,
    head: str,
    branch: str,
    expected_session_count: int | None = None,
) -> None:
    repo = repo.resolve()
    manifest_path = _safe_path(manifest_path, "manifest path")
    if not MANIFEST_PATH_RE.fullmatch(manifest_path):
        _fail("central manifest path is outside the single approved naming/location rule")
    base = _git(repo, "rev-parse", "--verify", f"{base}^{{commit}}").decode().strip()
    head = _git(repo, "rev-parse", "--verify", f"{head}^{{commit}}").decode().strip()
    manifest_bytes = _blob(repo, head, manifest_path)
    try:
        manifest = json.loads(manifest_bytes or b"", object_pairs_hook=_json_no_duplicates)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        _fail(f"central manifest is malformed JSON: {exc}")
    entries = _validate_manifest(manifest, manifest_path, authorization_id, base, branch)
    authorization = manifest["authorization"]
    authorization_bytes = _blob(repo, base, authorization["record_path"])
    if _digest(authorization_bytes or b"") != authorization["record_sha256"]:
        _fail("owner authorization record checksum does not match the approved base")

    expected_changes: dict[str, str] = {manifest_path: "A"}
    for entry in entries:
        expected_changes[entry["source"]["path"]] = "D"
        expected_changes[entry["archive"]["path"]] = "A"
        expected_changes[entry["mark"]["path"]] = "A"
        expected_changes[entry["workbook"]["path"]] = "M"
    changes = _name_status(repo, base, head)
    if changes != expected_changes:
        missing = sorted(set(expected_changes) - set(changes))
        extra = sorted(set(changes) - set(expected_changes))
        wrong = sorted(path for path in set(changes) & set(expected_changes) if changes[path] != expected_changes[path])
        _fail(f"transition change set is incomplete or unrelated (missing={missing}, extra={extra}, wrong_status={wrong})")

    all_paths = _paths(repo, base) + _paths(repo, head)
    for entry in entries:
        for label in ("source", "archive", "mark"):
            path = entry[label]["path"]
            collisions = {candidate for candidate in all_paths if candidate.casefold() == path.casefold() and candidate != path}
            if collisions:
                _fail(f"case-only path ambiguity for {path}: {sorted(collisions)}")
        source_path = entry["source"]["path"]
        archive_path = entry["archive"]["path"]
        mark_path = entry["mark"]["path"]
        if _blob(repo, base, archive_path, required=False) is not None or _blob(repo, base, mark_path, required=False) is not None:
            _fail(f"destination collision exists at the approved base for entry {entry['order']}")
        source_data = _blob(repo, base, source_path)
        archive_data = _blob(repo, head, archive_path)
        mark_data = _blob(repo, head, mark_path)
        _validate_blob(source_data or b"", entry["source"], f"entry {entry['order']} source")
        _validate_blob(archive_data or b"", entry["archive"], f"entry {entry['order']} archive")
        _validate_blob(mark_data or b"", entry["mark"], f"entry {entry['order']} Mark successor")
        if source_data != archive_data:
            _fail(f"entry {entry['order']} archive destination is not byte-identical to its source")
        if _mode(repo, base, source_path) != "100644" or _mode(repo, head, archive_path) != "100644" or _mode(repo, head, mark_path) != "100644":
            _fail(f"entry {entry['order']} contains a symlink, executable, submodule, or mode-only ambiguity")
    if _mode(repo, head, manifest_path) != "100644":
        _fail("central manifest must be a regular nonexecutable Git blob")
    for workbook_path in {entry["workbook"]["path"] for entry in entries}:
        if _mode(repo, base, workbook_path) != "100644" or _mode(repo, head, workbook_path) != "100644":
            _fail(f"workbook mode changed or is not a regular file: {workbook_path}")
    commit_lines = [
        line.split()
        for line in _git(repo, "rev-list", "--reverse", "--parents", f"{base}..{head}")
        .decode()
        .splitlines()
        if line
    ]
    if len(commit_lines) != len(entries):
        _fail("transition history must contain exactly four preservation commits")
    expected_parent = base
    for entry, commit_line in zip(entries, commit_lines):
        if len(commit_line) != 2 or commit_line[1] != expected_parent:
            _fail("transition history is not one linear four-commit sequence from the approved base")
        commit = commit_line[0]
        per_commit = _name_status(repo, expected_parent, commit)
        touched_sources = [
            candidate["source"]["path"]
            for candidate in entries
            if candidate["source"]["path"] in per_commit
        ]
        if touched_sources != [entry["source"]["path"]]:
            _fail("the four one-conversation preservation commits are missing or out of order")
        allowed = {
            entry["source"]["path"],
            entry["archive"]["path"],
            entry["mark"]["path"],
            entry["workbook"]["path"],
        }
        if entry["order"] == 4:
            allowed.add(manifest_path)
        if set(per_commit) != allowed:
            _fail(f"transition commit for entry {entry['order']} contains an incomplete or unrelated change")
        if per_commit[entry["source"]["path"]] != "D":
            _fail(f"transition commit for entry {entry['order']} does not delete its exact source")
        if any(per_commit[path] != "A" for path in (entry["archive"]["path"], entry["mark"]["path"])):
            _fail(f"transition commit for entry {entry['order']} does not add both exact transcript successors")
        if per_commit[entry["workbook"]["path"]] != "M":
            _fail(f"transition commit for entry {entry['order']} does not modify its exact workbook")
        if entry["order"] == 4 and per_commit[manifest_path] != "A":
            _fail("the final transition commit does not add the central manifest")
        workbook_path = entry["workbook"]["path"]
        before_workbook = _blob(repo, expected_parent, workbook_path) or b""
        after_workbook = _blob(repo, commit, workbook_path) or b""
        if (
            _digest(before_workbook) != entry["workbook"]["before_sha256"]
            or _digest(after_workbook) != entry["workbook"]["after_sha256"]
        ):
            _fail(f"workbook checksum evidence does not match entry {entry['order']}")
        _validate_controlled_workbook_cells(
            before_workbook,
            after_workbook,
            workbook_path,
            [entry["workbook"]],
        )
        expected_parent = commit
    if expected_parent != head:
        _fail("transition head is not the fourth exact preservation commit")
    if expected_session_count is None:
        expected_session_count = EXPECTED_ACTIVE_SESSION_POPULATION
    _validate_sqlite_catalog(repo, head, expected_session_count)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, help="Repository-relative central four-entry manifest path")
    parser.add_argument("--authorization-id", required=True, help="Exact later owner-authorization identifier")
    parser.add_argument("--base", required=True, help="Exact approved base revision")
    parser.add_argument("--head", required=True, help="Transition head revision")
    parser.add_argument("--branch", required=True, help="Protected target branch; must be main")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        repo = Path(_git(Path.cwd(), "rev-parse", "--show-toplevel").decode().strip())
        validate_transition(repo, args.manifest, args.authorization_id, args.base, args.head, args.branch)
    except TransitionValidationError as exc:
        print(f"GPT-5.6 transition validation failed: {exc}", file=sys.stderr)
        return 1
    print("GPT-5.6 four-file Mark Zhao transition validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
