# Backup, Rollback, and Recovery Specification

## Boundary

These controls are designed but not executed. No backup, clone, recovery test, database rebuild, application rollback, preference change, or transcript operation occurred in Phase 1.

## Recovery Domains

### Git Content Recovery

Git can restore tracked file contents and names from an approved commit. It does not preserve all macOS extended attributes, Finder metadata, immutable flags, or original creation timestamps. Git is therefore necessary but insufficient for preservation recovery.

### Metadata-Preserving Filesystem Backup

Before any future operational event, create a separately authorized, local, metadata-preserving backup using a tool and destination approved by the owner. Record filesystem type, tool/version, source and destination roots, creation time, byte counts, file counts, SHA-256 manifest, extended-attribute/ACL capture, immutable flags, and a read-only restore verification. The backup must be outside the working tree and must not be cloud-synchronized unless separately approved.

### Generated SQLite Recovery

The SQLite index is reproducible and excluded from Git. Recovery means discarding a failed generated database and rebuilding it from immutable transcripts plus approved normalized relationship records. Never treat the database as the sole identity or preservation record. Verify schema/extraction versions, row counts, preferred logical counts, FTS counts, and absence of sidecars after controlled closure.

### Application Rollback

Application changes require a tagged or committed known-good source state, versioned schemas and parser profiles, offline fixtures, and a documented rollback revision. Rolling back software must not roll back or delete additive migration evidence.

### Rendition-Preference Rollback

Preference rollback changes which immutable rendition applications expose; it never deletes or overwrites either rendition. Record a new additive preference event that identifies the prior and restored rendition, reason, authority, effective time, and validation outcome.

## Pre-Cutover Control Set

For each exact wave or pilot:

1. Freeze and hash the owner-approved population manifest.
2. Record every original path, size, SHA-256, filesystem metadata, logical-session reference, source conversation, and branch snapshot.
3. Verify the historical archive evidence copy and its independent checksum.
4. Produce the candidate replacement only in approved staging, never at the destination path.
5. Compare staged bytes to the visible source under the adopted human-review protocol.
6. Verify application compatibility in an isolated copy with preferred-rendition semantics.
7. Confirm the metadata-preserving backup and Git recovery point.
8. Require a signed or otherwise explicit owner decision for the exact operation.

## Failure Procedures

| Failure | Immediate containment | Recovery and evidence |
|---|---|---|
| Interrupted operation | Stop the wave; preserve completed event records and staged bytes; do not resume implicitly. | Reconcile the manifest item by item; owner decides resume, repeat, or abandon. |
| Incorrect identity mapping | Quarantine the new rendition and prevent preference or placement. | Preserve both records; add an incident record; restore the prior mapping/preference; require new evidence. |
| Wrong branch snapshot | Stop and retain the failed export as event evidence outside `GC TEXT FILES`. | Obtain explicit branch evidence and owner disposition; never relabel bytes silently. |
| Application incompatibility | Keep historical preferred rendition active. | Roll back application code or preference; fix under separate authority and rerun offline fixtures. |
| SQLite failure | Close access; preserve error logs outside transcript folders; do not repair source files. | Regenerate from immutable sources and approved manifests; validate counts and FTS. |
| Workbook mismatch | Stop workbook work and leave the original workbook unchanged. | Reconcile against the external manifest; restore from metadata-preserving backup if an authorized edit failed. |
| Git safeguard failure | Stop; do not bypass the guard. | Compare exact event manifest and worktree; remove unrelated changes through a separately controlled recovery action; require owner review. |
| Post-placement fidelity defect | Prevent or reverse preference; do not edit the placed rendition. | Add incident and disposition records; preserve defective bytes; owner decides a separately authorized repeat or successor rendition. |
| Checksum mismatch | Quarantine the affected artifact and stop the wave. | Recalculate from original sources; identify the first divergent custody step; never normalize to force a match. |
| Backup verification failure | Do not cut over. | Correct backup method and demonstrate restore integrity before reconsideration. |

## Wave-Level Rollback

A wave must be atomic at the preference layer even if physical archival additions are additive. If any item fails a mandatory gate, do not activate preferences for the wave. If a defect appears after activation, issue additive rollback preference events for affected sessions and preserve all event and rendition records. The wave report must distinguish attempted, exported, reviewed, placed, preferred, rolled back, quarantined, and unresolved counts.

## Original-Path and Hash Preservation

The event manifest must retain original path and SHA-256 indefinitely, even if an owner later authorizes pathname succession. A historical archive copy must be verified before any exceptional path operation. Source, staged, archive-copy, destination, and post-placement hashes must be independently recorded at each custody transition.

## Stop Conditions

Stop before operational change if any backup cannot be restored, original path/hash is missing, archive copy differs, identity or branch is unresolved, applications double-count, a workbook row is ambiguous, SQLite reconciliation fails, Git protection fails, an unrelated worktree change exists, or the exact event lacks owner authority.
