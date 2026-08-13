# Audit Report

## Executive conclusion

The preflight outcome is **QUALIFIED WITH COHORT RESTRICTIONS**. The exact proposed population is not a homogeneous 43-workbook batch.

- **24** proposed workbooks are `CLEAR — PILOT-MATCHING`.
- **18** proposed workbooks are `CONDITIONAL — ADDITIONAL PILOT REQUIRED`, distributed across ten bounded untested cohorts.
- **1** proposed workbook is `EXCLUDED — UNSUPPORTED OR HIGH RISK`.
- **0** proposed workbooks are inconclusive.
- The two adopted GPT-5.6 references are excluded from treatment and classified `CLEAR — REFERENCE-MATCHING` for that exclusion purpose; COSMOLOGY is not a clean package-risk reference.

A future rollout may be considered for separate authorization only as a phased operation: the 24 pilot-matching workbooks may use the already tested five-column method; each conditional cohort requires its own separately authorized pilot; and the high-risk workbook remains excluded unless the owner authorizes a separate forensic/remediation decision and a new method is validated. Nothing was authorized or executed by this audit.

## Evidence categories

- **Directly verified:** repository gates, current workbook identities and metadata, ZIP/CRC readability, XML parseability, package entries and relationships, workbook semantics, stored formatting, formulas, stored results, and risk objects.
- **Owner-supplied prior-pilot evidence:** native Excel one-save behavior, exact point-width read-backs, row-height outcomes, no-op serialization pattern, protected visual review, and removal of deleted pilot artifacts.
- **Reasonable inference:** the web-extension records bearing `wa200010215` and `bps.codex_control.document_id` are consistent with Codex/ChatGPT Excel task-pane state. The package objects themselves are directly verified; vendor identity beyond those embedded identifiers is an inference supported by the prior adoption record.
- **Unknown or not tested:** live Excel recalculation, native Excel rendering of the current 45 files, present add-in runtime state inside Excel, and serialization behavior for the ten untested cohorts.

## Repository gates

| Gate | Evidence | Result |
|---|---|---|
| Canonical root | /Users/john-blattner/Documents/GRAND CHRONOLOGY | PASS |
| Branch | main | PASS |
| HEAD | 8c05994e67939f86056f58610e1d07fd901d21e6 | PASS |
| Local origin/main | 8c05994e67939f86056f58610e1d07fd901d21e6 | PASS |
| Live origin/main | 8c05994e67939f86056f58610e1d07fd901d21e6 | PASS |
| Initial/pre-archive Git status | ## main...origin/main | PASS |
| GitHub Actions | https://github.com/jblattnernyc/grand-chronology-private/actions/runs/31453063503 | PASS — success |
| Pre-push hook | hooksPath=.githooks; object=e8e5829f580504cd02cf25865fb989d9154e266b; executable=True | PASS |
| Repository case/Unicode identity | GRAND CHRONOLOGY | PASS |
| Active workbook population | 45 tracked regular files; filesystem and Git populations identical | PASS |
| Proposed/excluded split | 43 proposed + 2 adopted references | PASS |

The single baseline GitHub Actions run was `Grand Chronology checks`, run ID `31453063503`, completed successfully for the exact baseline. The remote was inspected with `git ls-remote`; no fetch occurred.

## Population determination

Git and filesystem discovery both yielded exactly 45 `.xlsx` workbooks under `GC TEXT FILES`. Every file is tracked, regular, nonsymbolic, ZIP-readable, CRC-valid, and structurally parseable as OOXML. No case-folding or Unicode-normalization collision exists. Archive workbooks, `GC PUBLIC EDITION`, temporary files, outputs, legacy Numbers files, and unrelated spreadsheet sources were excluded by the active boundary.

The exact two exclusions are:

1. `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx` — adopted GPT-5.6 COSMOLOGY conformity reference.
2. `GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx` — adopted GPT-5.6 MUSIC conformity reference.

The August 10 adoption record directly identifies those paths as the two changed active references. Removing them from the verified 45-file population yields the exact proposed 43 without arbitrary selection.

## Pilot-source verification

