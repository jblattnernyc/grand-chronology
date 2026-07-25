# Status Separation, Verifier Independence, and Generic Optional Evidence

## Technical Status Contract

`READY`, `QUARANTINE`, and `REFUSED` are deterministic, mutually exclusive
technical outcomes.

`READY` means only that one exact official-export conversation was transformed
and packaged with all technical-fidelity gates satisfied. `QUARANTINE` preserves
a technically rendered package whose citation evidence remains quarantined.
`REFUSED` produces no transcript package.

Every package and review bundle keeps these fields separate:

1. `stager_status`
2. `conversion_fidelity_status`
3. `citation_status`
4. `asset_status`
5. `package_integrity_status`
6. `protocol_review_status`
7. `timestamp_convention_status`
8. `session_classification`
9. `factual_review_status`
10. `archive_authorization_status`
11. `optional_advisory_evidence`

A technically `READY` package may remain `DRAFT`, `NOT_REVIEWED`, and
`NOT_AUTHORIZED`.

## Verifier Independence

The Grand Chronology Verifier is outside the Stager. Phase 5 neither imports,
invokes, launches, tests, adapts, emulates, nor depends upon it. No Verifier
version, schema, `source_sha256`, result, report, or field value is required.
Its absence is valid and causes no warning, incomplete condition, or acceptance
blocker.

The implementation contains only an inert `verifier_invoked: false` boundary
assertion in generated records and explanatory documentation. This assertion
does not constitute a Verifier interface.

## Generic Optional Advisory Evidence

`optional_advisory_evidence` is a generic list and is valid when empty. A
voluntary item requires only:

- a generic `evidence_type`;
- a human-readable `label`;
- the advisory record SHA-256; and
- the SHA-256 of the Markdown it analyzed.

The item may retain its own declared result without changing technical status,
protocol status, classification, package completeness, or archive
authorization. A mismatched analyzed-source hash invalidates only that
association.

The Phase 4B effective outcomes for AT-036, AT-037, AT-038, AT-039, AT-040,
AT-043, and AT-046 are implemented and tested under this contract.

