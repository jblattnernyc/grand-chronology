# Historical Evidence Review

## Method

This review searched the existing `GC ARCHIVE/GC 2026` tree for workbook editing, migration, Numbers conversion, native Excel measurement or saving, preservation, formatting, AppleScript, add-ins/task panes, OOXML comparison, replacement, validation, and failures or inconclusive outcomes. The new audit folder was absent during this review and is excluded from the historical population. No archived script or application was executed.

Documented facts below are attributed to the records. Present applicability statements are audit judgments. Historical authorizations are closed and do not authorize current operations.

| Date | Record | Git object | SHA-256 | Operation | Documented result | Present applicability |
|---|---|---|---|---|---|---|
| 2026-07-04 | GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_migration_report_2026-07-04.md | d83d5efc6c9db53229cda367050118952a65707d | eb7452a7b8efd2bef50eecc815d51feaa65759a6647599fdd08afca6fafbbd9c | Exported 42 preserved Apple Numbers sources to .xlsx with Apple Numbers, archived the Numbers originals, and reported 42 successful validations. | Successful migration; no formulas or error cells reported. Folder immutable flags were changed under that operation's authorization. | Partially analogous. It establishes workbook provenance and the need for source/archive hashes, but it used Apple Numbers rather than the proposed native-Excel save method. |
| 2026-07-05 | GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_post_migration_final_review_2026-07-05.md | 9f84e54aabeff12bc3074f7926134c876f6ae563 | 13b93f54fd57a06d28102f91ca2bb20862c3f2e83365c872216bbd4df610c4ce | Reviewed migration fidelity, package readability, transcript accounting, and one later legitimate workbook update. | Successful with documented historical-schema and post-migration-update caveats. | Partially analogous. It supports current historical-schema distinctions but predates the present 45-workbook population and current formatting state. |
| 2026-07-08 | GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_path_normalization_2026-07-08.md | bb6bc15697bf38a01e1c91bc73382423aba49d95 | 402f1d510097b5d4c9d46ef35ebe5ecea7b384f4c49d4490a0d944f8192f2dfc | Documented Excel's failure to resolve a colon-bearing workbook path and an authorized path-only normalization. | Successful path correction without workbook-byte changes. | Directly applicable as a path-identity stop condition; it does not validate workbook saving or formatting. |
| 2026-07-09 | GC ARCHIVE/GC 2026/GC SPREADSHEET NORMALIZATION 2026-07-09/VALIDATION_REPORT.md | 1a1fbfca8913379e61fdd44483674698d330c47f | ba808a4e3739adcdf56692a61eba007c40895026c8fa3c6143bc162170149959 | Normalized colors, wrapping, row heights, and table boundaries across 44 workbooks and renamed two active workbooks. | Reported PASS for content preservation and visual review. | Partially analogous. It demonstrates corpus-wide formatting and validation, but it used a different writing method and does not qualify a native-Excel one-save workflow. |
| 2026-07-18 | GC ARCHIVE/GC 2026/2026-07-18-Grand_Chronology_XLSX_Index_Maintenance_Assessment.md | c728c58ec8b9c2722c6cd428f6c2fd4ae19fdab9 | c2b4d3109afb372b45552e4ead768321b7312e1fc7a514f6ba92df82f034a33e | Performed a read-only planning assessment of safe .xlsx index maintenance and recommended plan/apply separation, staging, hashes, backup, semantic comparison, and stop conditions. | Advisory; no implementation performed. | Directly applicable for preservation controls, but its counts and several policy statements are historical snapshots and do not supersede current authority. |
| 2026-07-18 | GC ARCHIVE/GC 2026/2026-07-18-Manual_vs_Automated_XLSX_Index_Maintenance_Report.md | 803e760699d850a7f5957e8ec93a7440b3694309 | a9a5d860d5e7ded32781ec45df9a05e2341f4dadebf6325a106c0e6ea2223abe | Compared manual Excel maintenance with programmatic alternatives and recommended Codex-assisted read-only extraction plus manual Excel entry for routine metadata updates. | Advisory; no implementation or methodology change. | Partially analogous. It supports native-application fidelity and explicit authorization but concerns value entry rather than the present formatting rollout. |
| 2026-08-09 | GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09/README.md | 445ce72dfeb3ae321ffe821d3e4621ccd7e85eee | a2868d2285214de4df8f189815f254b65a831ad90c493d5754b4ccfdab968a55 | Inventoried nine GPT-5.6 workbooks using OOXML, openpyxl, and the bundled artifact runtime; rendered and reviewed complete ranges. | Read-only inventory completed; no source workbook was modified. | Directly relevant to GPT-5.6 layout history, but its pilot classifications did not establish the current web-extension/task-pane risk now directly visible in two packages. |
| 2026-08-09 | GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY REPORT - 2026-08-09.md | e94098a0493fdd2ab8777ab4c0f980befa84679f | c4eeabf3246885ba8fce5234a15bab024d5a6937da6c67ceb3c2cb7d26475d16 | Reported nine readable GPT-5.6 workbooks, two schema families, no formulas, and a formatting-normalization proposal. | Concluded that uniformity, not readability damage, was the principal issue. | Partially analogous. It supplies historical formatting evidence; its rendered evidence was not native Excel and its package-risk conclusion is not controlling for this audit. |
| 2026-08-09 | GC ARCHIVE/GC 2026/GC WORKBOOK FORMATTING ROLLOUT - 2026-08-09/README.md | 3b3d7773c7290082292052a9b276565d5589be3e | 7a6bba68950870c3cd335fa9aff7788387a67371d72df5e007c2e756341725da | Applied semantic widths, wrapping, Topic bolding, and row-height formatting to 42 of 45 workbooks using the bundled artifact runtime, with narrow OOXML restoration of frozen-pane metadata. | Reported complete staged, semantic, visual, and active-replacement validation. | Highly analogous in scope but not in preservation method. It involved nonnative package rewriting and therefore does not qualify the proposed external-AppleScript one-save method. |
| 2026-08-09 | GC ARCHIVE/GC 2026/GC WORKBOOK NATIVE EXCEL LEGIBILITY CORRECTION - 2026-08-09/README.md | 78a517b95717ab173d9ba64a25f7e4561a43fe33 | 7e9176602a6b484ba7155b8c995a48fa1d62f2fb57b2b243add2fccdcaba84b5 | Measured 649 body rows in native Excel through OfficeJS and applied only necessary height increases to 40 workbooks through the bundled artifact runtime. | Reported PASS for semantic, package, active, and visual validation. | Directly relevant to native AutoFit behavior, but it was not a native-Excel save workflow and does not test external AppleScript serialization. |
| 2026-08-10 | GC ARCHIVE/GC 2026/GC GPT-5.6 REFERENCE WORKBOOK FORMATTING ADOPTION - 2026-08-10/README.md | aeda5dee847db32cbde4e53bc6a292fbc862bf95 | 1eb59ac01a16af244051b40acb5b8aa511eacde1c3157a19f5009b78913353c0 | Adopted COSMOLOGY and MUSIC as GPT-5.6 references after native Excel measurement, detected task-pane contamination in one temporary save, and reconstructed staged packages from exact Git baselines before replacement. | Successful reference adoption; the temporary contaminated MUSIC save was rejected. The active source package state was otherwise preserved. | Directly applicable to add-in contamination and package-comparison risks. It used package reconstruction and prior operational authority that this audit does not repeat or extend. |

