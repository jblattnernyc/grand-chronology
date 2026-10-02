# Excel Controller Qualification and Failed-Batch Evidence — Closeout

Prepared: October 2, 2026 (America/New_York).
Owner: John Blattner. Prepared by: Codex.
Document status: ACCEPTED BY JOHN BLATTNER — October 2, 2026.
Source checkpoint: accession and subsequent cleanup AUTHORIZED; execution results are recorded separately in the collection-level ACCESSION_REPORT.md.

## Scope and authorization

John Blattner accepted this closeout on October 2, 2026 and expressly authorized retaining the four compiled AppleScripts as historical controller evidence for this accession, excluding `.DS_Store`, moving both Excel evidence folders into the collection below, verifying placement, and then discarding the two named redundant folders. Runner Recovery must be preserved. Filesystem protection changes and Git staging, committing, and pushing are not authorized by this instruction.

The owner's instruction is recorded verbatim:

> I accept the closeout and approve retaining the four compiled AppleScripts as historical controller evidence for this accession. Record that decision, exclude `.DS_Store`, move both Excel evidence folders into the proposed archive collection, and verify placement. After successful placement, discard `GC-C01-ORDER1-20260813.NCDFww` and `GRAND CHRONOLOGY RECOVERY COPIES`. Preserve Runner Recovery.

These are legacy external work directories created for the August 13, 2026 Excel undertakings. This record does not retroactively designate them as new repository-root Active GC Project Workspaces. The current archival eligibility, acceptance, accession, and preservation boundaries govern any later placement.

Governing documents: [GC_GUIDELINES.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md>) (HISTORICAL PROJECT ARCHIVE; ACTIVE GC PROJECT WORKSPACES AND ARCHIVAL ACCESSION) and [AGENTS.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md>).

## Sources and accepted terminal dispositions

| Label | Original source folder | Accepted terminal disposition |
|---|---|---|
| BATCH | `/Users/john-blattner/Documents/GC-EXCEL-BATCH-STAGING-20260813.p8S2b3` | FAILED — SUPERSEDED; retained as historical execution evidence |
| REQUAL | `/Users/john-blattner/Documents/GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W` | COMPLETE WITHIN ORIGINAL ORDER 1 SCOPE — SUPERSEDED AS AN OPERATIONAL WORKSPACE; retained as qualification evidence |

Both undertakings used the recorded Git baseline `631310ee4609bbcf93ad1a757cf87e194cb5d470`. That is their historical baseline, not a statement of the repository's current revision. The owner accepted this closeout and its 65-file package, including all four compiled controllers and this closeout, with `.DS_Store` excluded.

## Historical outcome and preservation purpose

**BATCH.** The original campaign population was 41 workbooks. Its retained summary records 0 passing workbooks, 1 failed workbook, and 40 unprocessed workbooks. Order 1 exhausted three fresh treatment attempts; the instrumented third attempt localized AppleScript error -1728 to `EXACTLY_ONE_SAVE`. The campaign stopped before later orders. All four retained workbook copies still have the source-baseline checksum, consistent with the recorded absence of an accepted saved treatment. Historical records report active-source preservation as PASS. Preserve this failed execution to explain the controller defect, systemic stop, and need for subsequent requalification.

Evidence: [BATCH_SUMMARY.md](BATCH_SUMMARY.md), [FINAL_GATE.json](FINAL_GATE.json), [batch_manifest.json](batch_manifest.json), and the logs under `ORDER-01_C01_GC-GPT-4-1-AI/attempts`.

**REQUAL.** Its authorized population was Order 1 alone. The first attempt completed one save but native readback found each column width five points above its documented target. The second fresh treatment corrected the width translation. Historical records report package, semantic, native, visual, and final-preservation checks as PASS and confirm that Order 2 was not processed. The accepted treatment is `attempt-2/treatment.xlsx` (9,503 bytes; SHA-256 `a71bd530e2ddb480d87d6b99e4078d9f6a5f4993fe3008a08f01631985d922e6`). Preserve both attempts, their diagnostic evidence, controller artifacts, and screenshots as the record of a completed qualification within that limited scope. This qualification did not itself perform active-workbook replacement.

Evidence: [REQUALIFICATION_SUMMARY.md](../GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W/REQUALIFICATION_SUMMARY.md), [CAMPAIGN_MANIFEST.json](../GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W/CAMPAIGN_MANIFEST.json), [FINAL_GATE.json](../GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W/FINAL_GATE.json), and [POST_EVIDENCE_FINAL_CONFIRMATION.json](../GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W/POST_EVIDENCE_FINAL_CONFIRMATION.json).

