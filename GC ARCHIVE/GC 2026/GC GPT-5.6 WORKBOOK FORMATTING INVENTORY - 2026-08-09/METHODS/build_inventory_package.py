#!/usr/bin/env python3
"""Build the permanent human- and machine-readable workbook inventory package."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
OUTPUT_ROOT = (
    PROJECT_ROOT
    / "GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09"
)
METHODS_ROOT = OUTPUT_ROOT / "METHODS"

DATE_LABEL = "2026-08-09"
INVENTORY_STEM = f"GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - {DATE_LABEL}"
REPORT_NAME = f"GC GPT-5.6 WORKBOOK FORMATTING INVENTORY REPORT - {DATE_LABEL}.md"
STANDARD_NAME = f"GC GPT-5.6 WORKBOOK FORMATTING STANDARD PROPOSAL - {DATE_LABEL}.md"
ROLLOUT_NAME = f"GC GPT-5.6 WORKBOOK FORMATTING ROLLOUT PLAN - {DATE_LABEL}.md"

STRUCTURAL_PATH = METHODS_ROOT / "STRUCTURAL_INVENTORY.json"
ARTIFACT_PATH = METHODS_ROOT / "ARTIFACT_TOOL_INSPECTION.json"
VISUAL_PATH = METHODS_ROOT / "VISUAL_REVIEW.json"
INITIAL_PATH = METHODS_ROOT / "INITIAL_STATE.json"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def json_compact(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def cell_style_roles(sheet: dict[str, Any]) -> dict[str, Any]:
    return {
        "title_row": sheet["style_summaries"]["title_row"],
        "header_row": sheet["style_summaries"]["header_row"],
        "body_used_range": sheet["style_summaries"]["body_used_range"],
    }


def markdown_list(paths: list[str]) -> str:
    if not paths:
        return "- None."
    return "\n".join(f"- `{path}`" for path in paths)


def main() -> int:
    structural = read_json(STRUCTURAL_PATH)
    artifact = read_json(ARTIFACT_PATH)
    visual = read_json(VISUAL_PATH)
    initial = read_json(INITIAL_PATH)

    artifact_by_path = {item["source_relative_path"]: item for item in artifact["workbooks"]}
    visual_by_path = {item["source_relative_path"]: item for item in visual["reviews"]}

    assert len(structural["workbooks"]) == 9
    assert len(artifact["workbooks"]) == 9
    assert len(visual["reviews"]) == 9
    assert artifact["imported_workbook_count"] == 9
    assert artifact["successful_preview_count"] == 9
    assert artifact["worksheet_error_count"] == 0

    workbooks: list[dict[str, Any]] = []
    for workbook in structural["workbooks"]:
        source_relative = workbook["source_relative_path"]
        artifact_item = artifact_by_path[source_relative]
        visual_item = visual_by_path[source_relative]
        final_item = dict(workbook)
        final_item["recommended_classification"] = visual_item["final_classification"]
        final_item["visual_review"] = visual_item
        final_item["artifact_tool_verification"] = {
            "imported": artifact_item["imported"],
            "import_error": artifact_item["import_error"],
            "formula_error_scan": artifact_item["formula_error_scan_ndjson"],
            "worksheets": [
                {
                    "name": sheet["name"],
                    "order": sheet["order"],
                    "used_range": sheet["used_range"],
                    "table_inspection_completed": sheet["table_inspection_ndjson"] is not None,
                    "computed_style_inspection_completed": sheet["computed_style_inspection_ndjson"] is not None,
                    "preview": sheet["preview"],
                    "error": sheet["error"],
                }
                for sheet in artifact_item["worksheets"]
            ],
            "raw_inspection_evidence": "METHODS/ARTIFACT_TOOL_INSPECTION.json",
        }
        workbooks.append(final_item)

    worksheet_count = sum(item["worksheet_count"] or 0 for item in workbooks)
    classification_counts = Counter(item["recommended_classification"] for item in workbooks)
    schema_workbooks: defaultdict[str, list[str]] = defaultdict(list)
    for workbook in workbooks:
        schemas = sorted({sheet["header"]["schema_signature"] for sheet in workbook["worksheets"]})
        for schema in schemas:
            schema_workbooks[schema].append(workbook["source_relative_path"])

    notes_present_count = sum(
        any(sheet["header"]["notes_column_present"] for sheet in item["worksheets"])
        for item in workbooks
    )
    formula_count = sum(
        sheet["formulas"]["count"] for item in workbooks for sheet in item["worksheets"]
    )
    formula_error_count = sum(
        sheet["formulas"]["visible_error_count"]
        for item in workbooks
        for sheet in item["worksheets"]
    )
    object_totals = {
        key: sum(item["object_part_counts"].get(key, 0) for item in workbooks)
        for key in (
            "table_parts",
            "chart_parts",
            "pivot_table_parts",
            "pivot_cache_parts",
            "drawing_parts",
            "media_parts",
            "external_link_parts",
            "comments_parts",
            "threaded_comments_parts",
            "vml_drawing_parts",
        )
    }
    defined_name_count = sum(item["defined_name_count"] or 0 for item in workbooks)
    merged_range_count = sum(
        len(sheet["merged_ranges"]) for item in workbooks for sheet in item["worksheets"]
    )
    hidden_row_count = sum(
        len(sheet["hidden_rows"]) for item in workbooks for sheet in item["worksheets"]
    )
    hidden_column_count = sum(
        len(sheet["hidden_columns"]) for item in workbooks for sheet in item["worksheets"]
    )
    freeze_pane_sheet_count = sum(
        bool(sheet["freeze_panes"]) for item in workbooks for sheet in item["worksheets"]
    )
    placeholder_counts: Counter[str] = Counter()
    for item in workbooks:
        for sheet in item["worksheets"]:
            placeholder_counts.update(sheet["placeholder_rows"]["behavior_counts"])

    topic_nonempty_count = sum(
        sheet["font_and_topic_boldness"]["topic_nonempty_count"]
        for item in workbooks
        for sheet in item["worksheets"]
    )
    topic_bold_count = sum(
        sheet["font_and_topic_boldness"]["topic_bold_count"]
        for item in workbooks
        for sheet in item["worksheets"]
    )

    summary = {
        "source_workbook_count": len(workbooks),
        "worksheet_count": worksheet_count,
        "classification_totals": dict(sorted(classification_counts.items())),
        "schema_group_count": len(schema_workbooks),
        "schema_groups": {
            schema: {"workbook_count": len(paths), "workbooks": sorted(paths)}
            for schema, paths in sorted(schema_workbooks.items())
        },
        "workbooks_with_notes_column": notes_present_count,
        "workbooks_without_notes_column": len(workbooks) - notes_present_count,
        "merged_range_count": merged_range_count,
        "defined_name_count": defined_name_count,
        "hidden_row_count": hidden_row_count,
        "hidden_column_count": hidden_column_count,
        "worksheets_with_freeze_panes": freeze_pane_sheet_count,
        "formula_count": formula_count,
        "visible_formula_error_count": formula_error_count,
        "object_part_totals": object_totals,
        "body_row_behavior_totals": dict(sorted(placeholder_counts.items())),
        "nonempty_topic_cell_count": topic_nonempty_count,
        "bold_nonempty_topic_cell_count": topic_bold_count,
        "artifact_tool_imported_workbook_count": artifact["imported_workbook_count"],
        "successful_preview_count": artifact["successful_preview_count"],
        "visually_reviewed_worksheet_count": visual["reviewed_worksheet_count"],
        "visual_reviews_with_clipping": sum(
            item["clipped_or_hidden_text_observed"] is True for item in visual["reviews"]
        ),
        "unexpected_blank_or_default_sheet_count": sum(
            item["unexpected_blank_or_default_sheet"] is True for item in visual["reviews"]
        ),
        "content_outside_visible_used_range_count": sum(
            item["content_outside_visible_used_range"] is True for item in visual["reviews"]
        ),
    }

    inventory = {
        "inventory_identity": {
            "title": INVENTORY_STEM,
            "inventory_date": DATE_LABEL,
            "status": "Permanent additive archival inventory; no workbook rollout performed",
            "project_root": str(PROJECT_ROOT),
            "source_root": structural["scope"]["source_root"],
            "output_root": str(OUTPUT_ROOT),
            "pilot_commit": structural["pilot_reference"]["commit"],
        },
        "scope_and_exclusions": {
            "included": "Every legitimate regular .xlsx workbook under the GPT-5.6 source root.",
            "excluded": [
                "Temporary Excel lock files matching ~$*.xlsx",
                "Symbolic-link .xlsx candidates",
                "Temporary or export-name candidates",
                "Files outside the GPT-5.6 source root",
            ],
            "excluded_candidates_found": structural["scope"]["excluded_candidates"],
        },
        "methodology": {
            "initial_state_evidence": "METHODS/INITIAL_STATE.json",
            "structural_ooxml_evidence": "METHODS/STRUCTURAL_INVENTORY.json",
            "artifact_tool_evidence": "METHODS/ARTIFACT_TOOL_INSPECTION.json",
            "visual_review_evidence": "METHODS/VISUAL_REVIEW.json",
            "structural_method": structural["method"],
            "artifact_tool_method": artifact["method"],
            "visual_method": visual["review_method"],
        },
        "pilot_standard": structural["pilot_reference"],
        "summary": summary,
        "workbooks": workbooks,
    }

    inventory_json_path = OUTPUT_ROOT / f"{INVENTORY_STEM}.json"
    inventory_json_path.write_text(
        json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    csv_fields = [
        "inventory_date",
        "recommended_classification",
        "absolute_path",
        "repository_relative_path",
        "source_relative_path",
        "filename",
        "sha256",
        "file_size_bytes",
        "modification_timestamp_local",
        "workbook_count",
        "worksheet_count",
        "worksheet_names_in_order",
        "worksheet_visibilities",
        "used_ranges",
        "header_schemas",
        "notes_column_present",
        "merged_ranges",
        "table_count",
        "chart_count",
        "pivot_table_count",
        "drawing_part_count",
        "image_count",
        "defined_name_count",
        "hidden_rows",
        "hidden_columns",
        "freeze_panes",
        "column_widths_points_pilot_scale",
        "row_heights_points",
        "wrap_text_summary",
        "font_summary",
        "topic_boldness_summary",
        "style_summary_including_fills_borders_alignments",
        "number_formats",
        "formula_count",
        "visible_formula_error_count",
        "placeholder_row_behavior",
        "visual_readability_findings",
        "pilot_comparison",
        "preview_paths",
        "artifact_tool_imported",
        "initial_checksum_match",
    ]
    inventory_csv_path = OUTPUT_ROOT / f"{INVENTORY_STEM}.csv"
    with inventory_csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=csv_fields)
        writer.writeheader()
        for item in workbooks:
            sheets = item["worksheets"]
            artifact_sheets = item["artifact_tool_verification"]["worksheets"]
            writer.writerow(
                {
                    "inventory_date": DATE_LABEL,
                    "recommended_classification": item["recommended_classification"],
                    "absolute_path": item["absolute_path"],
                    "repository_relative_path": item["repository_relative_path"],
                    "source_relative_path": item["source_relative_path"],
                    "filename": item["filename"],
                    "sha256": item["sha256_initial"],
                    "file_size_bytes": item["file_size_bytes"],
                    "modification_timestamp_local": item["modification_timestamp_local"],
                    "workbook_count": item["workbook_count"],
                    "worksheet_count": item["worksheet_count"],
                    "worksheet_names_in_order": json_compact(item["worksheet_names_in_order"]),
                    "worksheet_visibilities": json_compact([sheet["visibility"] for sheet in sheets]),
                    "used_ranges": json_compact([sheet["used_range"] for sheet in sheets]),
                    "header_schemas": json_compact([sheet["header"]["normalized_values"] for sheet in sheets]),
                    "notes_column_present": any(sheet["header"]["notes_column_present"] for sheet in sheets),
                    "merged_ranges": json_compact([sheet["merged_ranges"] for sheet in sheets]),
                    "table_count": sum(len(sheet["tables"]) for sheet in sheets),
                    "chart_count": sum(len(sheet["charts"]) for sheet in sheets),
                    "pivot_table_count": sum(len(sheet["pivot_tables"]) for sheet in sheets),
                    "drawing_part_count": item["object_part_counts"].get("drawing_parts", 0),
                    "image_count": sum(len(sheet["images"]) for sheet in sheets),
                    "defined_name_count": item["defined_name_count"],
                    "hidden_rows": json_compact({sheet["name"]: sheet["hidden_rows"] for sheet in sheets}),
                    "hidden_columns": json_compact({sheet["name"]: sheet["hidden_columns"] for sheet in sheets}),
                    "freeze_panes": json_compact({sheet["name"]: sheet["freeze_panes"] for sheet in sheets}),
                    "column_widths_points_pilot_scale": json_compact(
                        {
                            sheet["name"]: {
                                col["header"] or col["column"]: col["width_points_pilot_scale"]
                                for col in sheet["column_widths"]
                            }
                            for sheet in sheets
                        }
                    ),
                    "row_heights_points": json_compact(
                        {
                            sheet["name"]: {
                                str(row["row"]): row["height_points"] for row in sheet["row_heights"]
                            }
                            for sheet in sheets
                        }
                    ),
                    "wrap_text_summary": json_compact({sheet["name"]: sheet["wrap_text"] for sheet in sheets}),
                    "font_summary": json_compact(
                        {
                            sheet["name"]: {
                                "families": sheet["font_and_topic_boldness"]["font_families_populated"],
                                "sizes": sheet["font_and_topic_boldness"]["font_sizes_populated"],
                            }
                            for sheet in sheets
                        }
                    ),
                    "topic_boldness_summary": json_compact(
                        {
                            sheet["name"]: {
                                "nonempty": sheet["font_and_topic_boldness"]["topic_nonempty_count"],
                                "bold": sheet["font_and_topic_boldness"]["topic_bold_count"],
                                "all_bold": sheet["font_and_topic_boldness"]["all_nonempty_topic_values_bold"],
                            }
                            for sheet in sheets
                        }
                    ),
                    "style_summary_including_fills_borders_alignments": json_compact(
                        {sheet["name"]: cell_style_roles(sheet) for sheet in sheets}
                    ),
                    "number_formats": json_compact({sheet["name"]: sheet["number_formats_populated"] for sheet in sheets}),
                    "formula_count": sum(sheet["formulas"]["count"] for sheet in sheets),
                    "visible_formula_error_count": sum(sheet["formulas"]["visible_error_count"] for sheet in sheets),
                    "placeholder_row_behavior": json_compact(
                        {sheet["name"]: sheet["placeholder_rows"]["behavior_counts"] for sheet in sheets}
                    ),
                    "visual_readability_findings": json_compact(item["visual_review"]),
                    "pilot_comparison": json_compact({sheet["name"]: sheet["pilot_comparison"] for sheet in sheets}),
                    "preview_paths": json_compact(
                        [sheet["preview"]["inventory_relative_path"] for sheet in artifact_sheets]
                    ),
                    "artifact_tool_imported": item["artifact_tool_verification"]["imported"],
                    "initial_checksum_match": item["initial_checksum_match"],
                }
            )

    class_paths: defaultdict[str, list[str]] = defaultdict(list)
    for item in workbooks:
        class_paths[item["recommended_classification"]].append(item["repository_relative_path"])

    width_rows = []
    for item in workbooks:
        sheet = item["worksheets"][0]
        widths = {col["header"]: col["width_points_pilot_scale"] for col in sheet["column_widths"]}
        width_rows.append(
            "| `{}` | {} | {} | {} | {} | {} | {} | {} |".format(
                item["source_relative_path"],
                widths.get("TOPIC", "—"),
                widths.get("DATE", "—"),
                widths.get("TIMESTAMP (ISO 8601)", "—"),
                widths.get("AUTO-GENERATED TITLE", "—"),
                widths.get("CONVERSATION ID", "—"),
                widths.get("FILE NAME", "—"),
                widths.get("NOTES", "—"),
            )
        )

    report = f"""# GC GPT-5.6 Workbook Formatting Inventory Report — {DATE_LABEL}

