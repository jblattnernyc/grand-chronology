# Traceability Matrix

## Purpose

The authoritative proposed-requirement record is `requirements.json`. The mechanically derived `traceability_matrix.csv` presents the same fifty requirements for spreadsheet review. Each row includes requirement ID, policy area, statement, supporting Phase 3 evidence, responsible component or human role, acceptance criterion, failure or quarantine behavior, separate-authorization flag, and authorization stage.

## Evidence Codes

| Code | Source |
|---|---|
| `E-P3-REPORT` | Parent `PHASE3_REPORT.md` |
| `E-P3-CROSS` | Parent `CROSS_EXPORT_REPORT.md` |
| `E-P3-CENSUS` | Parent `CENSUS_REPORT.md` |
| `E-P3-REQUIREMENTS` | Parent `INTEGRATION_REQUIREMENTS.md` |
| `E-P3-GATE` | Parent `results/phase3_validation_gate.json` |
| `E-P3-SUMMARY` | Parent `results/phase3_cross_export_summary.json` |

## Coverage Summary

| Policy area | Requirement IDs |
|---|---|
| Conversation identity and selection | `REQ-ID-001`–`002`, `REQ-SEL-001` |
| Official export and preservation master | `REQ-EXP-001`–`003` |
| Atomic package, status, and manifest | `REQ-PKG-001`–`003` |
| Citation fidelity | `REQ-CIT-001`–`005` |
| Asset and media fidelity | `REQ-AST-001`–`007` |
| Exact visible content | `REQ-FID-001` |
| Verifier and timestamp handoff | `REQ-VER-001`–`003` |
| Scholarly and manual review | `REQ-QLT-001`, `REQ-REV-001` |
| Filename, classification, and authorization | `REQ-NAME-001`, `REQ-CLASS-001`, `REQ-AUTH-001`–`002` |
| Placement and immutability | `REQ-ARC-001`–`002` |
| Package retention | `REQ-RET-001`–`004` |
| Additive corrections | `REQ-COR-001`–`002` |
| Schema, guards, and application boundaries | `REQ-SCH-001`, `REQ-GRD-001`, `REQ-APP-001`–`003` |
| Superpower retirement | `REQ-OPS-001` |
| Rollback and recovery | `REQ-RBK-001`–`002` |
| Testing, audit, and external actions | `REQ-TST-001`, `REQ-AUD-001`, `REQ-EXT-001` |

## Decision Trace

The thirteen proposed decisions in `decisions.json` answer the required adoption questions and cite the same evidence catalog. Narrative implementations are located in the Executive Decision Memorandum and the corresponding policy documents. No requirement or decision is authorized merely because it appears in a traceability record.
