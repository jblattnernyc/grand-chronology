#!/usr/bin/env python3
"""Read-only OOXML audit for the Grand Chronology workbook preflight.

This program reads tracked .xlsx files as ZIP packages, parses XML in memory,
and writes audit evidence only to the explicitly supplied output directory. It
does not open Excel, invoke a spreadsheet authoring library, or modify a source
workbook or OOXML package.
"""

from __future__ import annotations

import argparse
import base64
import csv
import datetime as dt
import hashlib
import json
import os
import posixpath
import re
import stat
import subprocess
import sys
import unicodedata
import warnings
import zipfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from typing import Any
from xml.etree import ElementTree as ET

warnings.filterwarnings("ignore", category=DeprecationWarning)


REQUIRED_BASELINE = "8c05994e67939f86056f58610e1d07fd901d21e6"
ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
ACTIVE_PREFIX = "GC TEXT FILES/"
EXCLUSIONS = {
    "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx": (
        "Adopted GPT-5.6 COSMOLOGY conformity reference"
    ),
    "GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx": (
        "Adopted GPT-5.6 MUSIC conformity reference"
    ),
}
PILOT_PATH = "GC TEXT FILES/GC GPT-4.1/GC AI/GC GPT-4.1 AI.xlsx"
PILOT_REPORTED = {
    "git_object": "4c7699b6be2732c0521958bb95efb42a23a72bce",
    "sha256": "c9fc40f46ac0512f31cf81480365c8ecd32d3af6204382542e95fefc10afb982",
    "byte_count": 5571,
}

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_REL_DOC = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_REL_PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
NS_CT = "http://schemas.openxmlformats.org/package/2006/content-types"
R_ID = f"{{{NS_REL_DOC}}}id"

CELL_REF_RE = re.compile(r"^\$?([A-Za-z]{1,3})\$?([0-9]+)$")
FORMULA_ERRORS = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}

SEMANTIC_ALIASES = {
    "TOPIC": "TOPIC",
    "CHAT": "TOPIC",
    "TITLE OF CONVERSATION": "TOPIC",
    "DATE": "DATE",
    "TIMESTAMP (ISO 8601)": "TIMESTAMP (ISO 8601)",
    "AUTO-GENERATED TITLE": "AUTO-GENERATED TITLE",
    "AI-GENERATED TITLE": "AUTO-GENERATED TITLE",
    "TITLE": "AUTO-GENERATED TITLE",
    "CONVERSATION ID": "CONVERSATION ID",
    "FILE NAME": "FILE NAME",
    "NOTES": "NOTES",
    "MODEL": "MODEL",
}

KNOWN_REL_SUFFIXES = {
    "/officeDocument", "/worksheet", "/styles", "/sharedStrings", "/theme",
    "/core-properties", "/extended-properties", "/custom-properties",
    "/hyperlink", "/table", "/drawing", "/chart", "/image", "/comments",
    "/threadedComment", "/person", "/vmlDrawing", "/pivotTable", "/pivotCacheDefinition",
    "/pivotCacheRecords", "/slicer", "/slicerCache", "/queryTable", "/externalLink",
    "/connections", "/oleObject", "/package", "/control", "/ctrlProp", "/printerSettings",
    "/calcChain", "/metadata", "/webextension", "/webextensiontaskpanes", "/taskpane", "/customXml",
    "/customXmlProps", "/vbaProject", "/dialogsheet", "/macrosheet",
}

KNOWN_WORKBOOK_CHILDREN = {
    "fileVersion", "fileSharing", "workbookPr", "workbookProtection", "bookViews",
    "sheets", "functionGroups", "externalReferences", "definedNames", "calcPr",
    "oleSize", "customWorkbookViews", "pivotCaches", "smartTagPr", "smartTagTypes",
    "webPublishing", "fileRecoveryPr", "webPublishObjects", "extLst", "AlternateContent", "revisionPtr",
}

KNOWN_WORKSHEET_CHILDREN = {
    "sheetPr", "dimension", "sheetViews", "sheetFormatPr", "cols", "sheetData",
    "sheetCalcPr", "sheetProtection", "protectedRanges", "scenarios", "autoFilter",
    "sortState", "dataConsolidate", "customSheetViews", "mergeCells", "phoneticPr",
    "conditionalFormatting", "dataValidations", "hyperlinks", "printOptions", "pageMargins",
    "pageSetup", "headerFooter", "rowBreaks", "colBreaks", "customProperties",
    "cellWatches", "ignoredErrors", "smartTags", "drawing", "legacyDrawing",
    "legacyDrawingHF", "picture", "oleObjects", "controls", "webPublishItems",
    "tableParts", "extLst",
}


def run(args: list[str], cwd: Path = ROOT) -> str:
    return subprocess.check_output(args, cwd=cwd, text=True).strip()


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def qn(ns: str, tag: str) -> str:
    return f"{{{ns}}}{tag}"


