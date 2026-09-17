# Targeted diagnostic validation

## Executed outcomes

| Batch | Selection | Tests | Failures | Errors | Result |
|---|---|---:|---:|---:|---|
| f374118d-a701-4c09-aa7a-7b98f325efa1 | Focused readiness | 7 | 0 | 0 | PASS |
| 16a56595-131a-4229-b1de-61501e04877b | test_saved_queries_fts_searches_and_metadata | 1 | 0 | 0 | PASS |

Readiness covered interrupted writes, synchronization-error propagation, batch isolation, deliberately failed-fixture retention, source-identity/checksum diagnostics, malformed-record refusal, constructor/recording-failure retention, and bounded evidence growth. These were deliberately injected synthetic conditions, not observed storage failures.

The compatibility method ran once after readiness and resource review. It validated saved-query count 19, FTS external-content consistency, expected searches, and published filename/build metadata through rebuild and fresh verification. Its 21 source-capture records all had matching identities. The original uninjected Source changed before capture discrepancy did not recur. A single passing run does not establish its cause or prove it cannot recur.

## Cleanup

Seven readiness runs and two compatibility runs were cleaned only through registered ownership and recorded child exits. Cleanup inventories preceded deletion; separate fresh processes verified absence. A further independent process, PID 16842, checked all nine exact new paths and found them absent. No historical runtime directory was inspected. Prior recorded cleanup claims remain historical evidence, not revalidated claims.

## Resources

| Measurement | Readiness | Compatibility |
|---|---:|---:|
| Sampled peak live runtime bytes | 17,309 | 1,956,914 |
| Main process peak RSS bytes | 46,530,560 | 50,331,648 |
| Child peak RSS bytes | 39,747,584 | 17,072,128 |

New journal growth was 5,221,708 bytes in total: test_results 3,724,529; cleanup_verification 1,495,945; resource_measurements 1,234. Readiness resource review observed 31,233,011,712 available storage bytes before compatibility execution. No resource concern was identified for this bounded run. Disk samples can miss instantaneous peaks; journal growth is measured separately. No production sizing threshold is proposed.

## Preservation and limits

Thirty-three payload copies across the four preservation packages matched recorded checksums. All 31 permitted original canonical/accepted source files matched reference copies. The 59 retained extraction/helper definitions and schema/query SQL remain unchanged; schema 5 and extraction rules 2026-08-03.1 remain controlling.

No full suite, rotation campaign, concurrency campaign, production catalog, service, application, network, backup, Git mutation or accession operation occurred. Complete power-loss durability and physical-drive protection are not established. Same-filesystem recovery is not independent backup. Earlier diagnostic batch authorship/execution provenance remains unresolved. No iCloud cause is inferred.

Raw results remain in append-only evidence frames. Summary interpretation and the independent new-run absence check are in evidence/failure_matrix.json. The current implementation diff is relative to reference/pre-repair-source/.
