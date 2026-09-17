# Broader P-03 synthetic validation — terminal report

## Outcome

BLOCKED on an unexplained source-identity change. The cleanup/harness group passed 11 methods. Initialization then passed 3 methods and errored in test_legacy_adoption_preserves_bytes during rebuild postpublication verification: Sources changed during verification. Total: 15 executed, 14 passed, 1 error, no assertion failures. No further group or retry was executed.

The retained captures show ctime variation for both synthetic sources while captured hashes, device, inode, size and mtime matched within their postrewrite groups. This is stronger diagnostic evidence than the previous unlocated refusal, but it does not identify the responsible operation or external cause. Source checks remain unchanged. No iCloud attribution is made.

## Preflight and preservation

Bounded read-only Git commands used GIT_OPTIONAL_LOCKS=0 and 30-second limits. Exact root, main and HEAD 524f165e1569511ed79ffc9e28462ebada738b73 matched initially and finally; porcelain status was empty and no workspace content was tracked/staged. The preceding 96-entry nonruntime manifest matched before work. Ordinary path/availability checks passed, and reference/pre-broader-validation/ was collision-free.

Twenty-eight root reports, evidence, implementation and test files were copied byte-for-byte under that directory, plus a checksum inventory. All 61 payloads across preservation packages verified unchanged. All 31 permitted original canonical/accepted source files still match references. Fifty-nine extraction/helper definitions and both SQL files remain unchanged. Schema 5 and extraction rules 2026-08-03.1 remain unchanged. No existing reference package or historical runtime was modified.

## Implementation and requirement coverage

Only implementation/atomic_rebuild.py and tests/fixture_factory.py were adapted: component-group selectors, one-time detailed event/predeletion records, compact repeated status summaries, and disk samples at coordinator hooks. The scoped diff is in evidence/implementation.patch. Source-identity and parsing semantics were not changed.

Cleanup, evidence interruption/refusal, batch isolation, failure retention and independent cleanup tests passed. Bootstrap lock exclusion, empty initialization and initial-interruption refusal passed. The full adoption flow failed during its rebuild. Remaining initialization, persistent ownership/concurrency, rotation, recovery/interruption, boundary, compatibility and root/index Make groups were not reached. Complete coverage and integration readiness are not established. Detailed coverage is in VALIDATION_REPORT.md and evidence/failure_matrix.json.

## Exact retained runtime

Of 21 newly registered runs, 19 successful runs were independently confirmed absent. Two new roots remain unchanged for owner disposition:

- runtime/runs/3a9af8c3-7d5a-4523-9ac7-fa8d00649b9d — anchor; 7,026 regular-file bytes.
- runtime/runs/a45ad126-2823-4390-8027-b4d4effcf0d6 — failed adoption/rebuild; 1,530,043 regular-file bytes.

All their registered children are recorded exited. Per-run failure files preserve diagnostic inventories. Final retained entry identities/hashes and source ctime observations are recorded in evidence/failure_matrix.json. No deletion was attempted on these two retained roots. Historical runtime was not enumerated, inspected, reused or cleaned; its earlier reported remnants remain outside scope.

## Resources and durability

The successful group sampled 529,996 live runtime bytes, main peak RSS 49,446,912 bytes, child peak RSS 37,650,432 bytes, and 4,488,046 new evidence-write bytes. The failed group's peak measurements were not saved and remain unavailable. Its retained total 1,537,069 bytes is a postfailure measurement, not a peak. Samples may miss intermediate peaks. No production sizing threshold is proposed.

Candidate protection, pathname replacement, recovery, synchronization, complete power-loss durability and physical-drive protection remain distinct. This incomplete phase proves no complete production durability guarantee. Same-filesystem recovery is not independent backup. Production storage and actual maintenance/consumer coordination remain unresolved. No network, production SQLite, application/service, backup, Git mutation or archival operation occurred.

## Next owner decision

