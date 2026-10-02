# Excel evidence accession and cleanup report

Completed: 2026-10-02T23:19:12.961582+00:00 (UTC).
Owner authority: John Blattner's October 2, 2026 acceptance, reproduced in the [accepted closeout](GC-EXCEL-BATCH-STAGING-20260813.p8S2b3/CLOSEOUT.md).

## Verified placement — PASS

Both evidence folders were moved once into this collection, retaining their original folder names. Their original Documents-root paths are absent. All 65 accepted files (64 original evidence files plus the accepted closeout), directory entries, file SHA-256 checksums, byte counts, modes, modification times, and flags match the inventory taken immediately before movement. The 64 original evidence checksums also match the historical prior-evidence baseline. Nanosecond modification times are stored as strings to avoid numeric precision loss.

- `GC-EXCEL-BATCH-STAGING-20260813.p8S2b3`: 24 accepted files.
- `GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W`: 41 accepted files, including all four owner-approved compiled AppleScripts as nonoperational historical controller evidence.
- `.DS_Store` was removed before movement and is absent from the collection.
- No exact or case-only destination collision or symbolic link was present in the accepted evidence.

The [accepted inventory](ACCEPTED_INVENTORY.json) records the moved members. This report and that inventory are two additive accession records; they are not included in the 65-file member count. The moved evidence is immutable following verified placement. No historical controllers were executed. Complete macOS extended-attribute or creation-time preservation is not certified.

## Conditional cleanup — PASS

After successful placement verification, the exact inventories of the following folders were rechecked, their three redundant workbook files were deleted, and their empty directories were removed:

- `/Users/john-blattner/Documents/GC-C01-ORDER1-20260813.NCDFww` — two baseline-identical workbooks, verified against the existing archived source baseline.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY RECOVERY COPIES` — one workbook, verified byte-for-byte against local Git commit `f21d31ad8089d0d3243687f6306cdbb443f9eeed`.

Both discarded root paths are absent. No fresh remote recovery test was performed.

## Runner Recovery — PRESERVED

`/Users/john-blattner/Documents/Grand Chronology Runner Recovery` remains in place. All 2,834 inventoried descendant entries match the pre-operation snapshot, including file bytes and SHA-256 checksums, file modification times, modes, flags, directory entries, and symbolic-link targets. No Runner Recovery files were modified or removed.

## Operational boundary

No existing archived transcript or historical archive record was changed. No active workbook, application source, SQLite database, or public-edition content was changed. No filesystem immutable flags were set. Git staging, committing, and pushing were not performed; this new accession is not yet protected by a new remote commit.
