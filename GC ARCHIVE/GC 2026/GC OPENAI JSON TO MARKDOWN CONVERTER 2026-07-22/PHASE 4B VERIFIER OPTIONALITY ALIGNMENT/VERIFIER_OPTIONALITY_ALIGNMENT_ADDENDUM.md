# Phase 4B Verifier Optionality Alignment Addendum

**Date:** July 23, 2026  
**Documentation status:** `APPROVED`  
**Implementation status:** `NOT_AUTHORIZED_BY_THIS_ADDENDUM`  
**Decision class:** additive alignment with current canonical methodology  
**Completed evidence modified:** none

## Executive Decision

The Grand Chronology Verifier is an entirely optional advisory application. The export project must preserve that status.

The proposed Phase 5 Stager must not modify, import, invoke, launch, test, orchestrate, or depend upon the Verifier. No Verifier report or `PASS` result may be required for Stager status, package completeness, protocol review, session classification, official status, factual review, later human consideration, or a future pilot request.

The completed Phase 4 and Phase 4A packages predate or do not reflect the current optionality rule. Their mandatory Verifier provisions are superseded prospectively by this addendum. Their remaining controls are preserved.

## Reason for Additive Alignment

The current canonical sources state:

- protocol compliance is determined from the session record itself;
- no particular application is required;
- the Verifier is optional and advisory;
- the absence of a Verifier result is not a protocol defect or incomplete workflow;
- `PASS` does not determine official status; and
- `PASS` does not establish factual or scholarly accuracy.

The completed export-project design instead requires a Verifier handoff, makes a Verifier result part of the permanent evidence unit, includes mandatory Verifier acceptance tests, and requires Verifier `PASS` for a future pilot candidate.

Silently editing the completed packages would damage traceability. This addendum preserves them and records the later controlling decision separately.

## Scope of Supersession

Phase 4B supersedes only provisions that:

1. require the Verifier to run;
2. require the Stager to invoke, orchestrate, adapt, or test the Verifier;
3. require a Verifier result for package completeness, review completeness, retention completeness, acceptance, or a pilot;
4. treat Verifier `FAIL` as changing Stager status or official eligibility;
5. treat a Verifier hash mismatch as invalidating the underlying Stager package rather than the mismatched report; or
6. require a Verifier source or interface change.

No other completed requirement is reduced.

## Effective Status Model

The Stager status model concerns official-export derivative fidelity and package integrity:

- `READY`: the exact selected conversation was converted and packaged with all mandatory source, content, citation, asset, decoder, checksum, schema, atomicity, path, and manifest gates satisfied.
- `QUARANTINE`: a diagnostic derivative exists outside `GC TEXT FILES` and is explicitly ineligible for strict fidelity treatment under an applicable Stager category.
- `REFUSED`: a source, identity, schema, content, asset, decoder, integrity, or package failure prevents a transcript package.

Stager status must remain separate from:

- `protocol_review_status`;
- `timestamp_convention_status`;
- `session_classification`;
- `factual_review_status`;
- `archive_authorization_status`; and
- any optional advisory report.

Recommended review-record structure:

```json
{
  "stager_status": "READY",
  "conversion_fidelity_status": "EXACT",
  "citation_status": "CLEAR",
  "asset_status": "COMPLETE",
  "package_integrity_status": "VERIFIED",
  "protocol_review_status": "NOT_REVIEWED",
  "timestamp_convention_status": "NOT_REVIEWED",
  "session_classification": "UNDECIDED",
  "optional_advisory_evidence": [],
  "factual_review_status": "NOT_REVIEWED",
  "archive_authorization_status": "NOT_AUTHORIZED"
}
```

This is a design example, not an adopted production schema.

## Draft and Nonofficial Sessions

The Stager must be capable of faithfully deriving a conversation that is not a completed official session. Technical fidelity and protocol completeness are different questions.

A draft may therefore have:

```json
{
  "stager_status": "READY",
  "protocol_review_status": "INCOMPLETE_SESSION",
  "session_classification": "DRAFT",
  "optional_advisory_evidence": []
}
```

`READY` in this context means the official-export derivative is complete and faithful. It does not mean that the session is official, protocol-complete, factually reliable, or authorized for placement.

## Optional Advisory Evidence

