#!/usr/bin/env python3
"""Fail-closed validation for the exact four-file GPT-5.6 exporter transition."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import posixpath
import re
import sqlite3
import subprocess
import sys
import zipfile
from decimal import Decimal, InvalidOperation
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
PUSH_PREPARATION_AUTHORIZATION_PATH = (
    "GC ARCHIVE/GC 2026/GC CHATGPT EXPORTER ARCHIVE MIGRATION 2026-07-31/"
    "EVIDENCE/PHASE 4/PHASE_4D_SIMPLIFIED_TRANSITION_COMPLETION_AUTHORIZATION - 2026-08-02.md"
)
PUSH_PREPARATION_SUBJECT = "Repair GPT-5.6 workbook semantic validation"
PUSH_PREPARATION_CHANGES = {
    PUSH_PREPARATION_AUTHORIZATION_PATH: "A",
    "GC TEXT FILES/GC INDEX/validate_gpt56_transition.py": "M",
    "GC TEXT FILES/GC INDEX/test_validate_gpt56_transition.py": "M",
}
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
REVISION_RE = re.compile(r"^[0-9a-f]{40}$")
UUID_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    re.IGNORECASE,
)
ISO_Z_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
CELL_RE = re.compile(r"^[A-Z]{1,3}([1-9][0-9]*)$")

RELATIONSHIP_NAMESPACE = "http://schemas.openxmlformats.org/package/2006/relationships"
OFFICE_RELATIONSHIP_NAMESPACE = (
    "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
)
MARKUP_COMPATIBILITY_NAMESPACE = (
    "http://schemas.openxmlformats.org/markup-compatibility/2006"
)
VOLATILE_PARTS = {
    "docProps/app.xml",
    "docProps/core.xml",
    "xl/calcChain.xml",
    "xl/sharedStrings.xml",
}
VOLATILE_RELATIONSHIP_SUFFIXES = (
    "/extended-properties",
    "/metadata/core-properties",
    "/calcChain",
    "/sharedStrings",
)
BOOLEAN_ATTRIBUTES = {
    "applyAlignment",
    "applyBorder",
    "applyFill",
    "applyFont",
    "applyNumberFormat",
    "applyProtection",
    "bestFit",
    "collapsed",
    "customFormat",
    "customHeight",
    "customWidth",
    "hidden",
    "pivotButton",
    "quotePrefix",
    "showGridLines",
    "showRowColHeaders",
    "showZeros",
    "thickBot",
    "thickTop",
}

BORDER_SIDE_ELEMENTS = {
    "left",
    "right",
    "top",
    "bottom",
    "diagonal",
    "vertical",
    "horizontal",
    "start",
    "end",
}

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


def _local_name(value: str) -> str:
    return value.rsplit("}", 1)[-1]


def _namespace(value: str) -> str:
    return value[1:].split("}", 1)[0] if value.startswith("{") else ""


def _normalized_number(value: str) -> str:
    try:
        number = Decimal(value)
    except InvalidOperation:
        return value
    if not number.is_finite():
        return value
    normalized = format(number.normalize(), "f")
    return "0" if normalized in {"-0", ""} else normalized


def _normalized_boolean(value: str) -> str:
    return "1" if value.strip().lower() in {"1", "true", "on", "yes"} else "0"


def _semantic_text(node: ET.Element) -> str:
    text = node.text or ""
    return "" if not text.strip() else text


def _plain_xml_projection(
    node: ET.Element,
    *,
    relationship_map: dict[str, tuple[str, str, str]] | None = None,
    omit_cells: bool = False,
) -> tuple[Any, ...]:
    local = _local_name(node.tag)
    if local in {"AlternateContent", "revisionPtr"}:
        return ("volatile",)
    if (
        local in {"objectDefaults", "extraClrSchemeLst"}
        and not node.attrib
        and not list(node)
        and not _semantic_text(node)
    ):
        return ("volatile",)
    attributes: list[tuple[str, Any]] = []
    for key, value in node.attrib.items():
        namespace = _namespace(key)
        attr_name = _local_name(key)
        if namespace == MARKUP_COMPATIBILITY_NAMESPACE or "revision" in namespace:
            continue
        if attr_name in {"uid", "dyDescent", "spans"}:
            continue
        if attr_name == "count":
            continue
        if attr_name in BOOLEAN_ATTRIBUTES:
            normalized = _normalized_boolean(value)
            if normalized == "0":
                continue
            value = normalized
        if namespace == OFFICE_RELATIONSHIP_NAMESPACE and attr_name == "id":
            if relationship_map is None or value not in relationship_map:
                _fail(f"workbook relationship identifier is unresolved: {value}")
            attributes.append((key, relationship_map[value]))
        else:
            attributes.append((key, value))
    children: list[tuple[Any, ...]] = []
    for child in node:
        child_local = _local_name(child.tag)
        if omit_cells and child_local == "c":
            continue
        if child_local == "selection":
            continue
        projected = _plain_xml_projection(
            child,
            relationship_map=relationship_map,
            omit_cells=omit_cells,
        )
        if projected == ("volatile",):
            continue
        children.append(projected)
    return (
        node.tag,
        tuple(sorted(attributes)),
        _semantic_text(node),
        tuple(children),
    )


def _relationship_source(path: str) -> str:
    if path == "_rels/.rels":
        return ""
    pure = PurePosixPath(path)
    if pure.parent.name != "_rels" or not pure.name.endswith(".rels"):
        _fail(f"workbook relationship part has an invalid location: {path}")
    return str(pure.parent.parent / pure.name.removesuffix(".rels"))


def _relationship_target(source: str, target: str, mode: str) -> str:
    if mode.lower() == "external":
        return target
    if target.startswith("/"):
        normalized = posixpath.normpath(target.lstrip("/"))
    else:
        normalized = posixpath.normpath(posixpath.join(posixpath.dirname(source), target))
    if normalized in {"", ".", ".."} or normalized.startswith("../"):
        _fail("workbook relationship escapes or ambiguously addresses the XLSX package")
    return normalized


def _relationships(
    archive: zipfile.ZipFile,
    names: set[str],
) -> tuple[
    dict[str, dict[str, tuple[str, str, str]]],
    tuple[tuple[str, tuple[tuple[str, str, str], ...]], ...],
]:
    by_source: dict[str, dict[str, tuple[str, str, str]]] = {}
    semantic_sets: list[tuple[str, tuple[tuple[str, str, str], ...]]] = []
    for path in sorted(name for name in names if name.endswith(".rels")):
        source = _relationship_source(path)
        try:
            root = ET.fromstring(archive.read(path))
        except ET.ParseError as exc:
            _fail(f"workbook relationship XML is malformed at {path}: {exc}")
        identifiers: dict[str, tuple[str, str, str]] = {}
        semantic: list[tuple[str, str, str]] = []
        for node in root:
            identifier = node.attrib.get("Id", "")
            rel_type = node.attrib.get("Type", "")
            target = node.attrib.get("Target", "")
            mode = node.attrib.get("TargetMode", "")
            if not identifier or not rel_type or not target or identifier in identifiers:
                _fail(f"workbook relationship entry is incomplete or duplicated at {path}")
            relation = (rel_type, _relationship_target(source, target, mode), mode.lower())
            identifiers[identifier] = relation
            if not rel_type.endswith(VOLATILE_RELATIONSHIP_SUFFIXES):
                semantic.append(relation)
        by_source[source] = identifiers
        semantic_sets.append((source, tuple(sorted(semantic))))
    return by_source, tuple(semantic_sets)


def _content_types(archive: zipfile.ZipFile, names: set[str]) -> tuple[Any, ...]:
    path = "[Content_Types].xml"
    if path not in names:
        _fail("workbook lacks [Content_Types].xml")
    try:
        root = ET.fromstring(archive.read(path))
    except ET.ParseError as exc:
        _fail(f"workbook content-type XML is malformed: {exc}")
    defaults: dict[str, str] = {}
    overrides: dict[str, str] = {}
    for node in root:
        local = _local_name(node.tag)
        if local == "Default":
            extension = node.attrib.get("Extension", "").casefold()
            if extension in defaults:
                _fail("workbook contains duplicate content-type defaults")
            defaults[extension] = node.attrib.get("ContentType", "")
        elif local == "Override":
            part_name = node.attrib.get("PartName", "").lstrip("/")
            if part_name in overrides:
                _fail("workbook contains duplicate content-type overrides")
            overrides[part_name] = node.attrib.get("ContentType", "")

    effective: list[tuple[str, str]] = []
    for name in sorted(names - {path} - VOLATILE_PARTS):
        extension = PurePosixPath(name).suffix.lstrip(".").casefold()
        effective.append((name, overrides.get(name, defaults.get(extension, ""))))
    return tuple(effective)


def _style_component(node: ET.Element) -> tuple[Any, ...]:
    attributes = tuple(
        sorted(
            (key, _normalized_boolean(value) if _local_name(key) in BOOLEAN_ATTRIBUTES else value)
            for key, value in node.attrib.items()
            if _local_name(key) not in {"count", "knownFonts"}
            and _namespace(key) != MARKUP_COMPATIBILITY_NAMESPACE
            and "revision" not in _namespace(key)
        )
    )
    local = _local_name(node.tag)
    has_explicit_font_name = local == "font" and any(
        _local_name(child.tag) == "name" for child in node
    )
    children: list[tuple[Any, ...]] = []
    for child in node:
        child_local = _local_name(child.tag)
        if has_explicit_font_name and child_local == "family":
            continue
        if (
            local == "border"
            and child_local in BORDER_SIDE_ELEMENTS
            and not child.attrib
            and not list(child)
            and not _semantic_text(child)
        ):
            continue
        children.append(_style_component(child))
    return node.tag, attributes, _semantic_text(node), tuple(sorted(children))


def _style_table(archive: zipfile.ZipFile, names: set[str]) -> tuple[tuple[Any, ...], ...]:
    if "xl/styles.xml" not in names:
        return (("default",),)
    try:
        root = ET.fromstring(archive.read("xl/styles.xml"))
    except ET.ParseError as exc:
        _fail(f"workbook style XML is malformed: {exc}")
    collections = {_local_name(child.tag): child for child in root}
    num_formats = {
        node.attrib.get("numFmtId", ""): node.attrib.get("formatCode", "")
        for node in collections.get("numFmts", ())
    }

    def components(name: str) -> list[tuple[Any, ...]]:
        return [_style_component(node) for node in collections.get(name, ())]

    fonts = components("fonts")
    fills = components("fills")
    borders = components("borders")
    base_nodes = list(collections.get("cellStyleXfs", ()))

    def component_at(items: list[tuple[Any, ...]], raw: str, label: str) -> tuple[Any, ...]:
        try:
            return items[int(raw or "0")]
        except (IndexError, ValueError):
            _fail(f"workbook style references an invalid {label} identifier")

    def num_format(raw: str) -> tuple[str, str]:
        return (
            ("custom", num_formats[raw].replace(r"\-", "-"))
            if raw in num_formats
            else ("builtin", raw or "0")
        )

    def xf_semantics(node: ET.Element, *, include_base: bool) -> tuple[Any, ...]:
        raw = {_local_name(key): value for key, value in node.attrib.items()}
        base: tuple[Any, ...] | None = None
        if include_base and "xfId" in raw:
            try:
                base = xf_semantics(base_nodes[int(raw["xfId"])], include_base=False)
            except (IndexError, ValueError):
                _fail("workbook style references an invalid base-style identifier")
        child_semantics = tuple(sorted(_style_component(child) for child in node))
        meaningful_attributes: list[tuple[str, str]] = []
        for key, value in raw.items():
            if key in {"fontId", "fillId", "borderId", "numFmtId", "xfId"}:
                continue
            if key in BOOLEAN_ATTRIBUTES:
                normalized = _normalized_boolean(value)
                if normalized == "0":
                    continue
                value = normalized
            if (
                key == "applyAlignment"
                and base is not None
                and tuple(
                    child for child in child_semantics if _local_name(child[0]) == "alignment"
                )
                == tuple(
                    child for child in base[6] if _local_name(child[0]) == "alignment"
                )
            ):
                continue
            meaningful_attributes.append((key, value))
        return (
            num_format(raw.get("numFmtId", "0")),
            component_at(fonts, raw.get("fontId", "0"), "font") if fonts else ("default-font",),
            component_at(fills, raw.get("fillId", "0"), "fill") if fills else ("default-fill",),
            component_at(borders, raw.get("borderId", "0"), "border") if borders else ("default-border",),
            base,
            tuple(sorted(meaningful_attributes)),
            child_semantics,
        )

    cell_xfs = list(collections.get("cellXfs", ()))
    if not cell_xfs:
        return (("default",),)
    return tuple(xf_semantics(node, include_base=True) for node in cell_xfs)


def _style_at(styles: tuple[tuple[Any, ...], ...], value: str, label: str) -> tuple[Any, ...]:
    try:
        return styles[int(value or "0")]
    except (IndexError, ValueError):
        _fail(f"workbook cell or dimension has an invalid style at {label}")


def _rich_string(node: ET.Element | None) -> tuple[str, tuple[Any, ...]]:
    if node is None:
        return "", ()
    runs = [child for child in node if _local_name(child.tag) == "r"]
    text = "".join(child.text or "" for child in node.iter() if _local_name(child.tag) == "t")
    if not runs:
        return text, ()
    run_semantics: list[tuple[str, tuple[Any, ...] | None]] = []
    for run in runs:
        run_text = "".join(child.text or "" for child in run.iter() if _local_name(child.tag) == "t")
        properties = next((child for child in run if _local_name(child.tag) == "rPr"), None)
        run_semantics.append((run_text, _style_component(properties) if properties is not None else None))
    if len(run_semantics) == 1 and run_semantics[0][1] is None:
        return text, ()
    return text, tuple(run_semantics)


def _shared_strings(archive: zipfile.ZipFile, names: set[str]) -> list[tuple[str, tuple[Any, ...]]]:
    if "xl/sharedStrings.xml" not in names:
        return []
    try:
        root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
    except ET.ParseError as exc:
        _fail(f"workbook shared-string XML is malformed: {exc}")
    return [_rich_string(node) for node in root if _local_name(node.tag) == "si"]


def _cell_semantics(
    cell: ET.Element,
    shared: list[tuple[str, tuple[Any, ...]]],
    styles: tuple[tuple[Any, ...], ...],
    label: str,
) -> tuple[Any, ...]:
    style = _style_at(styles, cell.attrib.get("s", "0"), label)
    formula_node = next((node for node in cell if _local_name(node.tag) == "f"), None)
    other_attributes = tuple(
        sorted(
            (key, value)
            for key, value in cell.attrib.items()
            if _local_name(key) not in {"r", "s", "t"}
            and _namespace(key) != MARKUP_COMPATIBILITY_NAMESPACE
            and "revision" not in _namespace(key)
        )
    )
    if formula_node is not None:
        formula_attributes = tuple(
            sorted(
                (key, value)
                for key, value in formula_node.attrib.items()
                if _local_name(key) != "si"
            )
        )
        return style, (formula_node.text or "", formula_attributes), ("formula-cache-ignored",), other_attributes
    value_node = next((node for node in cell if _local_name(node.tag) == "v"), None)
    raw = value_node.text or "" if value_node is not None else ""
    cell_type = cell.attrib.get("t", "")
    if cell_type == "s":
        try:
            value = shared[int(raw)]
        except (IndexError, ValueError):
            _fail(f"workbook shared-string reference is invalid at {label}")
        logical_value: tuple[Any, ...] = ("text", value[0], value[1])
    elif cell_type == "inlineStr":
        inline = next((node for node in cell if _local_name(node.tag) == "is"), None)
        value = _rich_string(inline)
        logical_value = ("text", value[0], value[1])
    elif cell_type == "str":
        logical_value = ("text", raw, ())
    elif cell_type == "b":
        logical_value = ("boolean", _normalized_boolean(raw))
    elif cell_type == "e":
        logical_value = ("error", raw)
    elif cell_type == "d":
        logical_value = ("date", raw)
    elif raw == "":
        logical_value = ("blank",)
    else:
        logical_value = ("number", _normalized_number(raw))
    return style, None, logical_value, other_attributes


def _workbook_projection(
    root: ET.Element,
    relationships: dict[str, tuple[str, str, str]],
) -> tuple[Any, ...]:
    sheets: list[tuple[str, str, tuple[str, str, str]]] = []
    for node in root.iter():
        if _local_name(node.tag) != "sheet":
            continue
        rel_id = next(
            (
                value
                for key, value in node.attrib.items()
                if _namespace(key) == OFFICE_RELATIONSHIP_NAMESPACE and _local_name(key) == "id"
            ),
            None,
        )
        if rel_id is None or rel_id not in relationships:
            _fail("workbook sheet relationship is incomplete")
        sheets.append((node.attrib.get("name", ""), node.attrib.get("state", "visible"), relationships[rel_id]))
    if len({name for name, _state, _target in sheets}) != len(sheets):
        _fail("workbook contains duplicate worksheet names")
    meaningful: list[tuple[Any, ...]] = []
    for child in root:
        local = _local_name(child.tag)
        if local in {"fileVersion", "bookViews", "sheets", "AlternateContent", "revisionPtr"}:
            continue
        if local == "calcPr":
            attributes = tuple(
                sorted(
                    (key, value)
                    for key, value in child.attrib.items()
                    if _local_name(key) not in {"calcId", "forceFullCalc", "fullCalcOnLoad"}
                )
            )
            if attributes:
                meaningful.append((child.tag, attributes, "", ()))
            continue
        if local == "workbookPr":
            attributes = tuple(
                sorted(
                    (key, value)
                    for key, value in child.attrib.items()
                    if _local_name(key) != "defaultThemeVersion"
                )
            )
            if attributes:
                meaningful.append((child.tag, attributes, "", ()))
            continue
        projection = _plain_xml_projection(child, relationship_map=relationships)
        if projection != ("volatile",):
            meaningful.append(projection)
    return tuple(sheets), tuple(meaningful)


def _worksheet_projection(
    root: ET.Element,
    styles: tuple[tuple[Any, ...], ...],
    relationships: dict[str, tuple[str, str, str]],
    label: str,
) -> tuple[Any, ...]:
    def project(node: ET.Element) -> tuple[Any, ...] | None:
        local = _local_name(node.tag)
        if local in {"c", "dimension", "selection"}:
            return None
        attributes: list[tuple[str, Any]] = []
        for key, value in node.attrib.items():
            namespace = _namespace(key)
            attr_name = _local_name(key)
            if namespace == MARKUP_COMPATIBILITY_NAMESPACE or "revision" in namespace:
                continue
            if attr_name in {"uid", "dyDescent", "spans", "count"}:
                continue
            if local == "sheetView" and attr_name in {"workbookViewId", "tabSelected", "topLeftCell"}:
                continue
            if local == "pane" and attr_name == "activePane":
                continue
            if local == "row" and attr_name == "s":
                attributes.append((key, _style_at(styles, value, f"{label} row")))
                continue
            if local == "col" and attr_name == "style":
                attributes.append((key, _style_at(styles, value, f"{label} column")))
                continue
            if attr_name in BOOLEAN_ATTRIBUTES:
                normalized = _normalized_boolean(value)
                if normalized == "0":
                    continue
                value = normalized
            if namespace == OFFICE_RELATIONSHIP_NAMESPACE and attr_name == "id":
                if value not in relationships:
                    _fail(f"workbook worksheet relationship is unresolved at {label}")
                attributes.append((key, relationships[value]))
            else:
                attributes.append((key, value))
        children = tuple(child_projection for child in node if (child_projection := project(child)) is not None)
        return node.tag, tuple(sorted(attributes)), _semantic_text(node), children

    result = project(root)
    if result is None:
        _fail(f"workbook worksheet projection is empty at {label}")
    return result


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
        member_names = [name for name in archive.namelist() if not name.endswith("/")]
        if len(member_names) != len(set(member_names)) or len({name.casefold() for name in member_names}) != len(member_names):
            _fail("workbook contains duplicate or case-ambiguous XLSX package members")
        names = set(member_names)
        required = {"[Content_Types].xml", "xl/workbook.xml", "xl/_rels/workbook.xml.rels"}
        if not required.issubset(names):
            _fail("workbook lacks required XLSX package parts")
        relationships, relationship_sets = _relationships(archive, names)
        workbook_relationships = relationships.get("xl/workbook.xml", {})
        try:
            workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        except ET.ParseError as exc:
            _fail(f"workbook XML is malformed: {exc}")
        workbook_semantics = _workbook_projection(workbook, workbook_relationships)
        sheets = workbook_semantics[0]
        styles = _style_table(archive, names)
        shared = _shared_strings(archive, names)
        cells: dict[tuple[str, str], tuple[Any, ...]] = {}
        sheet_structures: list[tuple[str, str, tuple[Any, ...]]] = []
        for sheet_name, _state, relationship in sheets:
            rel_type, target, mode = relationship
            if mode == "external" or not rel_type.endswith("/worksheet") or target not in names:
                _fail(f"workbook worksheet target is invalid for {sheet_name}")
            try:
                sheet = ET.fromstring(archive.read(target))
            except ET.ParseError as exc:
                _fail(f"workbook worksheet XML is malformed at {target}: {exc}")
            for cell in (node for node in sheet.iter() if _local_name(node.tag) == "c"):
                coordinate = cell.attrib.get("r")
                if not coordinate:
                    _fail(f"workbook contains an unaddressed cell in {sheet_name}")
                key = (sheet_name, coordinate)
                if key in cells:
                    _fail(f"workbook contains duplicate cell coordinates at {sheet_name}!{coordinate}")
                cells[key] = _cell_semantics(cell, shared, styles, f"{sheet_name}!{coordinate}")
            sheet_structures.append(
                (
                    sheet_name,
                    target,
                    _worksheet_projection(
                        sheet,
                        styles,
                        relationships.get(target, {}),
                        f"{sheet_name}:{target}",
                    ),
                )
            )

        ignored = {
            "[Content_Types].xml",
            "xl/workbook.xml",
            "xl/styles.xml",
            *VOLATILE_PARTS,
        }
        ignored.update(name for name in names if name.endswith(".rels"))
        ignored.update(target for _sheet, target, _projection in sheet_structures)
        structural_parts: list[tuple[str, Any]] = []
        for name in sorted(names - ignored):
            raw = archive.read(name)
            if name.endswith(".xml"):
                try:
                    root = ET.fromstring(raw)
                except ET.ParseError as exc:
                    _fail(f"workbook XML package member is malformed at {name}: {exc}")
                structural_parts.append(
                    (
                        name,
                        _plain_xml_projection(
                            root,
                            relationship_map=relationships.get(name, {}),
                        ),
                    )
                )
            else:
                structural_parts.append((name, _digest(raw)))
        structure = (
            _content_types(archive, names),
            workbook_semantics,
            relationship_sets,
            tuple(sheet_structures),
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
        _fail(f"workbook semantic structure or unrelated content changed: {path}")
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
        before_value = before_filename[2]
        after_value = after_filename[2]
        if (
            before_value != ("text", spec["filename_before"], ())
            or after_value != ("text", spec["filename_after"], ())
        ):
            _fail(f"controlled filename update does not match {path}:{filename_key}")
        if before_filename[0:2] != after_filename[0:2] or before_filename[1] is not None:
            _fail(f"controlled filename cell changed semantic style or formula at {path}")
    changed = {key for key in set(before_cells) | set(after_cells) if before_cells.get(key) != after_cells.get(key)}
    if changed != allowed:
        _fail(f"workbook contains unlisted logical cell changes: {path}")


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


def _validate_single_push_preparation(
    repo: Path,
    push_base: str,
    transition_base: str,
) -> None:
    commit_lines = [
        line.split()
        for line in _git(
            repo,
            "rev-list",
            "--reverse",
            "--parents",
            f"{push_base}..{transition_base}",
        )
        .decode()
        .splitlines()
        if line
    ]
    if (
        len(commit_lines) != 1
        or len(commit_lines[0]) != 2
        or commit_lines[0][0] != transition_base
        or commit_lines[0][1] != push_base
    ):
        _fail("single-push preparation history is not one linear commit")
    subject = _git(repo, "show", "-s", "--format=%s", transition_base).decode().strip()
    if subject != PUSH_PREPARATION_SUBJECT:
        _fail("single-push preparation commit subject is not approved")
    if _name_status(repo, push_base, transition_base) != PUSH_PREPARATION_CHANGES:
        _fail("single-push preparation commit contains an incomplete or unrelated change")
    if _blob(
        repo,
        push_base,
        PUSH_PREPARATION_AUTHORIZATION_PATH,
        required=False,
    ) is not None:
        _fail("superseding completion authorization already exists at the push base")
    for path in PUSH_PREPARATION_CHANGES:
        if _mode(repo, transition_base, path) != "100644":
            _fail(f"single-push preparation path is not a regular Git blob: {path}")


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
    push_base = _git(repo, "rev-parse", "--verify", f"{base}^{{commit}}").decode().strip()
    head = _git(repo, "rev-parse", "--verify", f"{head}^{{commit}}").decode().strip()
    manifest_bytes = _blob(repo, head, manifest_path)
    try:
        manifest = json.loads(manifest_bytes or b"", object_pairs_hook=_json_no_duplicates)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        _fail(f"central manifest is malformed JSON: {exc}")
    if not isinstance(manifest, dict) or not isinstance(manifest.get("repository"), dict):
        _fail("manifest repository evidence is missing or malformed")
    declared_base = manifest["repository"].get("base_revision")
    if not isinstance(declared_base, str) or not REVISION_RE.fullmatch(declared_base):
        _fail("manifest base revision is malformed")
    transition_base = _git(
        repo,
        "rev-parse",
        "--verify",
        f"{declared_base}^{{commit}}",
    ).decode().strip()
    if transition_base != declared_base:
        _fail("manifest base revision is not an exact full commit identifier")
    if push_base != transition_base:
        _validate_single_push_preparation(repo, push_base, transition_base)
    entries = _validate_manifest(
        manifest,
        manifest_path,
        authorization_id,
        transition_base,
        branch,
    )
    authorization = manifest["authorization"]
    authorization_bytes = _blob(repo, transition_base, authorization["record_path"])
    if _digest(authorization_bytes or b"") != authorization["record_sha256"]:
        _fail("owner authorization record checksum does not match the approved base")

    expected_changes: dict[str, str] = {manifest_path: "A"}
    for entry in entries:
        expected_changes[entry["source"]["path"]] = "D"
        expected_changes[entry["archive"]["path"]] = "A"
        expected_changes[entry["mark"]["path"]] = "A"
        expected_changes[entry["workbook"]["path"]] = "M"
    changes = _name_status(repo, transition_base, head)
    if changes != expected_changes:
        missing = sorted(set(expected_changes) - set(changes))
        extra = sorted(set(changes) - set(expected_changes))
        wrong = sorted(path for path in set(changes) & set(expected_changes) if changes[path] != expected_changes[path])
        _fail(f"transition change set is incomplete or unrelated (missing={missing}, extra={extra}, wrong_status={wrong})")

    all_paths = _paths(repo, transition_base) + _paths(repo, head)
    for entry in entries:
        for label in ("source", "archive", "mark"):
            path = entry[label]["path"]
            collisions = {candidate for candidate in all_paths if candidate.casefold() == path.casefold() and candidate != path}
            if collisions:
                _fail(f"case-only path ambiguity for {path}: {sorted(collisions)}")
        source_path = entry["source"]["path"]
        archive_path = entry["archive"]["path"]
        mark_path = entry["mark"]["path"]
        if _blob(repo, transition_base, archive_path, required=False) is not None or _blob(repo, transition_base, mark_path, required=False) is not None:
            _fail(f"destination collision exists at the approved base for entry {entry['order']}")
        source_data = _blob(repo, transition_base, source_path)
        archive_data = _blob(repo, head, archive_path)
        mark_data = _blob(repo, head, mark_path)
        _validate_blob(source_data or b"", entry["source"], f"entry {entry['order']} source")
        _validate_blob(archive_data or b"", entry["archive"], f"entry {entry['order']} archive")
        _validate_blob(mark_data or b"", entry["mark"], f"entry {entry['order']} Mark successor")
        if source_data != archive_data:
            _fail(f"entry {entry['order']} archive destination is not byte-identical to its source")
        if _mode(repo, transition_base, source_path) != "100644" or _mode(repo, head, archive_path) != "100644" or _mode(repo, head, mark_path) != "100644":
            _fail(f"entry {entry['order']} contains a symlink, executable, submodule, or mode-only ambiguity")
    if _mode(repo, head, manifest_path) != "100644":
        _fail("central manifest must be a regular nonexecutable Git blob")
    for workbook_path in {entry["workbook"]["path"] for entry in entries}:
        if _mode(repo, transition_base, workbook_path) != "100644" or _mode(repo, head, workbook_path) != "100644":
            _fail(f"workbook mode changed or is not a regular file: {workbook_path}")
    commit_lines = [
        line.split()
        for line in _git(repo, "rev-list", "--reverse", "--parents", f"{transition_base}..{head}")
        .decode()
        .splitlines()
        if line
    ]
    if len(commit_lines) != 1:
        _fail("transition history must contain exactly one consolidated preservation commit")
    commit_line = commit_lines[0]
    if len(commit_line) != 2 or commit_line[0] != head or commit_line[1] != transition_base:
        _fail("transition history is not one linear consolidated commit from the approved base")
    if _name_status(repo, transition_base, head) != expected_changes:
        _fail("consolidated transition commit contains an incomplete or unrelated change")

    workbooks: dict[str, list[dict[str, Any]]] = {}
    for entry in entries:
        workbooks.setdefault(entry["workbook"]["path"], []).append(entry["workbook"])
    for workbook_path, specs in workbooks.items():
        before_workbook = _blob(repo, transition_base, workbook_path) or b""
        after_workbook = _blob(repo, head, workbook_path) or b""
        before_sha256 = _digest(before_workbook)
        after_sha256 = _digest(after_workbook)
        for spec in specs:
            if spec["before_sha256"] != before_sha256 or spec["after_sha256"] != after_sha256:
                _fail(f"workbook checksum evidence does not match the consolidated transition: {workbook_path}")
        _validate_controlled_workbook_cells(
            before_workbook,
            after_workbook,
            workbook_path,
            specs,
        )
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