The recommended next scope is bounded read-only diagnosis of the two newly retained roots and their metadata/write-intent evidence. Preserve their state and do not rerun or weaken identity checks. Any change to source-state acceptance or any alternate storage experiment requires an exact owner decision. Canonical integration remains unready and unauthorized.

## Exact retained nonruntime inventory

There are 126 retained nonruntime files. All are Git-ignored. The final checksum manifest covers 125 files, excluding itself and the entire runtime subtree; prior embedded manifests retain their original scope.

- `.gitignore`
- `DECISION_REGISTER.md`
- `DESIGN.md`
- `INTEGRATION_PROPOSAL.md`
- `SOURCE_INVENTORY.json`
- `TERMINAL_REPORT.md`
- `VALIDATION_REPORT.md`
- `WORKSPACE_CHARTER.md`
- `evidence/cleanup_verification.json`
- `evidence/failure_matrix.json`
- `evidence/final_inventory.sha256`
- `evidence/implementation.patch`
- `evidence/resource_measurements.json`
- `evidence/test_results.json`
- `implementation/Makefile`
- `implementation/atomic_rebuild.py`
- `implementation/build_gc_text_index.py`
- `implementation/gc_queries.sql`
- `implementation/gc_schema.sql`
- `reference/accepted/DECISION_REGISTER.md`
- `reference/accepted/DESIGN.md`
- `reference/accepted/SOURCE_INVENTORY.json`
- `reference/accepted/TERMINAL_REPORT.md`
- `reference/accepted/VALIDATION_REPORT.md`
- `reference/accepted/WORKSPACE_CHARTER.md`
- `reference/accepted/evidence/failure_matrix.json`
- `reference/accepted/evidence/final_inventory.sha256`
- `reference/accepted/evidence/implementation.patch`
- `reference/accepted/evidence/test_results.json`
- `reference/accepted/implementation/Makefile`
- `reference/accepted/implementation/atomic_rebuild.py`
- `reference/accepted/implementation/build_gc_text_index.py`
- `reference/accepted/implementation/gc_queries.sql`
- `reference/accepted/implementation/gc_schema.sql`
- `reference/accepted/tests/fixture_factory.py`
- `reference/accepted/tests/test_boundaries.py`
- `reference/accepted/tests/test_compatibility.py`
- `reference/accepted/tests/test_rebuild.py`
- `reference/accepted/tests/test_recovery.py`
- `reference/appended-evidence-review/PRESERVATION_INVENTORY.json`
- `reference/appended-evidence-review/cleanup_verification.json`
- `reference/appended-evidence-review/resource_measurements.json`
- `reference/appended-evidence-review/test_results.json`
- `reference/canonical/CHANGELOG.md`
- `reference/canonical/Makefile`
- `reference/canonical/README.md`
- `reference/canonical/USER_GUIDE.md`
- `reference/canonical/build_gc_text_index.py`
- `reference/canonical/gc_queries.sql`
- `reference/canonical/gc_schema.sql`
- `reference/canonical/index.gitignore`
- `reference/canonical/root.Makefile`
- `reference/canonical/test_build_gc_text_index.py`
- `reference/canonical/test_sqlite_readonly.py`
- `reference/pre-broader-validation/DECISION_REGISTER.md`
- `reference/pre-broader-validation/DESIGN.md`
- `reference/pre-broader-validation/INTEGRATION_PROPOSAL.md`
- `reference/pre-broader-validation/PRESERVATION_INVENTORY.json`
- `reference/pre-broader-validation/SOURCE_INVENTORY.json`
- `reference/pre-broader-validation/TERMINAL_REPORT.md`
- `reference/pre-broader-validation/VALIDATION_REPORT.md`
- `reference/pre-broader-validation/WORKSPACE_CHARTER.md`
- `reference/pre-broader-validation/evidence/cleanup_verification.json`
- `reference/pre-broader-validation/evidence/failure_matrix.json`
- `reference/pre-broader-validation/evidence/final_inventory.sha256`
- `reference/pre-broader-validation/evidence/implementation.patch`
- `reference/pre-broader-validation/evidence/resource_measurements.json`
- `reference/pre-broader-validation/evidence/test_results.json`
- `reference/pre-broader-validation/implementation/Makefile`
- `reference/pre-broader-validation/implementation/atomic_rebuild.py`
- `reference/pre-broader-validation/implementation/build_gc_text_index.py`
- `reference/pre-broader-validation/implementation/gc_queries.sql`
- `reference/pre-broader-validation/implementation/gc_schema.sql`
- `reference/pre-broader-validation/tests/fixture_factory.py`
- `reference/pre-broader-validation/tests/root.Makefile`
- `reference/pre-broader-validation/tests/test_boundaries.py`
- `reference/pre-broader-validation/tests/test_cleanup.py`
- `reference/pre-broader-validation/tests/test_compatibility.py`
- `reference/pre-broader-validation/tests/test_initialization.py`
- `reference/pre-broader-validation/tests/test_make.py`
- `reference/pre-broader-validation/tests/test_ownership.py`
- `reference/pre-broader-validation/tests/test_recovery.py`
- `reference/pre-broader-validation/tests/test_rotation.py`
- `reference/pre-diagnostic/DECISION_REGISTER.md`
- `reference/pre-diagnostic/DESIGN.md`
- `reference/pre-diagnostic/INTEGRATION_PROPOSAL.md`
- `reference/pre-diagnostic/PRESERVATION_INVENTORY.json`
- `reference/pre-diagnostic/SOURCE_INVENTORY.json`
- `reference/pre-diagnostic/TERMINAL_REPORT.md`
- `reference/pre-diagnostic/VALIDATION_REPORT.md`
- `reference/pre-diagnostic/WORKSPACE_CHARTER.md`
- `reference/pre-diagnostic/evidence/cleanup_verification.json`
- `reference/pre-diagnostic/evidence/failure_matrix.json`
- `reference/pre-diagnostic/evidence/final_inventory.sha256`
- `reference/pre-diagnostic/evidence/implementation.patch`
- `reference/pre-diagnostic/evidence/resource_measurements.json`
- `reference/pre-diagnostic/evidence/test_results.json`
- `reference/pre-repair-source/PRESERVATION_INVENTORY.json`
- `reference/pre-repair-source/implementation/atomic_rebuild.py`
- `reference/pre-repair-source/tests/fixture_factory.py`
- `reference/pre-repair-source/tests/test_cleanup.py`
- `reference/pre-repair-source/tests/test_compatibility.py`
- `reference/prior-attempt/DECISION_REGISTER.md`
- `reference/prior-attempt/DESIGN.md`
- `reference/prior-attempt/INTEGRATION_PROPOSAL.md`
- `reference/prior-attempt/PRESERVATION_INVENTORY.json`
- `reference/prior-attempt/SOURCE_INVENTORY.json`
- `reference/prior-attempt/TERMINAL_REPORT.md`
- `reference/prior-attempt/VALIDATION_REPORT.md`
- `reference/prior-attempt/WORKSPACE_CHARTER.md`
- `reference/prior-attempt/evidence/cleanup_verification.json`
- `reference/prior-attempt/evidence/failure_matrix.json`
- `reference/prior-attempt/evidence/final_inventory.sha256`
- `reference/prior-attempt/evidence/implementation.patch`
- `reference/prior-attempt/evidence/resource_measurements.json`
- `reference/prior-attempt/evidence/test_results.json`
- `tests/fixture_factory.py`
- `tests/root.Makefile`
- `tests/test_boundaries.py`
- `tests/test_cleanup.py`
- `tests/test_compatibility.py`
- `tests/test_initialization.py`
- `tests/test_make.py`
- `tests/test_ownership.py`
- `tests/test_recovery.py`
- `tests/test_rotation.py`

P-03 SUCCESSOR SYNTHETIC PHASE BLOCKED — OWNER DIRECTION REQUIRED