An operator may voluntarily create a Verifier report outside the Stager workflow. Phase 5 is not required to implement a Verifier-specific attachment command, parser, adapter, or schema.

If an optional Verifier report is later linked by a human review or evidence system:

1. it must remain clearly labeled `OPTIONAL_ADVISORY`;
2. its result must not change Stager status;
3. its absence must not create an error or incomplete field;
4. its analyzed source checksum should equal the reviewed Markdown checksum;
5. a checksum mismatch invalidates only the report-to-transcript association; and
6. `PASS` or `FAIL` remains an advisory description under the Verifier's own current rules.

Phase 5 may provide a generic optional-evidence reference list, but it must not require a Verifier-shaped record or execute Verifier behavior.

## Effective Stager Architecture

```mermaid
flowchart LR
    Z["Official OpenAI ZIP<br/>preservation master"] --> S["Thin local Stager<br/>inspect, stage, verify package, prepare review"]
    S --> H["Human review of session record<br/>protocol, timestamp, classification, metadata"]
    H --> R["Separate authorization request"]
    O["Optional advisory tool report<br/>created outside Stager"] -. "may be linked additively" .-> H
    R -. "not authorized in Phase 5" .-> A["GC TEXT FILES and spreadsheet"]
```

The Stager owns:

- official-export intake and integrity;
- exact conversation-ID selection;
- copied converter execution;
- active-visible-branch and exact round-trip controls;
- citation disposition;
- same-export asset authority;
- signature and bounded decoder validation;
- package state, manifests, inventories, and checksums;
- atomic no-overwrite output;
- protected-path guards;
- review-record preparation; and
- authorization guards.

The Stager does not own:

- Grand Chronology protocol adjudication;
- Verifier execution or adaptation;
- official-session classification;
- factual or scholarly judgment;
- archive placement;
- spreadsheet or SQLite writing; or
- methodology adoption.

## Effective Command Surface

The reduced Phase 5 command surface should be:

```text
gc_openai_export_stager inspect --source-zip ZIP --conversation-id ID --record NEW.json
gc_openai_export_stager stage --source-zip ZIP --conversation-id ID --package-dir NEW_DIR
gc_openai_export_stager verify-package --package-dir DIR --record NEW.json
gc_openai_export_stager prepare-review --package-dir DIR --record NEW.json
```

`verify-package` verifies package checksums, inventory, manifest consistency, asset sidecars, and provenance. It does not invoke or emulate the Grand Chronology Verifier and does not determine protocol conformance.

`prepare-review` populates known technical evidence and leaves protocol, timestamp, classification, factual, filename, proposed-placement, and spreadsheet-value judgments incomplete for human review. It does not require a Verifier field.

## Decision Delta

### Completed Phase 4

| Decision | Effective Phase 4B treatment |
|---|---|
| `DEC-001` | Retained. The converter remains the technical foundation, not immediate archive authority. |
| `DEC-002` | Retained. Source-authority hierarchy is unchanged. |
| `DEC-003` | Retained. Citation quarantine remains disqualifying for strict Stager `READY`. |
| `DEC-004` | Retained. No citation exception or inferred URL is introduced. |
| `DEC-005` | Retained. Missing authoritative assets remain hard `REFUSED`. |
| `DEC-006` | Retained. Bounded decoder validation remains mandatory. |
| `DEC-007` | Refined. Converter, protocol review, timestamp, classification, factual review, authorization, and any optional advisory result remain separate dimensions; the advisory dimension may be absent. |
| `DEC-008` | Refined. A Verifier result belongs to the evidence unit only if voluntarily generated and retained. |
| `DEC-009` | Refined. The Stager owns no Verifier handoff or orchestration. Direct session-record review remains outside the Stager's technical-fidelity responsibility. |
| `DEC-010` | Retained. Transcript and spreadsheet writes require separate target-specific authority. |
| `DEC-011` | Retained. Existing transcript records remain immutable. |
| `DEC-012` | Retained as a later operational recommendation; no action is authorized here. |
| `DEC-013` | Superseded prospectively by the narrower Phase 4B Phase 5 authorization proposal. |

### Completed Phase 4A

