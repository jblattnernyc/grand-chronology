# GC GPT-5.6 Workbook Formatting Inventory Report — 2026-08-09

## Executive conclusion

The GPT-5.6 tree contains **9 legitimate Microsoft Excel workbooks and 9 worksheets**. All nine files are readable OOXML packages, all nine imported successfully through the bundled spreadsheet runtime, and every worksheet received a complete used-range render and direct visual review. The accepted pilot workbooks—`GC COSMOLOGY.xlsx` and `GC DRAFTS.xlsx`—are **PILOT_CONFORMING**. Two additional workbooks are **SUBSTANTIALLY_CONFORMING**, and five are **FORMATTING_UPDATE_RECOMMENDED**. There are no schema exceptions, manual-review cases, or unreadable/damaged files.

No source workbook was modified during the inventory. At package-build time, every source checksum still matched the pre-inspection baseline; the final manifest records the post-work checksum reconciliation.

## Exact inventory counts

| Measure | Count |
|---|---:|
| Source workbooks | 9 |
| Worksheets | 9 |
| Successful artifact-tool imports | 9 |
| Successful complete worksheet renders | 9 |
| Directly reviewed worksheet renders | 9 |
| Six-column workbooks without Notes | 7 |
| Seven-column workbooks with Notes | 2 |
| Merged ranges | 9 |
| Defined names | 0 |
| Hidden rows | 0 |
| Hidden columns | 0 |
| Worksheets with freeze panes | 0 |
| Formulas | 0 |
| Visible formula errors | 0 |
| Completed record rows | 14 |
| Topic-only placeholder rows | 178 |
| Orphan non-Topic data rows | 0 |
| Fully blank reserved body rows | 0 |

## Classification totals

| Classification | Count |
|---|---:|
| `PILOT_CONFORMING` | 2 |
| `SUBSTANTIALLY_CONFORMING` | 2 |
| `FORMATTING_UPDATE_RECOMMENDED` | 5 |
| `SCHEMA_EXCEPTION` | 0 |
| `MANUAL_REVIEW_REQUIRED` | 0 |
| `UNREADABLE_OR_DAMAGED` | 0 |

### Pilot-conforming workbooks

- `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`

### Substantially conforming workbooks

- `GC TEXT FILES/GC GPT-5.6/GC EXTRA CHATS/GC EXTRA CHATS.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx`

### Formatting updates recommended

- `GC TEXT FILES/GC GPT-5.6/GC AI/GC AI.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC QUANTUM/GC QUANTUM.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC TECHNOLOGY/GC TECHNOLOGY.xlsx`

## Schema groups

Two legitimate schemas are present:

1. **Six columns, no Notes:** `TOPIC | DATE | TIMESTAMP (ISO 8601) | AUTO-GENERATED TITLE | CONVERSATION ID | FILE NAME` — **7 workbooks**.
2. **Seven columns, with Notes:** `TOPIC | DATE | TIMESTAMP (ISO 8601) | AUTO-GENERATED TITLE | CONVERSATION ID | FILE NAME | NOTES` — **2 workbooks**.

The absence of `NOTES` in seven workbooks is intentional and is not a defect or schema exception.

## Observed formatting patterns

- Every workbook has one visible worksheet, a merged title band in row 1, a header row in row 2, hidden gridlines, and no freeze panes.
- Every title row is 24 points and every header row is 30 points.
- All populated body text is wrapped. Body-row heights are AutoFit-compatible in the OOXML records.
- The accepted pilot widths match the stated semantic point widths after the empirically exact pilot conversion from OOXML width units: width value × 6.
- All populated cells use Helvetica Neue-family fonts at 10 points, except for the 12-point title.
- The pilot files apply actual bold formatting to every nonempty Topic value. Across the corpus, 44 of 192 nonempty Topic cells use the actual bold flag. Nonpilot Topic cells generally use `Helvetica Neue Medium` without the bold flag.
- The established visual language is consistent: red headers, yellow Topic cells, blue interior borders, green perimeter emphasis, white metadata cells, and centered/left-aligned roles according to field type. Apart from enabling the wrap-text flag, the pilot did not alter fills, borders, other alignment properties, or number formats.
- There are no tables, charts, pivot tables, drawings, images, defined names, formulas, external links, or comments in the inventoried files.

## Semantic width inventory in points

The following values use the pilot-derived point scale that exactly reproduces all seven accepted pilot widths.

| Workbook | Topic | Date | Timestamp | Auto Title | Conversation ID | File Name | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|
| `GC AI/GC AI.xlsx` | 373.992 | 60.984 | 147.984 | 132.984 | 240.0 | 169.992 | — |
| `GC COSMOLOGY/GC COSMOLOGY.xlsx` | 165.0 | 69.984 | 150.0 | 180.0 | 240.0 | 259.992 | — |
| `GC EXTRA CHATS/GC EXTRA CHATS.xlsx` | 167.11 | 61.031 | 149.11 | 133.031 | 240.0 | 245.11 | 354.0 |
| `GC FIELDS/GC FIELDS.xlsx` | 152.11 | 61.031 | 119.11 | 133.031 | 240.0 | 235.031 | — |
| `GC MATH/GC MATH.xlsx` | 167.11 | 61.031 | 148.031 | 133.031 | 240.0 | 208.031 | — |
| `GC MUSIC/GC MUSIC.xlsx` | 147.0 | 60.984 | 147.984 | 165.0 | 240.0 | 270.0 | — |
| `GC QUANTUM/GC QUANTUM.xlsx` | 275.11 | 61.031 | 148.031 | 165.0 | 240.0 | 270.0 | — |
| `GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx` | 165.0 | 69.984 | 150.0 | 180.0 | 240.0 | 259.992 | 360.0 |
| `GC TECHNOLOGY/GC TECHNOLOGY.xlsx` | 279.0 | 60.984 | 118.992 | 190.992 | 240.0 | 303.984 | — |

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