The active pilot source is `GC TEXT FILES/GC GPT-4.1/GC AI/GC GPT-4.1 AI.xlsx`. Its Git object, SHA-256, and byte count exactly match the owner-supplied baseline: `4c7699b6be2732c0521958bb95efb42a23a72bce`, `c9fc40f46ac0512f31cf81480365c8ecd32d3af6204382542e95fefc10afb982`, and `5571` bytes.

Direct OOXML inspection confirms one visible worksheet named `Sheet 1 - GRAND CHRONOLOGY - AI`, sheet ID 1, actual populated extent `A1:E10`, title row 1, header row 2, body rows 3–10, merge `A1:E1`, freeze pane `A3`, the exact five-column pilot schema, no formulas, no defined names, no tables, charts, drawings, comments, validations, conditional formatting, macros, custom XML, connections, web extensions, task panes, embedded objects, or unknown parts.

The active source's current stored widths and wrapping reflect its present archive state, not the deleted temporary pilot result. The reported one-save behavior, 180/70/170/180/260 point read-backs, TOPIC-only body wrapping, 24/30 point title/header heights, native AutoFit outcomes, no-op serialization envelope, and protected visual review remain owner-supplied historical evidence because the audit neither reran the pilot nor reconstructed its deleted outputs.

## Adopted reference comparison

| Reference | Git object | SHA-256 | Bytes | Used range | Body heights | Package parts | Package risk |
|---|---|---|---|---|---|---|---|
| GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx | 67dce194df5b4d1f54e96f0bef2891265cf92575 | 231a4fa48dd54103a6f39a0c2b7bfcac64d6c5f9575c56c8f13f88c164dcf853 | 9507 | A1:F31 | 14.0 | 13 | web-extension parts=3; task panes=1 |
| GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx | fd212209e382428ea29c085f21664f39da030ec3 | b718997047ae1a6a8ea40a8639336840d91f9fbcb7b483298f68ff5c166a6150 | 5394 | A1:F19 | 14.0 | 8 | web-extension parts=0; task panes=0 |

The two references agree on the six-column schema, stored semantic widths corresponding to 180/approximately 70/150/180/240/approximately 260 points, all-body wrapping, 24-point title height, 30-point header height, no freeze pane, and 14-point body rows. They differ in row count, values, sheet names, relationship identifiers, style-table serialization, calculation metadata, ZIP directory entries, and package risk.

COSMOLOGY contains three web-extension parts, one task-pane definition, an OMEX store identifier `wa200010215`, a `bps.codex_control.document_id` property, and standard Excel `AlternateContent`/revision-pointer serialization. MUSIC contains none of those extension/task-pane parts. Therefore, only their semantic widths, wrapping, and height rules can inform the intended six-column visual standard; COSMOLOGY must not be generalized as a clean package standard.

## Package and semantic findings

All 45 workbooks passed ZIP/CRC and XML checks. Every workbook contains exactly one visible worksheet. All have a merged title row, title row 1, header row 2, and body start at row 3. Thirty-six workbooks freeze rows 1–2 at `A3`; all nine GPT-5.6 workbooks have no freeze pane. No workbook protection exists. Forty-three workbooks omit calculation properties; COSMOLOGY and the GPT-5.6 DRAFTS workbook store `calcId=0`.

Across all 45 workbooks there are:

- 0 formulas and 0 stored formula-error values;
- 0 tables, charts, drawings, comments, threaded comments, PivotTables, pivot caches, slicers, query tables, external links, connections, embedded packages, OLE objects, ActiveX controls, printer-settings parts, custom XML parts, VBA projects, macro sheets, dialog sheets, data validations, conditional-formatting rules, defined names, and hyperlinks;
- 207 directly inferred Topic-only placeholder rows: 178 in GPT-5.6 and 29 in GPT-OSS-20B; and
- eight recognized historical schema sequences, all preserved without normalization.

Because Excel was prohibited, the zero-error result concerns stored cell values and cached formula results only. It is not a recalculation claim.

## High-risk workbook

`GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx` is excluded. Its current identity is Git object `e2cdcd754de6b2d5e0b9e5247e047cf26f338d5e`, SHA-256 `fe530ba83cc15e7d56704d102966453212485038ed6124ac1b4a7de9ade7ae90`, `12128` bytes, modified `2026-08-09T15:29:54.086711-04:00`. It contains:

