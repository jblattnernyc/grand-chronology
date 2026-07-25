# Schema Compatibility Record

## Validated Profiles

The Stager carries read-only copies of the completed Phase 3 schema profiles:

| Profile | SHA-256 |
|---|---|
| `schemas/phase3_schema_july6.json` | `7c339376e862dadfc5923605a90b9e70c511e9de812f3e5d483da4d29527aa8f` |
| `schemas/phase3_schema_july21.json` | `cdb8d58a57e9ebebc95602dc7cc37351e60a43aac5cc6f8b17db35f96993ca80` |

For every inspected export, the Stager profiles:

- top-level conversation keys;
- mapping-node keys;
- message keys;
- content keys;
- content types;
- content-part shapes; and
- content-reference types.

Every observed key or shape must occur in at least one validated profile.
Validated-but-unobserved keys are recorded and do not create a false refusal.
Any newly observed key or shape produces `SCHEMA_UNVALIDATED`; strict staging
refuses until a separately authorized regression review approves the new
profile.

The comparison does not replace content-fidelity, citation, or asset gates.
Unsupported visible content receives a specific fail-closed refusal even when
the same fixture would also expose a new schema shape.

## Validation Evidence

- Synthetic current-profile conversations stage as `READY`.
- A synthetic material new top-level key refuses as `SCHEMA_UNVALIDATED`.
- The complete observed profile and per-dimension comparison are retained in
  inspection and package source-selection records.
- The Stager JSON schema files passed syntax validation and are exercised
  against generated package, refusal, and review records by local tests.
- No external JSON Schema validator was installed; validation uses syntax
  checks plus deterministic contract tests for required, constant, enum, and
  boundary fields.