| Decision | Effective Phase 4B treatment |
|---|---|
| `P4A-D01` | Retained. The official OpenAI ZIP remains the preservation master. |
| `P4A-D02` | Retained. A copy of the validated Phase 3 converter remains the proposed production engine. |
| `P4A-D03` | Retained. No external converter becomes the Grand Chronology authority. |
| `P4A-D04` | Retained. Phase 5 remains a thin local command-line Stager. |
| `P4A-D05` | Refined only to remove mandatory Verifier gates; every unaffected control remains binding. |
| `P4A-D06` | Retained and strengthened: no Verifier source change, invocation, adapter, test, or dependency in Phase 5. |
| `P4A-D07` | Retained. Methodology replacement remains a separate later decision. |
| `P4A-D08` | Retained. Archive, spreadsheet, SQLite, and live-pilot writes remain excluded. |
| `P4A-D09` | Retained. External converter code requires separate review and approval. |
| `P4A-D10` | Refined: a later pilot still requires separate authorization, but not Verifier `PASS`. |

## Requirements and Acceptance Tests

Nine of the fifty Phase 4 requirements receive explicit deltas in [REQUIREMENTS_DELTA.json](REQUIREMENTS_DELTA.json). The other forty-one remain effective without change.

Seven of the fifty acceptance-test outcomes receive explicit deltas in [ACCEPTANCE_TEST_DELTA.md](ACCEPTANCE_TEST_DELTA.md). The other forty-three remain effective without change.

The test identifiers remain `AT-001` through `AT-050`. No test identifier is deleted, renumbered, or counted twice.

## Retained Mandatory Controls

Phase 4B does not weaken:

1. official ZIP authority, checksum, and integrity testing;
2. read-only extraction provenance and complete member inventory;
3. exact-ID selection across all shards;
4. canonical JSON identity and schema-profile controls;
5. active-visible-branch reconstruction;
6. exact ordered visible role-and-content round trip;
7. all six citation categories and zero-quarantine requirement for strict `READY`;
8. same-export-only asset authority;
9. source/destination checksums and signatures;
10. bounded full-decoder validation and resource limits;
11. hard refusal for missing authoritative assets;
12. prohibition on omission, retrieval, substitution, reconstruction, repair, transcoding, or recompression;
13. mutually exclusive technical status;
14. no-overwrite atomic package creation;
15. protected-root and symlink-resolved path guards;
16. complete versioned manifests and append-only audit records;
17. immutable completed manifests and additive relationships;
18. human review and separate authorization records;
19. no runtime network access; and
20. final preservation comparison.

## Later Pilot Condition

A later pilot request must name:

- one new, nondefective, strict Stager-`READY` session;
- a direct, recorded confirmation that the session satisfies the applicable protocol;
- current Prompt #35 timestamp status;
- human classification as an official-session candidate;
- the exact intended final path;
- the exact proposed spreadsheet row; and
- the exact package and transcript checksums.

Verifier `PASS` is not a prerequisite. A Verifier report may be absent.

## Phase 4B Decision Register

| ID | Decision | Status |
|---|---|---|
| `P4B-D01` | Preserve completed Phase 1–4A evidence and align by additive delta | APPROVED |
| `P4B-D02` | Make the Verifier entirely optional and advisory in the export design | APPROVED |
| `P4B-D03` | Prohibit Phase 5 from modifying, invoking, testing, orchestrating, or depending on the Verifier | APPROVED |
| `P4B-D04` | Define Stager status solely through export-fidelity and package controls | APPROVED |
| `P4B-D05` | Keep protocol review and session classification method-neutral and separate | APPROVED |
| `P4B-D06` | Permit technically `READY` packages for faithfully exported drafts or other nonofficial sessions | APPROVED |
| `P4B-D07` | Make any advisory report optional evidence whose mismatch invalidates only its association | APPROVED |
| `P4B-D08` | Retain all fifty requirement and test identifiers through explicit deltas | APPROVED |
| `P4B-D09` | Remove Verifier `PASS` from any future pilot prerequisite | APPROVED |
| `P4B-D10` | Require separate owner approval of the superseding Phase 5 authorization | APPROVED |

## Conclusion

The export project should answer whether an exact official conversation was transformed into a faithful, complete, reproducible derivative. It should not make an optional protocol-audit application a technical dependency or authority.

Phase 4B restores that boundary without weakening the preservation and fidelity contract.