## Executive conclusion

The GPT-5.6 tree contains **{len(workbooks)} legitimate Microsoft Excel workbooks and {worksheet_count} worksheets**. All nine files are readable OOXML packages, all nine imported successfully through the bundled spreadsheet runtime, and every worksheet received a complete used-range render and direct visual review. The accepted pilot workbooks—`GC COSMOLOGY.xlsx` and `GC DRAFTS.xlsx`—are **PILOT_CONFORMING**. Two additional workbooks are **SUBSTANTIALLY_CONFORMING**, and five are **FORMATTING_UPDATE_RECOMMENDED**. There are no schema exceptions, manual-review cases, or unreadable/damaged files.

No source workbook was modified during the inventory. At package-build time, every source checksum still matched the pre-inspection baseline; the final manifest records the post-work checksum reconciliation.

## Exact inventory counts

| Measure | Count |
|---|---:|
| Source workbooks | {len(workbooks)} |
| Worksheets | {worksheet_count} |
| Successful artifact-tool imports | {artifact['imported_workbook_count']} |
| Successful complete worksheet renders | {artifact['successful_preview_count']} |
| Directly reviewed worksheet renders | {visual['reviewed_worksheet_count']} |
| Six-column workbooks without Notes | {len(workbooks) - notes_present_count} |
| Seven-column workbooks with Notes | {notes_present_count} |
| Merged ranges | {merged_range_count} |
| Defined names | {defined_name_count} |
| Hidden rows | {hidden_row_count} |
| Hidden columns | {hidden_column_count} |
| Worksheets with freeze panes | {freeze_pane_sheet_count} |
| Formulas | {formula_count} |
| Visible formula errors | {formula_error_count} |
| Completed record rows | {placeholder_counts.get('COMPLETED_RECORD', 0)} |
| Topic-only placeholder rows | {placeholder_counts.get('TOPIC_ONLY_PLACEHOLDER', 0)} |
| Orphan non-Topic data rows | {placeholder_counts.get('ORPHAN_NON_TOPIC_DATA', 0)} |
| Fully blank reserved body rows | {placeholder_counts.get('FULLY_BLANK_RESERVED_ROW', 0)} |

