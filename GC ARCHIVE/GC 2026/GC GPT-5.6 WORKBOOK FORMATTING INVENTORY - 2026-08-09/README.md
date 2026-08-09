# GC GPT-5.6 Workbook Formatting Inventory — 2026-08-09

## Purpose and authority

This directory is a permanent, additive Grand Chronology archival inventory created under the owner's August 9, 2026 authorization. It records the structure, formatting, readability, pilot comparison, and recommended classification of every legitimate Microsoft Excel `.xlsx` workbook under `GC TEXT FILES/GC GPT-5.6`.

The package is an inventory and proposal record. It does not adopt a new project policy and does not authorize or perform workbook formatting, documentation changes, Git commits, pushes, branches, pull requests, recovery tests, or external operations.

## Scope

- Source root: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.6`
- Legitimate workbooks: **9**
- Worksheets: **9**
- Inventory date: **2026-08-09**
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
GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09/
├── README.md
├── GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09.csv
├── GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09.json
├── GC GPT-5.6 WORKBOOK FORMATTING INVENTORY REPORT - 2026-08-09.md
├── GC GPT-5.6 WORKBOOK FORMATTING STANDARD PROPOSAL - 2026-08-09.md
├── GC GPT-5.6 WORKBOOK FORMATTING ROLLOUT PLAN - 2026-08-09.md
├── GC GPT-5.6 WORKBOOK FORMATTING INVENTORY MANIFEST - 2026-08-09.json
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
