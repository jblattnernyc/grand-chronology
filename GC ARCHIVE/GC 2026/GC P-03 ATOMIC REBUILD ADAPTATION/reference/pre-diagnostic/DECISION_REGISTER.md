# Continuation decision register

| Basis | Decision or observation |
|---|---|
| Owner authorization | Reuse the exact workspace; preserve prior reports and evidence before edits. |
| Independently observed | Preflight, original nonruntime manifest, exclusion, 31 source/reference pairs and 13 preserved records matched. |
| Owner boundary | Historical runtime contents remain uninspected and untouched. |
| Authored repair | Persist raw output, method status, launch/exit records and run ownership; journal filesystem write intents; register only new run paths. |
| Authored repair | Use a run-directory bootstrap lock around initial validation/adoption, then the catalog's stable lock; require MAINTENANCE=1 in Make. |
| Executed failure | Discovery loaded duplicate harness module state. Corrected by aliasing __main__ as fixture_factory. |
| Execution mistake | A patch command used the wrong relative working path, so it failed before modification. A following invocation interpreted an unsupported cleanup argument as a test pattern and ran zero tests. Its recorded PASSED is not acceptance. A zero-test guard was added. |
| Executed readiness | Four tests passed, including persisted child status, injected cleanup refusal/retry and fresh-process remnant checks. |
| Executed full suite | Eleven methods passed; the twelfth errored with Source changed before capture. Seven nested parser regressions passed. |
| Safety stop | The failing source-identity change was not deliberately injected. No identity check was relaxed and no further suite was run. |
| Evidence limitation | The exception omitted the source path and differing identity fields. Mutable event/cleanup lists were also aliased across batches during cleanup recovery; per-batch scenario totals are unreliable. |
| Independently observed cleanup | All 32 newly registered run paths were absent in a fresh process. Historical runtime was not enumerated. |
| Historical limitations preserved | No cause is assigned to iCloud; neither this discrepancy nor the prior harness defects explain the accepted experiment's earlier cleanup discrepancy. |

Raw method outputs and summaries remain in evidence/test_results.json. Interpretations are in evidence/failure_matrix.json. The original attempt's evidence remains unchanged under reference/prior-attempt/.
