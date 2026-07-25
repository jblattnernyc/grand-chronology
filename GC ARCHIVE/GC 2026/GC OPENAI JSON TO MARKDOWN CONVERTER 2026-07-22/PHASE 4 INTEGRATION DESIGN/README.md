# Phase 4 Integration Design

## Status

This directory is the preservation-safe Phase 4 design package for replacing the Superpower ChatGPT Markdown workflow with the validated official OpenAI JSON-to-Markdown converter. It is documentation and integration design only. It does not authorize production integration, archival placement, spreadsheet changes, database changes, or modification of any completed Phase 1–3 artifact.

**Overall recommendation:** approve a bounded Phase 5 implementation project, but do not authorize immediate operational adoption or any write to `GC TEXT FILES`. The converter is technically qualified as the replacement foundation for the two tested official export schemas. Citation policy, decoder-level media validation, production ownership, methodology changes, Verifier orchestration, retention infrastructure, and explicit archive-write controls must first be implemented and tested.

## Preservation Boundary

All Phase 4 output is confined to this directory. Every location outside it was treated as read-only. The preexisting working tree was dirty; its exact Git state, all tracked and untracked nonignored file hashes, and all 234 prior converter-project artifact hashes were recorded before substantive work in [PRESERVATION_BASELINE.md](PRESERVATION_BASELINE.md) and `baseline/`.

No existing Grand Chronology source, application, methodology document, transcript, spreadsheet, database, official OpenAI export, Superpower artifact, or Phase 1–3 converter artifact is modified by this package.

## Evidence Basis

The design relies principally on these completed Phase 3 records in the parent directory:

- `PHASE3_REPORT.md` (`E-P3-REPORT`)
- `CROSS_EXPORT_REPORT.md` (`E-P3-CROSS`)
- `CENSUS_REPORT.md` (`E-P3-CENSUS`)
- `INTEGRATION_REQUIREMENTS.md` (`E-P3-REQUIREMENTS`)
- `results/phase3_validation_gate.json` (`E-P3-GATE`)
- `results/phase3_cross_export_summary.json` (`E-P3-SUMMARY`)

Phase 3 established 4,901 exact visible-content census round trips; deterministic Markdown for 2,419 unchanged retained conversations; stable Markdown despite metadata-only source changes for 17 retained conversations; zero classification regressions; 653 present, signature-matching visible assets; two missing visible asset files; 252 July 21 citation-quarantined conversations; 2,211 strict passes; 32 passing automated tests; and a passing package gate.

## Required Distinctions

The package preserves six independent judgments:

1. Source-package integrity and provenance.
2. Converter visible-content, citation, and asset fidelity.
3. Grand Chronology Verifier protocol conformance.
4. Prompt #35 and current timestamp-convention status.
5. Filename, topic placement, and spreadsheet metadata quality.
6. Factual, historical, scientific, and scholarly reliability.

`EXACT` does not mean Verifier `PASS`. Verifier `PASS` does not mean factual accuracy. A newly created official session additionally requires the current timestamp convention even when the Verifier recognizes older conventions as nonfatal historical classifications.

## Deliverable Map

### Decisions and workflow

- [EXECUTIVE_DECISION_MEMO.md](EXECUTIVE_DECISION_MEMO.md)
- [TARGET_WORKFLOW_SPECIFICATION.md](TARGET_WORKFLOW_SPECIFICATION.md)
- [STANDARD_OPERATING_PROCEDURE_DRAFT.md](STANDARD_OPERATING_PROCEDURE_DRAFT.md)
- [STAGING_REVIEW_AND_ACCEPTANCE_GATES.md](STAGING_REVIEW_AND_ACCEPTANCE_GATES.md)
- [VERIFIER_HANDOFF_SPECIFICATION.md](VERIFIER_HANDOFF_SPECIFICATION.md)

### Policies

- [CITATION_QUARANTINE_POLICY.md](CITATION_QUARANTINE_POLICY.md)
- [ASSET_AND_MEDIA_POLICY.md](ASSET_AND_MEDIA_POLICY.md)
- [PACKAGE_AND_MANIFEST_RETENTION_POLICY.md](PACKAGE_AND_MANIFEST_RETENTION_POLICY.md)
- [EXISTING_TRANSCRIPT_TREATMENT.md](EXISTING_TRANSCRIPT_TREATMENT.md)
- [ROLLBACK_AND_RECOVERY_PLAN.md](ROLLBACK_AND_RECOVERY_PLAN.md)

### Proposed future changes

- [PROPOSED_METHODOLOGY_CHANGES.md](PROPOSED_METHODOLOGY_CHANGES.md)
- [PROPOSED_APPLICATION_CHANGES.md](PROPOSED_APPLICATION_CHANGES.md)
- [IMPLEMENTATION_SEQUENCE.md](IMPLEMENTATION_SEQUENCE.md)
- [ACCEPTANCE_TEST_PLAN.md](ACCEPTANCE_TEST_PLAN.md)
- [RISK_REGISTER.md](RISK_REGISTER.md)

### Traceability, machine records, and closure

- [TRACEABILITY_MATRIX.md](TRACEABILITY_MATRIX.md)
- `requirements.json`
- `decisions.json`
- `traceability_matrix.csv`
- [PHASE4_FINAL_REPORT.md](PHASE4_FINAL_REPORT.md)
- `artifact_inventory.json`
- `CHECKSUMS.sha256`
- `validation/`

## Review Order

Review the Executive Decision Memo first, then the target workflow and acceptance gates, then the three fidelity and retention policies. Review proposed methodology and application changes only after accepting the policy decisions. Use the traceability matrix to evaluate each requirement against Phase 3 evidence and its failure behavior.

## Authorization State

Every proposal in this directory is labeled `PROPOSED_NOT_AUTHORIZED`. Neither the documents nor the machine-readable records constitute permission to implement, archive a transcript, edit a spreadsheet, modify SQLite, change methodology, or alter an application.
