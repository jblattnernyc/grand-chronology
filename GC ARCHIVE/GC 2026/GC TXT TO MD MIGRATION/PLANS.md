# PLANS.md

## Purpose

This document preserves the canceled working plan for the Grand Chronology `.txt` to `.md` migration.

The canceled migration concerned original Grand Chronology `.txt` session exports located under:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-4`

The former goal was to replace the active legacy `.txt` corpus with Markdown exports from the original ChatGPT conversations, created with the Superpower ChatGPT Google Chrome extension, while preserving filenames, source provenance, and migration traceability.

## Cancellation Decision

Status: Canceled as of 2026-05-26.

The owner canceled the migration because some original GPT-4 ChatGPT conversations cannot be recovered and because the Grand Chronology project already accounts for preserved legacy `.txt` files, transitional timestamp conventions, and earlier export formats through its documentation, Verifier behavior, and SQLite index.

This cancellation freezes the migration workflow. Do not extract staged ZIP files, move Markdown exports into active transcript folders, retire original `.txt` files, delete staged ZIP files, or update rows as completed unless the owner approves a new replacement plan.

## Current Scope

Former total inventory: 263 original `.txt` files.

Current post-audit classification:

| Category | Count | Treatment |
|---|---:|---|
| Complete 35-user-turn `.txt` files | 142 | Historical official-session candidate set, but not actively migrating under the canceled plan |
| Legacy transitional or draft-like non-35-prompt `.txt` files | 121 | Preserve as legacy `.txt` material; not active replacement targets |
| Total original GPT-4 `.txt` files | 263 | Historical inventory only |

The former assumption that all 263 files were active migration candidates is superseded.

The working queue is:

`MANIFESTS/GC_TXT_TO_MD_MASTER_CHECKLIST_2026-05-25.csv`

The chronological reference list is:

`MANIFESTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.csv`

## Current Status

As of May 26, 2026:

1. The migration workspace has been created.
2. The master checklist has been created and sorted chronologically.
3. The chronological reference list has been created.
4. A migration-specific `AGENTS.md` has been created.
5. The first three Superpower ZIP exports have been staged and matched.
6. No transcript files have been extracted, moved, renamed, or edited.
7. The migration has been canceled and frozen.

Historical checklist status at freeze:

| Status | Count |
|---|---:|
| `zip_export_staged` | 3 |
| `pending_md_export` | 260 |

Historical match status at freeze:

| Status | Count |
|---|---:|
| `confirmed_zip_internal_md_match` | 3 |
| `not_started` | 260 |

## Governing Principles

1. Preserve original `.txt` filenames.
2. Preserve Superpower `.zip` filenames while staged.
3. Preserve internal Superpower `.md` filenames exactly.
4. Do not edit transcript content.
5. Match before extracting.
6. Extract only confirmed Markdown files.
7. Retire `.txt` files only after the corresponding `.md` file has been extracted, placed, and verified.
8. Update the master checklist after every material action.
9. Keep reports and manifests inside this migration workspace, not inside official transcript folders.

## Phase Plan

### Phase 1: Inventory and Planning

Status: Complete, then superseded by cancellation.

Tasks:

1. Inventory all original `.txt` files under `GC TEXT FILES/GC GPT-4`.
2. Create a master migration checklist.
3. Create a chronological reference list.
4. Determine archive-year routing from Prompt #35 or legacy Prompt #35 ISO-8601 timestamps.
5. Document the workflow in `AGENTS.md` and `PLANS.md`.

Deliverables:

1. `MANIFESTS/GC_TXT_TO_MD_MASTER_CHECKLIST_2026-05-25.csv`
2. `MANIFESTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.csv`
3. `REPORTS/GC_TXT_TO_MD_MASTER_CHECKLIST_SUMMARY_2026-05-25.md`
4. `REPORTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.md`
5. `AGENTS.md`
6. `PLANS.md`

### Phase 2: ZIP Staging and Match Verification

Status: Canceled and frozen.

Tasks:

1. Export original ChatGPT conversations with Superpower ChatGPT.
2. Place ZIP exports in `MD EXPORTS STAGING`.
3. Inspect ZIP contents without extraction.
4. Match internal `.md` files to the chronological master checklist.
5. Mark confirmed rows as `zip_export_staged` and `confirmed_zip_internal_md_match`.
6. Report ambiguous, duplicate, missing, or suspicious exports.

Recommended batch size:

1. Use small batches of 5 to 10 sessions until the workflow is fully proven.
2. Increase batch size only after matching, extraction, and verification are reliable.

No next batch is recommended under the canceled plan.

### Phase 3: Controlled Extraction

Status: Canceled before start.

Tasks:

1. Extract only confirmed internal `.md` files.
2. Preserve each internal `.md` filename exactly.
3. Record extracted Markdown paths in the master checklist.
4. Mark extracted rows as `md_extracted`.
5. Do not delete staged ZIP files until extraction and migration are verified.

Acceptance criteria:

1. Extracted `.md` file exists.
2. Extracted filename exactly matches the internal ZIP entry filename.
3. Master checklist records the extraction path.
4. No transcript content was edited.

### Phase 4: Active Corpus Placement

Status: Canceled before start.

Tasks:

1. Move confirmed `.md` files into the appropriate active `GC TEXT FILES` destination folder.
2. Preserve the Superpower Markdown filename exactly.
3. Record the final active Markdown path in the master checklist.
4. Mark placed rows as `md_migrated`.

Acceptance criteria:

1. Active `.md` file exists in the intended folder.
2. Active `.md` filename is unchanged from the Superpower export.
3. The original `.txt` file remains in place until the Markdown placement is verified.

### Phase 5: TXT Retirement

Status: Canceled before start.

Tasks:

1. Move the original `.txt` file to the correct archive-year destination.
2. Preserve the original `.txt` filename exactly.
3. Preserve source-folder subfolders to avoid filename collisions.
4. Record the retired `.txt` path in the master checklist.
5. Mark retired rows as `txt_retired`.

Archive destinations:

2024:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2024/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2024`