## Classification totals

| Classification | Count |
|---|---:|
| `PILOT_CONFORMING` | {classification_counts.get('PILOT_CONFORMING', 0)} |
| `SUBSTANTIALLY_CONFORMING` | {classification_counts.get('SUBSTANTIALLY_CONFORMING', 0)} |
| `FORMATTING_UPDATE_RECOMMENDED` | {classification_counts.get('FORMATTING_UPDATE_RECOMMENDED', 0)} |
| `SCHEMA_EXCEPTION` | {classification_counts.get('SCHEMA_EXCEPTION', 0)} |
| `MANUAL_REVIEW_REQUIRED` | {classification_counts.get('MANUAL_REVIEW_REQUIRED', 0)} |
| `UNREADABLE_OR_DAMAGED` | {classification_counts.get('UNREADABLE_OR_DAMAGED', 0)} |

### Pilot-conforming workbooks

{markdown_list(sorted(class_paths['PILOT_CONFORMING']))}

### Substantially conforming workbooks

{markdown_list(sorted(class_paths['SUBSTANTIALLY_CONFORMING']))}

### Formatting updates recommended

{markdown_list(sorted(class_paths['FORMATTING_UPDATE_RECOMMENDED']))}

## Schema groups

Two legitimate schemas are present:

1. **Six columns, no Notes:** `TOPIC | DATE | TIMESTAMP (ISO 8601) | AUTO-GENERATED TITLE | CONVERSATION ID | FILE NAME` — **{len(schema_workbooks.get('TOPIC | DATE | TIMESTAMP (ISO 8601) | AUTO-GENERATED TITLE | CONVERSATION ID | FILE NAME', []))} workbooks**.
2. **Seven columns, with Notes:** `TOPIC | DATE | TIMESTAMP (ISO 8601) | AUTO-GENERATED TITLE | CONVERSATION ID | FILE NAME | NOTES` — **{len(schema_workbooks.get('TOPIC | DATE | TIMESTAMP (ISO 8601) | AUTO-GENERATED TITLE | CONVERSATION ID | FILE NAME | NOTES', []))} workbooks**.

