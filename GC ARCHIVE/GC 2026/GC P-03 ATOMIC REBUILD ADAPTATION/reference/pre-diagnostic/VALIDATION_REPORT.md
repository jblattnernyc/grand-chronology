# Continuation validation report — blocked

## Exact executed outcomes

| Invocation | Methods | Passed | Failures | Errors | Interpretation |
|---|---:|---:|---:|---:|---|
| First readiness | 1 | 0 | 0 | 1 | Duplicate harness module state; corrected afterward |
| Accidental cleanup-pattern invocation | 0 | 0 | 0 | 0 | No validation; recorded PASSED must not be treated as success |
| Repaired cleanup/readiness suite | 4 | 4 | 0 | 0 | Readiness passed |
| Full suite, stopped early | 12 | 11 | 0 | 1 | Source identity changed before capture |

Seven nested parser regression tests passed in the full-suite compatibility method. These counts must not be added to prior accepted 32/7/119 results. Cross-batch event counts are unreliable and are not reported as validation totals.

The full-suite error occurred in test_saved_queries_fts_searches_and_metadata, during Run.verify -> snapshot, after rebuild returned. The refusal was Source changed before capture. The test did not deliberately inject an identity change. The recorded tuple compares device, inode, size, mtime and ctime; the exception did not preserve the path or differing component. No claim of changed source bytes, filesystem corruption or iCloud causation is supported. The existing guard was preserved and testing stopped.

Completed full-suite methods cover source eligibility/ignored-byte policy, injected identity/dataless/path refusals, WAL/sidecar refusal, cleanup readiness, unchanged extraction/SQL, candidate corruption refusal and parser regressions. Dedicated initialization/adoption, concurrency, Make, recovery and repeated-rotation methods were not reached. Passing incidental operations do not establish those complete requirements.

## Preservation and cleanup

The original nonruntime inventory matched 59 checksums, with only the manifest itself excluded. Thirteen prior report/evidence copies match their preservation inventory. All 31 permitted canonical/accepted source files still match the reference copies. Fifty-nine retained builder definitions and SQL bytes remain unchanged.

Thirty-two continuation UUID run directories were created. Bounded cleanup used recorded ownership, exact entry inventories and exited-child records. Fresh verification process 8775 checked absence at every exact new path without enumerating runtime. All were absent. Historical runtime contents were not accessed; the earlier 51-run record remains unverified here. Run-level cleanup succeeded; this does not cure the test/evidence defects.

## Resource and evidence limits

The successful readiness batch sampled 521,475 live runtime bytes. Its process peak RSS was 40,599,552 bytes and child peak RSS was 17,055,744 bytes. These are readiness-only values; sampled disk excludes evidence-file growth and can miss intermediate peaks. Full-suite peak disk/memory measurements were not saved on failure and remain unavailable.

Raw method output, errors and summaries are retained in evidence/test_results.json. The cleanup-recovery helper aliased event/cleanup arrays across batches; per-batch scenario totals must not be relied on. Current cleanup records and a separate fresh absence check are in evidence/cleanup_verification.json. Evidence persistence itself needs interruption-safe replacement and failed-fixture retention before another attempt.

No complete synthetic acceptance, operational storage suitability, power-loss durability, independent backup coverage or canonical integration is established.

P-03 SUCCESSOR SYNTHETIC PHASE BLOCKED — OWNER DIRECTION REQUIRED
