# Preparation-Attempt Record

## Campaign-folder creation precondition

Immediately before creation of this campaign folder, branch `main`, `HEAD`, the local `origin/main`, and the live `origin/main` were verified at `631310ee4609bbcf93ad1a757cf87e194cb5d470`; the worktree and index were completely clean. GitHub Actions run `31728610455` was verified as a completed successful push run for that exact commit. The tracked, executable `.githooks/pre-push` hook was also verified against the authorized commit.

## Preparation attempt 1

- Result: failed before preservation-baseline creation, workbook copying, or Excel launch.
- Diagnosed cause: the system Python runtime did not provide the read-only `openpyxl` dependency (`ModuleNotFoundError`).
- Corrective action: invoked the repository controller with the bundled workspace Python runtime identified through the spreadsheet-verification skill.

## Preparation attempt 2

- Result: failed before preservation-baseline creation, workbook copying, or Excel launch.
- Diagnosed cause: the audit-manifest parser requested the nonexistent field `actual_extent` instead of the documented `actual_populated_cell_extent`.
- Corrective action: corrected the parser field without changing any source workbook, existing repository file, or prior evidence.

## Preparation attempt 3

- Result: interrupted before preservation-baseline creation, workbook copying, or Excel launch.
- Diagnosed cause: the initial preservation walker over-scoped the repository to ignored dependency and build-product trees, including an application `.venv`, contrary to the repository policy that excludes dependency folders and build products from repository-controlled content. It blocked while hashing a setuptools test file.
- Corrective action: stopped the controller with `SIGINT`. The preservation boundary was made explicit: the complete tracked repository tree plus the complete pre-existing `GC ARCHIVE`, all archived transcripts, every active workbook, the complete `GC PUBLIC EDITION`, and all three retained external evidence directories. The new campaign folder is the sole exclusion. No prior evidence directory is reused as a source or treatment.

No attempt opened Microsoft Excel, created a workbook copy, modified an active workbook, or altered an existing repository record.

## Preparation attempt 4

- Result: interrupted before preservation-baseline creation, workbook copying, or Excel launch.
- Diagnosed cause: direct SHA-256 reads of remote-backed files within the separately versioned `GC PUBLIC EDITION` tree forced slow materialization. A separate read-only diagnostic hash process confirmed the same operating-system behavior and was also interrupted.
- Corrective action: retained a complete fixed-metadata and extended-attribute snapshot for every Public Edition path and added a native read-only Git index/blob mapping, nested HEAD/main identity, and index-file SHA-256 baseline. Direct worktree-content hashing remains enabled for the complete tracked primary repository tree, archive records, transcripts, active workbooks, and retained evidence, but does not force Public Edition worktree materialization.

This adjustment does not omit any Public Edition path from preservation monitoring and does not write to its nested repository.

## First order-1 monitor diagnostic

- Result: stopped before workbook-directory creation, workbook copying, or Excel launch.
- Observation: native writes inside the authorized campaign descendant propagated the descendant's directory modification time to its two pre-existing ancestor directories, `GC ARCHIVE` and `GC ARCHIVE/GC 2026`. No ancestor content, child path other than the authorized campaign folder, archive record, tracked file, workbook, or fixed workbook metadata changed.
- Treatment: the original raw baseline remains unchanged. Every monitor records this one field as an explicit operating-system ancestor-directory metadata observation. Only `mtime_ns` on those exact two directories is treated as the necessary effect of using the authorized campaign descendant; any other field or path deviation remains a systemic stop.