The absence of `NOTES` in seven workbooks is intentional and is not a defect or schema exception.

## Observed formatting patterns

- Every workbook has one visible worksheet, a merged title band in row 1, a header row in row 2, hidden gridlines, and no freeze panes.
- Every title row is 24 points and every header row is 30 points.
- All populated body text is wrapped. Body-row heights are AutoFit-compatible in the OOXML records.
- The accepted pilot widths match the stated semantic point widths after the empirically exact pilot conversion from OOXML width units: width value × 6.
- All populated cells use Helvetica Neue-family fonts at 10 points, except for the 12-point title.
- The pilot files apply actual bold formatting to every nonempty Topic value. Across the corpus, {topic_bold_count} of {topic_nonempty_count} nonempty Topic cells use the actual bold flag. Nonpilot Topic cells generally use `Helvetica Neue Medium` without the bold flag.
- The established visual language is consistent: red headers, yellow Topic cells, blue interior borders, green perimeter emphasis, white metadata cells, and centered/left-aligned roles according to field type. Apart from enabling the wrap-text flag, the pilot did not alter fills, borders, other alignment properties, or number formats.
- There are no tables, charts, pivot tables, drawings, images, defined names, formulas, external links, or comments in the inventoried files.

## Semantic width inventory in points

The following values use the pilot-derived point scale that exactly reproduces all seven accepted pilot widths.