def sha256_path(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def iso_time(value: float) -> str:
    return dt.datetime.fromtimestamp(value).astimezone().isoformat(timespec="microseconds")


def column_number(letters: str) -> int:
    value = 0
    for ch in letters.upper():
        value = value * 26 + ord(ch) - 64
    return value


def column_letters(number: int) -> str:
    chars: list[str] = []
    while number:
        number, rem = divmod(number - 1, 26)
        chars.append(chr(65 + rem))
    return "".join(reversed(chars))


def split_cell_ref(ref: str) -> tuple[int, int] | None:
    match = CELL_REF_RE.match(ref)
    if not match:
        return None
    return column_number(match.group(1)), int(match.group(2))


def attr_dict(element: ET.Element | None) -> dict[str, str] | None:
    if element is None:
        return None
    return {local(k): v for k, v in element.attrib.items()}


def xml_text(element: ET.Element | None) -> str:
    if element is None:
        return ""
    return "".join(element.itertext())


def rel_source_part(rels_part: str) -> str:
    if rels_part == "_rels/.rels":
        return ""
    parent = posixpath.dirname(rels_part)
    if posixpath.basename(parent) != "_rels":
        return ""
    source_parent = posixpath.dirname(parent)
    filename = posixpath.basename(rels_part)
    if not filename.endswith(".rels"):
        return ""
    return posixpath.join(source_parent, filename[:-5])


def resolve_target(source_part: str, target: str) -> str:
    if target.startswith("/"):
        return posixpath.normpath(target.lstrip("/"))
    return posixpath.normpath(posixpath.join(posixpath.dirname(source_part), target))


def parse_xml(data: bytes, part: str, errors: list[dict[str, str]]) -> ET.Element | None:
    try:
        return ET.fromstring(data)
    except Exception as exc:  # evidence capture, not repair
        errors.append({"part": part, "error": f"{type(exc).__name__}: {exc}"})
        return None


def xattrs(path: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    try:
        names = subprocess.check_output(["xattr", str(path)], text=True).splitlines()
        for name in sorted(filter(None, names)):
            encoded = subprocess.check_output(["xattr", "-p", "-x", name, str(path)], text=True)
            value = bytes.fromhex("".join(encoded.split()))
            result[name] = base64.b64encode(value).decode("ascii")
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        result["__ERROR__"] = f"{type(exc).__name__}: {exc}"
    return result


def source_snapshot(path: Path, relpath: str, git_blob: str, git_mode: str) -> dict[str, Any]:
    st = os.lstat(path)
    return {
        "repository_relative_path": relpath,
        "absolute_path": str(path),
        "filename": path.name,
        "model_generation_directory": Path(relpath).parts[1],
        "topic_directory": "/".join(Path(relpath).parts[2:-1]),
        "git_tracked": bool(run(["git", "ls-files", "--error-unmatch", "--", relpath])),
        "git_status_porcelain": run(["git", "status", "--porcelain=v1", "--", relpath]),
        "git_mode": git_mode,
        "git_object": git_blob,
        "sha256": sha256_path(path),
        "byte_count": st.st_size,
        "modification_time": iso_time(st.st_mtime),
        "modification_time_ns": st.st_mtime_ns,
        "filesystem_device": st.st_dev,
        "filesystem_inode": st.st_ino,
        "uid": st.st_uid,
        "gid": st.st_gid,
        "mode_octal": oct(stat.S_IMODE(st.st_mode)),
        "bsd_flags_numeric": getattr(st, "st_flags", 0),
        "bsd_flags_text": run(["stat", "-f", "%Sf", str(path)]),
        "file_type": run(["file", "-b", str(path)]),
        "mime_type": run(["file", "-b", "--mime-type", str(path)]),
        "is_regular_file": stat.S_ISREG(st.st_mode),
        "is_symbolic_link": stat.S_ISLNK(st.st_mode),
        "case_folded_path": unicodedata.normalize("NFC", relpath).casefold(),
        "unicode_nfc_path": unicodedata.normalize("NFC", relpath),
        "unicode_nfd_path": unicodedata.normalize("NFD", relpath),
        "extended_attributes_base64": xattrs(path),
    }


def parse_content_types(root: ET.Element | None) -> tuple[dict[str, str], dict[str, str]]:
    defaults: dict[str, str] = {}
    overrides: dict[str, str] = {}
    if root is None:
        return defaults, overrides
    for child in root:
        if local(child.tag) == "Default":
            defaults[child.attrib.get("Extension", "").lower()] = child.attrib.get("ContentType", "")
        elif local(child.tag) == "Override":
            overrides[child.attrib.get("PartName", "").lstrip("/")] = child.attrib.get("ContentType", "")
    return defaults, overrides


def generic_xml_summary(root: ET.Element | None) -> dict[str, Any] | None:
    if root is None:
        return None
    return {
        "root_element": local(root.tag),
        "root_attributes": {local(k): v for k, v in root.attrib.items()},
        "children": [
            {
                "element": local(child.tag),
                "attributes": {local(k): v for k, v in child.attrib.items()},
                "text": xml_text(child),
            }
            for child in root
        ],
    }


def content_type_for(name: str, defaults: dict[str, str], overrides: dict[str, str]) -> str | None:
    if name in overrides:
        return overrides[name]
    suffix = PurePosixPath(name).suffix.lstrip(".").lower()
    return defaults.get(suffix)


def is_known_content_type(value: str) -> bool:
    return value.startswith((
        "application/vnd.openxmlformats-officedocument.",
        "application/vnd.openxmlformats-package.",
        "application/vnd.ms-",
        "application/xml",
        "text/xml",
        "image/",
        "application/octet-stream",
    ))


def relationship_is_known(value: str) -> bool:
    lower = value.lower()
    return any(lower.endswith(suffix.lower()) for suffix in KNOWN_REL_SUFFIXES)


def entry_is_known(name: str) -> bool:
    if name == "[Content_Types].xml" or name == "_rels/.rels":
        return True
    prefixes = (
        "docProps/", "xl/worksheets/", "xl/_rels/", "xl/theme/", "xl/tables/",
        "xl/charts/", "xl/drawings/", "xl/comments", "xl/threadedComments/", "xl/persons/",
        "xl/pivotTables/", "xl/pivotCache/", "xl/slicers/", "xl/slicerCaches/",
        "xl/queryTables/", "xl/externalLinks/", "xl/embeddings/", "xl/printerSettings/",
        "xl/activeX/", "xl/ctrlProps/", "xl/media/", "xl/webextensions/", "xl/customXml/",
        "customXml/", "customUI/", "xl/macrosheets/", "xl/dialogsheets/", "xl/model/",
        "xl/richData/", "xl/revisionLogs/", "xl/customData/",
    )
    exact = {
        "xl/workbook.xml", "xl/styles.xml", "xl/sharedStrings.xml", "xl/calcChain.xml",
        "xl/connections.xml", "xl/vbaProject.bin", "xl/metadata.xml", "xl/taskpanes.xml",
    }
    return name in exact or name.startswith(prefixes)


def parse_relationships(
    names: set[str], data_by_name: dict[str, bytes], xml_errors: list[dict[str, str]]
) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]], dict[str, dict[str, Any]]]:
    relationships: list[dict[str, Any]] = []
    inbound: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_source_id: dict[str, dict[str, Any]] = {}
    for rels_part in sorted(n for n in names if n.endswith(".rels")):
        root = parse_xml(data_by_name[rels_part], rels_part, xml_errors)
        if root is None:
            continue
        source = rel_source_part(rels_part)
        for rel in root:
            if local(rel.tag) != "Relationship":
                continue
            target = rel.attrib.get("Target", "")
            mode = rel.attrib.get("TargetMode", "Internal")
            resolved = None if mode.lower() == "external" else resolve_target(source, target)
            item = {
                "rels_part": rels_part,
                "source_part": source,
                "id": rel.attrib.get("Id"),
                "type": rel.attrib.get("Type"),
                "target": target,
                "target_mode": mode,
                "resolved_target": resolved,
                "resolved_target_exists": None if resolved is None else resolved in names,
                "known_relationship_type": relationship_is_known(rel.attrib.get("Type", "")),
            }
            relationships.append(item)
            by_source_id[f"{source}\0{item['id']}"] = item
            if resolved is not None:
                inbound[resolved].append(item)
    return relationships, inbound, by_source_id


def shared_strings(root: ET.Element | None) -> list[str]:
    if root is None:
        return []
    result: list[str] = []
    for si in root.findall(qn(NS_MAIN, "si")):
        result.append("".join(node.text or "" for node in si.iter(qn(NS_MAIN, "t"))))
    return result


def style_inventory(root: ET.Element | None) -> dict[str, Any]:
    if root is None:
        return {
            "present": False, "fonts": [], "fills": [], "borders": [], "num_formats": {},
            "cell_xfs": [], "canonical_equivalence_groups": [],
        }
    fonts_node = root.find(qn(NS_MAIN, "fonts"))
    fills_node = root.find(qn(NS_MAIN, "fills"))
    borders_node = root.find(qn(NS_MAIN, "borders"))
    numfmts_node = root.find(qn(NS_MAIN, "numFmts"))
    xfs_node = root.find(qn(NS_MAIN, "cellXfs"))
    fonts = [ET.tostring(e, encoding="unicode") for e in list(fonts_node or [])]
    fills = [ET.tostring(e, encoding="unicode") for e in list(fills_node or [])]
    borders = [ET.tostring(e, encoding="unicode") for e in list(borders_node or [])]
    numfmts = {
        e.attrib.get("numFmtId", ""): e.attrib.get("formatCode", "")
        for e in list(numfmts_node or []) if local(e.tag) == "numFmt"
    }
    xfs: list[dict[str, Any]] = []
    canonical: dict[str, list[int]] = defaultdict(list)
    for idx, xf in enumerate(list(xfs_node or [])):
        alignment = xf.find(qn(NS_MAIN, "alignment"))
        protection = xf.find(qn(NS_MAIN, "protection"))
        item = {local(k): v for k, v in xf.attrib.items()}
        item["alignment"] = attr_dict(alignment)
        item["protection"] = attr_dict(protection)
        xfs.append(item)
        canonical[json.dumps(item, sort_keys=True, ensure_ascii=False)].append(idx)
    effective: dict[str, list[int]] = defaultdict(list)
    for idx, item in enumerate(xfs):
        font_id = int(item.get("fontId", 0))
        fill_id = int(item.get("fillId", 0))
        border_id = int(item.get("borderId", 0))
        num_fmt_id = str(item.get("numFmtId", 0))
        signature = {
            "font_xml": fonts[font_id] if font_id < len(fonts) else None,
            "fill_xml": fills[fill_id] if fill_id < len(fills) else None,
            "border_xml": borders[border_id] if border_id < len(borders) else None,
            "number_format_id": num_fmt_id,
            "number_format_code": numfmts.get(num_fmt_id),
            "alignment": item.get("alignment"),
            "protection": item.get("protection"),
        }
        effective[json.dumps(signature, sort_keys=True, ensure_ascii=False)].append(idx)
    return {
        "present": True,
        "fonts": fonts,
        "fills": fills,
        "borders": borders,
        "num_formats": numfmts,
        "cell_xfs": xfs,
        "canonical_equivalence_groups": [ids for ids in canonical.values() if len(ids) > 1],
        "effective_equivalence_groups": [ids for ids in effective.values() if len(ids) > 1],
        "effective_unique_style_count": len(effective),
    }


