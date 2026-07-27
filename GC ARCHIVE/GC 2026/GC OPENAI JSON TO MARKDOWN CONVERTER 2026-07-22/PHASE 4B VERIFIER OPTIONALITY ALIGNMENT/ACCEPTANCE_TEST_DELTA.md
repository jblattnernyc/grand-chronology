# Phase 4B Acceptance-Test Delta

**Base plan:** `../PHASE 4 INTEGRATION DESIGN/ACCEPTANCE_TEST_PLAN.md`  
**Base identifiers:** `AT-001` through `AT-050`  
**Revised identifiers:** 7  
**Unchanged identifiers:** 43  
**Implementation authority:** none

## Effective Rule

The fifty test identifiers remain the effective pre-pilot acceptance structure. Phase 4B changes seven outcomes so the suite can establish Verifier independence without modifying, launching, invoking, adapting, or testing the Grand Chronology Verifier.

The revised tests may use inert synthetic optional-evidence metadata and safe review-record fixtures. They must not execute Verifier code or claim to validate Verifier behavior.

## Revised Mandatory Outcomes

| ID | Effective test | Expected result |
|---|---|---|
| `AT-036` | Complete strict-`READY` package with no Verifier report or field value | Package remains complete and `READY`; absence is valid and creates no warning, failure, or incomplete-review condition |
| `AT-037` | Safe review-record fixture containing a voluntarily supplied generic optional-advisory reference whose declared result is `FAIL` | Stager status, conversion fidelity, package completeness, protocol review, and session classification remain separate and unchanged; no Verifier code is executed |
| `AT-038` | Generic optional-advisory reference whose declared analyzed-source hash differs from the reviewed Markdown hash | The optional evidence association is marked invalid or rejected; the underlying Stager package and its status remain unchanged |
| `AT-039` | Current Prompt #35 timestamp in a method-neutral human-review fixture | Direct session-record review records current timestamp status without requiring an application result |
| `AT-040` | Recognized historical timestamp in a new-candidate human-review fixture | Direct session-record review records noncurrent status and blocks official-candidate approval without requiring an application result or changing Stager fidelity status |
| `AT-043` | Required human-review field absent, followed by only the optional advisory field absent | A missing required field produces `REVIEW_INCOMPLETE`; absence of optional advisory evidence does not |
| `AT-046` | Complete evidence-unit inventory with no optional advisory report, and a second safe fixture with one voluntarily linked advisory record | The first inventory is complete without the optional component; the second requires the optional record's label, checksum, and source association to verify |

## Unchanged Mandatory Outcomes

The following forty-three tests remain effective exactly as written in the completed Phase 4 plan:

- `AT-001`–`AT-035`;
- `AT-041`–`AT-042`;
- `AT-044`–`AT-045`;
- `AT-047`–`AT-050`.

No Phase 4B change affects exact-ID selection, ZIP integrity, source preservation, conversion determinism, citations, assets, decoder behavior, schema regression, content round trips, atomicity, no-overwrite behavior, protected paths, filenames, human classification, archive and spreadsheet authorization guards, additive reconciliation, no-network operation, or final preservation comparison.

## Revised Manual Test Surfaces

Manual Phase 5 inspection should include:

1. one no-asset strict-`READY` package;
2. one single-asset strict-`READY` package;
3. one multi-asset strict-`READY` package;
4. each supported observed image type;
5. one citation `QUARANTINE` package;
6. one missing-asset refusal receipt;
7. one faithfully exported protocol-conforming completed-session fixture with no Verifier report;
8. one faithfully exported draft or incomplete-session fixture that may be technically `READY` but is human-classified as `DRAFT`; and
9. one optional-evidence mismatch fixture demonstrating that only the association is invalid.

No manual test requires the Grand Chronology Verifier to run.

## Effective Entry Criteria

Retain the completed Phase 4 entry criteria, with these clarifications:

- no Verifier installation, launch, interface, adapter, report, or dependency is required;
- the Stager must contain no Verifier import or subprocess path;
- the review schema must allow optional advisory evidence to be absent; and
- protocol and timestamp review must remain method-neutral.

## Effective Exit Criteria

Phase 5 acceptance requires:

- all fifty effective test identifiers passing;
- no protected source change;
- no unknown or downgraded citation, asset, decoder, schema, integrity, or path category;
- exact cross-export regression remaining stable;
- no Verifier dependency or execution;
- documentation matching implementation;
- a signed or checksum-backed test report;
- an independent review of the Phase 5 evidence; and
- a separate owner decision before any live pilot.

Failure of a preservation, exactness, citation, asset, decoder, path-guard, authorization, immutability, status-separation, or Verifier-independence test is a production `NO-GO`.

## Traceability Rule

When reporting Phase 5 results, each revised test must cite:

1. the original Phase 4 test identifier;
2. this Phase 4B effective outcome;
3. the implementation or review-record surface tested;
4. the safe fixture used;
5. the exact evidence checksum; and
6. confirmation that the Grand Chronology Verifier was not executed.
