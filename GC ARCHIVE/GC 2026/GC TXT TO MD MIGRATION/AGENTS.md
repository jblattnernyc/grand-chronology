# AGENTS.md

## Scope

This file governs work inside:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TXT TO MD MIGRATION`

This workspace preserves the planning, audit, and staging artifacts from a now-canceled owner-directed migration of original Grand Chronology `.txt` exports from:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-4`

to Markdown exports created with the Superpower ChatGPT Google Chrome extension.

## Cancellation Status

The `.txt` to `.md` migration is canceled as of 2026-05-26.

Reasons:

1. Some original GPT-4 ChatGPT conversations cannot be recovered from the available local ChatGPT archive copy.
2. The project already accounts for preserved legacy `.txt` exports, former timestamp conventions, and transitional formats through the root methodology, the Verifier, and the SQLite index.
3. A renewed audit found that the 263 original GPT-4 `.txt` files are not a single official 35-prompt migration population. Of those `.txt` files, 142 have 35 user turns and 121 are legacy transitional or draft-like non-35-prompt files.

No transcript, ZIP, Markdown export, manifest row, or staged artifact should be extracted, moved, renamed, deleted, or used as a replacement under the canceled migration plan unless the owner gives a new explicit instruction.

## Authority

1. The root repository instructions remain authoritative:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
2. The canonical project methodology remains authoritative:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
3. This file defines the local workflow for the migration workspace only.
4. If this file conflicts with the root `AGENTS.md` or `GC_GUIDELINES.md`, the higher-level file takes precedence unless the owner gives explicit migration-specific instructions.

## Purpose

The migration workspace now exists to:

1. Preserve the canceled migration plan as an audit record.
2. Document why the migration was canceled.
3. Prevent accidental continuation of the former 263-file replacement workflow.
4. Preserve staged Superpower ChatGPT ZIP exports as untouched evidence unless the owner later instructs otherwise.
5. Maintain any future reports as historical annotations, not active migration instructions.

## Controlling Artifacts

The primary migration queue is:

`MANIFESTS/GC_TXT_TO_MD_MASTER_CHECKLIST_2026-05-25.csv`

The chronological reference list is:

`MANIFESTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.csv`

The main summary reports are:

`REPORTS/GC_TXT_TO_MD_MASTER_CHECKLIST_SUMMARY_2026-05-25.md`

`REPORTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.md`

The ZIP pilot report is:

`REPORTS/GC_SUPERPOWER_ZIP_PILOT_MATCH_REPORT_2026-05-26.md`

The master checklist and chronological reference list are retained as historical planning artifacts. They should not be used as active migration instructions unless a new owner-approved migration plan supersedes this cancellation.

## Former Migration Scope

The canceled migration had covered all original `.txt` Grand Chronology session files under:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-4`

Former scope:

1. Total original `.txt` files: 263.
2. 142 `.txt` files have 35 user turns.
3. 121 `.txt` files are legacy transitional or draft-like non-35-prompt files.
4. The master checklist is sorted chronologically by the ISO-8601 timestamp in Prompt #35 metadata, or by the equivalent legacy timestamp metadata used by the earliest exports.
5. The former assumption that all 263 `.txt` files were active replacement candidates is superseded.

## Staging Policy

The staged Superpower ChatGPT exports remain in:

`MD EXPORTS STAGING`

Frozen staging rules:

1. Keep each Superpower export in its original `.zip` form.
2. Do not unzip staged exports under the canceled migration plan.
3. Do not rename the `.zip` file.
4. Do not rename internal `.md` files.
5. Do not edit the contents of the ZIP or Markdown export.

Codex may inspect ZIP contents directly, without extraction, to identify:

1. internal Markdown filename,
2. Markdown title,
3. first user prompt,
4. ChatGPT conversation URL,
5. Prompt #35 or legacy Prompt #35 ISO timestamp,
6. likely checklist row.

Staged ZIP exports may be deleted, extracted, or moved only if the owner gives a new explicit instruction.

## Artifact Preservation Rules

Agents must not:

1. Rename original `.txt` files.
2. Rename Superpower `.zip` files while staged.
3. Rename internal Superpower `.md` filenames.
4. Edit `.txt`, `.zip`, or `.md` transcript contents.
5. Modify archived transcript content to normalize older formatting or metadata.
6. Move files out of staging or active/archive destinations without updating the master checklist.

Agents may:

1. Create and update manifests.
2. Create and update reports.
3. Inspect ZIP contents without extraction.
4. Add cancellation, freeze, or audit annotations inside this migration workspace.

Agents may not resume extraction, Markdown placement, `.txt` retirement, or ZIP cleanup without a new owner-approved plan.

## Archive Destinations

Retired original `.txt` files must be archived by the year of the Prompt #35 or legacy Prompt #35 ISO timestamp.

2024 destination:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2024/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2024`

