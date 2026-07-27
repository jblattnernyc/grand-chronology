# SKILLS.md

## Purpose

This document preserves the skills and controls originally required to execute the Grand Chronology `.txt` to `.md` migration in a controlled, preservation-aware manner.

It applies only to:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TXT TO MD MIGRATION`

The migration must follow the local `AGENTS.md`, the local `PLANS.md`, the root project `AGENTS.md`, and the canonical `GC_GUIDELINES.md`.

## Cancellation Status

The `.txt` to `.md` migration is canceled as of 2026-05-26.

This document now functions as a historical skills record and a safety guide for the frozen workspace. Agents must not use it to resume extraction, Markdown placement, `.txt` retirement, ZIP cleanup, or checklist completion unless the owner approves a new migration plan.

## Required Competencies

Agents working in this frozen migration workspace should demonstrate competency in:

1. archival preservation,
2. transcript provenance management,
3. CSV manifest maintenance,
4. ZIP archive inspection,
5. Markdown export matching,
6. checksum and file-integrity review,
7. chronological ordering by Prompt #35 or legacy Prompt #35 ISO-8601 timestamps,
8. cautious filesystem operations,
9. batch reporting,
10. verification before cleanup,
11. cancellation discipline,
12. distinguishing active instructions from historical planning artifacts.

## Skill 1: Archival Preservation

Purpose:

Ensure original and replacement transcript artifacts remain trustworthy archival records.

Required practices:

1. Preserve original `.txt` filenames exactly.
2. Preserve Superpower `.zip` filenames while staged.
3. Preserve internal Superpower `.md` filenames exactly.
4. Do not edit transcript contents.
5. Do not normalize historical metadata inside preserved transcripts.
6. Treat all file movement as an archival action requiring manifest updates.

Failure conditions:

1. Renaming artifacts without explicit owner instruction.
2. Editing transcript content.
3. Moving original `.txt` files before Markdown replacements are verified.
4. Deleting ZIP files before extraction, migration, and verification are complete.

## Skill 2: Migration Manifest Maintenance

Purpose:

Preserve the master checklist as a historical migration control document.

Primary file:

`MANIFESTS/GC_TXT_TO_MD_MASTER_CHECKLIST_2026-05-25.csv`

Required practices:

1. Preserve all existing rows.
2. Preserve stable row identifiers.
3. Keep rows sorted by `chronological_sequence`.
4. Do not mark rows complete under the canceled migration plan.
5. Use clear notes for cancellation, ambiguity, duplicate exports, incomplete recovery, or manually reviewed cases if future owner-approved annotations are made.
6. Do not use the checklist as an active replacement queue unless a new owner-approved plan supersedes cancellation.

Recommended fields to update during migration:

1. `migration_status`
2. `match_status`
3. `superpower_md_original_filename`
4. `superpower_zip_original_filename`
5. `staged_zip_export_path`
6. `zip_entry_md_filename`
7. `zip_entry_md_bytes`
8. `zip_entry_md_sha256`
9. `zip_chatgpt_conversation_url`
10. `zip_match_evidence`
11. `staged_md_export_path`
12. `final_md_active_path`
13. `suggested_txt_archived_path`
14. `notes`

## Skill 3: Chronological Navigation

Purpose:

Preserve the chronological queue as a historical reference.

Primary file:

`MANIFESTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.csv`

Required practices:

1. Do not use `chronological_sequence` as an active migration order under the canceled plan.
2. Use `conversation_iso8601_timestamp` and `conversation_title_or_topic` to locate the original ChatGPT conversation.
3. Use `legacy_txt_relative_path` to identify the original `.txt` source.
4. Use the chronological list as a reference, not as a replacement for the master checklist.

Historical queue status at cancellation:

1. Rows 1 through 3 have staged and confirmed ZIP matches.
2. Rows 4 through 263 were pending when the migration was canceled.
3. No next test batch is recommended under the canceled plan.

## Skill 4: ZIP Archive Inspection

Purpose:

Inspect Superpower ChatGPT ZIP exports without modifying them.

Required practices:

1. List ZIP contents before extraction.
2. Confirm the number of internal Markdown files.
3. Read internal Markdown content directly from the ZIP when matching.
4. Do not extract until the match is confirmed.
5. Do not modify or repackage ZIP files.

Useful inspection signals:

1. internal Markdown filename,
2. Markdown H1 title,
3. ChatGPT conversation URL,
4. first user prompt,
5. Prompt #35 or legacy Prompt #35 ISO timestamp,
6. file size,
7. SHA-256 checksum of the internal Markdown entry.

Expected staging directory:

`MD EXPORTS STAGING`

## Skill 5: Markdown-to-TXT Matching

Purpose:

Confirm that a staged Superpower Markdown export corresponds to the correct original `.txt` file.

A match should rely on multiple independent signals.

Strong signals:

1. internal `.md` filename matches the original `.txt` filename stem after accounting for Superpower date prefixes,
2. first user prompt matches,
3. title or topic matches,
4. Prompt #35 or legacy Prompt #35 timestamp matches or is chronologically consistent,
5. ChatGPT conversation URL is present,
6. chronological sequence matches the intended export row.

Weak or insufficient signals:

1. topic similarity alone,
2. filename similarity alone,
3. approximate file size alone,
4. folder location alone,
5. manual assumption without evidence.

Required handling:

1. Confirmed matches may proceed to extraction.
2. Ambiguous matches must remain in staging.
3. Duplicate matches must be reported.
4. Missing expected exports must be reported.
5. Suspiciously short or malformed Markdown exports must be reviewed.

## Skill 6: Controlled Extraction

Purpose:

Document the controlled extraction standard. Extraction is inactive under the canceled migration plan.

Required practices:

1. Do not extract staged ZIP files under the canceled migration plan.
2. If a new owner-approved plan is created later, extract only confirmed internal `.md` entries.
3. Preserve the internal `.md` filename exactly.
4. Record the extracted file path in the master checklist.
5. Verify the extracted file exists and has expected size.
6. Do not delete the source ZIP until final verification is complete.

Prohibited actions:

1. Renaming extracted Markdown files.
2. Editing Markdown content after extraction.
3. Extracting unmatched or ambiguous entries.
4. Extracting into official transcript folders before match confirmation.

## Skill 7: Active Corpus Placement

Purpose:

Document the active corpus placement standard. Placement is inactive under the canceled migration plan.

Required practices:

1. Do not move Markdown exports into active transcript folders under the canceled migration plan.
2. If a new owner-approved plan is created later, move only confirmed `.md` files.
3. Place each `.md` file in the active destination corresponding to the original `.txt` source folder unless the owner gives different instructions.
4. Preserve the Markdown filename exactly.
5. Record the final active Markdown path in the master checklist.
6. Verify that the active Markdown file exists after movement.

Important constraint:

Do not remove or retire the original `.txt` file until the Markdown replacement is present and verified.

## Skill 8: TXT Retirement

Purpose:

Document the `.txt` retirement standard. Retirement is inactive under the canceled migration plan.

Archive destinations:

2024:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2024/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2024`

