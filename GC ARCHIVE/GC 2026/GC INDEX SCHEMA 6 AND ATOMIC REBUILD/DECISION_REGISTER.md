# P-03 decision register

| ID | Basis | Decision and disposition |
|---|---|---|
| D-01 | Owner authorization | Restrict all development and runtime writes to the exact excluded workspace; no canonical integration or production operation. |
| D-02 | Owner accepted initial design | Reliability first. Retain schema 5, extraction rules 2026-08-03.1, extraction functions, SQL schema, saved queries, and FTS structure. |
| D-03 | Owner authorization and design assumption | Require an explicit maintenance assertion plus cooperating-process locks. External service shutdown is a precondition, not inferred from lock acquisition. |
| D-04 | Experimental design | Use a unique run per attempt, immutable source-byte capture, isolated candidate, validated previous generation, atomic state records, and exact hash-based recovery. |
| D-05 | Experimental design | Add only technical rebuild_build_id metadata in the existing key/value table; preserve published filename metadata and all source-derived meanings. |
| D-06 | Owner authorization | Refuse existing WAL mode and all journal/sidecar states. Do not repair, checkpoint, or normalize. Missing/invalid initial catalogs are refusals. |
| D-07 | Owner authorization | Recovery cannot replace unidentified/newer bytes. Ambiguous generations require owner disposition. |
| D-08 | Independent synthetic observation | The first validator rejected sqlite_stat1/sqlite_stat4 created by unchanged PRAGMA optimize. Recognize their exact observed structures without changing schema or extraction. |
| D-09 | Independent synthetic testing | The initial suite failed at the new structure validator; a later Make dependency edit had a syntax error. Preserve those raw results separately from the corrected final test results. Neither failure changed canonical files. |
| D-10 | Experimental design | Use Make dependencies to order combined and parallel goals. Refuse generic clean; exact harness ownership controls cleanup. |
| D-11 | Owner handoff | P-01 sampled backup confidence and unverified workspace backup remain limitations. Do not inspect closed projects, operate Time Machine, or create a backup mechanism. |
| D-12 | Owner handoff | Preserve P-02 provenance and semantic distinctions; defer semantic implementation and any parser defects. Its 43 scenarios are not executed here as a production oracle. |
| D-13 | Validation limit | Process exits, SQLite commits, fsync, and successful replacement do not establish full power-loss durability or physical-drive protection. |