## 2026-07-04 — `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_migration_report_2026-07-04.md`

- Git object: `d83d5efc6c9db53229cda367050118952a65707d`
- SHA-256: `eb7452a7b8efd2bef50eecc815d51feaa65759a6647599fdd08afca6fafbbd9c`
- First/current recorded Git commit in this checkout: `14cb996dcda10268befee5da2a47861324efa020` at `2026-07-25T00:50:58-04:00`
- Documented operation: Exported 42 preserved Apple Numbers sources to .xlsx with Apple Numbers, archived the Numbers originals, and reported 42 successful validations.
- Documented outcome: Successful migration; no formulas or error cells reported. Folder immutable flags were changed under that operation's authorization.
- Present-audit assessment: Partially analogous. It establishes workbook provenance and the need for source/archive hashes, but it used Apple Numbers rather than the proposed native-Excel save method.

## 2026-07-05 — `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_post_migration_final_review_2026-07-05.md`

- Git object: `9f84e54aabeff12bc3074f7926134c876f6ae563`
- SHA-256: `13b93f54fd57a06d28102f91ca2bb20862c3f2e83365c872216bbd4df610c4ce`
- First/current recorded Git commit in this checkout: `14cb996dcda10268befee5da2a47861324efa020` at `2026-07-25T00:50:58-04:00`
- Documented operation: Reviewed migration fidelity, package readability, transcript accounting, and one later legitimate workbook update.
- Documented outcome: Successful with documented historical-schema and post-migration-update caveats.
- Present-audit assessment: Partially analogous. It supports current historical-schema distinctions but predates the present 45-workbook population and current formatting state.

## 2026-07-08 — `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_path_normalization_2026-07-08.md`

