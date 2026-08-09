# GC GPT-5.6 Workbook Formatting Standard Proposal — 2026-08-09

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