2025:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2025/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2025`

Required practices:

1. Do not retire original `.txt` files under the canceled migration plan.
2. If a new owner-approved plan is created later, determine archive year from the Prompt #35 or legacy Prompt #35 ISO-8601 timestamp recorded in the checklist.
3. Preserve source-folder subfolders under the archive destination.
4. Preserve original `.txt` filenames exactly.
5. Record retired `.txt` paths in the master checklist.
6. Verify the retired file exists after movement.

## Skill 9: Verification and Reconciliation

Purpose:

Confirm that the frozen workspace is complete, traceable, and internally consistent.

Required checks:

1. No transcript contents were edited.
2. No transcript artifact filenames were renamed.
3. Staged ZIP files remain untouched unless the owner gives a new instruction.
4. Original `.txt` files remain in place unless the owner gives a new instruction.
5. Existing manifests are understood as historical planning artifacts, not active migration instructions.

Recommended reconciliation checks:

1. Compare active `.md` size with the recorded ZIP internal `.md` size.
2. Compare active `.md` checksum with recorded `zip_entry_md_sha256`.
3. Confirm the original `.txt` no longer remains in the active source folder after retirement.
4. Confirm no duplicate `.md` destination filename was created.

## Skill 10: Batch Reporting

Purpose:

Document each batch so the migration remains auditable.

Reports should be written to:

`REPORTS`

Batch match reports should include:

1. ZIP files inspected,
2. Markdown entries found,
3. confirmed matches,
4. ambiguous matches,
5. unmatched exports,
6. duplicate exports,
7. evidence for each match.

Batch completion reports should include:

1. Markdown files extracted,
2. Markdown files placed in active corpus,
3. `.txt` files retired,
4. ZIP files removed or retained,
5. final status counts,
6. unresolved issues.

## Skill 11: Filesystem Safety

Purpose:

Prevent accidental loss, overwrite, or misplacement of archival material.

Required practices:

1. Prefer read-only inspection before movement.
2. Verify paths before moving files.
3. Avoid destructive commands unless the owner explicitly authorizes them.
4. Do not overwrite existing files.
5. Treat filename collisions as review items.
6. Use manifests to determine intended destinations.
7. Keep temporary files out of official transcript folders.

## Skill 12: Status Discipline

Purpose:

Keep the migration state clear and reproducible.

Use status values consistently if a new owner-approved plan is created. Under the canceled plan, do not mark rows complete.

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

Do not invent new status values unless the existing set is insufficient and the change is documented in a report.

## Skill 13: Cancellation Discipline

Purpose:

Prevent accidental continuation of a canceled preservation workflow.

Required practices:

1. Treat `AGENTS.md`, `PLANS.md`, and the cancellation report as controlling within this workspace.
2. Preserve staged ZIP exports and original transcript files unchanged.
3. Do not infer permission to continue from historical checklist rows, previous pilot matches, or older reports.
4. If future work is requested, first determine whether it is a read-only audit, documentation update, cleanup action, or a new migration plan.
5. Require explicit owner instruction before extraction, movement, deletion, or replacement of any transcript artifact.

## Definition of Proficiency

An agent is proficient for this migration when it can:

1. read and update the master checklist without damaging row structure,
2. inspect staged ZIP exports without extracting them,
3. match Markdown exports using multiple evidence signals,
4. preserve all artifact filenames,
5. extract and place only confirmed Markdown files,
6. retire original `.txt` files only after Markdown verification,
7. update manifests and reports accurately,
8. identify ambiguous cases and stop rather than guessing,
9. verify completed rows,
10. maintain a clear audit trail for every migration action,
11. recognize that this migration is canceled and avoid resuming it without explicit owner approval.