The later [41-workbook staging campaign](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION - 2026-08-13.8AFCcr/CAMPAIGN_SUMMARY.md>) repeated Order 1 from fresh active-source copies and reported 29 passing, 6 failed, and 6 blocked workbooks. The later [six-representative diagnostic requalification](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY DIAGNOSTIC REQUALIFICATION - 2026-08-13.RRLeCq/CAMPAIGN_SUMMARY.md>) is a separate undertaking. The [August 24 simplified direct rollout completion report](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY SIMPLIFIED DIRECT ROLLOUT COMPLETION REPORT - 2026-08-24.md>) documents subsequent completion of the substantive workbook rollout and closure of unused reconciliation-audit authority. This closeout creates no continuing authority to resume any earlier campaign.

Continuing active source for this collection: none. The retained controllers are historical experimental source and artifacts. Later archived controller code reads the original REQUAL `state.json`; that historical dependency explains the external path references. Preserve those references as execution provenance and use the source-to-destination mapping below. Do not rewrite existing archived scripts or operate them as active tools.

## Current preparation checks and limitations

- All 64 substantive preexisting files match the checksums recorded in the later campaign's historical prior-evidence inventory: 23 BATCH files and all 41 REQUAL files.
- All 28 JSON records parse successfully. All 7 workbook packages pass ZIP/CRC integrity checks. These observations establish file readability and package integrity, not a new Excel qualification.
- The two sources are ordinary directories; the current file inventory contains no symbolic links or special files. No application bundles, disk images, dependency directories, or current Python cache/bytecode artifacts were found in the two source trees.
- A targeted check of 51 text files for selected OpenAI/GitHub secret formats, AWS access-key identifiers, and private-key headers found no matches. It is not an exhaustive credential audit and does not cover every possible secret or binary container.
- Native Excel, historical Python/AppleScript controllers, and original visual validation were not rerun for preparation. Historical PASS results above are attributed to the preserved records.
- Original macOS extended attributes and complete filesystem metadata preservation are not certified. New-file creation necessarily changes the containing directory's metadata; existing file contents, modes, modification times, and flags are checked separately.

Checksum reference: [PRIOR_EVIDENCE_PRESERVATION_BASELINE.jsonl](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION - 2026-08-13.8AFCcr/PRIOR_EVIDENCE_PRESERVATION_BASELINE.jsonl>); SHA-256 `7551056bdd2cfb9c9466368843f7326e43cbf59d16f93f11e5355dc987355a71`. It also lists a historical BATCH Python cache and bytecode file that were already absent at preparation. The current BATCH `.DS_Store` has no matching substantive baseline entry. During preparation, its modification time changed while its contents, size, mode, and flags matched the initial observation; no preparation operation wrote that file. Its volatile Finder metadata is not a substantive preservation criterion. No removal occurred during preparation; the owner has now authorized its exclusion before movement.

## Accepted inventory and exclusions

| Source | Preexisting files | Preexisting logical bytes | Accepted original files | Finder-metadata exclusions |
|---|---:|---:|---:|---:|
| BATCH | 24 | 11,409,920 | 23 | 1 |
| REQUAL | 41 | 2,151,567 | 41 | 0 |

The detailed inventory below covers all preexisting files at preparation. The accepted package comprises 64 original evidence files plus this updated `BATCH/CLOSEOUT.md`: 65 files total. All four compiled controllers are included. `.DS_Store` is excluded. The final accepted inventory and placement verification are recorded separately at collection level.

Preserve the experimental workbook copies even when their bytes duplicate the baseline: their placement within individual attempts is evidentiary. Record any later authorized exclusion explicitly; do not alter original reports or historical inventories to conceal it.

### Compiled AppleScript decision — accepted

John Blattner expressly approved retaining the four `.scpt` files below as historical controller evidence for this accession on October 2, 2026. This scoped decision resolves their eligibility for this collection; it does not authorize execution, further development, or a general exemption for generated bytecode or disposable build products. Preserve their exact original bytes alongside their readable `.applescript` sources.

During the preceding October 2 read-only review, decompilation produced application-dictionary substitutions and did not establish exact text equivalence with the readable sources. No semantic equivalence or byte-identical reproducibility is claimed. No compilation or execution is required merely to complete this disposition.

