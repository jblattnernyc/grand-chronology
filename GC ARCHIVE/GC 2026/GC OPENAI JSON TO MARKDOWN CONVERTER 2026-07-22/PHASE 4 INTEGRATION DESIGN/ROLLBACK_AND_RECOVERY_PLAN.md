# Rollback and Recovery Plan

## Design Principle

Rollback is safest when production staging never modifies a preservation master or existing archive record. Before final placement, rollback means abandoning or retaining new staged derivatives. After final placement, an immutable transcript is not rolled back by deletion or alteration; incomplete downstream steps are reconciled additively.

## Failure Domains

### Source acquisition or integrity failure

Stop before conversion. Retain the questionable ZIP separately, its observed checksum, acquisition details, and failure record. Request a new official export if appropriate. Do not repair the ZIP or merge members from another export.

### Extraction failure

Remove only the program-created incomplete extraction directory after recording the failure, provided it is inside the authorized working-evidence root and has never been accepted. Preserve the ZIP unchanged. A rerun uses a new extraction destination.

### Conversion, citation, asset, media, or decoder failure

The atomic writer must leave no completed destination. Retain a refusal receipt or explicitly marked diagnostic QUARANTINE package where policy permits. A rerun uses a new destination and may occur only after a new official export, converter version, schema approval, or policy decision resolves the cause.

### Package-validation or manual-review failure

Do not edit the package. Mark the review attempt rejected in a separate record. Retain or abandon the staged package under retention policy. Generate a new package from the official master when correction is possible without source enrichment.

### Verifier failure

Do not modify the transcript to obtain PASS. Preserve the authentic derivative and Verifier result outside the official archive or route the session under separately authorized draft/protocol-error policy. Create a replacement session if correction requires changing the original conversation.

### Authorization denial or expiration

Leave the staged package unchanged. Record denial or expiration. No cleanup operation may broaden into authority to delete preservation evidence.

### Final placement conflict

If the target exists, stop. Never overwrite, merge, or rename the existing target. Propose a new unique filename, reperform classification and conflict checks, and request new target-specific authorization.

### Checksum failure during placement

The approved placement mechanism should verify bytes before final acceptance and expose no partial final transcript. If a partial nonaccepted test artifact is created, remove it only within the same explicitly authorized placement transaction and record the incident. Never delete an already accepted archived transcript.

### Spreadsheet failure after transcript placement

Keep the transcript unchanged. Create an additive reconciliation record containing final path and checksum, workbook target, intended row values, error, operator, and date. Complete the workbook update only under renewed spreadsheet authorization.

### Retention-copy or checksum-audit failure

Quarantine the suspect copy, preserve all other authenticated copies, and record the discrepancy. Recover from a checksum-verified preservation master without modifying the accepted transcript. A recovery action requires explicit authority and must record source and destination hashes.

## Recovery Priority

1. Preserve the unmodified official ZIP.
2. Preserve the accepted immutable transcript and its known-good checksum.
3. Preserve manifests, reviews, authorizations, and audit history.
4. Reconstruct replaceable derivatives only from authenticated masters and a retained converter identity.
5. Reconcile spreadsheets and generated catalogs additively.

## Prohibited Recovery Actions

- Combining assets or JSON from different official ZIPs without a new explicit provenance model.
- Editing a ZIP, JSON shard, manifest, accepted transcript, or completed Verifier report.
- Deleting an accepted transcript to restore spreadsheet consistency.
- Treating Git checkout, reset, or remote synchronization as a complete recovery of excluded archive material.
- Redirecting cleanup toward the repository root, home directory, `GC TEXT FILES`, or an existing unrelated directory.

## Recovery Test

Phase 5 should test recovery only in a program-created temporary replica. The test must demonstrate reconstruction of a staged Markdown package from a verified ZIP, refusal to overwrite, checksum equivalence, additive reconciliation after a simulated downstream failure, and complete removal of only the program-created test root. It must not use the repository's network recovery target or modify personal Codex configuration.