| Workbook | Topic | Date | Timestamp | Auto Title | Conversation ID | File Name | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(width_rows)}

## Visual findings

### Established facts

- No render showed clipped or hidden text, unreadable Topic labels, insufficient row height, unexpected blank/default sheets, or content outside the visible used range.
- `GC EXTRA CHATS.xlsx` is intentionally a title-and-header-only index, not an unexpected default blank sheet.
- In `GC DRAFTS.xlsx`, the 126-point rows are justified by long Notes entries and expose the complete text. They are not excessive.
- The Cosmology pilot uses a 28-point body row for `DARK ENERGY-DOMINATED ERA`; this is an appropriate wrapped AutoFit result.

### Interpretations

- AI, Quantum, and Technology allocate substantially more width to Topic than the pilot. Their content is readable, but the allocation creates horizontal sprawl and reduces uniformity.
- Fields and Math are presently readable because they contain Topic-only placeholders, but several metadata fields are materially narrower than the pilot and would provide less space after completed records are added.
- Music is visually sound with a completed record. Its modest width differences and medium-weight Topic values justify `SUBSTANTIALLY_CONFORMING` rather than an immediate readability-driven update.
- Extra Chats is visually sound in its current empty state. Its narrower Auto-Generated Title field is not presently operative.

## Risks and unresolved questions

1. A later formatting rollout will rewrite `.xlsx` ZIP packages even when the intended logical change is formatting-only. Semantic before-and-after comparison is therefore essential; raw workbook checksums are expected to change.
2. Reducing overwide Topic columns will cause some long labels to wrap and increase row height. This is intended under the pilot, but every changed workbook must be rerendered and visually reviewed.
3. The inventory does not establish whether all substantially conforming workbooks should be normalized immediately or retained until they gain completed records. That sequencing requires owner authorization.
4. Artifact-tool renders are complete spreadsheet-engine representations, not screenshots of the Microsoft Excel desktop interface. No render/import discrepancy was observed, but any rollout should include a final Excel-facing human review when practical.

## Evidence-backed conclusion

The corpus is structurally coherent and presently readable. The central issue is formatting uniformity, not damage, hidden content, schema inconsistency, or formula failure. A controlled rollout can therefore be limited to column widths, AutoFit body-row heights, wrapped text, and actual bold formatting for nonempty Topic values, while preserving every value, formula, schema, number format, fill, border, alignment, and workbook object.
"""
    (OUTPUT_ROOT / REPORT_NAME).write_text(report, encoding="utf-8")

    standard = f"""# GC GPT-5.6 Workbook Formatting Standard Proposal — {DATE_LABEL}

## Status

**PROPOSAL ONLY — NOT ADOPTED PROJECT POLICY**

This document derives a possible GPT-5.6 workbook-formatting standard from the accepted pilot in commit `5736e41a0981a5fa40c545a5844f7fb9faab72be` and the complete nine-workbook inventory. It does not amend `GC_GUIDELINES.md`, `USER_GUIDE.md`, `AGENTS.md`, or any other active methodology or documentation.

## Proposed scope

The proposal would govern presentation-only normalization of legitimate `.xlsx` indexes under `GC TEXT FILES/GC GPT-5.6`. It would not authorize any workbook edit by itself, and it would not apply retroactively to earlier model-generation trees without a separate decision.

## Proposed standard

### Schema preservation

1. Preserve the workbook's existing header schema and column order.
2. Recognize both current schemas as legitimate:
   - Six columns without `NOTES`.
   - Seven columns with `NOTES`.
