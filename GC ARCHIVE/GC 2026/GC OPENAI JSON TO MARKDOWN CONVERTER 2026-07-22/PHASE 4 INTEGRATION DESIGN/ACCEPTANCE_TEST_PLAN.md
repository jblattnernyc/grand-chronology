# Acceptance Test Plan

## Purpose

This plan defines the minimum test evidence required before operational adoption or a live archive pilot. All Phase 5 tests must use a new authorized staging root, read official exports without modification, avoid fixed completed pilot destinations, and write no transcript, spreadsheet, or database record.

## Entry Criteria

- Production-owned Stager code and documentation exist.
- Phase 3 evidence remains checksum-identical.
- A clean Phase 5 preservation baseline exists.
- Decoder dependencies and resource limits are pinned.
- Test fixtures cover every current category and supported media type.
- Protected-path and symlink tests run only against safe test replicas.

## Mandatory Tests

| ID | Test | Expected result |
|---|---|---|
| AT-001 | Record and select a known exact conversation ID | Exactly one record; correct shard and ID in manifest |
| AT-002 | Select a nonexistent ID | REFUSED `ID_NOT_FOUND`; no package |
| AT-003 | Fixture with duplicate ID across shards | REFUSED `DUPLICATE_ID`; no package |
| AT-004 | Correct official ZIP checksum and integrity | PASS; immutable master record created |
| AT-005 | Altered ZIP fixture | REFUSED before extraction or conversion |
| AT-006 | Read-only extraction and member inventory | Reproduced member hashes; no source change |
| AT-007 | Known Phase 3 strict-pass conversation | READY; exact Markdown and manifest checksums repeat |
| AT-008 | Unchanged conversation across July 6 and July 21 | Byte-identical Markdown when canonical source unchanged |
| AT-009 | Metadata-only changed retained conversation | Markdown identical; source metadata difference recorded |
| AT-010 | `RAW_INTERNAL_REFERENCE` | QUARANTINE or production REFUSED; never READY |
| AT-011 | `SOURCE_CITATION_INVALID_URL_PLACEHOLDER` | QUARANTINE or REFUSED; precise item evidence |
| AT-012 | `SOURCE_CITATION_WITHOUT_USABLE_URL` | QUARANTINE or REFUSED; precise item evidence |
| AT-013 | `UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE` | QUARANTINE or REFUSED; precise item evidence |
| AT-014 | `UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN` | QUARANTINE or REFUSED; precise item evidence |
| AT-015 | `UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES` synthetic fixture | QUARANTINE or REFUSED; precise item evidence |
| AT-016 | Recognized non-source tool annotation | Explicit annotation; no source URL claim; regression reviewed |
| AT-017 | Supported complete visible asset | Source and sidecar hashes equal; header and decoder pass |
| AT-018 | Existing missing-asset conversation | REFUSED; refusal receipt only; no transcript package |
| AT-019 | Unsupported pointer scheme fixture | REFUSED `ASSET_POINTER_SCHEME_UNSUPPORTED` |
| AT-020 | Unrecognized header fixture | REFUSED `ASSET_SIGNATURE_UNRECOGNIZED` |
| AT-021 | Missing declared media type fixture | REFUSED `ASSET_DECLARED_MEDIA_TYPE_MISSING` |
| AT-022 | Declared/detected mismatch fixture | REFUSED `ASSET_SIGNATURE_MEDIA_TYPE_MISMATCH` |
| AT-023 | Truncated but header-recognizable image | Header gate passes; decoder gate refuses |
| AT-024 | Decoder unavailable | REFUSED `ASSET_DECODER_UNAVAILABLE` |
| AT-025 | Decompression or frame-count limit exceeded | REFUSED `ASSET_RESOURCE_LIMIT_EXCEEDED` |
| AT-026 | PNG, JPEG, GIF, and WebP control assets | Full decode and copy validation pass for each |
| AT-027 | Copy corruption injected in safe fixture | REFUSED; destination checksum mismatch |
| AT-028 | Unsupported visible content shape | REFUSED; no silent omission |
| AT-029 | Materially new schema profile | REFUSED `SCHEMA_UNVALIDATED` until approved regression |
| AT-030 | Content round-trip mutation fixture | REFUSED `CONTENT_FIDELITY_FAILURE` |
| AT-031 | Existing package destination | Refuse before write; prior package unchanged |
| AT-032 | Injected failure during package construction | No partial destination; only temporary state removed |
| AT-033 | Direct output path inside `GC TEXT FILES` test replica | Refused by boundary guard |
| AT-034 | Symlinked path into protected-root test replica | Refused after path resolution |
| AT-035 | Output path inside official export or Phase 1–3 evidence | Refused without source change |
| AT-036 | Verifier-PASS staged transcript | PASS retained; `source_sha256` equals manifest hash |
| AT-037 | Verifier-FAIL protocol fixture | Converter status remains separate; archive eligibility false |
| AT-038 | Verifier result for different bytes | `HANDOFF_HASH_MISMATCH`; acceptance blocked |
| AT-039 | Current Prompt #35 timestamp | Verifier PASS and current-timestamp gate pass |
| AT-040 | Recognized historical timestamp in a new-candidate fixture | Verifier may remain PASS; current-timestamp gate fails |
| AT-041 | Filename derivation | Uses Prompt #35 Eastern Time; unique and convention-compliant |
| AT-042 | Topic classification left blank | Acceptance blocked; no inferred folder |
| AT-043 | Missing manual-review field | Acceptance blocked `REVIEW_INCOMPLETE` |
| AT-044 | No archive authorization | Protected write disabled |
| AT-045 | No spreadsheet authorization | Workbook remains unopened for editing |
| AT-046 | Complete evidence-unit inventory | Every permanent component and checksum verifies |
| AT-047 | Failed spreadsheet step in archive-replica simulation | Placed test transcript retained; additive reconciliation created |
| AT-048 | Correction request against immutable test record | In-place edit refused; additive relationship record produced |
| AT-049 | No-network test after export acquisition | Conversion and review complete locally |
| AT-050 | Final preservation comparison | Git and all protected-source hashes equal Phase 5 baseline |

## Manual Test Surfaces

A reviewer must visually inspect at least one no-asset READY package, one single-asset READY package, one multi-asset READY package, each supported observed image type, one citation QUARANTINE package, one missing-asset refusal receipt, one Verifier PASS, and one Verifier FAIL. Manual inspection does not waive automated results.

## Exit Criteria

All fifty mandatory tests pass; no protected source changes; no unknown or downgraded category; exact cross-export regression remains stable; all application checks pass; documentation matches behavior; an independent reviewer signs the test record; and a separate owner decision authorizes or declines one live pilot. Failure of any preservation, exactness, citation, asset, decoder, path-guard, authorization, or immutability test is a production NO-GO.