- Git object: `bb6bc15697bf38a01e1c91bc73382423aba49d95`
- SHA-256: `402f1d510097b5d4c9d46ef35ebe5ecea7b384f4c49d4490a0d944f8192f2dfc`
- First/current recorded Git commit in this checkout: `14cb996dcda10268befee5da2a47861324efa020` at `2026-07-25T00:50:58-04:00`
- Documented operation: Documented Excel's failure to resolve a colon-bearing workbook path and an authorized path-only normalization.
- Documented outcome: Successful path correction without workbook-byte changes.
- Present-audit assessment: Directly applicable as a path-identity stop condition; it does not validate workbook saving or formatting.

## 2026-07-09 — `GC ARCHIVE/GC 2026/GC SPREADSHEET NORMALIZATION 2026-07-09/VALIDATION_REPORT.md`

- Git object: `1a1fbfca8913379e61fdd44483674698d330c47f`
- SHA-256: `ba808a4e3739adcdf56692a61eba007c40895026c8fa3c6143bc162170149959`
- First/current recorded Git commit in this checkout: `14cb996dcda10268befee5da2a47861324efa020` at `2026-07-25T00:50:58-04:00`
- Documented operation: Normalized colors, wrapping, row heights, and table boundaries across 44 workbooks and renamed two active workbooks.
- Documented outcome: Reported PASS for content preservation and visual review.
- Present-audit assessment: Partially analogous. It demonstrates corpus-wide formatting and validation, but it used a different writing method and does not qualify a native-Excel one-save workflow.

## 2026-07-18 — `GC ARCHIVE/GC 2026/2026-07-18-Grand_Chronology_XLSX_Index_Maintenance_Assessment.md`

- Git object: `c728c58ec8b9c2722c6cd428f6c2fd4ae19fdab9`
- SHA-256: `c2b4d3109afb372b45552e4ead768321b7312e1fc7a514f6ba92df82f034a33e`
- First/current recorded Git commit in this checkout: `14cb996dcda10268befee5da2a47861324efa020` at `2026-07-25T00:50:58-04:00`
- Documented operation: Performed a read-only planning assessment of safe .xlsx index maintenance and recommended plan/apply separation, staging, hashes, backup, semantic comparison, and stop conditions.
- Documented outcome: Advisory; no implementation performed.
- Present-audit assessment: Directly applicable for preservation controls, but its counts and several policy statements are historical snapshots and do not supersede current authority.

## 2026-07-18 — `GC ARCHIVE/GC 2026/2026-07-18-Manual_vs_Automated_XLSX_Index_Maintenance_Report.md`

- Git object: `803e760699d850a7f5957e8ec93a7440b3694309`
- SHA-256: `a9a5d860d5e7ded32781ec45df9a05e2341f4dadebf6325a106c0e6ea2223abe`
- First/current recorded Git commit in this checkout: `14cb996dcda10268befee5da2a47861324efa020` at `2026-07-25T00:50:58-04:00`
- Documented operation: Compared manual Excel maintenance with programmatic alternatives and recommended Codex-assisted read-only extraction plus manual Excel entry for routine metadata updates.
- Documented outcome: Advisory; no implementation or methodology change.
- Present-audit assessment: Partially analogous. It supports native-application fidelity and explicit authorization but concerns value entry rather than the present formatting rollout.

## 2026-08-09 — `GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09/README.md`

- Git object: `445ce72dfeb3ae321ffe821d3e4621ccd7e85eee`
- SHA-256: `a2868d2285214de4df8f189815f254b65a831ad90c493d5754b4ccfdab968a55`
- First/current recorded Git commit in this checkout: `7cb5374a5acf788a6dc174a2fa23bc1daba3a92f` at `2026-08-09T17:06:35-04:00`
- Documented operation: Inventoried nine GPT-5.6 workbooks using OOXML, openpyxl, and the bundled artifact runtime; rendered and reviewed complete ranges.
- Documented outcome: Read-only inventory completed; no source workbook was modified.
- Present-audit assessment: Directly relevant to GPT-5.6 layout history, but its pilot classifications did not establish the current web-extension/task-pane risk now directly visible in two packages.

## 2026-08-09 — `GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY REPORT - 2026-08-09.md`

- Git object: `e94098a0493fdd2ab8777ab4c0f980befa84679f`
- SHA-256: `c4eeabf3246885ba8fce5234a15bab024d5a6937da6c67ceb3c2cb7d26475d16`
- First/current recorded Git commit in this checkout: `7cb5374a5acf788a6dc174a2fa23bc1daba3a92f` at `2026-08-09T17:06:35-04:00`
- Documented operation: Reported nine readable GPT-5.6 workbooks, two schema families, no formulas, and a formatting-normalization proposal.
- Documented outcome: Concluded that uniformity, not readability damage, was the principal issue.
- Present-audit assessment: Partially analogous. It supplies historical formatting evidence; its rendered evidence was not native Excel and its package-risk conclusion is not controlling for this audit.