- `xl/webextensions/taskpanes.xml`;
- `xl/webextensions/webextension1.xml`;
- `xl/webextensions/_rels/taskpanes.xml.rels`;
- a package-level `webextensiontaskpanes` relationship;
- OMEX store ID `wa200010215`;
- property `bps.codex_control.document_id`; and
- standard Excel `AlternateContent` and revision-pointer elements.

The objects are internally related, content-typed, and XML-valid; they are nevertheless unsupported by the external-AppleScript pilot and present a demonstrated add-in/task-pane preservation risk. The audit did not remove, alter, or sanitize them.

The adopted COSMOLOGY reference contains the same category of web-extension/task-pane objects and embedded identifiers (current Git object `67dce194df5b4d1f54e96f0bef2891265cf92575`, SHA-256 `231a4fa48dd54103a6f39a0c2b7bfcac64d6c5f9575c56c8f13f88c164dcf853`). Its exclusion from the proposed 43 is therefore independently justified both by reference status and package risk.

## Structural cohorts

| Cohort | Members | Disposition | Schema | Body-height mode | Package risk | Additional-pilot representative |
|---|---|---|---|---|---|---|
| C01 | 5 | CLEAR — PILOT-MATCHING | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| FILE NAME | variable | none | not required |
| C02 | 18 | CLEAR — PILOT-MATCHING | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| FILE NAME | uniform | none | not required |
| C03 | 4 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| FILE NAME \| NOTES | variable | none | GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/EARLY EXTRA CHATS.xlsx |
| C04 | 1 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | CHAT \| DATE \| TIMESTAMP (ISO 8601) \| TITLE | variable | none | GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/EARLY COSMIC CHATS DIRECTORY.xlsx |
| C05 | 1 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| MODEL \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| FILE NAME | uniform | none | GC TEXT FILES/GC GPT-4/EARLY TEST DIRECTORY/EARLY TEST DIRECTORY.xlsx |
| C06 | 1 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TITLE OF CONVERSATION \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE | variable | none | GC TEXT FILES/GC GPT-4/EXTRA CHATS DIRECTORY/EXTRA CHATS DIRECTORY.xlsx |
| C07 | 3 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| FILE NAME \| NOTES | uniform | none | GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx |
| C08 | 1 | CLEAR — PILOT-MATCHING | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| FILE NAME | uniform | none | not required |
| C09 | 4 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| CONVERSATION ID \| FILE NAME | variable | none | GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx |
| C10 | 1 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| CONVERSATION ID \| FILE NAME \| NOTES | no_body_rows | none | GC TEXT FILES/GC GPT-5.6/GC EXTRA CHATS/GC EXTRA CHATS.xlsx |
| C11 | 1 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| CONVERSATION ID \| FILE NAME | uniform | none | GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx |
| C12 | 1 | EXCLUDED — UNSUPPORTED OR HIGH RISK | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| AUTO-GENERATED TITLE \| CONVERSATION ID \| FILE NAME \| NOTES | variable | task_panes, web_extensions | not required |
| C13 | 1 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| FILE NAME \| NOTES | uniform | none | GC TEXT FILES/GC GPT-OSS-20B/GC EXTRA CHATS/GC EXTRA CHATS.xlsx |
| C14 | 1 | CONDITIONAL — ADDITIONAL PILOT REQUIRED | TOPIC \| DATE \| TIMESTAMP (ISO 8601) \| FILE NAME \| NOTES | variable | none | GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx |

The deterministic cohort signature includes worksheet count and visibility, sheet ID, title/header/body positions, schema and column order, used-range column count and presence of body rows, merge and freeze patterns, formula presence, object inventory, stored width vector, normalized wrapping mode, body-height mode, effective duplicate-style status, and package-risk profile. Exact row counts, values, titles, filenames, topic names, relationship IDs, and duplicate style-record counts remain recorded per workbook but do not create preservation-risk cohorts by themselves.

### C01 — CLEAR — PILOT-MATCHING

- `GC TEXT FILES/GC GPT-4.1/GC AI/GC GPT-4.1 AI.xlsx`
- `GC TEXT FILES/GC GPT-5.2/GC AI/GC AI.xlsx`
- `GC TEXT FILES/GC GPT-5.5/GC AI/GC AI.xlsx`
- `GC TEXT FILES/GC GPT-5.5/GC EXPERIMENTAL/GC EXPERIMENTAL.xlsx`
- `GC TEXT FILES/GC GPT-OSS-20B/GC COSMOLOGY/GC COSMOLOGY.xlsx`

