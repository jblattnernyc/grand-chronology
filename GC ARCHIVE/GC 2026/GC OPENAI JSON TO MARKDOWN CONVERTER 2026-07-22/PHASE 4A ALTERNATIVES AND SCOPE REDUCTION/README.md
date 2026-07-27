# Phase 4A Alternatives and Scope Reduction

## Status

This directory is an additive, documentation-only addendum to the completed Phase 4 integration-design package. It records the external-software review performed after Phase 4 and narrows the proposed Phase 5 implementation to the smallest production component that can preserve all approved fidelity, provenance, review, and authorization controls.

**Decision:** retain the validated Phase 3 converter as the proposed production conversion core; do not adopt an external converter as the Grand Chronology authority; and reduce Phase 5 to a thin, local command-line Grand Chronology OpenAI Export Stager.

Every decision in this directory is `PROPOSED_NOT_AUTHORIZED` unless the owner separately approves the revised Phase 5 authorization. Phase 4A does not authorize application implementation, methodology changes, operational adoption, a live pilot, or any archive, spreadsheet, or database write.

## Authorization Boundary

The owner authorized Phase 4A to:

- create new additive documentation only;
- preserve all completed Phase 1–4 artifacts unchanged;
- record the external-tool assessment;
- retain the validated Phase 3 converter as the proposed production core;
- reduce Phase 5 to a thin local command-line Stager; and
- produce an exact revised Phase 5 authorization for review.

The authorization expressly prohibited:

- modification of `GC APPS`, `GC TEXT FILES`, spreadsheets, SQLite, official exports, existing reports, or methodology;
- installation or execution of third-party software;
- application implementation;
- external data transmission;
- a live pilot;
- commit, push, or branch operations.

No existing Phase 4 document is superseded or altered by this package. Where Phase 4A narrows a proposed implementation choice, it does so prospectively and leaves the completed Phase 4 record intact.

## Deliverables

- [ALTERNATIVES_AND_SCOPE_REDUCTION_ADDENDUM.md](ALTERNATIVES_AND_SCOPE_REDUCTION_ADDENDUM.md): primary decision record, capability analysis, reduced architecture, retained controls, and implementation boundaries.
- [ALTERNATIVE_TOOL_DECISION_MATRIX.csv](ALTERNATIVE_TOOL_DECISION_MATRIX.csv): concise machine-readable comparison of the reviewed alternatives.
- [SOURCE_REGISTER.md](SOURCE_REGISTER.md): source list, review method, evidentiary limits, and terminology.
- [REVISED_PHASE5_AUTHORIZATION.md](REVISED_PHASE5_AUTHORIZATION.md): exact proposed authorization for a later owner decision.
- [PHASE4A_VALIDATION_REPORT.md](PHASE4A_VALIDATION_REPORT.md): scope, preservation, content, and checksum validation results.
- `CHECKSUMS.sha256`: SHA-256 inventory of the Phase 4A deliverables.

## Relationship to Phase 4

Phase 4 correctly determined that Grand Chronology requires a production-owned Stager around the validated converter. Phase 4A does not reverse that decision. It clarifies that the Stager should initially be a small command-line orchestration and safety component, not a broad application project.

The following Phase 4 conclusions remain unchanged:

1. The official OpenAI ZIP is the preservation master; its checksum is provenance and integrity evidence.
2. The Phase 3 converter is technically qualified as the replacement conversion foundation for the tested schemas.
3. Citation-incomplete conversations are not strict `READY`.
4. Missing authoritative assets require `REFUSED`.
5. Converter status, Verifier status, timestamp status, metadata quality, authorization, and factual review remain separate judgments.
6. The permanent evidence unit must retain provenance, outputs, assets, checksums, validation, review, and authorization records.
7. No Phase 5 test output may enter `GC TEXT FILES`.
8. A live pilot requires a distinct later authorization.

## Recommended Review Order

1. Read the primary addendum.
2. Review the decision matrix and source register.
3. Review the revised Phase 5 authorization.
4. Confirm that the validation report and checksum inventory pass.
5. Approve, revise, or decline the revised Phase 5 authorization as a separate decision.