2025:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2025/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2025`

Acceptance criteria:

1. Retired `.txt` file exists in the correct archive-year folder.
2. Retired `.txt` filename is unchanged.
3. Active `.md` replacement exists.
4. Master checklist records both final paths.

### Phase 6: Verification and ZIP Cleanup

Status: Canceled before start.

Tasks:

1. Verify active `.md` placement.
2. Verify retired `.txt` placement.
3. Verify checklist status and path fields.
4. Verify that no transcript content was edited.
5. Remove staged ZIP files only after successful verification, if ZIP retention is not required.
6. Mark rows as `verified_complete`.
7. Create a batch report.

Acceptance criteria:

1. Every completed row has a confirmed `.md` replacement.
2. Every completed row has a retired `.txt` archive path.
3. Every completed row has `verified_complete` status.
4. Temporary ZIP exports have either been retained intentionally or removed after verification.
5. A batch report records the completed actions.

## Batch Workflow

The batch workflow is inactive. If a new owner-approved migration or preservation workflow is created later, the historical workflow was:

1. Select the next chronological rows from the master checklist.
2. Export corresponding conversations from Superpower ChatGPT.
3. Stage ZIP files unchanged in `MD EXPORTS STAGING`.
4. Inspect ZIP contents without extraction.
5. Match internal Markdown entries to checklist rows.
6. Update match fields in the master checklist.
7. Produce a batch match report.
8. Extract only confirmed Markdown entries.
9. Move extracted Markdown files to active corpus destinations.
10. Retire corresponding `.txt` files to archive destinations.
11. Verify final locations.
12. Update checklist statuses.
13. Remove ZIP exports after verification when appropriate.
14. Produce a batch completion report.

## Match Evidence

A match should be based on multiple signals, including:

1. internal Markdown filename matching the original `.txt` filename stem after accounting for Superpower date prefixes,
2. first user prompt match,
3. title or topic match,
4. Prompt #35 or legacy Prompt #35 timestamp match or near match,
5. ChatGPT conversation URL present,
6. chronological sequence alignment.

If the evidence is insufficient, the row must remain unresolved and be marked for review.

## Risks and Controls

| Risk | Control |
|---|---|
| Wrong Markdown export matched to a `.txt` file | Require multiple match signals and report ambiguous cases. |
| Filename accidentally normalized | Preserve all `.txt`, `.zip`, and `.md` filenames exactly. |
| Original `.txt` removed too early | Retire `.txt` only after `.md` placement is verified. |
| ZIP deleted before extraction | Delete ZIP only after extraction, migration, and verification. |
| Early exports misclassified because role markers differ | Treat role-marker counts as diagnostics only. |
| File collision in archive folders | Preserve source-folder subfolders under year archive destinations. |
| Checklist falls out of sync | Update the master checklist after every material action. |
| Canceled migration accidentally resumed | Treat this `PLANS.md` cancellation notice and the cancellation report as controlling within this workspace unless the owner explicitly approves a new plan. |

## Reporting Plan

Reports should be created for each meaningful batch.

Batch match reports should include:

1. ZIP files inspected,
2. Markdown entries found,
3. confirmed matches,
4. ambiguous matches,
5. unmatched exports,
6. duplicate exports,
7. evidence used for each match.

Batch completion reports should include:

1. Markdown files extracted,
2. Markdown files moved into active corpus,
3. original `.txt` files retired,
4. ZIP files removed or retained,
5. final checklist status counts,
6. unresolved issues.

## Completion Criteria

The migration is not to be completed because it has been canceled.

The cancellation state is acceptable when:

1. No transcript content has been edited.
2. No artifact filenames have been renamed.
3. No staged ZIP files have been extracted, moved, or deleted under the canceled plan.
4. No original `.txt` files have been retired under the canceled plan.
5. The migration workspace documents the reason for cancellation.
6. Existing manifests and reports are understood as historical planning artifacts, not active replacement instructions.