3. Never add, remove, or infer a `NOTES` column during a formatting-only operation.
4. Preserve Topic-only placeholder rows permitted for the current GPT-5.6 generation, and never create a placeholder with an empty Topic field.

### Semantic column widths

| Field | Proposed width (points) | Pilot OOXML/Excel width value |
|---|---:|---:|
| TOPIC | 165 | 27.5 |
| DATE | 70 | 11.6640625 |
| TIMESTAMP (ISO 8601) | 150 | 25 |
| AUTO-GENERATED TITLE | 180 | 30 |
| CONVERSATION ID | 240 | 40 |
| FILE NAME | 260 | 43.33203125 |
| NOTES, when present | 360 | 60 |

The OOXML values shown above reproduce the accepted pilot within its native rounding behavior. Implementations should use the spreadsheet application's documented sizing interface and verify the resulting rendered widths rather than assuming that every library uses identical physical units.

### Row heights and wrapping

1. Preserve the title-row height at 24 points.
2. Preserve the header-row height at 30 points.
3. Enable wrapped text for the populated and intentionally reserved index range.
4. AutoFit every body row after width normalization.
5. Do not impose a fixed body height. Long Topic and Notes content may legitimately require taller rows.
6. Cap or manually review only genuinely excessive AutoFit results after visual rendering; the inventory demonstrates that 126-point Notes rows can be appropriate.

### Typography

1. Preserve the workbook's established Helvetica Neue-family typography, font sizes, title treatment, and header treatment.
2. Apply actual bold formatting to every nonempty Topic value.
3. Do not bold blank Topic cells merely to expand the formatted range.

### Preserve all non-target properties

A formatting-only operation should make no change to:

- Cell values or formulas.
- Header text, schema, or column order.
- Date and other number formats.
- Fills, borders, font colors, alignment properties other than the authorized wrap-text flag, or protection settings.
- Merged ranges.
- Tables, charts, pivot tables, drawings, images, comments, defined names, or external links.
- Worksheet names, order, visibility, gridline settings, freeze panes, print settings, or workbook properties.

### Proposed verification contract

For each authorized workbook:

1. Record the source checksum and file metadata before inspection or editing.
2. Render the complete used range before editing.
3. Make only the authorized formatting changes on a staged copy.
4. Compare values, formulas, schemas, number formats, fills, borders, all alignment properties other than the authorized wrap-text flag, merged ranges, and workbook objects semantically before replacement.
5. Render every worksheet after editing and review all text for clipping, awkward wrapping, and excessive height.
6. Replace the active workbook only after the staged copy passes and the exact source path has been reconfirmed.
7. Record the post-save checksum, semantic comparison, and visual result.

## Rationale

The pilot standard is readable across both schema variants. It reduces the horizontal sprawl seen in AI, Quantum, and Technology while reserving more space for completed metadata than the narrower fields in Fields and Math. AutoFit preserves long Topic and Notes text without requiring fixed-height compromises.

## Questions requiring an adoption decision

1. Should `SUBSTANTIALLY_CONFORMING` workbooks be normalized immediately or only when they receive completed records?
2. Should a numeric tolerance be formally adopted for application-specific width rounding?
3. Should a future separate policy consider freeze panes for long indexes, or should the current no-freeze state remain controlling?
4. Should Microsoft Excel desktop rendering become a mandatory final human review step for a rollout, in addition to artifact-tool rendering?
"""
    (OUTPUT_ROOT / STANDARD_NAME).write_text(standard, encoding="utf-8")

    pilot_paths = sorted(class_paths["PILOT_CONFORMING"])
    substantial_paths = sorted(class_paths["SUBSTANTIALLY_CONFORMING"])
    update_paths = sorted(class_paths["FORMATTING_UPDATE_RECOMMENDED"])
    rollout = f"""# GC GPT-5.6 Workbook Formatting Rollout Plan — {DATE_LABEL}

## Status and boundary

**PLANNING RECORD ONLY — NO ROLLOUT HAS BEEN AUTHORIZED OR PERFORMED**

This plan is phased, reversible, and limited to a possible later formatting-only operation. It does not authorize workbook editing, documentation adoption, committing, or pushing.

## Inventory-based cohorts

### Cohort 0 — Pilot-conforming; no formatting work proposed

{markdown_list(pilot_paths)}

These workbooks already implement the accepted pilot. A later rollout should use them as read-only references and should not resave them.

### Cohort 1 — Substantially conforming; optional low-priority normalization

{markdown_list(substantial_paths)}

- `GC EXTRA CHATS.xlsx` has no body rows. Its differences are presently nonoperative; normalization may be deferred until the first completed record.
- `GC MUSIC.xlsx` is readable with a completed record. A later normalization would principally align widths and convert medium-weight Topic values to the pilot's actual bold flag.

### Cohort 2 — Straightforward formatting-update candidates

{markdown_list([path for path in update_paths if path in {'GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx', 'GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx'}])}

Fields and Math are placeholder-only indexes with no current clipping. They are low-content candidates for a controlled width-and-bold pass, followed by full rendering.

