# Manifest Schema and Integrity Notes

## General Rules

CSV files use UTF-8, a single header row, quoted fields as required by RFC 4180 conventions, and `\n` record terminators. Deterministic record IDs are assigned by lexicographic transcript-relative-path order. IDs beginning `PROVISIONAL-GC-` are noncanonical planning references.

Missing values are never fabricated. The manifests use explicit terms such as `MISSING`, `UNAVAILABLE`, `UNRESOLVED`, `UNPARSEABLE`, and `NOT_APPLICABLE`.

## Relationship Keys

- `baseline_record_id` is the package’s physical-file key and resolves to exactly one row in `COMPLETE_TRANSCRIPT_BASELINE_MANIFEST.csv`.
- `candidate_record_id` resolves to one hosted candidate.
- `provisional_logical_session_reference` links candidate, identity, and unresolved-source records without asserting a canonical project identifier.
- Workbook relations use workbook-relative path, sheet name, and one-based row number.
- SQLite relations use current schema version, SQLite session ID, relative path, and checksum.

## Evidence Semantics

`DIRECT_ID` means a full UUID is recognizable in the existing rendition. `PREVIOUSLY_RECONCILED` means the July 22 audit established a conservative historical match without an embedded rendition ID. `UNMATCHED` means no conservative historical match was accepted. None of these values establish current conversation availability.

Branch states are deliberately separate from conversation IDs. `NO_BRANCH_DIVERGENCE_REPORTED` is not proof that only one branch exists; it is limited to the selected historical evidence.

## Workbook Counts

`nonempty_data_row_count` includes populated planning rows that do not yet correspond to transcript files. `current_transcript_mapped_row_count` counts current corpus relationships only. The 432 corpus mappings consist of 312 exact same-directory filename matches and 120 exact ISO matches to filename-less early GPT-4 rows.

## Checksum Semantics

`BASELINE_TRANSCRIPTS_SHA256.txt` hashes exact current transcript bytes and records repository-relative paths. `PHASE_0_REPORT_SHA256.txt` records the copied report and its original Desktop location. `PHASE_1_ARTIFACTS_SHA256.txt` is generated last by a documented nonrecursive process and excludes itself.
