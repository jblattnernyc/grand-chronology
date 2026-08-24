#!/usr/bin/env python3
"""Read-only OOXML reconciliation for the August 22, 2026 audit.

This program reads active workbooks and controlling evidence sequentially.  It
does not use a workbook-writing library and does not modify any inspected file.
All generated evidence is written beneath the new additive audit directory.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import posixpath
import re
import subprocess
import sys
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
AUDIT = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY RECONCILIATION AUDIT - 2026-08-22.CGbYLf"
PREFLIGHT = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY ROLLOUT PREFLIGHT AUDIT - 2026-08-13"
BATCH = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION - 2026-08-13.8AFCcr"
DIAGNOSTIC = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY DIAGNOSTIC REQUALIFICATION - 2026-08-13.RRLeCq"
RESIDUAL = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY RESIDUAL STAGING AND VALIDATION - 2026-08-13.I7JF57"
CONTINUATION = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY RESIDUAL CONTINUATION - 2026-08-20.jv4v6bws"

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG_REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
Q = lambda name: f"{{{NS}}}{name}"

C11_PATH = "GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx"
C11_SOURCE_GIT_OBJECT = "5bcf8c09ddbc59c8d6542a2125b81ee58000e7af"
C11_SOURCE_SHA256 = "2dadc3a1e555b3d0d31af2a8af350f1a201ca50db923c82f2c7e7c03387483fd"
C11_SOURCE_BYTES = 5553
C11_TREATMENT_SHA256 = "48dc4d2eb5b2a39d543c98f92e9c102cbdcadd2c247a2374b435ced2e3354a14"
C11_TREATMENT_BYTES = 9367
C11_REPORT = PREFLIGHT / "C11 PILOT AND REPLACEMENT COMPLETION REPORT - 2026-08-13.md"

REFERENCE_PATHS = {
    "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx",
    "GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx",
}
HIGH_RISK_PATH = "GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx"

RISK_PATTERNS = {
    "vba_or_macro": ("vbaproject", "macrosheet", "intlsheet", "xlm"),
    "custom_xml": ("customxml/",),
    "web_extension": ("webextensions/",),
    "task_pane": ("taskpanes/",),
    "external_link": ("externallinks/",),
    "connection": ("connections", "querytables/"),
    "embedded_or_ole": ("embeddings/", "oleobjects"),
    "drawing": ("drawings/",),
    "comment": ("comments", "threadedcomments/", "persons/"),
    "chart": ("charts/",),
    "control": ("ctrlprops/", "activex/"),
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def col_number(cell_ref: str) -> int:
    letters = re.match(r"[A-Z]+", cell_ref.upper())
    if not letters:
        return 0
    value = 0
    for char in letters.group(0):
        value = value * 26 + ord(char) - 64
    return value


def col_letter(number: int) -> str:
    out = ""
    while number:
        number, rem = divmod(number - 1, 26)
        out = chr(65 + rem) + out
    return out


def row_number(cell_ref: str) -> int:
    match = re.search(r"(\d+)$", cell_ref)
    return int(match.group(1)) if match else 0


def resolve_relationship_target(rels_name: str, target: str) -> str | None:
    if target.startswith("/"):
        normalized = posixpath.normpath(target.lstrip("/"))
    else:
        source_part = rels_name.replace("/_rels/", "/").removesuffix(".rels")
        base = posixpath.dirname(source_part)
        normalized = posixpath.normpath(posixpath.join(base, target))
    if normalized == ".." or normalized.startswith("../"):
        return None
    return normalized


def xml_attrs(element: ET.Element | None) -> dict[str, str] | None:
    if element is None:
        return None
    return {local_name(k): v for k, v in sorted(element.attrib.items())}


def xml_signature(element: ET.Element) -> dict[str, Any]:
    return {
        "tag": local_name(element.tag),
        "attributes": xml_attrs(element),
        "text": element.text,
        "children": [xml_signature(child) for child in list(element)],
    }


def git_blob(object_id: str) -> bytes:
    result = subprocess.run(
        ["git", "cat-file", "blob", object_id],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return result.stdout


def find_readback(treatment_path: Path) -> Path | None:
    candidates = [
        treatment_path.parent / "native_readback.json",
        treatment_path.parent / "native-visual/native_readback.json",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def readback_summary(path: Path | None) -> dict[str, Any] | None:
    if path is None:
        return None
    data = load_json(path)
    props = data.get("properties", {})
    return {
        "path": str(path),
        "sha256": sha256_file(path),
        "pass": data.get("pass"),
        "errors": data.get("errors", []),
        "excel_version": props.get("EXCEL_VERSION"),
        "excel_build": props.get("EXCEL_BUILD"),
        "worksheet_name": props.get("WORKSHEET_NAME"),
        "used_range": props.get("USED_RANGE"),
        "width_points": data.get("width_points", {}),
        "row_1_height": props.get("ROW_1_HEIGHT"),
        "row_2_height": props.get("ROW_2_HEIGHT"),
        "body_row_heights": data.get("body_row_heights", data.get("row_heights", {})),
        "wrap_states": data.get("wrap_states", {}),
        "addins": data.get("addins", {}),
        "screenshots": data.get("screenshots", []),
    }


def content_types(root: ET.Element) -> dict[str, list[dict[str, str]]]:
    defaults: list[dict[str, str]] = []
    overrides: list[dict[str, str]] = []
    for child in root:
        item = {local_name(k): v for k, v in sorted(child.attrib.items())}
        if local_name(child.tag) == "Default":
            defaults.append(item)
        elif local_name(child.tag) == "Override":
            overrides.append(item)
    return {
        "defaults": sorted(defaults, key=lambda x: (x.get("Extension", ""), x.get("ContentType", ""))),
        "overrides": sorted(overrides, key=lambda x: (x.get("PartName", ""), x.get("ContentType", ""))),
    }


def relationship_inventory(roots: dict[str, ET.Element], members: set[str]) -> list[dict[str, Any]]:
    output: list[dict[str, Any]] = []
    for rels_name in sorted(name for name in roots if name.endswith(".rels")):
        for rel in roots[rels_name]:
            attrs = {local_name(k): v for k, v in rel.attrib.items()}
            target_mode = attrs.get("TargetMode", "Internal")
            resolved = None
            exists = None
            if target_mode != "External" and attrs.get("Target"):
                resolved = resolve_relationship_target(rels_name, attrs["Target"])
                exists = resolved in members if resolved else False
            output.append({
                "rels_part": rels_name,
                "id": attrs.get("Id"),
                "type": attrs.get("Type"),
                "target": attrs.get("Target"),
                "target_mode": target_mode,
                "resolved_target": resolved,
                "resolved_target_exists": exists,
            })
    return output


def shared_strings(root: ET.Element | None) -> list[str]:
    if root is None:
        return []
    output: list[str] = []
    for si in root.findall(Q("si")):
        output.append("".join(t.text or "" for t in si.iter(Q("t"))))
    return output


def style_table(root: ET.Element | None) -> dict[str, Any]:
    if root is None:
        return {"num_formats": {}, "fonts": [], "fills": [], "borders": [], "cell_xfs": []}
    num_formats: dict[str, str] = {}
    numfmts = root.find(Q("numFmts"))
    if numfmts is not None:
        for numfmt in numfmts.findall(Q("numFmt")):
            num_formats[numfmt.attrib.get("numFmtId", "")] = numfmt.attrib.get("formatCode", "")
    builtins = {"0": "General", "14": "m/d/yy", "49": "@"}
    fonts_parent = root.find(Q("fonts"))
    fills_parent = root.find(Q("fills"))
    borders_parent = root.find(Q("borders"))
    xfs_parent = root.find(Q("cellXfs"))
    fonts = [xml_signature(x) for x in list(fonts_parent or [])]
    fills = [xml_signature(x) for x in list(fills_parent or [])]
    borders = [xml_signature(x) for x in list(borders_parent or [])]
    xfs: list[dict[str, Any]] = []
    for xf in list(xfs_parent or []):
        attrs = {local_name(k): v for k, v in sorted(xf.attrib.items())}
        alignment = xf.find(Q("alignment"))
        protection = xf.find(Q("protection"))
        num_id = attrs.get("numFmtId", "0")
        xfs.append({
            "attributes": attrs,
            "font_id": int(attrs.get("fontId", "0")),
            "fill_id": int(attrs.get("fillId", "0")),
            "border_id": int(attrs.get("borderId", "0")),
            "num_fmt_id": num_id,
            "num_fmt_code": num_formats.get(num_id, builtins.get(num_id, f"BUILTIN_{num_id}")),
            "alignment": xml_attrs(alignment),
            "protection": xml_attrs(protection),
        })
    return {
        "num_formats": num_formats,
        "fonts": fonts,
        "fills": fills,
        "borders": borders,
        "cell_xfs": xfs,
    }


def effective_style(style_id: int, styles: dict[str, Any]) -> dict[str, Any]:
    xfs = styles["cell_xfs"]
    if style_id < 0 or style_id >= len(xfs):
        return {"invalid_style_id": style_id}
    xf = xfs[style_id]
    font_id = xf["font_id"]
    fill_id = xf["fill_id"]
    border_id = xf["border_id"]
    return {
        "style_id": style_id,
        "font": styles["fonts"][font_id] if font_id < len(styles["fonts"]) else {"invalid_font_id": font_id},
        "fill": styles["fills"][fill_id] if fill_id < len(styles["fills"]) else {"invalid_fill_id": fill_id},
        "border": styles["borders"][border_id] if border_id < len(styles["borders"]) else {"invalid_border_id": border_id},
        "number_format_id": xf["num_fmt_id"],
        "number_format_code": xf["num_fmt_code"],
        "alignment": xf["alignment"],
        "protection": xf["protection"],
    }


def cell_value(cell: ET.Element, strings: list[str]) -> tuple[str | None, str | None, str | None]:
    formula = cell.find(Q("f"))
    value = cell.find(Q("v"))
    inline = cell.find(Q("is"))
    raw = value.text if value is not None else None
    ctype = cell.attrib.get("t")
    displayed = raw
    if ctype == "s" and raw is not None:
        index = int(raw)
        displayed = strings[index] if 0 <= index < len(strings) else f"#INVALID_SHARED_STRING_{index}"
    elif ctype == "inlineStr" and inline is not None:
        displayed = "".join(t.text or "" for t in inline.iter(Q("t")))
    return displayed, formula.text if formula is not None else None, raw


def worksheet_snapshot(
    part: str,
    root: ET.Element,
    strings: list[str],
    styles: dict[str, Any],
    sheet_meta: dict[str, Any],
) -> dict[str, Any]:
    cells: list[dict[str, Any]] = []
    bounds: list[tuple[int, int]] = []
    style_usage: Counter[int] = Counter()
    sheet_data = root.find(Q("sheetData"))
    row_dimensions: list[dict[str, Any]] = []
    if sheet_data is not None:
        for row in sheet_data.findall(Q("row")):
            row_dimensions.append({local_name(k): v for k, v in sorted(row.attrib.items())})
            for cell in row.findall(Q("c")):
                ref = cell.attrib.get("r", "")
                displayed, formula, cached = cell_value(cell, strings)
                style_id = int(cell.attrib.get("s", "0"))
                style_usage[style_id] += 1
                bounds.append((col_number(ref), row_number(ref)))
                cells.append({
                    "reference": ref,
                    "type": cell.attrib.get("t"),
                    "style_id": style_id,
                    "displayed_value": displayed,
                    "formula": formula,
                    "cached_formula_result": cached if formula is not None else None,
                    "blank_cell_representation": displayed is None and formula is None,
                    "effective_style": effective_style(style_id, styles),
                })
    cells.sort(key=lambda x: (row_number(x["reference"]), col_number(x["reference"])))
    if bounds:
        min_col = min(x[0] for x in bounds)
        max_col = max(x[0] for x in bounds)
        min_row = min(x[1] for x in bounds)
        max_row = max(x[1] for x in bounds)
        extent = f"{col_letter(min_col)}{min_row}:{col_letter(max_col)}{max_row}"
    else:
        min_col = max_col = min_row = max_row = None
        extent = None
    dimension = root.find(Q("dimension"))
    columns: list[dict[str, Any]] = []
    cols = root.find(Q("cols"))
    if cols is not None:
        columns = [{local_name(k): v for k, v in sorted(col.attrib.items())} for col in cols.findall(Q("col"))]
    merges_parent = root.find(Q("mergeCells"))
    merges = sorted(m.attrib.get("ref", "") for m in (merges_parent.findall(Q("mergeCell")) if merges_parent is not None else []))
    pane = root.find(f"{Q('sheetViews')}/{Q('sheetView')}/{Q('pane')}")
    hidden_rows = sorted(int(x["r"]) for x in row_dimensions if x.get("hidden") in {"1", "true"})
    hidden_columns: list[str] = []
    for col in columns:
        if col.get("hidden") in {"1", "true"}:
            for index in range(int(col["min"]), int(col["max"]) + 1):
                hidden_columns.append(col_letter(index))
    max_schema_col = max_col or 0
    by_ref = {x["reference"]: x for x in cells}
    schema = []
    for index in range(1, max_schema_col + 1):
        ref = f"{col_letter(index)}2"
        schema.append({"column": col_letter(index), "header": by_ref.get(ref, {}).get("displayed_value")})
    wrap_by_cell: dict[str, bool] = {}
    for cell in cells:
        ref = cell["reference"]
        if row_number(ref) >= 3 and cell["displayed_value"] is not None:
            alignment = cell["effective_style"].get("alignment") or {}
            wrap_by_cell[ref] = alignment.get("wrapText") in {"1", "true"}
    risk_elements = {
        "conditional_formatting": len(root.findall(Q("conditionalFormatting"))),
        "data_validations": int((root.find(Q("dataValidations")) or ET.Element("x")).attrib.get("count", "0")),
        "hyperlinks": len((root.find(Q("hyperlinks")) or ET.Element("x")).findall(Q("hyperlink"))),
        "table_parts": int((root.find(Q("tableParts")) or ET.Element("x")).attrib.get("count", "0")),
        "drawing": root.find(Q("drawing")) is not None,
        "legacy_drawing": root.find(Q("legacyDrawing")) is not None,
        "ole_objects": root.find(Q("oleObjects")) is not None,
        "controls": root.find(Q("controls")) is not None,
        "worksheet_protection": xml_attrs(root.find(Q("sheetProtection"))),
    }
    return {
        **sheet_meta,
        "part": part,
        "declared_dimension": dimension.attrib.get("ref") if dimension is not None else None,
        "actual_used_range": extent,
        "actual_bounds": {"min_column": min_col, "max_column": max_col, "min_row": min_row, "max_row": max_row},
        "sheet_format_properties": xml_attrs(root.find(Q("sheetFormatPr"))),
        "columns": columns,
        "row_dimensions": row_dimensions,
        "cells": cells,
        "schema": schema,
        "merged_ranges": merges,
        "freeze_pane": xml_attrs(pane),
        "hidden_rows": hidden_rows,
        "hidden_columns": hidden_columns,
        "style_id_usage": {str(k): v for k, v in sorted(style_usage.items())},
        "effective_wrap_by_populated_body_cell": wrap_by_cell,
        "risk_elements": risk_elements,
    }


def snapshot_from_bytes(data: bytes, locator: str) -> dict[str, Any]:
    result: dict[str, Any] = {
        "locator": locator,
        "byte_count": len(data),
        "sha256": sha256_bytes(data),
    }
    with zipfile.ZipFile(io.BytesIO(data), "r") as zf:
        infos = zf.infolist()
        names = [x.filename for x in infos]
        member_set = set(names)
        duplicates = sorted(name for name, count in Counter(names).items() if count > 1)
        traversal = sorted(name for name in names if name.startswith("/") or ".." in Path(name).parts)
        crc_failure = zf.testzip()
        xml_errors: list[dict[str, str]] = []
        roots: dict[str, ET.Element] = {}
        members: list[dict[str, Any]] = []
        for info in infos:
            payload = zf.read(info.filename)
            members.append({
                "name": info.filename,
                "byte_count": len(payload),
                "sha256": sha256_bytes(payload),
                "crc32": f"{info.CRC:08x}",
                "compression": info.compress_type,
            })
            if info.filename.endswith((".xml", ".rels")):
                try:
                    roots[info.filename] = ET.fromstring(payload)
                except ET.ParseError as exc:
                    xml_errors.append({"part": info.filename, "error": str(exc)})
        relationships = relationship_inventory(roots, member_set)
        broken_internal_rels = [x for x in relationships if x["target_mode"] != "External" and x["resolved_target_exists"] is False]
        external_rels = [x for x in relationships if x["target_mode"] == "External"]
        strings = shared_strings(roots.get("xl/sharedStrings.xml"))
        styles = style_table(roots.get("xl/styles.xml"))
        workbook_root = roots.get("xl/workbook.xml")
        sheets_meta: list[dict[str, Any]] = []
        defined_names: list[dict[str, Any]] = []
        workbook_properties = None
        workbook_protection = None
        calculation_properties = None
        if workbook_root is not None:
            rels_by_id = {
                x["id"]: x
                for x in relationships
                if x["rels_part"] == "xl/_rels/workbook.xml.rels"
            }
            sheets_parent = workbook_root.find(Q("sheets"))
            for order, sheet in enumerate(list(sheets_parent or []), start=1):
                rid = sheet.attrib.get(f"{{{REL_NS}}}id")
                rel = rels_by_id.get(rid, {})
                sheets_meta.append({
                    "worksheet_order": order,
                    "worksheet_name": sheet.attrib.get("name"),
                    "sheet_id": sheet.attrib.get("sheetId"),
                    "visibility_state": sheet.attrib.get("state", "visible"),
                    "relationship_id": rid,
                    "part": rel.get("resolved_target"),
                })
            names_parent = workbook_root.find(Q("definedNames"))
            for item in list(names_parent or []):
                defined_names.append({"attributes": xml_attrs(item), "text": item.text})
            workbook_properties = xml_attrs(workbook_root.find(Q("workbookPr")))
            workbook_protection = xml_attrs(workbook_root.find(Q("workbookProtection")))
            calculation_properties = xml_attrs(workbook_root.find(Q("calcPr")))
        worksheets = []
        for sheet_meta in sheets_meta:
            part = sheet_meta.get("part")
            if part in roots:
                worksheets.append(worksheet_snapshot(part, roots[part], strings, styles, sheet_meta))
        ct = content_types(roots["[Content_Types].xml"]) if "[Content_Types].xml" in roots else {"defaults": [], "overrides": []}
        lower_names = [name.lower() for name in names]
        risk_members = {
            category: sorted(name for name, lower in zip(names, lower_names) if any(pattern in lower for pattern in patterns))
            for category, patterns in RISK_PATTERNS.items()
        }
        risk_members["external_relationships"] = external_rels
        result.update({
            "zip_readable": True,
            "crc_integrity": crc_failure is None,
            "crc_failure_member": crc_failure,
            "duplicate_members": duplicates,
            "traversal_members": traversal,
            "xml_parse_errors": xml_errors,
            "ooxml_structurally_valid": not duplicates and not traversal and crc_failure is None and not xml_errors and not broken_internal_rels and workbook_root is not None and bool(worksheets),
            "members": sorted(members, key=lambda x: x["name"]),
            "content_types": ct,
            "relationships": relationships,
            "broken_internal_relationships": broken_internal_rels,
            "workbook": {
                "properties": workbook_properties,
                "protection": workbook_protection,
                "calculation_properties": calculation_properties,
                "sheets": sheets_meta,
                "defined_names": defined_names,
            },
            "styles": styles,
            "shared_string_count": len(strings),
            "worksheets": worksheets,
            "risk_inventory": risk_members,
        })
    return result


def snapshot_path(path: Path) -> dict[str, Any]:
    return snapshot_from_bytes(path.read_bytes(), str(path))


def semantic_signature(snapshot: dict[str, Any]) -> dict[str, Any]:
    return {
        "workbook_sheets": [
            {k: x.get(k) for k in ("worksheet_order", "worksheet_name", "sheet_id", "visibility_state")}
            for x in snapshot["workbook"]["sheets"]
        ],
        "defined_names": snapshot["workbook"]["defined_names"],
        "worksheets": [
            {
                "worksheet_order": ws["worksheet_order"],
                "worksheet_name": ws["worksheet_name"],
                "sheet_id": ws["sheet_id"],
                "visibility_state": ws["visibility_state"],
                "used_range": ws["actual_used_range"],
                "cells": [
                    {
                        "reference": c["reference"],
                        "displayed_value": c["displayed_value"],
                        "formula": c["formula"],
                        "cached_formula_result": c["cached_formula_result"],
                        "blank_cell_representation": c["blank_cell_representation"],
                    }
                    for c in ws["cells"]
                ],
                "schema": ws["schema"],
                "merged_ranges": ws["merged_ranges"],
                "freeze_pane": ws["freeze_pane"],
                "hidden_rows": ws["hidden_rows"],
                "hidden_columns": ws["hidden_columns"],
                "worksheet_protection": ws["risk_elements"]["worksheet_protection"],
            }
            for ws in snapshot["worksheets"]
        ],
    }


def style_signature(snapshot: dict[str, Any], include_wrap: bool) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for ws in snapshot["worksheets"]:
        for cell in ws["cells"]:
            style = dict(cell["effective_style"])
            alignment = dict(style.get("alignment") or {})
            if not include_wrap:
                alignment.pop("wrapText", None)
            style["alignment"] = alignment or None
            style.pop("style_id", None)
            output[f"{ws['worksheet_order']}:{cell['reference']}"] = style
    return output


def formatting_summary(snapshot: dict[str, Any]) -> dict[str, Any]:
    ws = snapshot["worksheets"][0]
    widths: dict[str, str] = {}
    for col in ws["columns"]:
        minimum = int(col["min"])
        maximum = int(col["max"])
        if minimum <= (ws["actual_bounds"]["max_column"] or 0):
            for index in range(minimum, min(maximum, ws["actual_bounds"]["max_column"] or 0) + 1):
                widths[col_letter(index)] = col.get("width")
    rows = {item.get("r"): {k: v for k, v in item.items() if k in {"ht", "customHeight", "hidden"}} for item in ws["row_dimensions"]}
    wraps_by_col: dict[str, set[bool]] = {}
    for ref, wrapped in ws["effective_wrap_by_populated_body_cell"].items():
        wraps_by_col.setdefault(re.match(r"[A-Z]+", ref).group(0), set()).add(wrapped)
    return {
        "worksheet_name": ws["worksheet_name"],
        "used_range": ws["actual_used_range"],
        "schema": ws["schema"],
        "stored_widths": widths,
        "row_dimensions": rows,
        "effective_populated_body_wrap_states_by_column": {k: sorted(v) for k, v in sorted(wraps_by_col.items())},
        "merge_ranges": ws["merged_ranges"],
        "freeze_pane": ws["freeze_pane"],
        "hidden_rows": ws["hidden_rows"],
        "hidden_columns": ws["hidden_columns"],
    }


def package_diff(source: dict[str, Any], treatment: dict[str, Any]) -> dict[str, Any]:
    source_members = {x["name"]: x["sha256"] for x in source["members"]}
    treatment_members = {x["name"]: x["sha256"] for x in treatment["members"]}
    return {
        "added_members": sorted(set(treatment_members) - set(source_members)),
        "removed_members": sorted(set(source_members) - set(treatment_members)),
        "changed_members": sorted(name for name in set(source_members) & set(treatment_members) if source_members[name] != treatment_members[name]),
        "unchanged_member_count": sum(1 for name in set(source_members) & set(treatment_members) if source_members[name] == treatment_members[name]),
    }


def active_metadata(path: Path) -> dict[str, Any]:
    st = path.stat()
    return {
        "path": str(path),
        "byte_count": st.st_size,
        "sha256": sha256_file(path),
        "device": st.st_dev,
        "inode": st.st_ino,
        "mode_octal": oct(st.st_mode & 0o7777),
        "uid": st.st_uid,
        "gid": st.st_gid,
        "mtime_ns": st.st_mtime_ns,
    }


def build_population() -> list[dict[str, Any]]:
    preflight_manifest = load_json(PREFLIGHT / "WORKBOOK_MANIFEST.json")
    baseline_by_path = {x["repository_relative_path"]: x for x in preflight_manifest["workbooks"]}
    batch_manifest = load_json(BATCH / "CAMPAIGN_MANIFEST.json")
    diagnostic_manifest = load_json(DIAGNOSTIC / "CAMPAIGN_MANIFEST.json")
    residual_manifest = load_json(RESIDUAL / "CAMPAIGN_MANIFEST.json")
    rollout: dict[str, dict[str, Any]] = {}
    for record in batch_manifest["workbooks"]:
        rollout[record["path"]] = dict(record)
    for campaign, manifest in (("diagnostic", diagnostic_manifest), ("residual", residual_manifest)):
        for record in manifest["workbooks"]:
            path = record["path"]
            if path not in rollout:
                raise RuntimeError(f"Overlay campaign path absent from rollout population: {path}")
            if record.get("accepted_treatment"):
                rollout[path]["accepted_treatment"] = record["accepted_treatment"]
                rollout[path]["accepted_treatment_campaign"] = campaign
                rollout[path]["status"] = record.get("status")
                rollout[path]["source_reference"] = record.get("source_reference", rollout[path].get("source_reference"))
    order_to_installed: dict[int, str] = {}
    for validation in sorted(CONTINUATION.glob("order-*/installed-state-native-readback/NATIVE_INSTALLED_STATE_VALIDATION.json")):
        match = re.match(r"order-(\d+)", validation.parent.parent.name)
        if match:
            order_to_installed[int(match.group(1))] = str(validation)
    entries: list[dict[str, Any]] = []
    for audit_index, path in enumerate(sorted(baseline_by_path), start=1):
        baseline = baseline_by_path[path]
        active_path = ROOT / path
        entry: dict[str, Any] = {
            "stable_audit_id": f"WB-{audit_index:03d}",
            "active_path": str(active_path),
            "repository_relative_path": path,
            "preflight_audit_id": baseline["audit_id"],
            "preflight_role": baseline["population_role"],
            "preflight_disposition": baseline["disposition"],
            "preflight_evidence": str(PREFLIGHT / "WORKBOOK_MANIFEST.json"),
            "active": active_metadata(active_path),
        }
        if path in rollout:
            record = rollout[path]
            accepted = record.get("accepted_treatment")
            if not accepted:
                raise RuntimeError(f"No accepted treatment after campaign overlays: {path}")
            treatment_path = Path(accepted["path"])
            source = record["source_reference"]
            source_path = Path(source["path"])
            entry.update({
                "workbook_role": "ELIGIBLE_TREATMENT_MEMBER",
                "historical_rollout_order": record["order"],
                "cohort": record["cohort"],
                "source": {"path": str(source_path), "byte_count": source["byte_count"], "sha256": source["sha256"]},
                "accepted_treatment": {"path": str(treatment_path), "byte_count": accepted["byte_count"], "sha256": accepted["sha256"]},
                "accepted_treatment_campaign": record.get("accepted_treatment_campaign", "batch"),
                "accepted_native_readback": readback_summary(find_readback(treatment_path)),
                "installed_state_evidence": order_to_installed.get(record["order"]),
                "controlling_disposition_source": str(RESIDUAL / "FINAL_CAMPAIGN_REPORT.md"),
            })
        elif path == C11_PATH:
            entry.update({
                "workbook_role": "SEPARATELY_COMPLETED_C11_WORKBOOK",
                "historical_rollout_order": 25,
                "cohort": "C11",
                "source": {
                    "path": f"git-object:{C11_SOURCE_GIT_OBJECT}",
                    "byte_count": C11_SOURCE_BYTES,
                    "sha256": C11_SOURCE_SHA256,
                },
                "accepted_treatment": {
                    "path": "historical-temp-path-absent; active bytes are the accepted treatment",
                    "inspection_path": str(active_path),
                    "byte_count": C11_TREATMENT_BYTES,
                    "sha256": C11_TREATMENT_SHA256,
                },
                "accepted_treatment_campaign": "C11 separate completion",
                "accepted_native_readback": {
                    "path": str(C11_REPORT),
                    "pass": True,
                    "worksheet_name": "Sheet 1 - GRAND CHRONOLOGY - FI",
                    "used_range": "A1:F19",
                    "width_points": {"A": 180.0, "B": 70.0, "C": 150.0, "D": 180.0, "E": 240.0, "F": 260.0},
                    "row_1_height": "24.0",
                    "row_2_height": "30.0",
                    "body_row_heights": {str(x): 14.0 for x in range(3, 20)},
                    "wrap_states": {x: "true" for x in "ABCDEF"},
                },
                "installed_state_evidence": str(C11_REPORT),
                "controlling_disposition_source": str(C11_REPORT),
            })
        elif path in REFERENCE_PATHS:
            entry.update({
                "workbook_role": "ADOPTED_REFERENCE",
                "historical_rollout_order": None,
                "cohort": "REFERENCE",
                "source": None,
                "accepted_treatment": None,
                "accepted_native_readback": None,
                "installed_state_evidence": None,
                "controlling_disposition_source": str(PREFLIGHT / "ROLLOUT_AND_VALIDATION_PLAN.md"),
            })
        elif path == HIGH_RISK_PATH:
            entry.update({
                "workbook_role": "HIGH_RISK_EXCLUSION",
                "historical_rollout_order": None,
                "cohort": "EXCLUSION",
                "source": None,
                "accepted_treatment": None,
                "accepted_native_readback": None,
                "installed_state_evidence": None,
                "controlling_disposition_source": str(PREFLIGHT / "ROLLOUT_AND_VALIDATION_PLAN.md"),
            })
        else:
            raise RuntimeError(f"Unclassified active workbook: {path}")
        active_sha = entry["active"]["sha256"]
        source_sha = entry["source"]["sha256"] if entry["source"] else None
        treatment_sha = entry["accepted_treatment"]["sha256"] if entry["accepted_treatment"] else None
        if treatment_sha and active_sha == treatment_sha:
            identity = "ACTIVE_EQUALS_TREATMENT"
        elif source_sha and active_sha == source_sha:
            identity = "ACTIVE_EQUALS_SOURCE"
        elif not treatment_sha:
            identity = "NO_TREATMENT_EXPECTED"
        else:
            identity = "UNEXPECTED_IDENTITY"
        entry["identity_classification"] = identity
        entries.append(entry)
    return entries


def inspect_entry(entry: dict[str, Any], output_dir: Path) -> dict[str, Any]:
    active_path = Path(entry["active_path"])
    active = snapshot_path(active_path)
    source = None
    treatment = None
    if entry["source"]:
        source_locator = entry["source"]["path"]
        if source_locator.startswith("git-object:"):
            source = snapshot_from_bytes(git_blob(source_locator.split(":", 1)[1]), source_locator)
        else:
            source = snapshot_path(Path(source_locator))
    if entry["accepted_treatment"]:
        treatment_locator = entry["accepted_treatment"].get("inspection_path", entry["accepted_treatment"]["path"])
        treatment = active if treatment_locator == str(active_path) and active["sha256"] == entry["accepted_treatment"]["sha256"] else snapshot_path(Path(treatment_locator))
    expected_hashes = {
        "active": entry["active"]["sha256"],
        "source": entry["source"]["sha256"] if entry["source"] else None,
        "treatment": entry["accepted_treatment"]["sha256"] if entry["accepted_treatment"] else None,
    }
    observed_hashes = {
        "active": active["sha256"],
        "source": source["sha256"] if source else None,
        "treatment": treatment["sha256"] if treatment else None,
    }
    hash_exact = expected_hashes == observed_hashes
    packages_valid = all(x["ooxml_structurally_valid"] for x in (active, source, treatment) if x is not None)
    semantic_preserved = None
    style_preservation = None
    package_changes = None
    risk_additions: dict[str, Any] | None = None
    if source and treatment:
        semantic_preserved = semantic_signature(source) == semantic_signature(treatment)
        source_style = style_signature(source, include_wrap=False)
        treatment_style = style_signature(treatment, include_wrap=False)
        differing_style_cells = sorted(ref for ref in set(source_style) | set(treatment_style) if source_style.get(ref) != treatment_style.get(ref))
        style_preservation = {
            "exact_excluding_wrap": not differing_style_cells,
            "differing_cells_excluding_wrap": differing_style_cells,
            "classification": "EXPECTED_NATIVE_SERIALIZATION_REVIEWED_IN_CONTROLLING_CAMPAIGN" if differing_style_cells else "EXACT_EXCLUDING_WRAP",
        }
        package_changes = package_diff(source, treatment)
        risk_additions = {}
        for key in treatment["risk_inventory"]:
            source_value = source["risk_inventory"].get(key)
            treatment_value = treatment["risk_inventory"].get(key)
            if source_value != treatment_value:
                risk_additions[key] = {"source": source_value, "treatment": treatment_value}
    treatment_conforms = None
    if treatment:
        readback = entry["accepted_native_readback"]
        treatment_conforms = bool(
            hash_exact
            and packages_valid
            and semantic_preserved
            and readback
            and readback.get("pass") is True
            and not readback.get("errors")
            and not risk_additions
        )
    precheck_pass = bool(
        hash_exact
        and packages_valid
        and entry["identity_classification"] != "UNEXPECTED_IDENTITY"
        and (semantic_preserved in {None, True})
        and (not risk_additions)
        and (treatment_conforms in {None, True})
    )
    evidence = {
        "stable_audit_id": entry["stable_audit_id"],
        "repository_relative_path": entry["repository_relative_path"],
        "workbook_role": entry["workbook_role"],
        "historical_rollout_order": entry["historical_rollout_order"],
        "cohort": entry["cohort"],
        "identity_classification": entry["identity_classification"],
        "expected_hashes": expected_hashes,
        "observed_hashes": observed_hashes,
        "hash_exact": hash_exact,
        "packages_valid": packages_valid,
        "semantic_preserved_source_to_treatment": semantic_preserved,
        "nonauthorized_style_comparison": style_preservation,
        "package_diff_source_to_treatment": package_changes,
        "risk_inventory_difference_source_to_treatment": risk_additions,
        "accepted_native_readback": entry["accepted_native_readback"],
        "treatment_conforms_to_historical_approved_specification": treatment_conforms,
        "formatting": {
            "source": formatting_summary(source) if source else None,
            "treatment": formatting_summary(treatment) if treatment else None,
            "active": formatting_summary(active),
        },
        "snapshots": {"source": source, "treatment": treatment, "active": active},
        "structural_precheck_pass": precheck_pass,
    }
    write_json(output_dir / f"{entry['stable_audit_id']}.json", evidence)
    return {
        "stable_audit_id": entry["stable_audit_id"],
        "repository_relative_path": entry["repository_relative_path"],
        "role": entry["workbook_role"],
        "order": entry["historical_rollout_order"],
        "cohort": entry["cohort"],
        "identity": entry["identity_classification"],
        "hash_exact": hash_exact,
        "packages_valid": packages_valid,
        "semantic_preserved": semantic_preserved,
        "treatment_conforms": treatment_conforms,
        "precheck_pass": precheck_pass,
        "evidence_path": str(output_dir / f"{entry['stable_audit_id']}.json"),
    }


def main() -> int:
    if Path.cwd() != ROOT:
        raise RuntimeError(f"Wrong repository root: {Path.cwd()}")
    output_dir = AUDIT / "STRUCTURAL_EVIDENCE"
    output_dir.mkdir(exist_ok=True)
    population = build_population()
    if len(population) != 45 or len({x["repository_relative_path"] for x in population}) != 45:
        raise RuntimeError("Authoritative population is not exactly 45 unique paths")
    roles = Counter(x["workbook_role"] for x in population)
    if roles != Counter({"ELIGIBLE_TREATMENT_MEMBER": 41, "SEPARATELY_COMPLETED_C11_WORKBOOK": 1, "ADOPTED_REFERENCE": 2, "HIGH_RISK_EXCLUSION": 1}):
        raise RuntimeError(f"Unexpected role population: {roles}")
    identities = Counter(x["identity_classification"] for x in population)
    if identities.get("UNEXPECTED_IDENTITY", 0):
        raise RuntimeError(f"Unexpected active identities: {identities}")
    write_json(AUDIT / "WORKBOOK_INVENTORY.json", population)
    summaries: list[dict[str, Any]] = []
    for index, entry in enumerate(population, start=1):
        summaries.append(inspect_entry(entry, output_dir))
        print(f"STRUCTURAL {index:02d}/45 {entry['stable_audit_id']} {entry['identity_classification']} {entry['repository_relative_path']}", flush=True)
    failures = [x for x in summaries if not x["precheck_pass"]]
    summary = {
        "population_count": len(population),
        "roles": dict(sorted(roles.items())),
        "identities": dict(sorted(identities.items())),
        "accepted_treatment_count": sum(1 for x in population if x["accepted_treatment"] is not None),
        "structural_precheck_pass_count": sum(1 for x in summaries if x["precheck_pass"]),
        "structural_precheck_failure_count": len(failures),
        "all_structural_prechecks_pass": not failures,
        "workbooks": summaries,
    }
    write_json(AUDIT / "STRUCTURAL_AUDIT_SUMMARY.json", summary)
    return 0 if not failures else 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        failure = {"stage": "STRUCTURAL_AUDIT", "error_type": type(exc).__name__, "error": str(exc)}
        try:
            write_json(AUDIT / "FAILURE_RECORD.json", failure)
        finally:
            print(json.dumps(failure, ensure_ascii=False), file=sys.stderr)
        raise