| Recorded compiled artifact | Bytes | SHA-256 |
|---|---:|---|
| `excel_environment_probe.scpt` | 9,508 | `87f66051d3fa2c7b38444840728872ca8c7c0e615c93ea9659e06d1027ca33b6` |
| `excel_readback.scpt` | 33,390 | `260d5db727f6cd6cb4509fa1d02b491c7053152aa5a3459394cf7eb05a146885` |
| `excel_treatment.scpt` | 26,204 | `1763d1d30480888664db712c924e69d516cc8edf8fade7ee33578be370283dff` |
| `excel_treatment_retry2.scpt` | 29,626 | `68bdc0ebf68fe4a44bbed025ea0dadbc412ae588c9b31683d2e06d9b8fbb21b4` |

### Detailed BATCH inventory

| Relative path | Bytes | Accepted disposition |
|---|---:|---|
| `.DS_Store` | 6,148 | Exclude before movement; owner authorized |
| `BATCH_SUMMARY.md` | 6,548 | Retain |
| `FINAL_GATE.json` | 3,688 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/WORKBOOK_LOG.json` | 641 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/WORKBOOK_LOG_RESUME_3.json` | 659 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/WORKBOOK_LOG_RESUME_4.json` | 682 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/attempts/attempt-1/excel_treatment.log` | 621 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/attempts/attempt-1/treatment.xlsx` | 5,571 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/attempts/attempt-2/excel_treatment.log` | 640 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/attempts/attempt-2/treatment.xlsx` | 5,571 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/attempts/attempt-3/excel_treatment.log` | 663 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/attempts/attempt-3/treatment.xlsx` | 5,571 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/evidence/source_package.json` | 3,580 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/evidence/source_semantic.json` | 215,223 | Retain |
| `ORDER-01_C01_GC-GPT-4-1-AI/source_reference_UNOPENED.xlsx` | 5,571 | Retain |
| `PREFLIGHT.json` | 2,772 | Retain |
| `addin_probe.applescript` | 574 | Retain |
| `batch_manifest.json` | 98,765 | Retain |
| `campaign.py` | 70,310 | Retain |
| `campaign_state.json` | 10,946,710 | Retain |
| `excel_readback.applescript` | 9,060 | Retain |
| `excel_save.applescript` | 8,875 | Retain |
| `ui_probe.applescript` | 1,570 | Retain |
| `workbook_status.csv` | 9,907 | Retain |

### Detailed REQUAL inventory

| Relative path | Bytes | Accepted disposition |
|---|---:|---|
| `CAMPAIGN_MANIFEST.json` | 2,335 | Retain |
| `FINAL_GATE.json` | 2,273 | Retain |
| `POST_EVIDENCE_FINAL_CONFIRMATION.json` | 967 | Retain |
| `REQUALIFICATION_SUMMARY.md` | 1,584 | Retain |
| `TEMPORARY_METADATA_OBSERVATIONS.json` | 2,161 | Retain |
| `WORKBOOK_STATUS.csv` | 1,026 | Retain |
| `attempt-1/excel_readback_failure_diagnostic.log` | 1,331 | Retain |
| `attempt-1/excel_treatment.log` | 361 | Retain |
| `attempt-1/native_readback_failure_diagnostic.json` | 959 | Retain |
| `attempt-1/native_visual.png` | 189,190 | Retain |
| `attempt-1/package_comparison.json` | 5,888 | Retain |
| `attempt-1/semantic_comparison.json` | 327,316 | Retain |
| `attempt-1/treatment.xlsx` | 9,507 | Retain |
| `attempt-1/treatment_package.json` | 4,590 | Retain |
| `attempt-1/treatment_semantic.json` | 196,546 | Retain |
| `attempt-2/excel_readback.log` | 996 | Retain |
| `attempt-2/excel_treatment.log` | 361 | Retain |
| `attempt-2/native_readback.json` | 1,671 | Retain |
| `attempt-2/native_visual.png` | 189,461 | Retain |
| `attempt-2/package_comparison_detailed.json` | 877 | Retain |
| `attempt-2/package_comparison_initial_classifier.json` | 5,888 | Retain |
| `attempt-2/semantic_comparison_detailed.json` | 1,003 | Retain |
| `attempt-2/semantic_comparison_initial_classifier.json` | 326,755 | Retain |
| `attempt-2/treatment.xlsx` | 9,503 | Retain |
| `attempt-2/treatment_package.json` | 4,590 | Retain |
| `attempt-2/treatment_semantic.json` | 196,540 | Retain |
| `excel_environment_probe.applescript` | 2,054 | Retain |
| `excel_environment_probe.log` | 144 | Retain |
| `excel_environment_probe.scpt` | 9,508 | Retain; owner-approved historical controller evidence |
| `excel_readback.applescript` | 6,633 | Retain |
| `excel_readback.scpt` | 33,390 | Retain; owner-approved historical controller evidence |
| `excel_treatment.applescript` | 6,269 | Retain |
| `excel_treatment.scpt` | 26,204 | Retain; owner-approved historical controller evidence |
| `excel_treatment_retry2.applescript` | 6,297 | Retain |
| `excel_treatment_retry2.scpt` | 29,626 | Retain; owner-approved historical controller evidence |
| `requalify.py` | 36,060 | Retain |
| `retry_order1.py` | 26,797 | Retain |
| `source_package.json` | 3,546 | Retain |
| `source_reference_UNOPENED.xlsx` | 5,571 | Retain |
| `source_semantic.json` | 192,641 | Retain |
| `state.json` | 283,148 | Retain |

## Authorized accession and source mapping

Approved collection root: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONTROLLER QUALIFICATION AND FAILED-BATCH EVIDENCE - 2026-08-13`.

