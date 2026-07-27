# Phase 4 Source-Preservation Baseline

## Purpose

This baseline records the state of the Grand Chronology working tree and all completed OpenAI JSON-to-Markdown converter artifacts before substantive Phase 4 design work. It supports a final bitwise comparison demonstrating that Phase 4 altered only files inside the authorized `PHASE 4 INTEGRATION DESIGN` directory.

## Authorized Write Boundary

The sole authorized write boundary is:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 4 INTEGRATION DESIGN`

All preexisting Grand Chronology files, all Phase 1–3 converter artifacts, both official OpenAI exports, Superpower evidence, applications, methodology documents, archived transcripts, spreadsheets, and databases are read-only for this project.

## Preexisting Repository State

The repository was already substantially dirty at the start of Phase 4. The preexisting state includes modified application and documentation files, modified spreadsheets, one tracked deletion, and untracked Grand Chronology transcript or supplementary-material paths. Phase 4 does not attribute, normalize, stage, discard, or otherwise alter any of these user-owned changes. The exact state is recorded in `baseline/git_status_short.txt` and `baseline/git_status_porcelain_v2.txt`.

## Recorded Inventories

- `tracked_worktree.sha256`: every Git-tracked regular file, with explicit markers for tracked missing or nonregular paths.
- `untracked_worktree.sha256`: every untracked, nonignored regular file known to Git.
- `prior_converter_artifacts.sha256`: every preexisting converter-project file outside Phase 4, including Phase 1–3 evidence and artifacts.
- `git_diff_binary.sha256`: SHA-256 of the complete unstaged binary Git diff.
- `BASELINE_CHECKSUMS.sha256`: checksums for the baseline records themselves.

The final preservation comparison must reproduce these inventories and report `FINAL_STATUS PASS` before Phase 4 can be considered complete.
