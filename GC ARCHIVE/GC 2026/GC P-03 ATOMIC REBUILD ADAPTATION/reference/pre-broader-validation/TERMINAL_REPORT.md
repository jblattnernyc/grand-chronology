# Targeted diagnostic continuation — terminal report

## Outcome

TARGETED DIAGNOSTIC CONTINUATION COMPLETE — BROADER P-03 VALIDATION NOT PERFORMED.

Seven focused readiness tests passed. The specified test_saved_queries_fts_searches_and_metadata ran exactly once and passed. All 21 compatibility capture identities matched; the prior uninjected discrepancy did not recur. This does not establish its cause or prove nonrecurrence.

## Preservation and source changes

Four sources were preserved unchanged under reference/pre-repair-source/, with PRESERVATION_INVENTORY.json as the fifth new retained file. Three sources were repaired: implementation/atomic_rebuild.py, tests/fixture_factory.py and tests/test_cleanup.py. The copied tests/test_compatibility.py required no change. Reports, source inventory, summary evidence, patch and final checksum inventory were updated within their authorized paths. Raw evidence files received new frames without replacing old bytes.

All 33 payloads across the four prior preservation packages verified against their recorded checksums. All 31 permitted original canonical/accepted sources matched references. The 59 retained extraction/helper definitions and SQL schema/query bytes remain unchanged. Schema 5 and extraction rules 2026-08-03.1 remain unchanged. Existing historical workspace runtime and successor historical runtime were not inspected.

## Repairs and tests

The harness now uses bounded streaming/cached evidence reads, checksummed V2 append frames, explicit interrupted-tail dispositions, malformed-record refusal, bounded frame/process evidence growth, deep-copied batch state without repeated history, early fixture registration, and per-run failure records for constructor and recording errors. Existing identity checks are retained.

Readiness batch f374118d-a701-4c09-aa7a-7b98f325efa1: 7 tests, 0 failures, 0 errors. Compatibility batch 16a56595-131a-4229-b1de-61501e04877b: 1 test, 0 failures, 0 errors. No unexpected failed run arose. Deliberate readiness failure injections were retained and then cleaned as documented synthetic probes.

## Cleanup and resources

All nine new run directories were independently confirmed absent, including a final exact-path check by fresh process 16842. No historical runtime was enumerated, reused or removed. Detailed ownership, child exits, inventories and per-run verification remain in evidence frames; independent final observations are in evidence/failure_matrix.json.

Readiness: 17,309 sampled runtime bytes; 46,530,560 main-process peak RSS bytes; 39,747,584 child peak RSS bytes. Compatibility: 1,956,914 sampled runtime bytes; 50,331,648 main-process peak RSS bytes; 17,072,128 child peak RSS bytes. Total new journal growth was 5,221,708 bytes. These are synthetic measurements; sampled disk may miss intermediate peaks. Available storage before compatibility was 31,233,011,712 bytes. No production capacity threshold is inferred.

## Final Git and limitations

Initial/final bounded Git checks used GIT_OPTIONAL_LOCKS=0 and 30-second limits. Main remained at 524f165e1569511ed79ffc9e28462ebada738b73 with clean porcelain status. No workspace content is tracked/staged; all 97 retained nonruntime files are ignored. No Git mutation occurred.

The original discrepancy and earlier diagnostic batch provenance remain unresolved. No iCloud attribution is made. Full P-03 ownership/rotation/recovery/concurrency/Make acceptance remains unestablished. Operational storage, actual maintenance coordination, backup coverage, power-loss durability and physical-drive protection remain unresolved. No network, service, application, production SQLite, backup or accession operation occurred. Same-filesystem recovery is not independent backup.

The next decision is whether to authorize broader synthetic validation under the repaired harness. No further execution occurred. See INTEGRATION_PROPOSAL.md.

## Exact retained nonruntime inventory

The checksum manifest covers the following files except itself. Runtime is excluded. Previously embedded inventories retain their historical scope.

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

TARGETED DIAGNOSTIC CONTINUATION COMPLETE — BROADER VALIDATION REQUIRES OWNER AUTHORIZATION
