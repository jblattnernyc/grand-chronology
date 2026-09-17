# Broader validation decision register

- Owner accepted the targeted diagnostic results and authorized broader synthetic validation only.
- Preflight and the preceding nonruntime checksum inventory passed. Twenty-eight deliverables plus preservation inventory were added under reference/pre-broader-validation/.
- Harness adaptation: explicit component-group selection; large inventories/capture records are journaled once before deletion; repeated status frames carry compact summaries. Coordinator hooks also sample owned synthetic disk usage.
- Cleanup/harness group: 11 methods passed.
- Initialization group: 3 methods passed; the legacy-adoption/rebuild method errored on an uninjected source-state comparison. Stop condition applied; no retry or further group.
- Diagnostic observation: source ctime varied while captured bytes, device, inode, size and mtime matched within each postrewrite group. Cause remains unresolved. Do not infer iCloud causation or relax source checks.
- Preservation: failed run and anchor retained; 19 successful new run paths independently absent. Historical runtime remains uninspected.
- Overall disposition: broader acceptance and integration readiness remain unestablished. Owner direction is needed for the two retained new runs and further diagnosis.

## Instrumented diagnostic disposition

Owner authorized preservation, focused instrumentation readiness, and one adoption test. Five readiness tests and one adoption test passed. Retrospective evidence revealed unexplained ctime/flag transitions before deliberate rewrite. Stop further execution. Do not infer causation, alter identity acceptance, or attribute changes to iCloud. The successful-run cleanup occurred before this finding; its retention gap is explicit.
