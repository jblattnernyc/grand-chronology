#!/usr/bin/env python3
"""Read-only structural and formatting analysis for the GPT-5.6 workbook inventory.

This script never saves or edits a source workbook. It combines openpyxl read-only
inspection with direct OOXML package inspection and writes one JSON evidence file
inside the authorized archival inventory directory.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import re
import sys
import zipfile
from collections import Counter
from datetime import datetime
from pathlib import Path, PurePosixPath
from typing import Any
from xml.etree import ElementTree as ET

import openpyxl
from openpyxl.cell.cell import MergedCell
from openpyxl.utils import get_column_letter, range_boundaries


PROJECT_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
SOURCE_ROOT = PROJECT_ROOT / "GC TEXT FILES/GC GPT-5.6"
OUTPUT_ROOT = (
    PROJECT_ROOT
    / "GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09"
)
METHODS_ROOT = OUTPUT_ROOT / "METHODS"
INITIAL_STATE_PATH = METHODS_ROOT / "INITIAL_STATE.json"
OUTPUT_PATH = METHODS_ROOT / "STRUCTURAL_INVENTORY.json"

PILOT_RELATIVE_PATHS = {
    "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx",
    (
        "GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/"
        "GC DRAFTS/GC DRAFTS.xlsx"
    ),
}

BASE_HEADERS = [
    "TOPIC",
    "DATE",
    "TIMESTAMP (ISO 8601)",
    "AUTO-GENERATED TITLE",
    "CONVERSATION ID",
    "FILE NAME",
]
NOTES_HEADERS = BASE_HEADERS + ["NOTES"]
PILOT_WIDTH_POINTS = {
    "TOPIC": 165.0,
    "DATE": 70.0,
    "TIMESTAMP (ISO 8601)": 150.0,
    "AUTO-GENERATED TITLE": 180.0,
    "CONVERSATION ID": 240.0,
    "FILE NAME": 260.0,
    "NOTES": 360.0,
}
VISIBLE_EXCEL_ERRORS = {
    "#NULL!",
    "#DIV/0!",
    "#VALUE!",
    "#REF!",
    "#NAME?",
    "#NUM!",
    "#N/A",
    "#GETTING_DATA",
    "#SPILL!",
    "#CALC!",
    "#FIELD!",
    "#BLOCKED!",
    "#UNKNOWN!",
    "#CONNECT!",
    "#BUSY!",
}

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_REL_DOC = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_REL_PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
NS_DRAW = "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
NS_CHART = "http://schemas.openxmlformats.org/drawingml/2006/chart"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def iso_local_timestamp(epoch_seconds: float) -> str:
    return datetime.fromtimestamp(epoch_seconds).astimezone().isoformat(timespec="seconds")


def jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, (datetime,)):
        return value.isoformat()
    if isinstance(value, (list, tuple, set)):
        return [jsonable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): jsonable(item) for key, item in value.items()}
    return str(value)


def normalize_header(value: Any) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value).strip()).upper()


def color_info(color: Any) -> dict[str, Any] | None:
    if color is None:
        return None
    result: dict[str, Any] = {}
    for key in ("type", "rgb", "indexed", "theme", "tint", "auto"):
        value = getattr(color, key, None)
        if value is not None:
            result[key] = jsonable(value)
    return result or None


def font_info(font: Any) -> dict[str, Any]:
    return {
        "name": font.name,
        "size_points": font.sz,
        "bold": bool(font.b),
        "italic": bool(font.i),
        "underline": font.u,
        "strike": bool(font.strike),
        "color": color_info(font.color),
        "vert_align": font.vertAlign,
    }


def fill_info(fill: Any) -> dict[str, Any]:
    return {
        "fill_type": fill.fill_type,
        "pattern_type": getattr(fill, "patternType", None),
        "foreground": color_info(fill.fgColor),
        "background": color_info(fill.bgColor),
    }


def side_info(side: Any) -> dict[str, Any]:
    if side is None:
        return {"style": None, "color": None}
    return {"style": side.style, "color": color_info(side.color)}


def border_info(border: Any) -> dict[str, Any]:
    return {
        "left": side_info(border.left),
        "right": side_info(border.right),
        "top": side_info(border.top),
        "bottom": side_info(border.bottom),
        "diagonal": side_info(border.diagonal),
        "vertical": side_info(border.vertical),
        "horizontal": side_info(border.horizontal),
        "diagonal_up": bool(border.diagonalUp),
        "diagonal_down": bool(border.diagonalDown),
    }


def alignment_info(alignment: Any) -> dict[str, Any]:
    return {
        "horizontal": alignment.horizontal,
        "vertical": alignment.vertical,
        "wrap_text": alignment.wrap_text,
        "shrink_to_fit": alignment.shrink_to_fit,
        "text_rotation": alignment.text_rotation,
        "indent": alignment.indent,
        "relative_indent": alignment.relativeIndent,
        "justify_last_line": alignment.justifyLastLine,
        "reading_order": alignment.readingOrder,
    }


def style_info(cell: Any) -> dict[str, Any]:
    return {
        "style_id": cell.style_id,
        "font": font_info(cell.font),
        "fill": fill_info(cell.fill),
        "border": border_info(cell.border),
        "alignment": alignment_info(cell.alignment),
        "number_format": cell.number_format,
        "protection": {
            "locked": cell.protection.locked,
            "hidden": cell.protection.hidden,
        },
    }


def canonical_style_key(style: dict[str, Any]) -> str:
    style_without_id = {key: value for key, value in style.items() if key != "style_id"}
    return json.dumps(style_without_id, sort_keys=True, separators=(",", ":"))


def summarize_styles(cells: list[Any]) -> dict[str, Any]:
    style_counter: Counter[str] = Counter()
    style_examples: dict[str, dict[str, Any]] = {}
    for cell in cells:
        if isinstance(cell, MergedCell):
            continue
        info = style_info(cell)
        key = canonical_style_key(info)
        style_counter[key] += 1
        style_examples.setdefault(key, info)
    ordered = []
    for key, count in sorted(style_counter.items(), key=lambda item: (-item[1], item[0])):
        ordered.append({"cell_count": count, **style_examples[key]})
    return {"distinct_effective_styles": len(ordered), "styles": ordered}


def clean_ooxml_target(base_part: str, target: str) -> str:
    if target.startswith("/"):
        return target.lstrip("/")
    base_dir = PurePosixPath(base_part).parent
    combined = base_dir / target
    parts: list[str] = []
    for part in combined.parts:
        if part == "..":
            if parts:
                parts.pop()
        elif part not in (".", ""):
            parts.append(part)
    return "/".join(parts)


def parse_workbook_ooxml(zf: zipfile.ZipFile) -> dict[str, Any]:
    workbook_root = ET.fromstring(zf.read("xl/workbook.xml"))
    rel_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    relationships = {
        rel.attrib["Id"]: clean_ooxml_target("xl/workbook.xml", rel.attrib["Target"])
        for rel in rel_root.findall(f"{{{NS_REL_PKG}}}Relationship")
    }
    sheets: list[dict[str, Any]] = []
    for order, sheet in enumerate(workbook_root.findall(f".//{{{NS_MAIN}}}sheet"), start=1):
        rel_id = sheet.attrib.get(f"{{{NS_REL_DOC}}}id")
        sheets.append(
            {
                "order": order,
                "name": sheet.attrib.get("name"),
                "sheet_id": sheet.attrib.get("sheetId"),
                "visibility": sheet.attrib.get("state", "visible"),
                "relationship_id": rel_id,
                "part": relationships.get(rel_id),
            }
        )

    defined_names = []
    for item in workbook_root.findall(f".//{{{NS_MAIN}}}definedName"):
        defined_names.append(
            {
                "name": item.attrib.get("name"),
                "local_sheet_id": item.attrib.get("localSheetId"),
                "hidden": item.attrib.get("hidden") == "1",
                "text": item.text,
            }
        )

    calc_pr = workbook_root.find(f"{{{NS_MAIN}}}calcPr")
    workbook_pr = workbook_root.find(f"{{{NS_MAIN}}}workbookPr")
    return {
        "sheets": sheets,
        "defined_names": defined_names,
        "calculation_properties": dict(calc_pr.attrib) if calc_pr is not None else {},
        "workbook_properties": dict(workbook_pr.attrib) if workbook_pr is not None else {},
    }


def parse_sheet_ooxml(zf: zipfile.ZipFile, part: str) -> dict[str, Any]:
    root = ET.fromstring(zf.read(part))
    dimension = root.find(f"{{{NS_MAIN}}}dimension")
    pane = root.find(f".//{{{NS_MAIN}}}pane")
    sheet_view = root.find(f".//{{{NS_MAIN}}}sheetView")
    sheet_format = root.find(f"{{{NS_MAIN}}}sheetFormatPr")
    auto_filter = root.find(f"{{{NS_MAIN}}}autoFilter")

    row_attributes: dict[str, dict[str, Any]] = {}
    cell_references: list[str] = []
    visible_error_cells: list[dict[str, Any]] = []
    formula_cells: list[str] = []
    for row in root.findall(f".//{{{NS_MAIN}}}sheetData/{{{NS_MAIN}}}row"):
        row_number = row.attrib.get("r")
        if row_number:
            row_attributes[row_number] = {
                "height_points": float(row.attrib["ht"]) if "ht" in row.attrib else None,
                "custom_height": row.attrib.get("customHeight") == "1",
                "hidden": row.attrib.get("hidden") == "1",
                "outline_level": int(row.attrib.get("outlineLevel", "0")),
                "collapsed": row.attrib.get("collapsed") == "1",
                "spans": row.attrib.get("spans"),
            }
        for cell in row.findall(f"{{{NS_MAIN}}}c"):
            reference = cell.attrib.get("r")
            if reference:
                cell_references.append(reference)
            if cell.find(f"{{{NS_MAIN}}}f") is not None and reference:
                formula_cells.append(reference)
            if cell.attrib.get("t") == "e":
                value = cell.findtext(f"{{{NS_MAIN}}}v")
                visible_error_cells.append({"cell": reference, "error": value})

    col_attributes = []
    for col in root.findall(f".//{{{NS_MAIN}}}cols/{{{NS_MAIN}}}col"):
        col_attributes.append(
            {
                "min": int(col.attrib["min"]),
                "max": int(col.attrib["max"]),
                "width_excel_units": float(col.attrib["width"]) if "width" in col.attrib else None,
                "custom_width": col.attrib.get("customWidth") == "1",
                "hidden": col.attrib.get("hidden") == "1",
                "outline_level": int(col.attrib.get("outlineLevel", "0")),
                "collapsed": col.attrib.get("collapsed") == "1",
                "style": col.attrib.get("style"),
            }
        )

    merged_ranges = [
        item.attrib["ref"] for item in root.findall(f".//{{{NS_MAIN}}}mergeCell")
    ]

    relationship_part = str(PurePosixPath(part).parent / "_rels" / (PurePosixPath(part).name + ".rels"))
    relationships = []
    if relationship_part in zf.namelist():
        rel_root = ET.fromstring(zf.read(relationship_part))
        for rel in rel_root.findall(f"{{{NS_REL_PKG}}}Relationship"):
            relationships.append(
                {
                    "id": rel.attrib.get("Id"),
                    "type": rel.attrib.get("Type"),
                    "target": clean_ooxml_target(part, rel.attrib.get("Target", "")),
                    "target_mode": rel.attrib.get("TargetMode"),
                }
            )

    content_outside_dimension = []
    if dimension is not None and dimension.attrib.get("ref") and cell_references:
        try:
            min_col, min_row, max_col, max_row = range_boundaries(dimension.attrib["ref"])
            for reference in cell_references:
                col_letters, row_digits = re.match(r"([A-Z]+)([0-9]+)", reference).groups()
                col_number = openpyxl.utils.column_index_from_string(col_letters)
                row_number = int(row_digits)
                if not (min_col <= col_number <= max_col and min_row <= row_number <= max_row):
                    content_outside_dimension.append(reference)
        except Exception:
            content_outside_dimension = ["DIMENSION_PARSE_ERROR"]

    return {
        "dimension_ref": dimension.attrib.get("ref") if dimension is not None else None,
        "sheet_view": dict(sheet_view.attrib) if sheet_view is not None else {},
        "show_grid_lines": (
            sheet_view.attrib.get("showGridLines", "1") != "0" if sheet_view is not None else True
        ),
        "sheet_format": dict(sheet_format.attrib) if sheet_format is not None else {},
        "pane": dict(pane.attrib) if pane is not None else None,
        "auto_filter_ref": auto_filter.attrib.get("ref") if auto_filter is not None else None,
        "rows": row_attributes,
        "columns": col_attributes,
        "merged_ranges": merged_ranges,
        "formula_cells": formula_cells,
        "visible_error_cells": visible_error_cells,
        "cell_reference_count": len(cell_references),
        "content_outside_dimension": content_outside_dimension,
        "relationships": relationships,
    }


def parse_drawing_parts(zf: zipfile.ZipFile) -> list[dict[str, Any]]:
    results = []
    for part in sorted(
        name
        for name in zf.namelist()
        if re.fullmatch(r"xl/drawings/drawing[0-9]+\.xml", name)
    ):
        root = ET.fromstring(zf.read(part))
        results.append(
            {
                "part": part,
                "two_cell_anchors": len(root.findall(f"{{{NS_DRAW}}}twoCellAnchor")),
                "one_cell_anchors": len(root.findall(f"{{{NS_DRAW}}}oneCellAnchor")),
                "absolute_anchors": len(root.findall(f"{{{NS_DRAW}}}absoluteAnchor")),
                "pictures": len(root.findall(f".//{{{NS_DRAW}}}pic")),
                "shapes": len(root.findall(f".//{{{NS_DRAW}}}sp")),
                "graphic_frames": len(root.findall(f".//{{{NS_DRAW}}}graphicFrame")),
                "chart_references": len(root.findall(f".//{{{NS_CHART}}}chart")),
            }
        )
    return results


def region_cells(ws: Any, min_row: int, max_row: int, min_col: int, max_col: int) -> list[Any]:
    cells = []
    for row in ws.iter_rows(
        min_row=min_row, max_row=max_row, min_col=min_col, max_col=max_col
    ):
        cells.extend(row)
    return cells


def chart_title(chart: Any) -> str | None:
    try:
        if chart.title and chart.title.tx and chart.title.tx.rich:
            paragraphs = chart.title.tx.rich.p
            runs = []
            for paragraph in paragraphs:
                if paragraph.r:
                    runs.extend(run.t for run in paragraph.r if run.t)
                if paragraph.endParaRPr and getattr(paragraph, "t", None):
                    runs.append(paragraph.t)
            if runs:
                return "".join(runs)
    except Exception:
        pass
    return None


def analyze_sheet(
    ws: Any,
    ws_values: Any,
    ooxml_sheet: dict[str, Any],
    visibility: str,
    order: int,
) -> dict[str, Any]:
    used_range = ws.calculate_dimension()
    min_col, min_row, max_col, max_row = range_boundaries(used_range)
    max_col = max(max_col, 1)
    max_row = max(max_row, 1)

    header_row = 2 if max_row >= 2 else 1
    raw_headers = [ws.cell(header_row, col).value for col in range(1, max_col + 1)]
    headers = [normalize_header(value) for value in raw_headers]
    while headers and headers[-1] == "":
        headers.pop()
        raw_headers.pop()
    schema_signature = " | ".join(headers)
    notes_present = "NOTES" in headers

    populated_cells = []
    reserved_cells = []
    for row in ws.iter_rows(min_row=min_row, max_row=max_row, min_col=min_col, max_col=max_col):
        for cell in row:
            if isinstance(cell, MergedCell):
                continue
            reserved_cells.append(cell)
            if cell.value is not None:
                populated_cells.append(cell)

    column_details = []
    for col_index in range(1, max_col + 1):
        letter = get_column_letter(col_index)
        dimension = ws.column_dimensions.get(letter)
        if dimension is not None and dimension.width is not None:
            width_units = float(dimension.width)
            explicit_width = True
        elif ws.sheet_format.defaultColWidth is not None:
            width_units = float(ws.sheet_format.defaultColWidth)
            explicit_width = False
        else:
            width_units = 13.0
            explicit_width = False
        width_points = round(width_units * 6.0, 3)
        header = headers[col_index - 1] if col_index <= len(headers) else ""
        target = PILOT_WIDTH_POINTS.get(header)
        column_cells = [
            ws.cell(row_index, col_index) for row_index in range(min_row, max_row + 1)
        ]
        nonempty = [cell for cell in column_cells if cell.value is not None]
        wrap_counts = Counter(str(cell.alignment.wrap_text) for cell in column_cells)
        font_families = Counter(cell.font.name or "(unspecified)" for cell in nonempty)
        font_sizes = Counter(str(cell.font.sz) for cell in nonempty)
        bold_nonempty = sum(bool(cell.font.b) for cell in nonempty)
        column_details.append(
            {
                "column": letter,
                "header": header or None,
                "populated_or_reserved_field": bool(header) or any(cell.has_style for cell in column_cells),
                "explicit_width": explicit_width,
                "width_excel_units": width_units,
                "width_points_pilot_scale": width_points,
                "pilot_target_points": target,
                "pilot_deviation_points": round(width_points - target, 3) if target is not None else None,
                "pilot_width_match": abs(width_points - target) <= 0.25 if target is not None else None,
                "hidden": bool(dimension.hidden) if dimension is not None else False,
                "outline_level": dimension.outlineLevel if dimension is not None else 0,
                "collapsed": bool(dimension.collapsed) if dimension is not None else False,
                "nonempty_cell_count": len(nonempty),
                "wrap_text_counts_in_used_rows": dict(sorted(wrap_counts.items())),
                "font_families_nonempty": dict(sorted(font_families.items())),
                "font_sizes_nonempty": dict(sorted(font_sizes.items())),
                "bold_nonempty_count": bold_nonempty,
            }
        )

    row_details = []
    for row_index in range(min_row, max_row + 1):
        dimension = ws.row_dimensions.get(row_index)
        xml_row = ooxml_sheet.get("rows", {}).get(str(row_index), {})
        height = (
            float(dimension.height)
            if dimension is not None and dimension.height is not None
            else float(ws.sheet_format.defaultRowHeight or 15.0)
        )
        row_cells = [ws.cell(row_index, col) for col in range(min_col, max_col + 1)]
        nonempty = [cell for cell in row_cells if cell.value is not None]
        row_details.append(
            {
                "row": row_index,
                "role": "title" if row_index == 1 else "header" if row_index == 2 else "body",
                "height_points": height,
                "explicit_height": bool(dimension is not None and dimension.height is not None),
                "ooxml_custom_height": bool(xml_row.get("custom_height", False)),
                "autofit_compatible": not bool(xml_row.get("custom_height", False)),
                "hidden": bool(dimension.hidden) if dimension is not None else False,
                "outline_level": dimension.outlineLevel if dimension is not None else 0,
                "collapsed": bool(dimension.collapsed) if dimension is not None else False,
                "nonempty_cell_count": len(nonempty),
                "wrapped_nonempty_cell_count": sum(
                    cell.alignment.wrap_text is True for cell in nonempty
                ),
                "max_text_length": max((len(str(cell.value)) for cell in nonempty), default=0),
            }
        )

    body_rows = []
    for row_index in range(3, max_row + 1):
        values = [ws.cell(row_index, col).value for col in range(1, max_col + 1)]
        topic_nonempty = values[0] is not None and str(values[0]).strip() != ""
        other_nonempty = any(value is not None and str(value).strip() != "" for value in values[1:])
        body_rows.append(
            {
                "row": row_index,
                "topic_nonempty": topic_nonempty,
                "other_fields_nonempty": other_nonempty,
                "row_behavior": (
                    "COMPLETED_RECORD"
                    if topic_nonempty and other_nonempty
                    else "TOPIC_ONLY_PLACEHOLDER"
                    if topic_nonempty
                    else "ORPHAN_NON_TOPIC_DATA"
                    if other_nonempty
                    else "FULLY_BLANK_RESERVED_ROW"
                ),
            }
        )
    behavior_counts = Counter(item["row_behavior"] for item in body_rows)

    hidden_rows = [item["row"] for item in row_details if item["hidden"]]
    hidden_columns = [item["column"] for item in column_details if item["hidden"]]

    topic_nonempty_cells = [
        ws.cell(row_index, 1)
        for row_index in range(3, max_row + 1)
        if ws.cell(row_index, 1).value is not None
        and str(ws.cell(row_index, 1).value).strip() != ""
    ]
    topic_bold_count = sum(bool(cell.font.b) for cell in topic_nonempty_cells)

    formula_cells = []
    visible_errors = []
    for row in ws.iter_rows(min_row=min_row, max_row=max_row, min_col=min_col, max_col=max_col):
        for cell in row:
            if isinstance(cell, MergedCell):
                continue
            if cell.data_type == "f":
                formula_cells.append({"cell": cell.coordinate, "formula": cell.value})
                cached = ws_values[cell.coordinate].value
                if isinstance(cached, str) and cached in VISIBLE_EXCEL_ERRORS:
                    visible_errors.append({"cell": cell.coordinate, "error": cached, "source": "cached_formula_result"})
            if cell.data_type == "e" or (
                isinstance(cell.value, str) and cell.value in VISIBLE_EXCEL_ERRORS
            ):
                visible_errors.append({"cell": cell.coordinate, "error": cell.value, "source": "cell_value"})
    for item in ooxml_sheet.get("visible_error_cells", []):
        if item not in visible_errors:
            visible_errors.append({**item, "source": "ooxml_error_cell"})

    tables = []
    for table in ws.tables.values():
        tables.append(
            {
                "name": table.name,
                "display_name": table.displayName,
                "ref": table.ref,
                "style_name": table.tableStyleInfo.name if table.tableStyleInfo else None,
                "show_first_column": table.tableStyleInfo.showFirstColumn if table.tableStyleInfo else None,
                "show_last_column": table.tableStyleInfo.showLastColumn if table.tableStyleInfo else None,
                "show_row_stripes": table.tableStyleInfo.showRowStripes if table.tableStyleInfo else None,
                "show_column_stripes": table.tableStyleInfo.showColumnStripes if table.tableStyleInfo else None,
            }
        )
    charts = [
        {
            "type": type(chart).__name__,
            "title": chart_title(chart),
            "anchor": jsonable(getattr(chart, "anchor", None)),
        }
        for chart in ws._charts
    ]
    images = [
        {
            "type": type(image).__name__,
            "format": getattr(image, "format", None),
            "width_pixels": getattr(image, "width", None),
            "height_pixels": getattr(image, "height", None),
            "anchor": jsonable(getattr(image, "anchor", None)),
        }
        for image in ws._images
    ]
    pivots = []
    for pivot in getattr(ws, "_pivots", []):
        pivots.append(
            {
                "name": getattr(pivot, "name", None),
                "cache_id": getattr(pivot, "cacheId", None),
            }
        )

    title_cells = region_cells(ws, 1, min(1, max_row), 1, max_col)
    header_cells = region_cells(ws, min(2, max_row), min(2, max_row), 1, max_col)
    body_cells = region_cells(ws, 3, max_row, 1, max_col) if max_row >= 3 else []

    populated_wrap_false = [
        cell.coordinate
        for cell in populated_cells
        if cell.row >= 3 and cell.alignment.wrap_text is not True
    ]
    all_recognized_widths_match = all(
        item["pilot_width_match"] is True
        for item in column_details
        if item["header"] in PILOT_WIDTH_POINTS
    ) and len([item for item in column_details if item["header"] in PILOT_WIDTH_POINTS]) == len(headers)
    title_height_match = max_row >= 1 and abs(row_details[0]["height_points"] - 24.0) <= 0.1
    header_height_match = max_row >= 2 and abs(row_details[1]["height_points"] - 30.0) <= 0.1
    body_autofit_compatible = all(item["autofit_compatible"] for item in row_details if item["role"] == "body")
    topic_bold_complete = topic_bold_count == len(topic_nonempty_cells)
    wrap_complete = not populated_wrap_false

    readability_flags: list[dict[str, Any]] = []
    for item in column_details:
        if item["pilot_width_match"] is False:
            readability_flags.append(
                {
                    "type": "PILOT_WIDTH_DEVIATION",
                    "column": item["column"],
                    "header": item["header"],
                    "observed_points": item["width_points_pilot_scale"],
                    "pilot_points": item["pilot_target_points"],
                }
            )
    if not title_height_match:
        readability_flags.append(
            {"type": "TITLE_ROW_HEIGHT_DEVIATION", "observed_points": row_details[0]["height_points"], "pilot_points": 24.0}
        )
    if not header_height_match and max_row >= 2:
        readability_flags.append(
            {"type": "HEADER_ROW_HEIGHT_DEVIATION", "observed_points": row_details[1]["height_points"], "pilot_points": 30.0}
        )
    if populated_wrap_false:
        readability_flags.append(
            {"type": "POPULATED_BODY_CELLS_NOT_WRAPPED", "cells": populated_wrap_false}
        )
    if not topic_bold_complete:
        readability_flags.append(
            {
                "type": "NONBOLD_TOPIC_VALUES",
                "cells": [cell.coordinate for cell in topic_nonempty_cells if not cell.font.b],
            }
        )
    tall_rows = [item["row"] for item in row_details if item["role"] == "body" and item["height_points"] > 120]
    if tall_rows:
        readability_flags.append(
            {"type": "TALL_BODY_ROWS_FOR_VISUAL_REVIEW", "rows": tall_rows, "threshold_points": 120}
        )
    if ooxml_sheet.get("content_outside_dimension"):
        readability_flags.append(
            {"type": "CONTENT_OUTSIDE_DECLARED_USED_RANGE", "cells": ooxml_sheet["content_outside_dimension"]}
        )

    expected_schema = headers in (BASE_HEADERS, NOTES_HEADERS)
    structural_pilot_match = all(
        (
            expected_schema,
            all_recognized_widths_match,
            title_height_match,
            header_height_match,
            body_autofit_compatible,
            topic_bold_complete,
            wrap_complete,
        )
    )

    return {
        "name": ws.title,
        "order": order,
        "visibility": visibility,
        "used_range": used_range,
        "ooxml_declared_used_range": ooxml_sheet.get("dimension_ref"),
        "content_outside_declared_used_range": ooxml_sheet.get("content_outside_dimension", []),
        "populated_cell_count": len(populated_cells),
        "reserved_cell_count": len(reserved_cells),
        "header": {
            "row": header_row,
            "raw_values": jsonable(raw_headers),
            "normalized_values": headers,
            "schema_signature": schema_signature,
            "recognized_grand_chronology_schema": expected_schema,
            "notes_column_present": notes_present,
        },
        "merged_ranges": [str(item) for item in ws.merged_cells.ranges],
        "tables": tables,
        "charts": charts,
        "pivot_tables": pivots,
        "images": images,
        "drawing_relationships": [
            item for item in ooxml_sheet.get("relationships", []) if item.get("type", "").endswith("/drawing")
        ],
        "hidden_rows": hidden_rows,
        "hidden_columns": hidden_columns,
        "freeze_panes": str(ws.freeze_panes) if ws.freeze_panes else None,
        "show_grid_lines": ws.sheet_view.showGridLines,
        "auto_filter_ref": ws.auto_filter.ref,
        "column_widths": column_details,
        "row_heights": row_details,
        "wrap_text": {
            "populated_cells_true": sum(cell.alignment.wrap_text is True for cell in populated_cells),
            "populated_cells_false_or_unspecified": sum(cell.alignment.wrap_text is not True for cell in populated_cells),
            "body_populated_cells_without_wrap": populated_wrap_false,
        },
        "font_and_topic_boldness": {
            "topic_nonempty_count": len(topic_nonempty_cells),
            "topic_bold_count": topic_bold_count,
            "all_nonempty_topic_values_bold": topic_bold_complete,
            "font_families_populated": dict(sorted(Counter(cell.font.name or "(unspecified)" for cell in populated_cells).items())),
            "font_sizes_populated": dict(sorted(Counter(str(cell.font.sz) for cell in populated_cells).items())),
            "bold_populated_cell_count": sum(bool(cell.font.b) for cell in populated_cells),
        },
        "style_summaries": {
            "title_row": summarize_styles(title_cells),
            "header_row": summarize_styles(header_cells),
            "body_used_range": summarize_styles(body_cells),
            "all_used_range": summarize_styles(reserved_cells),
        },
        "number_formats_populated": dict(sorted(Counter(cell.number_format for cell in populated_cells).items())),
        "formulas": {
            "count": len(formula_cells),
            "cells": formula_cells,
            "visible_error_count": len(visible_errors),
            "visible_errors": visible_errors,
        },
        "placeholder_rows": {
            "body_row_count": len(body_rows),
            "behavior_counts": dict(sorted(behavior_counts.items())),
            "rows": body_rows,
        },
        "pilot_comparison": {
            "recognized_schema": expected_schema,
            "all_semantic_widths_match": all_recognized_widths_match,
            "title_row_height_24_points": title_height_match,
            "header_row_height_30_points": header_height_match,
            "body_rows_autofit_compatible": body_autofit_compatible,
            "populated_body_text_wrapped": wrap_complete,
            "all_nonempty_topic_values_bold": topic_bold_complete,
            "structural_formatting_match": structural_pilot_match,
        },
        "readability_heuristic_flags": readability_flags,
    }


def analyze_workbook(path: Path, initial_entry: dict[str, Any]) -> dict[str, Any]:
    relative_path = path.relative_to(PROJECT_ROOT).as_posix()
    stat_result = path.stat()
    actual_sha = sha256_file(path)
    base_result: dict[str, Any] = {
        "absolute_path": str(path),
        "repository_relative_path": relative_path,
        "source_relative_path": path.relative_to(SOURCE_ROOT).as_posix(),
        "filename": path.name,
        "sha256_initial": initial_entry.get("sha256"),
        "sha256_at_structural_inspection": actual_sha,
        "initial_checksum_match": actual_sha == initial_entry.get("sha256"),
        "file_size_bytes": stat_result.st_size,
        "modification_timestamp_local": iso_local_timestamp(stat_result.st_mtime),
        "is_regular_file": path.is_file() and not path.is_symlink(),
        "is_symbolic_link": path.is_symlink(),
        "pilot_reference_workbook": relative_path in PILOT_RELATIVE_PATHS,
        "readable": False,
        "damage_or_read_error": None,
    }
    try:
        if not zipfile.is_zipfile(path):
            raise ValueError("The file is not a readable ZIP-based OOXML package.")
        with zipfile.ZipFile(path, "r") as zf:
            bad_member = zf.testzip()
            if bad_member is not None:
                raise ValueError(f"OOXML ZIP integrity failure at member: {bad_member}")
            names = zf.namelist()
            package = parse_workbook_ooxml(zf)
            ooxml_sheets = {
                item["name"]: parse_sheet_ooxml(zf, item["part"])
                for item in package["sheets"]
                if item.get("part") in names
            }
            object_parts = {
                "worksheet_parts": len([name for name in names if re.fullmatch(r"xl/worksheets/sheet[0-9]+\.xml", name)]),
                "table_parts": len([name for name in names if re.fullmatch(r"xl/tables/table[0-9]+\.xml", name)]),
                "chart_parts": len([name for name in names if re.fullmatch(r"xl/charts/chart[0-9]+\.xml", name)]),
                "pivot_table_parts": len([name for name in names if name.startswith("xl/pivotTables/") and name.endswith(".xml")]),
                "pivot_cache_parts": len([name for name in names if name.startswith("xl/pivotCache/") and name.endswith(".xml")]),
                "drawing_parts": len([name for name in names if re.fullmatch(r"xl/drawings/drawing[0-9]+\.xml", name)]),
                "media_parts": len([name for name in names if name.startswith("xl/media/") and not name.endswith("/")]),
                "external_link_parts": len([name for name in names if name.startswith("xl/externalLinks/") and name.endswith(".xml")]),
                "comments_parts": len([name for name in names if re.fullmatch(r"xl/comments[0-9]+\.xml", name)]),
                "threaded_comments_parts": len([name for name in names if name.startswith("xl/threadedComments/") and name.endswith(".xml")]),
                "vml_drawing_parts": len([name for name in names if name.startswith("xl/drawings/") and name.endswith(".vml")]),
            }
            drawing_details = parse_drawing_parts(zf)

        workbook = openpyxl.load_workbook(path, read_only=False, data_only=False, keep_links=True)
        values_workbook = openpyxl.load_workbook(path, read_only=False, data_only=True, keep_links=True)
        worksheets = []
        for order, ws in enumerate(workbook.worksheets, start=1):
            ws_values = values_workbook[ws.title]
            sheet_meta = next(
                (item for item in package["sheets"] if item["name"] == ws.title),
                {"visibility": ws.sheet_state},
            )
            worksheets.append(
                analyze_sheet(
                    ws,
                    ws_values,
                    ooxml_sheets.get(ws.title, {}),
                    sheet_meta.get("visibility", ws.sheet_state),
                    order,
                )
            )

        defined_names = package["defined_names"]
        base_result.update(
            {
                "readable": True,
                "workbook_count": 1,
                "worksheet_count": len(worksheets),
                "worksheets": worksheets,
                "worksheet_names_in_order": [item["name"] for item in worksheets],
                "defined_names": defined_names,
                "defined_name_count": len(defined_names),
                "object_part_counts": object_parts,
                "drawing_parts": drawing_details,
                "workbook_properties": {
                    "creator": workbook.properties.creator,
                    "last_modified_by": workbook.properties.lastModifiedBy,
                    "created": jsonable(workbook.properties.created),
                    "modified": jsonable(workbook.properties.modified),
                    "title": workbook.properties.title,
                    "subject": workbook.properties.subject,
                    "category": workbook.properties.category,
                    "description": workbook.properties.description,
                    "keywords": workbook.properties.keywords,
                    "calculation": jsonable(getattr(workbook, "calculation", None)),
                    "ooxml_calculation_properties": package["calculation_properties"],
                    "ooxml_workbook_properties": package["workbook_properties"],
                },
            }
        )
        workbook.close()
        values_workbook.close()

        all_sheets_expected_schema = all(
            sheet["header"]["recognized_grand_chronology_schema"] for sheet in worksheets
        )
        formula_errors = sum(sheet["formulas"]["visible_error_count"] for sheet in worksheets)
        unexpected_structure = (
            len(worksheets) != 1
            or any(sheet["visibility"] != "visible" for sheet in worksheets)
            or any(sheet["used_range"] == "A1:A1" and sheet["populated_cell_count"] == 0 for sheet in worksheets)
            or any(sheet["content_outside_declared_used_range"] for sheet in worksheets)
        )
        pilot_format_match = all(
            sheet["pilot_comparison"]["structural_formatting_match"] for sheet in worksheets
        )
        if not all_sheets_expected_schema:
            provisional = "SCHEMA_EXCEPTION"
        elif formula_errors or unexpected_structure:
            provisional = "MANUAL_REVIEW_REQUIRED"
        elif relative_path in PILOT_RELATIVE_PATHS and pilot_format_match:
            provisional = "PILOT_CONFORMING"
        elif pilot_format_match:
            provisional = "SUBSTANTIALLY_CONFORMING"
        else:
            provisional = "FORMATTING_UPDATE_RECOMMENDED"
        base_result["provisional_classification_before_visual_review"] = provisional
        base_result["provisional_classification_basis"] = {
            "recognized_schema_all_worksheets": all_sheets_expected_schema,
            "visible_formula_error_count": formula_errors,
            "unexpected_structure": unexpected_structure,
            "pilot_structural_formatting_match_all_worksheets": pilot_format_match,
        }
    except Exception as exc:
        base_result.update(
            {
                "readable": False,
                "damage_or_read_error": f"{type(exc).__name__}: {exc}",
                "workbook_count": 1,
                "worksheet_count": None,
                "worksheets": [],
                "worksheet_names_in_order": [],
                "defined_names": [],
                "defined_name_count": None,
                "object_part_counts": {},
                "drawing_parts": [],
                "provisional_classification_before_visual_review": "UNREADABLE_OR_DAMAGED",
                "provisional_classification_basis": {"read_error": str(exc)},
            }
        )
    return base_result


def enumerate_candidates() -> tuple[list[Path], list[dict[str, Any]]]:
    legitimate: list[Path] = []
    excluded: list[dict[str, Any]] = []
    for path in sorted(SOURCE_ROOT.rglob("*"), key=lambda item: item.as_posix().casefold()):
        if path.suffix.casefold() != ".xlsx":
            continue
        reason = None
        if path.name.startswith("~$"):
            reason = "temporary_excel_lock_file"
        elif path.is_symlink():
            reason = "symbolic_link_candidate"
        elif not path.is_file():
            reason = "not_a_regular_file"
        elif re.search(r"(?:^|[ _-])(temp|temporary|export|copy)(?:[ _.-]|$)", path.stem, re.IGNORECASE):
            reason = "temporary_or_export_name_candidate"
        if reason:
            excluded.append(
                {
                    "absolute_path": str(path),
                    "repository_relative_path": path.relative_to(PROJECT_ROOT).as_posix(),
                    "reason": reason,
                }
            )
        else:
            legitimate.append(path)
    return legitimate, excluded


def main() -> int:
    initial_state = json.loads(INITIAL_STATE_PATH.read_text(encoding="utf-8"))
    initial_by_path = {
        item["relative_path"]: item for item in initial_state["source_workbooks"]
    }
    workbooks, excluded = enumerate_candidates()
    results = []
    for path in workbooks:
        relative_path = path.relative_to(PROJECT_ROOT).as_posix()
        initial_entry = initial_by_path.get(relative_path)
        if initial_entry is None:
            initial_entry = {"sha256": None}
        results.append(analyze_workbook(path, initial_entry))

    schema_groups: Counter[str] = Counter()
    for workbook in results:
        for sheet in workbook.get("worksheets", []):
            schema_groups[sheet["header"]["schema_signature"]] += 1

    payload = {
        "method": {
            "script": str(Path(__file__)),
            "executed_at_local": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python_executable": sys.executable,
            "python_version": platform.python_version(),
            "openpyxl_version": openpyxl.__version__,
            "platform": platform.platform(),
            "read_only_guarantee": "No openpyxl save operation is present; OOXML packages are opened only for reading.",
            "width_conversion_note": (
                "The accepted pilot's stated semantic point widths equal the OOXML/Excel width value multiplied by six "
                "for all seven pilot columns; width_points_pilot_scale preserves that empirically exact pilot comparison."
            ),
        },
        "scope": {
            "project_root": str(PROJECT_ROOT),
            "source_root": str(SOURCE_ROOT),
            "output_root": str(OUTPUT_ROOT),
            "legitimate_workbook_count": len(workbooks),
            "excluded_candidate_count": len(excluded),
            "excluded_candidates": excluded,
        },
        "pilot_reference": {
            "commit": "5736e41a0981a5fa40c545a5844f7fb9faab72be",
            "workbooks": sorted(PILOT_RELATIVE_PATHS),
            "semantic_widths_points": PILOT_WIDTH_POINTS,
            "title_row_height_points": 24,
            "header_row_height_points": 30,
            "wrapped_text": True,
            "body_row_height_behavior": "AutoFit-compatible OOXML rows (no customHeight flag)",
            "nonempty_topic_values_bold": True,
        },
        "schema_groups_by_worksheet": dict(sorted(schema_groups.items())),
        "workbooks": results,
    }
    OUTPUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "output": str(OUTPUT_PATH),
        "workbook_count": len(results),
        "worksheet_count": sum(item.get("worksheet_count") or 0 for item in results),
        "all_initial_checksums_match": all(item.get("initial_checksum_match") for item in results),
        "classifications": dict(sorted(Counter(item["provisional_classification_before_visual_review"] for item in results).items())),
        "schema_groups": dict(sorted(schema_groups.items())),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