def effective_style(style_id: int, styles: dict[str, Any]) -> dict[str, Any]:
    xfs = styles.get("cell_xfs", [])
    if style_id < 0 or style_id >= len(xfs):
        return {"style_id": style_id, "invalid_style_id": True}
    xf = xfs[style_id]
    font_id = int(xf.get("fontId", 0))
    fill_id = int(xf.get("fillId", 0))
    border_id = int(xf.get("borderId", 0))
    num_fmt_id = str(xf.get("numFmtId", 0))
    return {
        "style_id": style_id,
        "font_id": font_id,
        "font_xml": styles.get("fonts", [None])[font_id] if font_id < len(styles.get("fonts", [])) else None,
        "fill_id": fill_id,
        "fill_xml": styles.get("fills", [None])[fill_id] if fill_id < len(styles.get("fills", [])) else None,
        "border_id": border_id,
        "border_xml": styles.get("borders", [None])[border_id] if border_id < len(styles.get("borders", [])) else None,
        "number_format_id": num_fmt_id,
        "number_format_code": styles.get("num_formats", {}).get(num_fmt_id),
        "alignment": xf.get("alignment"),
        "protection": xf.get("protection"),
        "xf": xf,
    }


def cell_value(cell: ET.Element, strings: list[str]) -> tuple[Any, str | None, str | None, bool]:
    cell_type = cell.attrib.get("t")
    formula_node = cell.find(qn(NS_MAIN, "f"))
    value_node = cell.find(qn(NS_MAIN, "v"))
    inline_node = cell.find(qn(NS_MAIN, "is"))
    formula = None if formula_node is None else xml_text(formula_node)
    cached = None if value_node is None else (value_node.text or "")
    blank_representation = formula_node is None and value_node is None and inline_node is None
    if cell_type == "s" and cached not in (None, ""):
        try:
            value: Any = strings[int(cached)]
        except (ValueError, IndexError):
            value = cached
    elif cell_type == "inlineStr":
        value = xml_text(inline_node)
    elif cell_type == "b":
        value = cached == "1"
    elif cell_type in {"str", "e", "d"}:
        value = cached
    else:
        value = cached
    return value, formula, cached, blank_representation