### C02 — CLEAR — PILOT-MATCHING

- `GC TEXT FILES/GC GPT-4.1/GC COSMOLOGY/GC GPT-4.1 COSMOLOGY.xlsx`
- `GC TEXT FILES/GC GPT-4.1/GC MUSIC/GC GPT-4.1 MUSIC.xlsx`
- `GC TEXT FILES/GC GPT-4.1/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC GPT-4.1 DRAFTS.xlsx`
- `GC TEXT FILES/GC GPT-4.1/GC TECHNOLOGY/GC GPT-4.1 TECHNOLOGY.xlsx`
- `GC TEXT FILES/GC GPT-4/EARLY GPT-4 ADDENDUM/EARLY GPT-4 ADDENDUM.xlsx`
- `GC TEXT FILES/GC GPT-4/EARLY GPT-4 DIRECTORY/EARLY GPT-4 DIRECTORY.xlsx`
- `GC TEXT FILES/GC GPT-5.0/GC AI/GC AI.xlsx`
- `GC TEXT FILES/GC GPT-5.0/GC COSMOLOGY/GC COSMOLOGY.xlsx`
- `GC TEXT FILES/GC GPT-5.0/GC INDUSTRY/GC INDUSTRY.xlsx`
- `GC TEXT FILES/GC GPT-5.0/GC TECHNOLOGY/GC TECHNOLOGY.xlsx`
- `GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/GC COSMOLOGY.xlsx`
- `GC TEXT FILES/GC GPT-5.2/GC FIELDS/GC FIELDS.xlsx`
- `GC TEXT FILES/GC GPT-5.2/GC INDUSTRY/GC INDUSTRY.xlsx`
- `GC TEXT FILES/GC GPT-5.2/GC MUSIC ERAS/GC MUSIC ERAS.xlsx`
- `GC TEXT FILES/GC GPT-5.2/GC MUSIC GENRES/GC MUSIC GENRES.xlsx`
- `GC TEXT FILES/GC GPT-5.4/GC MILITARY/GC MILITARY.xlsx`
- `GC TEXT FILES/GC GPT-5.4/GC USA/GC USA.xlsx`
- `GC TEXT FILES/GC GPT-5.5/GC TECHNOLOGY/GC TECHNOLOGY.xlsx`

### C03 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-4.1/GC EXTRA CHATS/GC EXTRA CHATS.xlsx`
- `GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/EARLY EXTRA CHATS.xlsx`
- `GC TEXT FILES/GC GPT-5.4/GC EXTRA CHATS/GC EXTRA CHATS.xlsx`
- `GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`

### C04 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/EARLY COSMIC CHATS DIRECTORY.xlsx`

### C05 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-4/EARLY TEST DIRECTORY/EARLY TEST DIRECTORY.xlsx`

### C06 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-4/EXTRA CHATS DIRECTORY/EXTRA CHATS DIRECTORY.xlsx`

### C07 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-5.2/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx`
- `GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx`
- `GC TEXT FILES/GC GPT-5.5/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`

### C08 — CLEAR — PILOT-MATCHING

- `GC TEXT FILES/GC GPT-5.5/GC FIELDS/GC FIELDS.xlsx`

### C09 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-5.6/GC AI/GC AI.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC QUANTUM/GC QUANTUM.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC TECHNOLOGY/GC TECHNOLOGY.xlsx`

### C10 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-5.6/GC EXTRA CHATS/GC EXTRA CHATS.xlsx`

### C11 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx`

### C12 — EXCLUDED — UNSUPPORTED OR HIGH RISK

- `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`

### C13 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-OSS-20B/GC EXTRA CHATS/GC EXTRA CHATS.xlsx`

### C14 — CONDITIONAL — ADDITIONAL PILOT REQUIRED

- `GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`

## Ordinary historical differences

The following differences are directly recorded but do not independently require exclusion: workbook-specific row counts and content; legitimate placeholder populations; sheet names; document-property timestamps; relationship IDs; absence or presence of later metadata columns when historically appropriate; stored body heights resulting from prior legibility corrections; and multiple effective-style records that render equivalently. Schema, freeze, merge, wrapping, width, height-mode, and style-table differences were considered in cohort construction even when they were judged bounded rather than dangerous.