### Cohort 3 — Width-rebalancing candidates requiring focused visual review

{markdown_list([path for path in update_paths if path not in {'GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx', 'GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx'}])}

AI, Quantum, and Technology have substantially overwide Topic columns. The pilot width will wrap some long labels and increase their row heights. That behavior is expected, but every affected row requires focused post-change review.

### Schema exceptions

- None identified.

### Manual-review-required or damaged files

- None identified.

## Phased implementation plan

### Phase 0 — Separate authorization and exact target lock

1. Obtain written owner authorization naming the exact cohort and workbook paths.
2. Reconfirm repository identity, branch, clean status, and absence of exact or case-only path ambiguity.
3. Record fresh whole-file checksums and file metadata.
4. Stop if any workbook has changed since this inventory unless the owner accepts a refreshed baseline.

### Phase 1 — Staged-copy preparation

1. Copy one authorized workbook to a newly created, nonsymbolic local staging directory outside the active workbook tree.
2. Preserve the source file unchanged until the staged copy passes every check.
3. Record the staged copy's initial checksum and semantic inventory.

### Phase 2 — Minimal formatting operation

1. Apply only the authorized semantic widths.
2. Preserve 24-point title and 30-point header heights.
3. Preserve or enable wrapping over the intentionally used/reserved range.
4. Apply actual bold formatting only to nonempty Topic values.
5. AutoFit body rows after width changes.
6. Do not alter values, formulas, schemas, number formats, fills, borders, alignment properties other than the authorized wrap-text flag, merged ranges, or workbook objects.

### Phase 3 — Semantic and visual verification

1. Compare every value and formula before and after.
2. Compare schemas, header order, number formats, fills, borders, all alignment properties other than the authorized wrap-text flag, merged ranges, worksheet identities, and object inventories.
3. Scan formulas for visible errors even though the current baseline contains no formulas.
4. Render every worksheet's complete used range.
5. Review headers, long Topic labels, all completed records, every Notes cell, and every row whose height materially changed.
6. Reject clipping, hidden text, awkward wrapping, unexplained extreme height, or any non-target semantic difference.

### Phase 4 — Reversible owner review

1. Present the staged workbook, semantic diff, before/after renders, and checksums to the owner.
2. If rejected, discard only the staged copy; the active workbook remains untouched.
3. If accepted under separate replacement authority, replace exactly one active workbook and immediately recompute its checksum and semantic inventory.
4. Retain an auditable event record outside the active workbook.

### Phase 5 — Cohort progression

1. Complete and review one workbook before proceeding to the next.
2. Begin with Cohort 2 if the objective is to validate empty/placeholder-only behavior.
3. Proceed to Cohort 3 only after the long-Topic wrapping behavior is accepted.
4. Treat Cohort 1 as optional and defer it if uniformity does not justify a resave.
5. Never resave Cohort 0 merely to prove conformance.

### Phase 6 — Later Git action only under separate authority

1. Run `make git-check` before any authorized commit.
2. Confirm that only the authorized workbook files and additive rollout evidence changed.
3. Commit and push only under separate explicit authorization.

## Rollback model

The primary rollback is prevention: the source workbook remains unchanged until a staged copy passes and replacement is separately authorized. After an authorized replacement, Git can restore the immediately preceding tracked workbook content, but restoration itself is a separate deliberate operation. Never use broad or destructive Git commands.

## Stop conditions

Stop on a checksum mismatch, path ambiguity, source change since baseline, unsupported workbook object, semantic difference outside the authorized formatting properties, incomplete render, formula error, clipping, unexplained tall row, or any request to broaden the operation beyond the named cohort.

## Recommended next authorization

If the owner wishes to proceed, authorize a **single-workbook staged formatting implementation and verification** on one Cohort 2 file—preferably `GC FIELDS.xlsx`—without replacement, commit, or push. This would test the proposed procedure while leaving the active workbook unchanged.
"""
    (OUTPUT_ROOT / ROLLOUT_NAME).write_text(rollout, encoding="utf-8")

    readme = f"""# GC GPT-5.6 Workbook Formatting Inventory — {DATE_LABEL}

## Purpose and authority

This directory is a permanent, additive Grand Chronology archival inventory created under the owner's August 9, 2026 authorization. It records the structure, formatting, readability, pilot comparison, and recommended classification of every legitimate Microsoft Excel `.xlsx` workbook under `GC TEXT FILES/GC GPT-5.6`.

The package is an inventory and proposal record. It does not adopt a new project policy and does not authorize or perform workbook formatting, documentation changes, Git commits, pushes, branches, pull requests, recovery tests, or external operations.

## Scope

- Source root: `{structural['scope']['source_root']}`
- Legitimate workbooks: **{len(workbooks)}**
- Worksheets: **{worksheet_count}**
- Inventory date: **{DATE_LABEL}**
- Accepted pilot reference: commit `5736e41a0981a5fa40c545a5844f7fb9faab72be`

Excluded by rule were temporary Excel lock files, symbolic-link duplicates, temporary/export-name candidates, and files outside the GPT-5.6 tree. No excluded `.xlsx` candidate was found during enumeration.