def inspect_worksheet(
    part: str,
    root: ET.Element,
    strings: list[str],
    styles: dict[str, Any],
    relationship_lookup: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    dimension = root.find(qn(NS_MAIN, "dimension"))
    sheet_format = root.find(qn(NS_MAIN, "sheetFormatPr"))
    auto_filter = root.find(qn(NS_MAIN, "autoFilter"))
    merge_cells = root.find(qn(NS_MAIN, "mergeCells"))
    hyperlinks_node = root.find(qn(NS_MAIN, "hyperlinks"))
    validations_node = root.find(qn(NS_MAIN, "dataValidations"))
    conditional_nodes = root.findall(qn(NS_MAIN, "conditionalFormatting"))
    pane = root.find(f"{qn(NS_MAIN, 'sheetViews')}/{qn(NS_MAIN, 'sheetView')}/{qn(NS_MAIN, 'pane')}")

    columns: list[dict[str, Any]] = []
    cols_node = root.find(qn(NS_MAIN, "cols"))
    for col in list(cols_node or []):
        if local(col.tag) == "col":
            columns.append({local(k): v for k, v in col.attrib.items()})

    rows: list[dict[str, Any]] = []
    cells: list[dict[str, Any]] = []
    cell_map: dict[tuple[int, int], dict[str, Any]] = {}
    populated_coords: list[tuple[int, int]] = []
    formula_errors: list[dict[str, Any]] = []
    sheet_data = root.find(qn(NS_MAIN, "sheetData"))
    for row in list(sheet_data or []):
        row_record = {local(k): v for k, v in row.attrib.items()}
        rows.append(row_record)
        for cell in row.findall(qn(NS_MAIN, "c")):
            ref = cell.attrib.get("r", "")
            coord = split_cell_ref(ref)
            if coord is None:
                continue
            value, formula, cached, blank = cell_value(cell, strings)
            style_id = int(cell.attrib.get("s", "0"))
            record = {
                "reference": ref,
                "column_index": coord[0],
                "row_index": coord[1],
                "type": cell.attrib.get("t"),
                "style_id": style_id,
                "value": value,
                "formula": formula,
                "stored_formula_result": cached if formula is not None else None,
                "blank_cell_representation": blank,
                "effective_style": effective_style(style_id, styles),
            }
            cells.append(record)
            cell_map[coord] = record
            if formula is not None or value not in (None, ""):
                populated_coords.append(coord)
            candidates = [value, cached]
            for candidate in candidates:
                if isinstance(candidate, str) and candidate in FORMULA_ERRORS:
                    formula_errors.append({"reference": ref, "error": candidate, "formula": formula, "cell_type": cell.attrib.get("t")})
                    break

    if populated_coords:
        min_col = min(c for c, _ in populated_coords)
        max_col = max(c for c, _ in populated_coords)
        min_row = min(r for _, r in populated_coords)
        max_row = max(r for _, r in populated_coords)
        actual_extent = f"{column_letters(min_col)}{min_row}:{column_letters(max_col)}{max_row}"
    else:
        min_col = max_col = min_row = max_row = None
        actual_extent = None

    header_row = None
    header_score = -1
    for row_number in sorted({r for _, r in cell_map}):
        values = [cell_map[(c, row_number)]["value"] for c in sorted(c for c, r in cell_map if r == row_number)]
        score = sum(1 for v in values if isinstance(v, str) and v.strip().upper() in SEMANTIC_ALIASES)
        if score > header_score and score >= 2:
            header_score = score
            header_row = row_number

    schema: list[dict[str, Any]] = []
    title_row = header_row - 1 if header_row and header_row > 1 else None
    body_start = header_row + 1 if header_row else None
    body_end = max_row if header_row and max_row and max_row >= header_row else None
    if header_row:
        for (col_idx, row_idx), record in sorted(cell_map.items()):
            if row_idx != header_row or record["value"] in (None, ""):
                continue
            text = str(record["value"]).strip()
            schema.append({
                "column_index": col_idx,
                "column_letter": column_letters(col_idx),
                "header_text": text,
                "semantic_column": SEMANTIC_ALIASES.get(text.upper()),
            })

    logical_cols = [entry["column_index"] for entry in schema]
    blank_columns_within = []
    adjacent_blank_columns = []
    if logical_cols and header_row:
        for col_idx in range(min(logical_cols), max(logical_cols) + 1):
            if cell_map.get((col_idx, header_row), {}).get("value") in (None, ""):
                blank_columns_within.append(column_letters(col_idx))
        for col_idx in (min(logical_cols) - 1, max(logical_cols) + 1):
            if col_idx >= 1:
                has_content = any(c == col_idx and rec["value"] not in (None, "") for (c, _), rec in cell_map.items())
                if not has_content:
                    adjacent_blank_columns.append(column_letters(col_idx))

    semantic_by_col = {entry["column_index"]: entry["semantic_column"] for entry in schema}
    placeholder_rows: list[int] = []
    body_wrap: dict[str, Counter] = defaultdict(Counter)
    body_values: list[dict[str, Any]] = []
    if body_start and body_end:
        for row_idx in range(body_start, body_end + 1):
            row_values: dict[str, Any] = {}
            for col_idx, semantic in semantic_by_col.items():
                if semantic is None:
                    continue
                rec = cell_map.get((col_idx, row_idx))
                value = None if rec is None else rec["value"]
                row_values[semantic] = value
                alignment = None if rec is None else rec["effective_style"].get("alignment")
                wrapped = bool(alignment and alignment.get("wrapText") in {"1", "true", "True"})
                body_wrap[semantic]["wrapped" if wrapped else "not_wrapped"] += 1
            non_topic = [v for k, v in row_values.items() if k != "TOPIC" and v not in (None, "")]
            if row_values.get("TOPIC") not in (None, "") and not non_topic:
                placeholder_rows.append(row_idx)
            body_values.append({"row": row_idx, "values_by_semantic_column": row_values})

    merges = [child.attrib.get("ref") for child in list(merge_cells or []) if local(child.tag) == "mergeCell"]
    hyperlinks: list[dict[str, Any]] = []
    for link in list(hyperlinks_node or []):
        item = {local(k): v for k, v in link.attrib.items()}
        rid = link.attrib.get(R_ID)
        if rid:
            item["relationship"] = relationship_lookup.get(f"{part}\0{rid}")
        hyperlinks.append(item)

    validation_count = len(list(validations_node or []))
    conditional_rule_count = sum(len(node.findall(qn(NS_MAIN, "cfRule"))) for node in conditional_nodes)
    unknown_children = sorted({local(child.tag) for child in root if local(child.tag) not in KNOWN_WORKSHEET_CHILDREN})
    formula_count = sum(1 for cell in cells if cell["formula"] is not None)
    style_ids = Counter(str(cell["style_id"]) for cell in cells)

    return {
        "part": part,
        "declared_dimension": None if dimension is None else dimension.attrib.get("ref"),
        "actual_populated_cell_extent": actual_extent,
        "actual_bounds": {"min_column": min_col, "max_column": max_col, "min_row": min_row, "max_row": max_row},
        "sheet_format_properties": attr_dict(sheet_format),
        "columns": columns,
        "rows": rows,
        "title_row": title_row,
        "header_row": header_row,
        "body_row_start": body_start,
        "body_row_end": body_end,
        "schema": schema,
        "blank_columns_within_logical_range": blank_columns_within,
        "blank_adjacent_columns": adjacent_blank_columns,
        "placeholder_rows": placeholder_rows,
        "placeholder_row_count": len(placeholder_rows),
        "merged_ranges": merges,
        "freeze_pane": attr_dict(pane),
        "hidden_rows": [int(r["r"]) for r in rows if r.get("hidden") in {"1", "true", "True"} and "r" in r],
        "hidden_columns": [c for c in columns if c.get("hidden") in {"1", "true", "True"}],
        "row_dimensions": rows,
        "column_dimensions": columns,
        "outline_rows": [r for r in rows if int(r.get("outlineLevel", "0")) > 0],
        "outline_columns": [c for c in columns if int(c.get("outlineLevel", "0")) > 0],
        "auto_filter_range": None if auto_filter is None else auto_filter.attrib.get("ref"),
        "cells": cells,
        "body_values": body_values,
        "formula_count": formula_count,
        "stored_formula_errors": formula_errors,
        "body_wrap_summary": {key: dict(value) for key, value in sorted(body_wrap.items())},
        "style_id_usage": dict(sorted(style_ids.items(), key=lambda item: int(item[0]))),
        "hyperlinks": hyperlinks,
        "data_validation_count": validation_count,
        "conditional_formatting_block_count": len(conditional_nodes),
        "conditional_formatting_rule_count": conditional_rule_count,
        "unknown_worksheet_children": unknown_children,
        "worksheet_protection": attr_dict(root.find(qn(NS_MAIN, "sheetProtection"))),
        "table_part_count": len(list(root.find(qn(NS_MAIN, "tableParts")) or [])),
        "drawing_element_present": root.find(qn(NS_MAIN, "drawing")) is not None,
        "legacy_drawing_element_present": root.find(qn(NS_MAIN, "legacyDrawing")) is not None,
        "ole_objects_element_present": root.find(qn(NS_MAIN, "oleObjects")) is not None,
        "controls_element_present": root.find(qn(NS_MAIN, "controls")) is not None,
        "extension_list_present": root.find(qn(NS_MAIN, "extLst")) is not None,
    }


def body_height_signature(sheet: dict[str, Any]) -> dict[str, Any]:
    start = sheet.get("body_row_start")
    end = sheet.get("body_row_end")
    explicit = {int(r["r"]): float(r["ht"]) for r in sheet.get("rows", []) if "r" in r and "ht" in r}
    default = float((sheet.get("sheet_format_properties") or {}).get("defaultRowHeight", "15"))
    heights: list[float] = []
    if start and end:
        heights = [explicit.get(row, default) for row in range(start, end + 1)]
    return {
        "default": default,
        "unique_effective_heights": sorted(set(heights)),
        "taller_than_default_count": sum(1 for value in heights if value > default),
        "shorter_than_default_count": sum(1 for value in heights if value < default),
        "body_row_count": len(heights),
    }


def width_signature(sheet: dict[str, Any]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    schema_cols = [entry["column_index"] for entry in sheet.get("schema", [])]
    for idx in schema_cols:
        match = None
        for definition in sheet.get("columns", []):
            if int(definition.get("min", "0")) <= idx <= int(definition.get("max", "0")):
                match = definition
        result.append({
            "column_index": idx,
            "column_letter": column_letters(idx),
            "semantic_column": next((e["semantic_column"] for e in sheet.get("schema", []) if e["column_index"] == idx), None),
            "stored_width": None if match is None else match.get("width"),
            "custom_width": None if match is None else match.get("customWidth"),
            "best_fit": None if match is None else match.get("bestFit"),
        })
    return result


def feature_inventory(names: set[str], relationships: list[dict[str, Any]], worksheets: list[dict[str, Any]], workbook: dict[str, Any]) -> dict[str, Any]:
    lower_names = {name.lower() for name in names}
    all_text_rel = "\n".join(str(rel.get("type", "")) + " " + str(rel.get("target", "")) for rel in relationships).lower()
    def count_prefix(prefix: str) -> int:
        return sum(1 for name in lower_names if name.startswith(prefix.lower()))
    features = {
        "tables": count_prefix("xl/tables/"),
        "charts": count_prefix("xl/charts/"),
        "drawings": count_prefix("xl/drawings/"),
        "comments": sum(1 for name in lower_names if name.startswith("xl/comments")),
        "threaded_comments": count_prefix("xl/threadedcomments/"),
        "persons": count_prefix("xl/persons/"),
        "pivot_tables": count_prefix("xl/pivottables/"),
        "pivot_caches": count_prefix("xl/pivotcache/"),
        "slicers": count_prefix("xl/slicers/") + count_prefix("xl/slicercaches/"),
        "query_tables": count_prefix("xl/querytables/") + count_prefix("xl/queries/"),
        "external_links": count_prefix("xl/externallinks/"),
        "connections": int("xl/connections.xml" in lower_names),
        "embedded_packages": count_prefix("xl/embeddings/"),
        "ole_objects": sum(1 for sheet in worksheets if sheet.get("ole_objects_element_present")) + sum(1 for rel in relationships if str(rel.get("type", "")).lower().endswith("/oleobject")),
        "activex_controls": count_prefix("xl/activex/") + count_prefix("xl/ctrlprops/"),
        "printer_settings": count_prefix("xl/printersettings/"),
        "custom_xml": count_prefix("customxml/") + count_prefix("xl/customxml/"),
        "web_extensions": count_prefix("xl/webextensions/"),
        "task_panes": int("xl/taskpanes.xml" in lower_names) + int("taskpane" in all_text_rel),
        "vba_projects": int("xl/vbaproject.bin" in lower_names),
        "macro_sheets": count_prefix("xl/macrosheets/"),
        "dialog_sheets": count_prefix("xl/dialogsheets/"),
        "data_validations": sum(sheet.get("data_validation_count", 0) for sheet in worksheets),
        "conditional_formatting_rules": sum(sheet.get("conditional_formatting_rule_count", 0) for sheet in worksheets),
        "hyperlinks": sum(len(sheet.get("hyperlinks", [])) for sheet in worksheets),
        "defined_names": len(workbook.get("defined_names", [])),
        "worksheet_extension_lists": sum(1 for sheet in worksheets if sheet.get("extension_list_present")),
        "workbook_alternate_content": sum(1 for item in workbook.get("extension_elements", []) if item.get("element") == "AlternateContent"),
        "workbook_revision_pointers": sum(1 for item in workbook.get("extension_elements", []) if item.get("element") == "revisionPtr"),
    }
    return features


def inspect_workbook(path: Path, relpath: str, snapshot: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    package: dict[str, Any] = {
        "repository_relative_path": relpath,
        "sha256": snapshot["sha256"],
        "zip_readable": False,
        "zip_test_result": None,
        "ooxml_structural_validity": False,
        "xml_parse_errors": [],
        "entries": [],
        "relationships": [],
        "risk_indicators": {},
    }
    structural: dict[str, Any] = {
        "repository_relative_path": relpath,
        "workbook": {},
        "worksheets": [],
        "styles": {},
        "shared_string_count": 0,
    }
    try:
        with zipfile.ZipFile(path, "r") as zf:
            infos = zf.infolist()
            names_list = [info.filename for info in infos]
            names = set(names_list)
            duplicate_counts = Counter(names_list)
            bad_crc = zf.testzip()
            package["zip_readable"] = True
            package["zip_test_result"] = "PASS" if bad_crc is None else f"CRC_FAILURE:{bad_crc}"
            data_by_name: dict[str, bytes] = {}
            for info in infos:
                if info.filename not in data_by_name:
                    data_by_name[info.filename] = zf.read(info)

            ct_root = None
            if "[Content_Types].xml" in data_by_name:
                ct_root = parse_xml(data_by_name["[Content_Types].xml"], "[Content_Types].xml", package["xml_parse_errors"])
            defaults, overrides = parse_content_types(ct_root)
            package["content_types"] = {"defaults": defaults, "overrides": overrides}
            relationships, inbound, rel_lookup = parse_relationships(names, data_by_name, package["xml_parse_errors"])
            package["relationships"] = relationships

            document_properties: dict[str, Any] = {}
            for prop_part in ("docProps/app.xml", "docProps/core.xml", "docProps/custom.xml"):
                if prop_part in data_by_name:
                    prop_root = parse_xml(data_by_name[prop_part], prop_part, package["xml_parse_errors"])
                    document_properties[prop_part] = generic_xml_summary(prop_root)
            package["document_properties"] = document_properties
            themes: dict[str, Any] = {}
            for theme_part in sorted(name for name in names if name.startswith("xl/theme/") and name.endswith(".xml")):
                theme_root = parse_xml(data_by_name[theme_part], theme_part, package["xml_parse_errors"])
                if theme_root is None:
                    themes[theme_part] = None
                    continue
                schemes = {}
                for element in theme_root.iter():
                    if local(element.tag) in {"clrScheme", "fontScheme", "fmtScheme"}:
                        schemes[local(element.tag)] = {local(k): v for k, v in element.attrib.items()}
                themes[theme_part] = {
                    "root": local(theme_root.tag),
                    "attributes": {local(k): v for k, v in theme_root.attrib.items()},
                    "schemes": schemes,
                }
            package["theme_summaries"] = themes

            for info in infos:
                pure = PurePosixPath(info.filename)
                normalized = posixpath.normpath(info.filename)
                traversal = pure.is_absolute() or any(part == ".." for part in pure.parts) or normalized.startswith("../")
                is_directory = info.is_dir() or info.filename.endswith("/")
                normalized_matches = (normalized + "/" == info.filename) if is_directory else (normalized == info.filename)
                content_type = content_type_for(info.filename, defaults, overrides)
                incoming = inbound.get(info.filename, [])
                package["entries"].append({
                    "path": info.filename,
                    "directory_entry": is_directory,
                    "uncompressed_size": info.file_size,
                    "compressed_size": info.compress_size,
                    "crc32_hex": f"{info.CRC:08x}",
                    "compression_method": info.compress_type,
                    "duplicate_entry": duplicate_counts[info.filename] > 1,
                    "path_normalized": normalized_matches,
                    "normalized_path": normalized,
                    "suspicious_traversal_path": traversal,
                    "content_type": content_type,
                    "content_type_declared": content_type is not None or info.filename == "[Content_Types].xml",
                    "known_content_type": None if content_type is None else is_known_content_type(content_type),
                    "incoming_relationships": incoming,
                    "package_relationship": any(rel["source_part"] == "" for rel in incoming),
                    "workbook_relationship": any(rel["source_part"] == "xl/workbook.xml" for rel in incoming),
                    "worksheet_relationship": any(rel["source_part"].startswith("xl/worksheets/") for rel in incoming),
                    "known_package_entry": is_directory or entry_is_known(info.filename),
                })
            package["zip_entry_count"] = len(package["entries"])
            package["package_part_count"] = sum(1 for entry in package["entries"] if not entry["directory_entry"])
            package["directory_entry_count"] = sum(1 for entry in package["entries"] if entry["directory_entry"])

            strings_root = None
            if "xl/sharedStrings.xml" in data_by_name:
                strings_root = parse_xml(data_by_name["xl/sharedStrings.xml"], "xl/sharedStrings.xml", package["xml_parse_errors"])
            strings = shared_strings(strings_root)
            structural["shared_string_count"] = len(strings)

            styles_root = None
            if "xl/styles.xml" in data_by_name:
                styles_root = parse_xml(data_by_name["xl/styles.xml"], "xl/styles.xml", package["xml_parse_errors"])
            styles = style_inventory(styles_root)
            structural["styles"] = styles

            workbook_root = None
            if "xl/workbook.xml" in data_by_name:
                workbook_root = parse_xml(data_by_name["xl/workbook.xml"], "xl/workbook.xml", package["xml_parse_errors"])
            workbook: dict[str, Any] = {
                "workbook_properties": None,
                "workbook_protection": None,
                "calculation_properties": None,
                "defined_names": [],
                "sheets": [],
                "unknown_workbook_children": [],
                "extension_elements": [],
            }
            if workbook_root is not None:
                workbook["workbook_properties"] = attr_dict(workbook_root.find(qn(NS_MAIN, "workbookPr")))
                workbook["workbook_protection"] = attr_dict(workbook_root.find(qn(NS_MAIN, "workbookProtection")))
                workbook["calculation_properties"] = attr_dict(workbook_root.find(qn(NS_MAIN, "calcPr")))
                defined = workbook_root.find(qn(NS_MAIN, "definedNames"))
                for item in list(defined or []):
                    workbook["defined_names"].append({"name": item.attrib.get("name"), "attributes": {local(k): v for k, v in item.attrib.items()}, "formula": xml_text(item)})
                sheets_node = workbook_root.find(qn(NS_MAIN, "sheets"))
                for index, sheet in enumerate(list(sheets_node or [])):
                    rid = sheet.attrib.get(R_ID)
                    relationship = rel_lookup.get(f"xl/workbook.xml\0{rid}") if rid else None
                    workbook["sheets"].append({
                        "order": index + 1,
                        "name": sheet.attrib.get("name"),
                        "sheet_id": sheet.attrib.get("sheetId"),
                        "relationship_id": rid,
                        "visibility_state": sheet.attrib.get("state", "visible"),
                        "relationship": relationship,
                    })
                workbook["unknown_workbook_children"] = sorted({local(child.tag) for child in workbook_root if local(child.tag) not in KNOWN_WORKBOOK_CHILDREN})
                workbook["extension_elements"] = [
                    {"element": local(child.tag), "namespace": child.tag.split("}", 1)[0].lstrip("{") if "}" in child.tag else None, "attributes": {local(k): v for k, v in child.attrib.items()}}
                    for child in workbook_root if local(child.tag) in {"AlternateContent", "revisionPtr", "extLst"}
                ]
            structural["workbook"] = workbook

            invalid_sheet_targets: list[dict[str, Any]] = []
            worksheets: list[dict[str, Any]] = []
            for sheet in workbook.get("sheets", []):
                relationship = sheet.get("relationship")
                target = None if relationship is None else relationship.get("resolved_target")
                if not target or target not in data_by_name:
                    invalid_sheet_targets.append({"sheet": sheet, "reason": "missing or unresolved worksheet target"})
                    continue
                root = parse_xml(data_by_name[target], target, package["xml_parse_errors"])
                if root is None or local(root.tag) != "worksheet":
                    invalid_sheet_targets.append({"sheet": sheet, "target": target, "reason": "target is not a parseable worksheet"})
                    continue
                inspected = inspect_worksheet(target, root, strings, styles, rel_lookup)
                inspected.update({
                    "worksheet_name": sheet.get("name"),
                    "worksheet_order": sheet.get("order"),
                    "sheet_id": sheet.get("sheet_id"),
                    "relationship_id": sheet.get("relationship_id"),
                    "visibility_state": sheet.get("visibility_state"),
                    "stored_column_widths": None,
                    "body_height_signature": None,
                })
                inspected["stored_column_widths"] = width_signature(inspected)
                inspected["body_height_signature"] = body_height_signature(inspected)
                worksheets.append(inspected)
            structural["worksheets"] = worksheets

            features = feature_inventory(names, relationships, worksheets, workbook)
            allowed_defined = {"_xlnm.print_area", "_xlnm.print_titles", "_xlnm._filterdatabase"}
            unknown_defined = [item for item in workbook.get("defined_names", []) if str(item.get("name", "")).casefold() not in allowed_defined]
            text_hits: list[dict[str, Any]] = []
            office_script_hits: list[str] = []
            for name, data in data_by_name.items():
                lower = data.lower()
                if any(token in lower for token in (b"chatgpt", b"openai", b"codex", b"wa200010215", b"bps.codex_control")):
                    text_hits.append({
                        "entry": name,
                        "chatgpt": b"chatgpt" in lower,
                        "openai": b"openai" in lower,
                        "codex": b"codex" in lower,
                        "omex_store_id_wa200010215": b"wa200010215" in lower,
                        "codex_control_property": b"bps.codex_control" in lower,
                    })
                if any(token in lower for token in (b"officescript", b"office script", b"scriptlab", b"automate tab")):
                    office_script_hits.append(name)
            binary_parts = sorted(name for name in names if name.lower().endswith((".bin", ".dat")))
            unexplained_binary = [name for name in binary_parts if not any(token in name.lower() for token in ("vbaproject.bin", "embeddings/", "activex/", "printersettings/"))]
            unknown_relationships = [rel for rel in relationships if not rel["known_relationship_type"]]
            external_relationships = [rel for rel in relationships if str(rel.get("target_mode", "")).lower() == "external"]
            unknown_content_types = sorted({entry["content_type"] for entry in package["entries"] if entry["content_type"] and entry["known_content_type"] is False})
            unknown_entries = [entry["path"] for entry in package["entries"] if not entry["known_package_entry"]]
            missing_content_types = [entry["path"] for entry in package["entries"] if not entry["directory_entry"] and not entry["content_type_declared"] and not entry["path"].endswith(".rels") and entry["path"] != "[Content_Types].xml"]
            unknown_workbook_objects = {
                "workbook_children": workbook.get("unknown_workbook_children", []),
                "worksheet_children": {
                    sheet.get("worksheet_name", sheet.get("part", "")): sheet.get("unknown_worksheet_children", [])
                    for sheet in worksheets if sheet.get("unknown_worksheet_children")
                },
            }
            if not unknown_workbook_objects["workbook_children"] and not unknown_workbook_objects["worksheet_children"]:
                unknown_workbook_objects = {}
            risk = {
                "duplicate_zip_entries": any(entry["duplicate_entry"] for entry in package["entries"]),
                "non_normalized_paths": any(not entry["path_normalized"] for entry in package["entries"]),
                "traversal_paths": any(entry["suspicious_traversal_path"] for entry in package["entries"]),
                "malformed_xml": bool(package["xml_parse_errors"]),
                "invalid_or_ambiguous_worksheet_targets": bool(invalid_sheet_targets),
                "invalid_worksheet_target_details": invalid_sheet_targets,
                "unknown_relationships": unknown_relationships,
                "external_relationships": external_relationships,
                "unknown_content_types": unknown_content_types,
                "unknown_package_entries": unknown_entries,
                "unknown_workbook_objects": unknown_workbook_objects,
                "missing_content_type_declarations": missing_content_types,
                "unexplained_binary_parts": unexplained_binary,
                "chatgpt_openai_codex_identifier_hits": text_hits,
                "office_script_indicators": office_script_hits,
                "unknown_defined_names": unknown_defined,
                **features,
            }
            package["risk_indicators"] = risk
            package["ooxml_structural_validity"] = (
                package["zip_test_result"] == "PASS"
                and "[Content_Types].xml" in names
                and "_rels/.rels" in names
                and "xl/workbook.xml" in names
                and not package["xml_parse_errors"]
                and not invalid_sheet_targets
                and not risk["duplicate_zip_entries"]
                and not risk["traversal_paths"]
            )
    except Exception as exc:
        package["fatal_error"] = f"{type(exc).__name__}: {exc}"
    return package, structural


def pilot_match(structural: dict[str, Any], package: dict[str, Any]) -> tuple[bool, list[str]]:
    reasons: list[str] = []
    workbook = structural.get("workbook", {})
    sheets = structural.get("worksheets", [])
    if len(workbook.get("sheets", [])) != 1 or len(sheets) != 1:
        reasons.append("worksheet count is not exactly one parseable worksheet")
        return False, reasons
    sheet = sheets[0]
    expected_headers = ["TOPIC", "DATE", "TIMESTAMP (ISO 8601)", "AUTO-GENERATED TITLE", "FILE NAME"]
    headers = [item["header_text"] for item in sheet.get("schema", [])]
    if workbook["sheets"][0].get("visibility_state") != "visible":
        reasons.append("worksheet is not visible")
    if workbook["sheets"][0].get("sheet_id") != "1":
        reasons.append("worksheet ID is not 1")
    if sheet.get("title_row") != 1 or sheet.get("header_row") != 2 or sheet.get("body_row_start") != 3:
        reasons.append("title/header/body positions differ from rows 1/2/3")
    if headers != expected_headers:
        reasons.append("semantic header sequence differs from the five-column pilot")
    if sheet.get("merged_ranges") != ["A1:E1"]:
        reasons.append("merged-range pattern differs from A1:E1")
    pane = sheet.get("freeze_pane") or {}
    if pane.get("topLeftCell") != "A3" or pane.get("state") != "frozen":
        reasons.append("freeze pane differs from A3")
    if sheet.get("formula_count"):
        reasons.append("formulas are present")
    risk = package.get("risk_indicators", {})
    prohibited_keys = [
        "tables", "charts", "drawings", "comments", "threaded_comments", "pivot_tables", "pivot_caches",
        "slicers", "query_tables", "external_links", "connections", "embedded_packages", "ole_objects",
        "activex_controls", "printer_settings", "custom_xml", "web_extensions", "task_panes", "vba_projects",
        "macro_sheets", "dialog_sheets", "data_validations", "conditional_formatting_rules", "hyperlinks",
        "defined_names", "worksheet_extension_lists", "workbook_alternate_content", "workbook_revision_pointers",
    ]
    if any(risk.get(key) for key in prohibited_keys):
        reasons.append("one or more workbook objects or untested package features are present")
    technical_keys = [
        "duplicate_zip_entries", "non_normalized_paths", "traversal_paths", "malformed_xml",
        "invalid_or_ambiguous_worksheet_targets", "unknown_relationships", "unknown_content_types",
        "external_relationships", "unknown_package_entries", "unknown_workbook_objects", "unexplained_binary_parts", "office_script_indicators", "unknown_defined_names",
    ]
    if any(risk.get(key) for key in technical_keys):
        reasons.append("one or more package-risk indicators are present")
    return not reasons, reasons


def disposition(relpath: str, structural: dict[str, Any], package: dict[str, Any]) -> tuple[str, list[str]]:
    if relpath in EXCLUSIONS:
        return "CLEAR — REFERENCE-MATCHING", [EXCLUSIONS[relpath]]
    if not package.get("zip_readable") or not package.get("ooxml_structural_validity"):
        return "INCONCLUSIVE", ["ZIP or OOXML structure could not be validated conclusively"]
    risk = package.get("risk_indicators", {})
    high_risk_keys = [
        "duplicate_zip_entries", "non_normalized_paths", "traversal_paths", "malformed_xml",
        "invalid_or_ambiguous_worksheet_targets", "unknown_relationships", "unknown_content_types",
        "external_relationships", "unknown_package_entries", "unknown_workbook_objects", "unexplained_binary_parts", "office_script_indicators", "unknown_defined_names",
        "web_extensions", "task_panes", "vba_projects", "macro_sheets", "dialog_sheets", "custom_xml",
        "external_links", "connections", "query_tables", "embedded_packages", "ole_objects", "activex_controls",
    ]
    present = [key for key in high_risk_keys if risk.get(key)]
    if present:
        return "EXCLUDED — UNSUPPORTED OR HIGH RISK", ["High-risk or unsupported indicators: " + ", ".join(present)]
    matches, reasons = pilot_match(structural, package)
    if matches:
        return "CLEAR — PILOT-MATCHING", ["Materially matches the successful five-column pilot structure"]
    return "CONDITIONAL — ADDITIONAL PILOT REQUIRED", reasons or ["Bounded structural cohort is not represented by the successful pilot"]


def cohort_signature(structural: dict[str, Any], package: dict[str, Any], disp: str) -> dict[str, Any]:
    sheets = structural.get("worksheets", [])
    workbook = structural.get("workbook", {})
    first = sheets[0] if len(sheets) == 1 else {}
    bounds = first.get("actual_bounds") or {}
    risk = package.get("risk_indicators", {})
    object_keys = [
        "tables", "charts", "drawings", "comments", "threaded_comments", "pivot_tables", "pivot_caches",
        "slicers", "data_validations", "conditional_formatting_rules", "hyperlinks", "printer_settings",
        "worksheet_extension_lists", "workbook_alternate_content", "workbook_revision_pointers",
    ]
    object_features = sorted(key for key in object_keys if risk.get(key))
    wrap_modes = {}
    for semantic, counts in (first.get("body_wrap_summary") or {}).items():
        if counts.get("wrapped") and counts.get("not_wrapped"):
            wrap_modes[semantic] = "mixed"
        elif counts.get("wrapped"):
            wrap_modes[semantic] = "all_wrapped"
        elif counts.get("not_wrapped"):
            wrap_modes[semantic] = "none_wrapped"
    height_values = (first.get("body_height_signature") or {}).get("unique_effective_heights") or []
    height_mode = "no_body_rows" if not height_values else "uniform" if len(height_values) == 1 else "variable"
    high_risk_keys = [
        "duplicate_zip_entries", "non_normalized_paths", "traversal_paths", "malformed_xml",
        "invalid_or_ambiguous_worksheet_targets", "unknown_relationships", "unknown_content_types",
        "external_relationships", "unknown_package_entries", "unknown_workbook_objects", "unexplained_binary_parts", "office_script_indicators", "unknown_defined_names",
        "web_extensions", "task_panes", "vba_projects", "macro_sheets", "dialog_sheets", "custom_xml",
        "external_links", "connections", "query_tables", "embedded_packages", "ole_objects", "activex_controls",
    ]
    return {
        "disposition": disp,
        "worksheet_count": len(workbook.get("sheets", [])),
        "visibility_states": [s.get("visibility_state") for s in workbook.get("sheets", [])],
        "sheet_ids": [s.get("sheet_id") for s in workbook.get("sheets", [])],
        "title_row": first.get("title_row"),
        "header_row": first.get("header_row"),
        "body_row_start": first.get("body_row_start"),
        "semantic_columns": [item.get("semantic_column") for item in first.get("schema", [])],
        "raw_headers": [item.get("header_text") for item in first.get("schema", [])],
        "used_range_column_count": bounds.get("max_column"),
        "used_range_has_body_rows": bool(first.get("body_row_start") and first.get("body_row_end") and first.get("body_row_end") >= first.get("body_row_start")),
        "merged_ranges": first.get("merged_ranges"),
        "freeze_pane": first.get("freeze_pane"),
        "formula_present": bool(first.get("formula_count")),
        "object_features": object_features,
        "stored_widths": [item.get("stored_width") for item in first.get("stored_column_widths", [])],
        "body_wrap_modes": wrap_modes,
        "body_height_mode": height_mode,
        "effective_duplicate_styles_present": bool(structural.get("styles", {}).get("effective_equivalence_groups", [])),
        "package_risk_profile": sorted(key for key in high_risk_keys if risk.get(key)),
    }


def csv_safe_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    if ROOT not in output.parents and output != ROOT:
        pass
    else:
        raise SystemExit("Output must remain outside the Grand Chronology repository")
    output.mkdir(parents=True, exist_ok=True)

    if ROOT.resolve() != Path.cwd().resolve():
        raise SystemExit("Run from the canonical repository root")
    if run(["git", "rev-parse", "HEAD"]) != REQUIRED_BASELINE:
        raise SystemExit("HEAD baseline mismatch")

    raw_index = run(["git", "ls-files", "-s", "GC TEXT FILES/**/*.xlsx"])
    index: dict[str, tuple[str, str]] = {}
    for line in raw_index.splitlines():
        left, relpath = line.split("\t", 1)
        mode, blob, _stage = left.split()
        index[relpath] = (mode, blob)
    paths = sorted(index)
    if len(paths) != 45:
        raise SystemExit(f"Expected 45 tracked workbooks, found {len(paths)}")
    if set(EXCLUSIONS) - set(paths):
        raise SystemExit("An expected reference exclusion is missing")

    manifest: dict[str, Any] = {
        "audit_schema_version": "1.0",
        "required_baseline": REQUIRED_BASELINE,
        "active_boundary": "tracked regular .xlsx files under GC TEXT FILES",
        "active_workbook_count": len(paths),
        "proposed_workbook_count": len(paths) - len(EXCLUSIONS),
        "exclusion_count": len(EXCLUSIONS),
        "pilot_source": {"path": PILOT_PATH, "owner_reported_identity": PILOT_REPORTED},
        "workbooks": [],
    }
    package_inventory: dict[str, Any] = {
        "audit_schema_version": "1.0",
        "required_baseline": REQUIRED_BASELINE,
        "workbook_count": len(paths),
        "workbooks": [],
    }
    snapshots: list[dict[str, Any]] = []
    cohort_rows: list[dict[str, Any]] = []
    risk_rows: list[dict[str, Any]] = []
    cohort_inputs: list[tuple[str, dict[str, Any], dict[str, Any], str, list[str]]] = []

    for audit_id, relpath in enumerate(paths, start=1):
        mode, blob = index[relpath]
        path = ROOT / relpath
        snapshot = source_snapshot(path, relpath, blob, mode)
        snapshots.append(snapshot)
        package, structural = inspect_workbook(path, relpath, snapshot)
        disp, reasons = disposition(relpath, structural, package)
        proposed = relpath not in EXCLUSIONS
        pilot_matches, pilot_differences = pilot_match(structural, package)
        identity = dict(snapshot)
        identity.update({
            "audit_id": f"WB-{audit_id:03d}",
            "population_role": "PROPOSED_43" if proposed else "EXCLUDED_REFERENCE",
            "exclusion_reason": None if proposed else EXCLUSIONS[relpath],
            "zip_readability": package.get("zip_readable"),
            "zip_test_result": package.get("zip_test_result"),
            "ooxml_structural_validity": package.get("ooxml_structural_validity"),
            "disposition": disp,
            "disposition_reasons": reasons,
            "pilot_material_match": pilot_matches,
            "pilot_differences": pilot_differences,
            "structural_and_semantic_capture": structural,
            "package_risk_indicators": package.get("risk_indicators"),
        })
        manifest["workbooks"].append(identity)
        package_inventory["workbooks"].append(package)
        cohort_inputs.append((relpath, structural, package, disp, reasons))

    signatures: dict[str, list[str]] = defaultdict(list)
    sig_values: dict[str, dict[str, Any]] = {}
    for relpath, structural, package, disp, _reasons in cohort_inputs:
        if relpath in EXCLUSIONS:
            continue
        sig = cohort_signature(structural, package, disp)
        key = json.dumps(sig, sort_keys=True, ensure_ascii=False)
        signatures[key].append(relpath)
        sig_values[key] = sig
    ordered_keys = sorted(signatures, key=lambda key: min(signatures[key]))
    cohort_id_by_path: dict[str, str] = {}
    cohort_definitions: list[dict[str, Any]] = []
    for number, key in enumerate(ordered_keys, start=1):
        cid = f"C{number:02d}"
        members = sorted(signatures[key])
        for member in members:
            cohort_id_by_path[member] = cid
        candidates = [item for item in manifest["workbooks"] if item["repository_relative_path"] in members]
        representative = max(candidates, key=lambda item: (item["byte_count"], item["repository_relative_path"]))
        additional_pilot = sig_values[key]["disposition"] == "CONDITIONAL — ADDITIONAL PILOT REQUIRED"
        cohort_definitions.append({
            "cohort_id": cid,
            "member_count": len(members),
            "members": members,
            "deterministic_signature": sig_values[key],
            "additional_pilot_required": additional_pilot,
            "representative_workbook": representative["repository_relative_path"] if additional_pilot else None,
            "representative_selection_reason": "Largest byte count in the deterministic cohort, providing the densest package example" if additional_pilot else None,
        })
    manifest["structural_cohorts"] = cohort_definitions

    pilot_record = next(item for item in manifest["workbooks"] if item["repository_relative_path"] == PILOT_PATH)
    manifest["pilot_source"]["directly_verified_identity"] = {
        "git_object": pilot_record["git_object"],
        "sha256": pilot_record["sha256"],
        "byte_count": pilot_record["byte_count"],
        "identity_matches_owner_report": {
            key: pilot_record[key] == PILOT_REPORTED[key] for key in ("git_object", "sha256", "byte_count")
        },
    }

    risk_columns = [
        "duplicate_zip_entries", "non_normalized_paths", "traversal_paths", "malformed_xml",
        "invalid_or_ambiguous_worksheet_targets", "web_extensions", "task_panes", "vba_projects",
        "macro_sheets", "dialog_sheets", "office_script_indicators", "custom_xml", "external_links",
        "connections", "query_tables", "embedded_packages", "ole_objects", "activex_controls", "drawings",
        "charts", "tables", "comments", "threaded_comments", "data_validations", "conditional_formatting_rules",
        "pivot_tables", "pivot_caches", "slicers", "printer_settings", "unknown_relationships",
        "external_relationships", "unknown_content_types", "unknown_package_entries", "unknown_workbook_objects", "unexplained_binary_parts", "unknown_defined_names",
        "chatgpt_openai_codex_identifier_hits", "workbook_alternate_content", "workbook_revision_pointers",
    ]
    for item in manifest["workbooks"]:
        if item["population_role"] == "PROPOSED_43":
            structural = item["structural_and_semantic_capture"]
            first = structural.get("worksheets", [{}])[0] if structural.get("worksheets") else {}
            cohort_rows.append({
                "audit_id": item["audit_id"],
                "repository_relative_path": item["repository_relative_path"],
                "cohort_id": cohort_id_by_path[item["repository_relative_path"]],
                "disposition": item["disposition"],
                "schema_headers": " | ".join(entry["header_text"] for entry in first.get("schema", [])),
                "semantic_columns": " | ".join(str(entry["semantic_column"]) for entry in first.get("schema", [])),
                "worksheet_count": len(structural.get("workbook", {}).get("sheets", [])),
                "worksheet_names": csv_safe_json([sheet.get("name") for sheet in structural.get("workbook", {}).get("sheets", [])]),
                "worksheet_visibility": csv_safe_json([sheet.get("visibility_state") for sheet in structural.get("workbook", {}).get("sheets", [])]),
                "declared_dimension": first.get("declared_dimension"),
                "actual_extent": first.get("actual_populated_cell_extent"),
                "title_row": first.get("title_row"),
                "header_row": first.get("header_row"),
                "body_row_start": first.get("body_row_start"),
                "body_row_end": first.get("body_row_end"),
                "merged_ranges": csv_safe_json(first.get("merged_ranges")),
                "freeze_pane": csv_safe_json(first.get("freeze_pane")),
                "formula_count": first.get("formula_count"),
                "stored_formula_error_count": len(first.get("stored_formula_errors", [])),
                "object_inventory": csv_safe_json({key: value for key, value in item["package_risk_indicators"].items() if key in risk_columns and value}),
                "stored_widths": csv_safe_json(first.get("stored_column_widths")),
                "body_wrap_summary": csv_safe_json(first.get("body_wrap_summary")),
                "body_height_signature": csv_safe_json(first.get("body_height_signature")),
                "style_xf_count": len(structural.get("styles", {}).get("cell_xfs", [])),
                "zip_entry_count": next(pkg for pkg in package_inventory["workbooks"] if pkg["repository_relative_path"] == item["repository_relative_path"])["zip_entry_count"],
                "package_part_count": next(pkg for pkg in package_inventory["workbooks"] if pkg["repository_relative_path"] == item["repository_relative_path"])["package_part_count"],
                "zip_directory_entry_count": next(pkg for pkg in package_inventory["workbooks"] if pkg["repository_relative_path"] == item["repository_relative_path"])["directory_entry_count"],
                "additional_pilot_required": item["disposition"] == "CONDITIONAL — ADDITIONAL PILOT REQUIRED",
                "pilot_material_match": item["pilot_material_match"],
                "disposition_reasons": " | ".join(item["disposition_reasons"]),
            })
        risk = item["package_risk_indicators"]
        row = {
            "audit_id": item["audit_id"],
            "repository_relative_path": item["repository_relative_path"],
            "population_role": item["population_role"],
            "disposition": item["disposition"],
            "zip_readable": item["zip_readability"],
            "ooxml_structural_validity": item["ooxml_structural_validity"],
        }
        for key in risk_columns:
            value = risk.get(key)
            row[key] = csv_safe_json(value) if isinstance(value, (list, dict)) else value
        risk_rows.append(row)

    manifest_path = output / "WORKBOOK_MANIFEST.draft.json"
    package_path = output / "PACKAGE_INVENTORY.draft.json"
    snapshot_path = output / "SOURCE_PRESERVATION_BASELINE.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    package_path.write_text(json.dumps(package_inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    snapshot_path.write_text(json.dumps({"required_baseline": REQUIRED_BASELINE, "workbooks": snapshots}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    cohort_fieldnames = list(cohort_rows[0])
    with (output / "STRUCTURAL_COHORTS.draft.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=cohort_fieldnames)
        writer.writeheader()
        writer.writerows(cohort_rows)
    risk_fieldnames = list(risk_rows[0])
    with (output / "PACKAGE_RISK_MATRIX.draft.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=risk_fieldnames)
        writer.writeheader()
        writer.writerows(risk_rows)

    summary = {
        "workbooks": len(manifest["workbooks"]),
        "proposed": sum(1 for item in manifest["workbooks"] if item["population_role"] == "PROPOSED_43"),
        "excluded_references": sum(1 for item in manifest["workbooks"] if item["population_role"] == "EXCLUDED_REFERENCE"),
        "dispositions_all_45": dict(Counter(item["disposition"] for item in manifest["workbooks"])),
        "dispositions_proposed_43": dict(Counter(item["disposition"] for item in manifest["workbooks"] if item["population_role"] == "PROPOSED_43")),
        "cohort_count": len(cohort_definitions),
        "pilot_identity": manifest["pilot_source"],
        "formula_count": sum(sum(sheet.get("formula_count", 0) for sheet in item["structural_and_semantic_capture"].get("worksheets", [])) for item in manifest["workbooks"]),
        "stored_formula_error_count": sum(sum(len(sheet.get("stored_formula_errors", [])) for sheet in item["structural_and_semantic_capture"].get("worksheets", [])) for item in manifest["workbooks"]),
    }
    (output / "ANALYSIS_SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