## Preservation and limitations

The final pre-archive comparison matched all 45 source files on SHA-256, byte count, modification time, device/inode identity, mode, flags, ownership, and extended attributes: `True`. No Excel process or lock file was detected. No existing archive record or transcript changed. No executable rollout automation was created; `READ_ONLY_AUDIT.py` has inspection-only behavior.

Limitations: read-only OOXML inspection cannot prove native Excel recalculation, current native rendering, or future save behavior. No GUI, add-in, task pane, OfficeJS surface, LibreOffice, Numbers, or spreadsheet-authoring library was used. The ten conditional cohorts remain unqualified until separate pilots succeed. The high-risk workbook remains excluded. The audit's favorable findings do not authorize any operational step.

## Complete workbook identity table

| ID | Role | Path | Git object | SHA-256 | Bytes | Modification time | ZIP/CRC | OOXML valid | Disposition |
|---|---|---|---|---|---|---|---|---|---|
| WB-001 | PROPOSED_43 | GC TEXT FILES/GC GPT-4.1/GC AI/GC GPT-4.1 AI.xlsx | 4c7699b6be2732c0521958bb95efb42a23a72bce | c9fc40f46ac0512f31cf81480365c8ecd32d3af6204382542e95fefc10afb982 | 5571 | 2026-08-09T20:37:48.716015-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-002 | PROPOSED_43 | GC TEXT FILES/GC GPT-4.1/GC COSMOLOGY/GC GPT-4.1 COSMOLOGY.xlsx | fbceb8963c06da6f00f5f401d1950b124c81a415 | 47b2797245b1db87b5dff6998eee3d79fda37f1a246ea4d2c0a519b04b78ea4a | 6701 | 2026-08-09T20:37:49.250982-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-003 | PROPOSED_43 | GC TEXT FILES/GC GPT-4.1/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | b67360a63a1e960baec79ceb1e4300eb53b169f1 | 0bb60af9ff81d164243277f1b0b114eea79457c0847750ec1cb054e088fc6d04 | 5741 | 2026-08-09T20:37:49.406927-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-004 | PROPOSED_43 | GC TEXT FILES/GC GPT-4.1/GC MUSIC/GC GPT-4.1 MUSIC.xlsx | 5f1ef47bfd58d717e8296fb6160a5e6dbd1bcab1 | 05d6e9901d1d240a8e57a074dec8d7b5107a79ffea93f76f5c143f14aeea0565 | 5345 | 2026-08-09T20:37:49.490561-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-005 | PROPOSED_43 | GC TEXT FILES/GC GPT-4.1/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC GPT-4.1 DRAFTS.xlsx | 592eb77ee11a1e75fb27fa3e9a8ee9009744554f | a84d87358c8933347032be8b669f53b1ad03d90155e3f752444bbfc5b06ef1c8 | 5360 | 2026-08-09T20:37:49.549130-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-006 | PROPOSED_43 | GC TEXT FILES/GC GPT-4.1/GC TECHNOLOGY/GC GPT-4.1 TECHNOLOGY.xlsx | f4076b74433ea0e0d50ccee1d4d52f2d870a2e75 | 3a2a32390d94f1b9d568bcd36e17f2d39f78482fd649faf27a4183e08fb327d0 | 5275 | 2026-08-09T20:37:49.606122-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-007 | PROPOSED_43 | GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/EARLY COSMIC CHATS DIRECTORY.xlsx | 997f817677ab8dacb931a9eeea62dcbc683acb17 | 040e5a8ed8ca6c8309ff9c490c8bc3fb66bada7cc907be45c027e96e26762d71 | 9189 | 2026-08-09T20:37:49.662604-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-008 | PROPOSED_43 | GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/EARLY EXTRA CHATS.xlsx | 9b312f7745d7d7fe7c3a7e55a24f34f94d838a35 | 0fa37c4b8ebd5a6518a5d389312b546d2d49c712e117de08a0154ca804ef9b46 | 8136 | 2026-08-09T20:37:49.975790-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-009 | PROPOSED_43 | GC TEXT FILES/GC GPT-4/EARLY GPT-4 ADDENDUM/EARLY GPT-4 ADDENDUM.xlsx | 7dcf6fc99c9cb4fc036e9fc87aeafa98de8d6a83 | f7f57dfdf35adebdd0c93c450ebcbf1c56121edc428531fa74a5ea13d5bfb7bc | 6710 | 2026-08-09T20:37:50.201762-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-010 | PROPOSED_43 | GC TEXT FILES/GC GPT-4/EARLY GPT-4 DIRECTORY/EARLY GPT-4 DIRECTORY.xlsx | 7f390d5ed12f104092e46b9d61726969c33611e6 | c0573557fb3271c2e592abff2e31cd09240c61b6d7740669f1f95b3d3a95a0de | 9165 | 2026-08-09T20:37:50.324425-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-011 | PROPOSED_43 | GC TEXT FILES/GC GPT-4/EARLY TEST DIRECTORY/EARLY TEST DIRECTORY.xlsx | 1d09cda8b2e970a1960d3b4688bc3bb585899a09 | 9738f694555ee01fad1bf4f10259df71dfde81551035b9f3649afb6c412a35d5 | 6832 | 2026-08-09T20:37:50.554918-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-012 | PROPOSED_43 | GC TEXT FILES/GC GPT-4/EXTRA CHATS DIRECTORY/EXTRA CHATS DIRECTORY.xlsx | bfb828e530be5e1fe9bd84865b8fc70c4a1b8f08 | df4e57098697bdee1aa92e83fb70c245ae787148edf01deefc0fbeb7297c0b4d | 7312 | 2026-08-09T20:37:50.702649-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-013 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.0/GC AI/GC AI.xlsx | c78c2b05a9073eff5a8f86c83a0aa09c73359519 | e7936218cebec1bf012089f324b461d2b8690ee2a0e03ed233f6ff871f006611 | 4722 | 2026-08-09T20:37:50.838626-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-014 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.0/GC COSMOLOGY/GC COSMOLOGY.xlsx | 1a8126db902b7e2d6bfe9bb184e8970b00c9108b | 8f5cbacb5e042d92fd097a2e73a6564f6cf1eb7e30a4c4999df9bb680440ed91 | 5464 | 2026-08-09T20:37:50.866842-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-015 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.0/GC INDUSTRY/GC INDUSTRY.xlsx | 5ee342684bf364017b97f398a8f70851660b89da | 057c0c740533c2bebeaed3a3fd55edd35d39a00ace1be9bcf32d9cf2c164cc5c | 5000 | 2026-08-09T20:37:50.925988-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-016 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.0/GC TECHNOLOGY/GC TECHNOLOGY.xlsx | 6141516438fbdd16458e88d321fbf6dd4518be6e | a308903f623de595eac370c0b410e1824338dd9314d691a9a003a712a1cfbef3 | 4758 | 2026-08-09T20:37:50.960156-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-017 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.2/GC AI/GC AI.xlsx | 5baf079e7e0bd86f6effdf6e9970c55bae2b0b0a | 37d0aab36c5c8492116ddd9184dce17ee35fcf541418e0e4ffe0e7b18e36e706 | 5347 | 2026-08-09T20:37:50.987891-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-018 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/GC COSMOLOGY.xlsx | 30361c65411e94af8d7daa07f6e2b7d5129d177a | 598503ea6918fc2548fc6972669e95c413535f80813e02bfe4cae31c57e9abd4 | 5391 | 2026-08-09T20:37:51.036448-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-019 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.2/GC FIELDS/GC FIELDS.xlsx | 601618162437d95bcd4399d41ef0076699578af0 | 5e279f2605dd0136e36ce4015ecfee760e6c573f407316c2dd4c4cce3a3aeeab | 6334 | 2026-08-09T20:37:51.090084-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-020 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.2/GC INDUSTRY/GC INDUSTRY.xlsx | 0f5396f3046cb7a450890eb9ad320dd07ca5097b | bc167bb1535fa62347068043c40d8d718f09118e8390e9e8952ed98139463df7 | 4767 | 2026-08-09T20:37:51.187967-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-021 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.2/GC MUSIC ERAS/GC MUSIC ERAS.xlsx | f600d76ec6c6f985cec7e7db32d3f5c47dd7abc8 | 39d785ecf3610a80c5dcc79d9eace389d10ee659e3ae0597df70662b82e4d39c | 4767 | 2026-08-09T20:37:51.218441-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-022 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.2/GC MUSIC GENRES/GC MUSIC GENRES.xlsx | 71da6e37649058982471d5b9b1207fd9e486cdab | 9689d29f0c9114f090e07886017663e9d88606530e52d5d52927214e6fd02008 | 5298 | 2026-08-09T20:37:51.260975-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-023 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.2/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx | 624b9a57c50ced7d70cb90fd68ec7dc88cd53c48 | 76ae1a2c769afdb38110c2f4e8224028966307b87630d8352506538e8dfa7622 | 4966 | 2026-08-09T20:37:51.316722-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-024 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.4/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | 9a663b1cd225656c26e492b12b2658ae0e93b7bc | 60385bdc266c69c9b58c595153d107c2a4b25144100a61384570323273358d9f | 6770 | 2026-08-09T20:37:51.353443-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-025 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.4/GC MILITARY/GC MILITARY.xlsx | abc869bda08e652fe6363602a878591baf2fe6e8 | 9834044eb1c2e6e8bf532a72755a27f0382a7182591bbdb049f02eaa5d1f753e | 5929 | 2026-08-09T20:37:51.496934-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-026 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | 8072921d52fa3b4625325428bf073c8df51e0bd9 | 794d8566f412055e7e3783646cb5246329486d439e8d7995f4b35e2a7707ae9d | 5885 | 2026-08-09T20:37:51.570329-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-027 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx | 9fd1bdec40468e1c77596d4ef6ce645b253b61ae | 78c9865ad061478d64a0049f5a041ba368312d8e622c8802f8e26d2a4311f401 | 5167 | 2026-08-09T20:37:51.696052-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-028 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.4/GC USA/GC USA.xlsx | b488a2a7018e2ed87872ba5326866cb2f7d3e555 | b865fde0239863542830d2a7acce3c83f0dd7d71442e1dcd1423f65004078fdf | 4728 | 2026-08-09T20:37:51.748523-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-029 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.5/GC AI/GC AI.xlsx | fdab049b799e0183be1fbb9ed043affbcd146075 | 2df075055fe5ef29c07e7cd9252c784ba45bf15652dd3738eb82d3b3fbb7ae74 | 5488 | 2026-08-09T20:37:51.778659-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-030 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.5/GC EXPERIMENTAL/GC EXPERIMENTAL.xlsx | fea0b226be3c56dc25ab912f3b3ee885ea2e6d12 | 14fbe50d51812f495ac894e7f1ffd62416eb4dbc0eb7636bd86abe1272c086d0 | 5871 | 2026-08-09T20:37:51.821864-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-031 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.5/GC FIELDS/GC FIELDS.xlsx | 1176f50defbd1210a037d2b4363e9567387e4998 | c5d901011a614d0a42743344f0b7324304d7008d151fdbcba6dc24f571adcd18 | 4845 | 2026-08-09T18:25:18.700197-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-032 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.5/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | 548c6ffa8480b07ba5beba24318be2fe53fd4bd5 | 59cae9ce67be9b7a73a34bed68827361000912e0678b79a2c73f0ceb3a87ece2 | 5064 | 2026-08-09T20:37:51.889998-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-033 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.5/GC TECHNOLOGY/GC TECHNOLOGY.xlsx | db5875b29096099c80b25f46701c9ccc952bae9c | 439cedfc34dc28e62c243bfad0cc0974b201f41c47fc5e722cf2ec6efa5867f5 | 5568 | 2026-08-09T20:37:51.937477-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-034 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.6/GC AI/GC AI.xlsx | 97135145e375855f05b0cf7c458fe7f891befa72 | 2cf2ab6f894094b58d58c30ee8d4aed9a8e46a5139ab500fb58c786065bc1c0c | 5719 | 2026-08-09T20:37:51.996726-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-035 | EXCLUDED_REFERENCE | GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx | 67dce194df5b4d1f54e96f0bef2891265cf92575 | 231a4fa48dd54103a6f39a0c2b7bfcac64d6c5f9575c56c8f13f88c164dcf853 | 9507 | 2026-08-10T22:34:36.001763-04:00 | PASS | True | CLEAR — REFERENCE-MATCHING |
| WB-036 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.6/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | 5c36b8c50aa0f819f93438c4a121b64294df0e89 | 551a096c7fae10bea0cfdd59346ab4d162c5c663f987ad7176e3c219d2aded8d | 4515 | 2026-08-09T18:25:18.908244-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-037 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx | 5bcf8c09ddbc59c8d6542a2125b81ee58000e7af | 2dadc3a1e555b3d0d31af2a8af350f1a201ca50db923c82f2c7e7c03387483fd | 5553 | 2026-08-09T16:56:14.775611-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-038 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx | 3a179b030215cc72e156f63a4e428f1b9ea7d4bd | ea395b9c161621fd09378b7c24eaa3d343551cf9e44ff2b69f3691667d4098ec | 6042 | 2026-08-09T20:37:52.077177-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-039 | EXCLUDED_REFERENCE | GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx | fd212209e382428ea29c085f21664f39da030ec3 | b718997047ae1a6a8ea40a8639336840d91f9fbcb7b483298f68ff5c166a6150 | 5394 | 2026-08-10T22:34:36.002505-04:00 | PASS | True | CLEAR — REFERENCE-MATCHING |
| WB-040 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.6/GC QUANTUM/GC QUANTUM.xlsx | e942cfea37bcdeab62f23326260dfb7b38524485 | 79b7496ee4e675785298fd7fceaf4658404bac86787dca125cc4e0e30e7d1d54 | 6029 | 2026-08-09T20:37:52.237907-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-041 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | e2cdcd754de6b2d5e0b9e5247e047cf26f338d5e | fe530ba83cc15e7d56704d102966453212485038ed6124ac1b4a7de9ade7ae90 | 12128 | 2026-08-09T15:29:54.086711-04:00 | PASS | True | EXCLUDED — UNSUPPORTED OR HIGH RISK |
| WB-042 | PROPOSED_43 | GC TEXT FILES/GC GPT-5.6/GC TECHNOLOGY/GC TECHNOLOGY.xlsx | 9bd7cbab7dd95718b020bb8d5077a726913be5d7 | e11e631f8921ee9e9293511360cc9095cd27ef8654de757647192cb4f8485f1d | 5704 | 2026-08-09T20:37:52.338609-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-043 | PROPOSED_43 | GC TEXT FILES/GC GPT-OSS-20B/GC COSMOLOGY/GC COSMOLOGY.xlsx | 74ea60557bc1357fd390a783e77a1b574a3da71a | 1361c47fef972e74e16b10e90fb093c9405b2cfe4402b9bfd5e5bcf517af7e59 | 5755 | 2026-08-09T20:37:52.425757-04:00 | PASS | True | CLEAR — PILOT-MATCHING |
| WB-044 | PROPOSED_43 | GC TEXT FILES/GC GPT-OSS-20B/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | 762fca08762053ce8740532d1113be838149185e | b080798f57f4d012b6e6c1d2f7500fd7c707c90fa8aa590202628a6fff496fbd | 5099 | 2026-08-09T20:37:52.502595-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |
| WB-045 | PROPOSED_43 | GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | 0a6e46c9448d3ff18b5f9394105e3d280e663415 | 8d00937a7ef00e315e9fd8239ca76f1b9d46fd3bd5de41308ff41414502e6a72 | 7249 | 2026-08-09T20:37:52.543633-04:00 | PASS | True | CONDITIONAL — ADDITIONAL PILOT REQUIRED |

## Final archive and preservation verification

- Finalized: `2026-08-13T12:29:24-04:00` (`2026-08-13T16:29:24Z`)
- Authorized archive folder created: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY ROLLOUT PREFLIGHT AUDIT - 2026-08-13`
- Temporary workspace removal: **COMPLETED**; the exact temporary path was confirmed absent after cleanup.
- Repository branch and baseline: `main` at `8c05994e67939f86056f58610e1d07fd901d21e6`; local and live `origin/main` matched.
- Git index: no staged paths.
- Tracked worktree: no changes.
- Git status: only this additive, untracked audit folder.
- Existing tracked `GC ARCHIVE` records: unchanged.
- `GC TEXT FILES` tracked content, including all transcripts: unchanged.
- All 45 active workbook identities: preserved on SHA-256, byte count, modification time, device/inode, mode, BSD flags, ownership, extended attributes, and Git object.
- Microsoft Excel process and workbook lock files: none detected.