## Authority order and safeguards

The inventory followed `GC_GUIDELINES.md`, the root `AGENTS.md`, the repository-owned Grand Chronology skill, and the Spreadsheets skill. No applicable nested `AGENTS.md` existed in the source tree or intended archive parent. Existing transcripts, workbooks, archive records, applications, documentation, SQLite files, and `GC PUBLIC EDITION` remained outside the write scope.

## Methodology

1. Confirmed that the output directory had no exact, case-only, or materially equivalent collision.
2. Recorded the initial clean Git status and pilot commit.
3. Enumerated regular `.xlsx` files and computed pre-inspection SHA-256 checksums.
4. Performed direct OOXML and openpyxl inspection without saving any workbook.
5. Imported every workbook through the bundled `@oai/artifact-tool` runtime, inspected values/formulas and computed styles, scanned for visible Excel errors, and rendered every complete used range.
6. Directly reviewed every preview at original resolution.
7. Generated normalized CSV and complete JSON inventories, an evidence-backed report, a proposal, and a reversible rollout plan.
8. Recomputed source checksums and verified repository-change confinement before finalizing the manifest.

The accepted pilot's stated semantic point widths equal the workbook's OOXML/Excel width value multiplied by six for every pilot field. The inventory records both the native width and this empirically exact pilot-comparison scale; it does not claim that all spreadsheet libraries expose physical points identically.

## Directory structure

```text
{OUTPUT_ROOT.name}/
├── README.md
├── {INVENTORY_STEM}.csv
├── {INVENTORY_STEM}.json
├── {REPORT_NAME}
├── {STANDARD_NAME}
├── {ROLLOUT_NAME}
├── GC GPT-5.6 WORKBOOK FORMATTING INVENTORY MANIFEST - {DATE_LABEL}.json
├── PREVIEWS/
│   └── <collision-resistant workbook directory>/<worksheet render>.png
└── METHODS/
    ├── INITIAL_STATE.json
    ├── STRUCTURAL_INVENTORY.json
    ├── ARTIFACT_TOOL_INSPECTION.json
    ├── VISUAL_REVIEW.json
    ├── FINAL_VERIFICATION.json
    ├── ARCHIVE_PACKAGE_CHECKSUMS.sha256
    ├── analyze_workbooks.py
    ├── artifact_inspect_render.mjs
    ├── build_inventory_package.py
    ├── verify_final_state.py
    └── finalize_manifest.py
```

## Classification definitions

- `PILOT_CONFORMING`: Accepted pilot workbook that matches the pilot formatting and passes visual review.
- `SUBSTANTIALLY_CONFORMING`: Readable nonpilot workbook with no present defect and only modest or presently nonoperative deviations.
- `FORMATTING_UPDATE_RECOMMENDED`: Readable workbook with material width imbalance, horizontal sprawl, or several pilot deviations supporting a controlled normalization pass.
- `SCHEMA_EXCEPTION`: Workbook whose schema is outside the two recognized variants. None were found.
- `MANUAL_REVIEW_REQUIRED`: Readable workbook with unresolved structural or visual uncertainty. None were found.
- `UNREADABLE_OR_DAMAGED`: Workbook that cannot be reliably opened or inspected. None were found.

The intentional absence of a `NOTES` column is not a defect and never causes an exception classification by itself.

## Reading order

1. Read the inventory report for conclusions and exact counts.
2. Use the CSV for workbook-level filtering and reconciliation.
3. Use the JSON for complete worksheet-level evidence.
4. Review `PREVIEWS` for visual evidence.
5. Read the standard proposal and rollout plan only as proposals requiring later authorization.
6. Use the manifest and checksum catalogue for package-integrity verification.

## Limitations

The previews are complete spreadsheet-engine renders produced by the bundled artifact runtime; they are not Microsoft Excel desktop screenshots. The inventory did not edit or resave source workbooks and did not perform a rollout. The standard proposal remains unadopted.
"""
    (OUTPUT_ROOT / "README.md").write_text(readme, encoding="utf-8")

    build_summary = {
        "generated_at_local": datetime.now().astimezone().isoformat(timespec="seconds"),
        "workbook_count": len(workbooks),
        "worksheet_count": worksheet_count,
        "classification_totals": dict(sorted(classification_counts.items())),
        "schema_groups": {schema: len(paths) for schema, paths in sorted(schema_workbooks.items())},
        "generated_files": [
            "README.md",
            inventory_csv_path.name,
            inventory_json_path.name,
            REPORT_NAME,
            STANDARD_NAME,
            ROLLOUT_NAME,
        ],
        "checksums_at_build": {
            path.name: sha256_file(path)
            for path in (
                OUTPUT_ROOT / "README.md",
                inventory_csv_path,
                inventory_json_path,
                OUTPUT_ROOT / REPORT_NAME,
                OUTPUT_ROOT / STANDARD_NAME,
                OUTPUT_ROOT / ROLLOUT_NAME,
            )
        },
    }
    (METHODS_ROOT / "BUILD_SUMMARY.json").write_text(
        json.dumps(build_summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(json.dumps(build_summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