| Original source | Approved member destination |
|---|---|
| `/Users/john-blattner/Documents/GC-EXCEL-BATCH-STAGING-20260813.p8S2b3` | `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONTROLLER QUALIFICATION AND FAILED-BATCH EVIDENCE - 2026-08-13/GC-EXCEL-BATCH-STAGING-20260813.p8S2b3` |
| `/Users/john-blattner/Documents/GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W` | `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONTROLLER QUALIFICATION AND FAILED-BATCH EVIDENCE - 2026-08-13/GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W` |

`CLOSEOUT.md` travels inside the BATCH member. Both original folder names and the original substantive filenames and bytes remain intact. The collection name identifies the August 13 undertaking; 2026 is the accession year. Reconfirm the final accepted inventory and absence of exact or case-only collisions immediately before movement.

Owner acceptance, compiled-controller eligibility, Finder-metadata exclusion, movement, verification, and the conditional cleanup are now expressly authorized. After verified placement, the accepted records become immutable. Filesystem protection changes and Git staging, committing, and pushing remain separate operations without authority in this instruction. No remote protection of this addition is claimed before a successful push.

## Related redundant copies — authorized after verified placement

**C01 copies.** `/Users/john-blattner/Documents/GC-C01-ORDER1-20260813.NCDFww` contains only `C01_ORDER1_SOURCE_BASELINE.xlsx` and `C01_ORDER1_TREATMENT.xlsx`, each 5,571 bytes, each SHA-256 `c9fc40f46ac0512f31cf81480365c8ecd32d3af6204382542e95fefc10afb982`. Their bytes match the tracked [archived Order 1 source baseline](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION - 2026-08-13.8AFCcr/order-01-C01-GC-GPT-4-1-AI/source-reference-UNOPENED.xlsx>). Their original names, paths, checksums, and then-observed metadata are separately recorded in the historical prior-evidence inventory. The owner authorizes discarding this exact redundant external folder after successful Excel evidence placement and verification.

**GC FIELDS recovery.** `/Users/john-blattner/Documents/GRAND CHRONOLOGY RECOVERY COPIES` contains one workbook at `GC GPT-5.6/GC FIELDS/GC FIELDS PRE-REPLACEMENT RECOVERY - 2026-08-09 - 5636c00e/GC FIELDS.xlsx`: 5,478 bytes; SHA-256 `5636c00ebc775a9d8b83824e5ac6666cdd4034445e1d0574040435d150f0bf85`. Its bytes exactly match `GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx` in local Git commit `f21d31ad8089d0d3243687f6306cdbb443f9eeed`, which is an ancestor of the locally recorded `origin/main`. The August 9 formatting inventory also records this checksum. The owner authorizes discarding this exact redundant external recovery folder after successful Excel evidence placement and verification. No fresh GitHub recovery test or complete macOS-metadata reconstruction is claimed.

**Runner recovery.** `/Users/john-blattner/Documents/Grand Chronology Runner Recovery` is outside this Excel closeout's accepted-content inventory and cleanup proposal. Retain it for its current rollback purpose. This task grants no authority to modify it.

## Accepted source checkpoint and execution record

This closeout records the accepted outcome and authority before movement. Verify all placed contents against the final accepted inventory and confirm both original source paths are absent before deleting either redundant folder. Record actual placement, cleanup, and Runner Recovery preservation results as new collection-level evidence in `ACCESSION_REPORT.md`; do not revise this accepted closeout after verified placement.

Preparation preserves existing source records and historical archive records. No transcript, active workbook, application source, SQLite database, public-edition file, or personal application state is changed. Git inspection during preparation is read-only; the preexisting untracked repository folder `GC GPT 5.6 CLOSEOUT - 2026-09-22` remains unrelated.

