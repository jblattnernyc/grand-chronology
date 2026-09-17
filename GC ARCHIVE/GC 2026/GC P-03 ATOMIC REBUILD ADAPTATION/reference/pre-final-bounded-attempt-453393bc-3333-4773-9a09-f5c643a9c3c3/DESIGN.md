# Broader harness adaptation — partial validation

The underlying synthetic catalog algorithm and source-identity safeguards remain unchanged. The latest patch adds explicit component-group selections for initialization, ownership, rotation, recovery, boundaries, cleanup, compatibility and Make. This avoids a single unbounded evidence batch.

Detailed scenario payloads are appended once as scenario_event records. Detailed cleanup inventories and capture records are appended once as predeletion_inventory records. Routine latest-state records retain compact summaries; raw details remain in earlier journal frames. Consumers must distinguish record kinds rather than treating every intermediate frame as a complete current-state snapshot. Catalog/run registration occurs at stable state-record boundaries in the tested harness; broader concurrency validation was not reached.

Disk sampling now occurs at coordinator hooks as well as test and cleanup boundaries. It includes only this process's registered new-run trees. No historical runtime traversal is performed. These samples are not exact instantaneous disk peaks. V2 frame and per-process growth limits remain the existing synthetic guardrails.

Unexpected failures preserve the failed run and anchor, with per-run failure inventories and source capture records. The current failure shows ctime-only variation within otherwise matching postrewrite source snapshots. The expected capture identity checks still include ctime. No repair or interpretation of that variation was implemented.

The current evidence reader preserves legacy/V1/V2 frames and explicit interrupted-tail dispositions. It remains a synthetic diagnostic mechanism, not an assurance of arbitrary-client coordination, hostile same-user isolation, complete power-loss durability or independent backup. Operational storage and actual maintenance procedures remain unresolved. The accepted targeted design is preserved under reference/pre-broader-validation/DESIGN.md.

## Instrumented diagnostic continuation

Checksum-framed per-run atomic diagnostic records and expanded intent observations are implemented. The records describe Python-level observations, not complete external-process activity. Full-lifetime transition detection and raw-intent preservation before cleanup remain blocking gaps; see TERMINAL_REPORT.md.

## Provisional retention gate
The new harness replays source observations and explicitly expected fixture-write operations, rejecting unexplained lifetime changes before cleanup. It archives raw intent/diagnostic bytes in 128 KiB chunks with per-chunk and per-file hashes and a completion record, and latches cleanup refusals. Root ownership, child exits, namespace ownership and predeletion identities must pass. Only the first readiness method executed; full validation is incomplete. The gate currently omits the specific failing entry and expected/observed tuple in its refusal evidence. Readiness and earlier modes remain unvalidated after these changes.


## September 15 cleanup-diagnostic phase

Bounded cleanup diagnostics were implemented and the injected-observation check passed. Retention readiness stopped after four passing tests and one error on an uninjected raw-diagnostic identity mismatch; the sixth test was not executed. Complete preapproval inventories now survive refusal, but precise raw-preservation refusal diagnostics remain incomplete. Retained runs remain owner-disposition artifacts. See TERMINAL_REPORT.md, VALIDATION_REPORT.md, and evidence/failure_matrix.json for exact evidence and limitations. No adoption, broader validation, canonical integration, or production operation is authorized.
