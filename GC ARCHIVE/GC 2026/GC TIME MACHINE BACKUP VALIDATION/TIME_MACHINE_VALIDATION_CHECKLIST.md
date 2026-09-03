# Time Machine Validation Checklist

## Final Disposition

`COMPLETE WITH LIMITATIONS — OWNER ACCEPTED; CLOSEOUT-READY`

## Authority and Preflight

- [x] Read `GC_GUIDELINES.md`, root `AGENTS.md`, `PLANS.md`, and the repository-owned Grand Chronology skill completely.
- [x] Read the applicable Mac computer-control skill completely.
- [x] Confirm exact repository root and branch through authorized read-only Git inspection.
- [x] Confirm a clean initial private-repository working tree.
- [x] Confirm no exact or case-only workspace collision.
- [x] Confirm the workspace is an ordinary directory outside `GC ARCHIVE`, not a symbolic link, and contains no nested repository.
- [x] Confirm the workspace is ignored, untracked, and unstaged without changing repository Git configuration.

## Sample Preparation

- [x] Create `TIME_MACHINE_RESTORE_TEST.txt` with deterministic nonsecret text.
- [x] Record its exact path, byte count, SHA-256, permissions, modification time, and creation time.
- [x] Select and record one unambiguous ordinary representative file from each required area.

## Time Machine Inspection and Backup

- [x] Independently observe the configured destination and confirm the expected SanDisk device.
- [x] Independently confirm that the Grand Chronology root is not excluded.
- [x] Complete exactly one authorized manual backup after artifact creation.
- [x] Record the exact snapshot time and successful terminal result.
- [x] Confirm read-only visibility of all five representative files and the workspace artifact in that backup.

## Restore and Comparison

- [x] Create `CONTROL` inside the workspace.
- [x] Move only the test artifact to `CONTROL/TIME_MACHINE_RESTORE_TEST.txt`.
- [x] Restore only the backed-up artifact to the exact original workspace path.
- [x] Compare SHA-256, byte count, basic permissions, modification time, and creation time.
- [x] Confirm identical bytes as the primary result; no basic metadata difference was observed.

## Cleanup and Final Verification

- [x] Remove the restored artifact, control copy, empty `CONTROL`, and all disposable test material.
- [x] Confirm that only the five Markdown deliverables and operational `.gitignore` remain.
- [x] Confirm no credential, cache, dependency, symbolic link, special entry, or build product remains.
- [x] Reconfirm that the workspace is ignored, untracked, and unstaged.
- [x] Confirm that permanent repository and sampled canonical, archival, application, transcript, and public-edition sources remain unchanged.
- [x] Stop for owner review without accession or Git publication.

## Post-Validation Owner Disposition

- [x] John Blattner explicitly accepted the P-01 result and its documented limitations on September 2, 2026.
- [x] Record the acceptance without, at that stage, beginning closeout-readiness validation, creating `EXPECTED_ACCESSION_INVENTORY.sha256`, moving or accessioning the workspace, applying filesystem protection, or performing Git operations.

## Separately Authorized Closeout-Readiness Review

- [x] Read `GC_GUIDELINES.md`, root `AGENTS.md`, `PLANS.md`, and the repository-owned Grand Chronology skill completely before acting.
- [x] Confirm the exact accepted workspace is an ordinary, nonsymbolic directory outside `GC ARCHIVE` and contains no nested repository.
- [x] Confirm the workspace contained exactly the five substantive Markdown records and operational `.gitignore` before manifest creation.
- [x] Confirm no credential, dependency, cache, bytecode, application bundle, disk image, package, build product, temporary file, symbolic link, special entry, or internal case-only collision exists.
- [x] Confirm the expected archive parent is an ordinary, nonsymbolic directory.
- [x] Confirm no exact or case-only collision exists at `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TIME MACHINE BACKUP VALIDATION`.
- [x] Identify the five substantive Markdown files as the checksum-recorded accession payload.
- [x] Preserve the operational `.gitignore` while active and record its mandatory removal under later accession authority; do not use forced staging as a workaround.
- [x] Create `EXPECTED_ACCESSION_INVENTORY.sha256` with SHA-256 values for the five substantive Markdown files.
- [x] Verify every checksum entry successfully from the workspace root.
- [x] Confirm the closeout-ready active workspace contains exactly seven ordinary regular files: five Markdown records, the checksum manifest, and operational `.gitignore`.
- [x] Perform no Git command because the closeout-readiness authorization expressly prohibits Git operations; preserve the earlier validation-phase Git findings as historical evidence rather than restating them as a new check.
- [x] Stop for owner review without removing `.gitignore`, moving or accessioning the workspace, applying filesystem protection, changing Time Machine, or beginning another project.