2025 destination:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2025/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2025`

Preserve source-folder subfolders when retiring files to avoid filename collisions. For example:

`ORIGINAL GRAND CHRONOLOGY .TXT FILES 2024/EARLY COSMIC CHATS/<original filename>.txt`

## Matching Rules

A staged `.md` export may be considered a confirmed match when multiple independent signals agree, including:

1. internal `.md` filename matching the original `.txt` filename stem after accounting for Superpower date prefixes,
2. first user prompt match,
3. title or topic match,
4. Prompt #35 or legacy Prompt #35 timestamp match or near match,
5. ChatGPT conversation URL present,
6. checklist chronological position matches the intended export sequence.

Ambiguous matches must remain in staging and be reported; do not extract or move them.

## Checklist Status Values

Use clear status values in the master checklist only if the owner later reactivates or replaces the migration plan.

Recommended `migration_status` values:

1. `pending_md_export`
2. `zip_export_staged`
3. `md_extracted`
4. `md_migrated`
5. `txt_retired`
6. `verified_complete`
7. `needs_review`

Recommended `match_status` values:

1. `not_started`
2. `confirmed_zip_internal_md_match`
3. `confirmed_extracted_md_match`
4. `ambiguous_match`
5. `missing_export`
6. `duplicate_export`
7. `needs_manual_review`

## Verification Checklist

The row-completion workflow is inactive. If the owner later reactivates a scoped workflow, before marking a row complete:

1. The staged export is recorded in the master checklist.
2. The internal `.md` filename is recorded exactly.
3. The `.md` file has been extracted without renaming.
4. The `.md` file exists in the correct active `GC TEXT FILES` folder.
5. The original `.txt` file exists in the correct archive-year folder.
6. The original `.txt` filename is unchanged.
7. The active `.md` filename is unchanged from the Superpower internal export filename.
8. The master checklist records final paths and verified status.
9. The temporary ZIP export has either been retained intentionally or removed after verification.
10. No transcript contents were edited.

## Reporting

Create or update a report after each audit action. Under the canceled plan, reports should document review, cancellation, freeze status, or owner-directed cleanup decisions. If a new migration is approved later, a batch report should include:

1. number of ZIP files inspected,
2. number of Markdown entries found,
3. confirmed matches,
4. ambiguous matches,
5. missing expected exports,
6. duplicate or suspicious exports,
7. files extracted,
8. files migrated,
9. `.txt` files retired,
10. ZIP files removed after verification, if any.

Reports belong in:

`REPORTS`

Manifests and machine-readable checklists belong in:

`MANIFESTS`

Do not place reports, manifests, or temporary files in official transcript folders.

## Definition of Done

A migration row should not be marked complete under the canceled plan. If a new owner-approved migration plan is created later, a migration row is complete only when:

1. The correct Superpower `.md` export has been identified.
2. The `.md` file has been extracted and placed without renaming.
3. The original `.txt` file has been archived without renaming.
4. The master checklist has been updated.
5. A report records the action.
6. Verification confirms that all expected files exist in their final locations.
7. No transcript content has been edited.