## 2026-08-09 — `GC ARCHIVE/GC 2026/GC WORKBOOK FORMATTING ROLLOUT - 2026-08-09/README.md`

- Git object: `3b3d7773c7290082292052a9b276565d5589be3e`
- SHA-256: `7a6bba68950870c3cd335fa9aff7788387a67371d72df5e007c2e756341725da`
- First/current recorded Git commit in this checkout: `d672009ffce6e7b5d43256efee71f5740ff1e2b5` at `2026-08-09T18:28:38-04:00`
- Documented operation: Applied semantic widths, wrapping, Topic bolding, and row-height formatting to 42 of 45 workbooks using the bundled artifact runtime, with narrow OOXML restoration of frozen-pane metadata.
- Documented outcome: Reported complete staged, semantic, visual, and active-replacement validation.
- Present-audit assessment: Highly analogous in scope but not in preservation method. It involved nonnative package rewriting and therefore does not qualify the proposed external-AppleScript one-save method.

## 2026-08-09 — `GC ARCHIVE/GC 2026/GC WORKBOOK NATIVE EXCEL LEGIBILITY CORRECTION - 2026-08-09/README.md`

- Git object: `78a517b95717ab173d9ba64a25f7e4561a43fe33`
- SHA-256: `7e9176602a6b484ba7155b8c995a48fa1d62f2fb57b2b243add2fccdcaba84b5`
- First/current recorded Git commit in this checkout: `59193a45e74c6f62be58e79ccd8f7163c6f5381a` at `2026-08-09T20:42:37-04:00`
- Documented operation: Measured 649 body rows in native Excel through OfficeJS and applied only necessary height increases to 40 workbooks through the bundled artifact runtime.
- Documented outcome: Reported PASS for semantic, package, active, and visual validation.
- Present-audit assessment: Directly relevant to native AutoFit behavior, but it was not a native-Excel save workflow and does not test external AppleScript serialization.

## 2026-08-10 — `GC ARCHIVE/GC 2026/GC GPT-5.6 REFERENCE WORKBOOK FORMATTING ADOPTION - 2026-08-10/README.md`

- Git object: `aeda5dee847db32cbde4e53bc6a292fbc862bf95`
- SHA-256: `1eb59ac01a16af244051b40acb5b8aa511eacde1c3157a19f5009b78913353c0`
- First/current recorded Git commit in this checkout: `8c05994e67939f86056f58610e1d07fd901d21e6` at `2026-08-10T22:39:14-04:00`
- Documented operation: Adopted COSMOLOGY and MUSIC as GPT-5.6 references after native Excel measurement, detected task-pane contamination in one temporary save, and reconstructed staged packages from exact Git baselines before replacement.
- Documented outcome: Successful reference adoption; the temporary contaminated MUSIC save was rejected. The active source package state was otherwise preserved.
- Present-audit assessment: Directly applicable to add-in contamination and package-comparison risks. It used package reconstruction and prior operational authority that this audit does not repeat or extend.


## Owner-supplied external-AppleScript pilot evidence

No existing repository record matching the supplied external-AppleScript pilot description was identified by filename/content searches for `external AppleScript`, `no-op control`, the reported point-width vector, or the reported serialization language. The pilot result therefore has no repository path, Git object, or archived artifact hash available to this audit.

The owner supplied the successful method and outcome as contextual evidence. The current audit independently verified the pilot source path and its exact Git object, SHA-256, byte count, sheet identity, range, schema, merge, freeze pane, formula absence, and clean package-object profile. The deleted temporary save outputs, native point read-backs, no-op control, and protected visual review were not independently reproducible under this authorization and remain explicitly owner-supplied facts.

## Failed, rejected, or limiting evidence

- The July 8 path record documents a valid workbook that Excel could not resolve because of a colon-bearing path; this supports fail-closed path checks.
- The August 10 reference adoption record documents a temporary native Excel save that introduced task-pane metadata into MUSIC; that output was rejected before active replacement. This is directly relevant to add-in inactivation and package-diff gates.
- The August 9 GPT-5.6 inventory used nonnative renders and did not establish a clean task-pane risk profile for all workbooks. Its conclusions are historical, not controlling.
- The present audit directly finds preexisting task-pane state in the active GPT-5.6 COSMOLOGY reference and GPT-5.6 DRAFTS workbook. This is not a modification failure during the audit; it is a current package condition.
