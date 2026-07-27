# Package and Manifest Retention Policy

## Authority Classes

| Class | Material | Retention status | Interpretation |
|---|---|---|---|
| Preservation master | Unmodified official OpenAI ZIP | Permanent | Package-level vendor-origin master |
| Visible-content authority | Official conversation JSON inside the master ZIP | Permanent through ZIP; optionally retained extracted | Authority for selected visible conversation content |
| Working evidence | Read-only extracted export | Retain or reproducibly regenerate | Not a new master; must match ZIP-member hashes |
| Provenance evidence | Manifest, checksums, source-member inventory, converter identity | Permanent | Demonstrates source-to-derivative chain |
| Human-readable derivative | Converter Markdown | Permanent with accepted package; replaceable from master in principle | Not the preservation master |
| Asset derivative | Unchanged checksum-identical package sidecars | Permanent with accepted package | Human-usable copies of official-export assets |
| Validation record | Converter diagnostics, decoder results, Verifier outputs, tests | Permanent | Records distinct validation dimensions |
| Decision record | Manual review, authorization, filename and classification decision | Permanent | Records human responsibility and acceptance basis |
| Historical or defect evidence | Superpower JSON/Markdown and comparison records | Preserve unchanged under existing custody | Never substitute for official master or JSON authority |

## Permanent Evidence Unit

For each accepted conversation, retain together or through stable content-addressed links:

1. Official ZIP original filename, byte size, SHA-256, acquisition date, custodian, and integrity result.
2. Extracted export or documented reproducible extraction recipe with member inventory and hashes.
3. Exact conversation ID, source shard/member name, source shard hash, and selected canonical JSON hash.
4. Converter human-readable version and immutable source identity.
5. `transcript.md` and its SHA-256.
6. `manifest.json`, schema version, and its SHA-256.
7. Every asset sidecar, source pointer, original and export names, declared and detected types, decoder results, byte size, and source/destination hashes.
8. Converter content, citation, asset, schema, atomicity, and source-unchanged validation results.
9. Grand Chronology Verifier result, Verifier version, and `source_sha256`.
10. Manual review record, factual-review status, reviewer, and date.
11. Proposed and authorized filename, topic classification, spreadsheet values, and authorization identifiers.
12. Final archive path and final transcript SHA-256.
13. Spreadsheet update receipt or reconciliation record.
14. Subsequent errata, annotations, supersession, or replacement-session links.

## Extraction Disposition

The extracted export is read-only working evidence. It may be removed from an active working location only after the official ZIP has been independently reverified, the extraction recipe and tool version are documented, relevant member names and hashes are retained, and a reproducibility test recovers the same JSON shard and used asset hashes. If any condition is absent, retain the extraction.

## Manifest Immutability

A completed manifest is immutable. Later validation or review must create a new dated sidecar that references the original manifest checksum. Do not reopen a package and revise its status. A rerun uses a new destination and records the prior package relationship.

## Batch-Level and Conversation-Level Records

ZIP and extraction records may be stored once per export batch and referenced by many conversation packages through stable identifiers and checksums. Conversation-specific manifests, Markdown, assets, Verifier results, reviews, and authorizations remain individually retained. The relationship must remain resolvable without relying solely on a mutable filesystem path.

## Storage and Backup

Maintain at least two independently verified copies of preservation masters and accepted evidence units, consistent with the owner's broader backup practice. Git is not a complete backup because `GC ARCHIVE` and large preservation masters may be excluded. Checksum audits should be periodic and additive; a failed audit creates an incident record rather than rewriting prior results.

## Disposal Restrictions

Do not discard the official ZIP, checksum, selected-source identity, accepted package, final transcript checksum, Verifier result, manual review, or authorization record. Temporary program-created directories may be removed after failure only when their exact location is inside authorized staging and they have never been accepted as a completed package.
