# Final Schema Compatibility Record and Additive Correction

## Status

`PASS — CORRECTED ADDITIVELY AFTER INDEPENDENT REVIEW`

This record supersedes only the two erroneous human-readable checksum values in
`SCHEMA_COMPATIBILITY_RECORD.md`. The earlier record remains preserved as
pre-review evidence and was not edited.

## Correct Validated Profile Checksums

| Profile | Correct SHA-256 |
|---|---|
| `schemas/phase3_schema_july6.json` | `7c3393a293fe8e76e560849e7abf24471d1882ac557f498a122fbb47513b7f34` |
| `schemas/phase3_schema_july21.json` | `cdb8d5254abded136219bff52c78a21ca83f90ca24b3eba99576d408a0da1326` |

These values match both the Stager copies and the completed protected Phase 3
schema-profile originals. The Stager already calculated and emitted the correct
hashes dynamically; the defect was limited to the pre-review narrative record.

## Compatibility Policy

The effective policy remains:

- profile top-level conversation keys, node keys, message keys, content keys,
  content types, part shapes, and content-reference types;
- require every observed key or shape to occur in a validated profile;
- record validated-but-unobserved shapes without false refusal;
- refuse newly observed shapes as `SCHEMA_UNVALIDATED`; and
- preserve separate content-fidelity, citation, asset, and unsupported-visible
  content gates.

## Correction Relationship

- relationship type: `ADDITIVE_EVIDENCE_CORRECTION`
- reason: incorrect copied-profile checksum transcription
- identified by:
  `INDEPENDENT_IMPLEMENTATION_EVIDENCE_REVIEW.md`, finding `P5-IR-005`
- earlier record modified: `false`
- protected Phase 3 evidence modified: `false`

