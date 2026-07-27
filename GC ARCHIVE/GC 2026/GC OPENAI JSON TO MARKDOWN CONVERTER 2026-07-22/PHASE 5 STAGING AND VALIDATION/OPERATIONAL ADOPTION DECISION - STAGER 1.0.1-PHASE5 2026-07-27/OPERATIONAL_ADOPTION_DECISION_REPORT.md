# Operational Adoption Decision Report

## Decision

**OPERATIONAL_ADOPTION_STATUS: `AUTHORIZED_ASSET_FREE_ONLY`**

Grand Chronology OpenAI Export Stager version `1.0.1-phase5` is adopted as the current bounded official-export staging workflow for asset-free sessions only.

This decision does not authorize a live run. The first operational use with an official OpenAI export requires a separate owner authorization.

## Release Identity

- Application: Grand Chronology OpenAI Export Stager
- Version: `1.0.1-phase5`
- Assessed release-manifest SHA-256: `03fedff7a29688e7128e3101edc8000519a80006397323369f3b44fbd4771b20`
- `VERSION.json` SHA-256: `3978ff7d4f13de3041689546b915ba76970efecc09bb94e3c7cb81f72d6f0340`
- Assessed source commit: `9dc4cafc2b17a7ecf93ee6e90ee9d75e65e49946`
- Current decision base: `e30454feb8d34505202492a54f898b74cef1a5eb`

## Conditional-Adoption Requirements

### Source-Control Preservation — Satisfied

The assessed Stager source and adopted methodology were merged through private PR #2. The assessed source commit is an ancestor of the current `main` commit. The release checksum manifest verifies all 32 entries.

### Content-Recovery Coverage — Owner Accepted with Metadata Limitation

The owner accepts the private Grand Chronology Git repository as adequate independent content-recovery coverage for tracked `GC ARCHIVE` evidence and relevant source material contained within that tree.

This is a bounded content-recovery determination. Git does not preserve every macOS extended attribute, Finder attribute, immutable flag, access-control-list entry, or creation timestamp and is not a metadata-complete backup. The standing project requirement for metadata-preserving backup remains unchanged.

### Asset-Bearing Coverage — Restricted

Initial operational adoption is limited to asset-free sessions.

Asset-bearing operational use remains `NOT_AUTHORIZED` until a separately authorized asset-bearing official pilot completes:

1. same-export asset resolution;
2. asset copy;
3. source-and-destination digest equality;
4. signature validation;
5. complete decoder validation;
6. package inventory;
7. retained-package verification; and
8. preservation comparison.

### Pilot 2 Checksum Transcription — Reconciled Additively

The sealed Pilot 2 `PILOT_COMMAND_AND_RUNTIME_RECORD.md` records an incorrect `VERSION.json` checksum:

```text
3978ff7d142c7b4a6f82d7627b179f70c8fc8137d9f38a6f8b855c6510639489
```

The verified value is:

```text
3978ff7d4f13de3041689546b915ba76970efecc09bb94e3c7cb81f72d6f0340
```

The sealed record remains unchanged. The separate additive reconciliation record explains the documentary discrepancy and its limited evidentiary effect.

### Runtime and Human-Decision Boundaries — Mandatory

The Stager remains a local technical-preparation workflow with no runtime network retrieval or external repair. `READY`, `QUARANTINE`, and `REFUSED` remain technical outcomes only. They do not determine protocol conformance, timestamp status, session classification, filename, topic placement, factual reliability, archival acceptance, spreadsheet values, index status, or operational authorization.

The Grand Chronology Verifier remains optional and independent.

## Verified Evidence and Owner Attestation

Local Git history and GitHub metadata independently verify the two merge commits, PR identities, commit ancestry, tracked archive count, and successful GitHub Actions results. Local read-only inspection also confirms 1,377 tracked `GC ARCHIVE` files and an existing SQLite catalog containing 432 indexed sessions with `quick_check=ok`.

The completed clean-clone network recovery-test result is recorded here as an owner-attested prior result. It was not rerun under this authorization because a new network recovery test requires its own explicit authorization.

## Validation and Preservation

- Operational-adoption assessment checksum manifest: 10 of 10 entries passed.
- Pilot 2 closeout checksum manifest: 31 of 31 entries passed.
- Pilot 2 retained-package checksum manifest: 4 of 4 entries passed.
- Stager release checksum manifest: 32 of 32 entries passed.
- Relevant assessment and Pilot 2 JSON records: 24 of 24 parsed.
- `make check`: `PASS`.
- `make git-check`: `PASS`.
- Existing `GC ARCHIVE` records changed: no.
- Files under `GC TEXT FILES` changed: no.
- Sealed assessment or Pilot 2 records changed: no.
- Stager application source changed: no.

## Remaining Authorization Boundaries

The following remain `NOT_AUTHORIZED`:

- the first live operational use with an official OpenAI export;
- every asset-bearing operational run;
- archival placement under `GC TEXT FILES`;
- spreadsheet modification;
- SQLite-index modification;
- factual or scholarly approval;
- publication or external transmission; and
- merge of the review pull request created for these records.

## Created Decision Records

1. `OWNER_AUTHORIZATION_RECEIPT.md`
2. `PILOT_2_CHECKSUM_TRANSCRIPTION_RECONCILIATION.md`
3. `OPERATIONAL_ADOPTION_DECISION.json`
4. `OPERATIONAL_ADOPTION_DECISION_REPORT.md`
5. `DECISION_EVIDENCE_AND_PRESERVATION_VERIFICATION.json`
6. `CHECKSUMS.sha256`
