# P-03 validation report — cleanup resolved

EXPERIMENTAL IMPLEMENTATION VALIDATED ON SYNTHETIC DATA

P-03 SYNTHETIC WORKSPACE PHASE COMPLETE — AWAITING OWNER REVIEW — NO CANONICAL INTEGRATION OR PRODUCTION OPERATION AUTHORIZED

## Owner-authorized cleanup resolution

The owner separately authorized nonrecursive removal of the four recorded run roots
and the single empty sources/ child. Immediately before removal, all five paths
matched their recorded inode identities, device 16777229, UID 501, ordinary-directory
status, zero filesystem flags, lexical containment, exact case, and expected contents.
The sources/ child was removed first. Each of the five directories was removed only
with os.rmdir after confirming it was empty. A separate fresh process independently
confirmed all five paths absent and runtime/runs/ empty. No runtime artifact remains.

The original cleanup records, earlier blocked audit, test failures, successful test
results, and retained-directory identities remain preserved in evidence/test_results.json.
The reason the first cleanup records reported removal while directory shells remained
is still unresolved. This owner-authorized disposition resolves the retained-artifact
blocker; it does not establish a cause or correct the harness's reporting behavior.

No tests were rerun. The prior final results remain 32 passing top-level methods,
seven nested parser regressions, and 119 named scenario events. Implementation,
tests, reference copies, and canonical sources were not modified. No production,
network, Git, or archival accession operation was performed during this cleanup.
Earlier Git/source observations below are historical implementation-phase evidence,
not fresh checks made under this cleanup authorization. Workspace inventory hashes
confirm that all files outside the five authorized closeout-record targets remain
unchanged from the preceding manifest.

The exact 27-file deliverable inventory and proposed later integration targets are
retained in the companion TERMINAL_REPORT.md. The checksum manifest
was refreshed after the authorized evidence/report updates and excludes itself.

## Preserved original report — historical blocked disposition

The following report is retained verbatim as the earlier state. Its blocked status
and retained-artifact statements are superseded only by the cleanup resolution above.

---

# P-03 validation report

Disposition: BLOCKED AT INDEPENDENT CLEANUP AUDIT — OWNER DIRECTION REQUIRED.
The experimental implementation's final synthetic suite passed, but the phase is
not declared complete because four run-directory shells remain under uncertain
current cleanup ownership.

## Final executed results

- 32 top-level unittest methods: 0 failures, 0 errors, 0 skips; elapsed 11.003 seconds.
- 119 named scenario events. These are parameterized observations and process events,
  not 119 independent test methods. The final harness created and reported removing
  113 run directories.
- Seven copied parser regression tests passed inside one compatibility method, with
  all temporary fixtures explicitly confined to that method's run tmp/ directory.
- Every one of the 19 unchanged saved SQL statements executed during candidate and
  catalog validation. FTS external-content rank=1 integrity checks passed for valid
  catalogs; intentionally damaged FTS candidates were rejected.
- Expected searches returned 3 syntheticmarker records, 2 inflationary epoch records,
  and 1 newgenerationmarker record in the three-record compatibility catalog.
- Fourteen rebuild stages and five recovery stages were interrupted in harness-owned
  child processes using exit code 73. Recovery preserved or restored the recorded old
  generation. Three cooperating reader/writer/rebuild children were terminated only
  through their retained harness Popen identities after refusal tests.
- Standalone serial and parallel rebuild-check and combined parallel Make goals passed.
  Missing inputs/catalogs and generic clean were refused.
- Source additions, disappearance, changed bytes, ignored-file additions, parser
  failures, source-open denial, candidate corruption, schema/version/identity changes,
  WAL/SHM/journal states, orphan sidecars, aliases, links, collisions, and simulated
  disk-full/permission/fsync/replacement faults behaved as asserted.
- Fresh-connection postpublication failure was followed by explicit identity-checked
  recovery. Unknown/newer bytes and mismatched recovery identities were refused.

Raw unittest output, per-scenario data, generation hashes, source inventories,
subprocess output, and pre-deletion inventories are in evidence/test_results.json.
Interpretive requirement mapping is separately recorded in evidence/failure_matrix.json.

## Development failures retained

The first suite ran 25 methods with 10 failures and 22 errors (including parameterized
subtest failures). The new validator rejected SQLite-owned optimizer statistics
created by the unchanged builder. An isolated observation identified sqlite_stat1
and sqlite_stat4. After correcting the validator, 25 methods passed. Expanded tests
then ran 32 methods with 2 Make syntax failures from an experimental dependency edit.
After correcting the Makefile, the final 32-method suite passed. All earlier raw
results remain in the test-results history; they are not represented as passes.

## Independent closeout finding

The final harness reports no retained runs. An independent directory listing found
these four remnants from the first batch despite its recorded removal events:

- `runtime/runs/test_existing_parser_regressions_in_bounded_synthetic_tmp_a96bbd765d464d749cf684695ead7d1a` (empty)
- `runtime/runs/test_symbolic_links_and_hard_link_aliases_0ece66201e6d461cbfad13dfbb911c9c` (contains the empty `sources/` directory)
- `runtime/runs/test_symbolic_links_and_hard_link_aliases_87f670bd5a9f4fcfae8d9362d3ed3151` (empty)
- `runtime/runs/test_symbolic_links_and_hard_link_aliases_ca180427d12b4ad2a428be8a339d80ec` (empty)

All owner markers, databases, sidecars, fixture files, links, and temporary files are
absent from these remnants. Their paths match historical harness evidence, but their
continued presence/reappearance after recorded removal is unexplained. No current
owner marker remains. Cleanup stopped without removing or reusing the directories.
The discrepancy is a closeout blocker and supersedes the harness-only cleanup result.
No assertion is made about which process or mechanism caused it.

## Preservation and scope checks

Final SHA-256 and byte-count checks match all six canonical sources and immutable
reference copies. Implementation schema and saved-query files remain byte-identical
to their references. AST comparisons confirm all copied extraction functions and
record definitions are unchanged; only the unsafe build entry points and production
defaults were removed from the experimental builder.

Read-only Git checks with GIT_OPTIONAL_LOCKS=0 still report the exact root, main,
HEAD 524f165e1569511ed79ffc9e28462ebada738b73, empty porcelain status, and no tracked
or staged workspace content. git check-ignore confirms the workspace-local * rule.
This is not an archive-wide content comparison; actual transcript contents were not
accessed. No canonical source write, production SQLite operation, application/service
operation, network access, Git mutation, or archive accession occurred.

## Limits

DESIGN.md documents the cooperative maintenance assumption, fixed synthetic paths,
single-attempt model, no automatic bootstrap/rotation, conservative recovery, and
limits of fsync and process-termination evidence. Actual-corpus behavior, performance,
arbitrary external-client exclusion, hostile namespace races, complete power-loss
durability, physical-drive protection, and workspace backup coverage are unverified.
The copied legacy read-only Makefile test suite was inspected but not executed; its
applicable missing-catalog/read-only guarantees are covered by the new synthetic tests.

---

Current disposition: P-03 SYNTHETIC WORKSPACE PHASE COMPLETE — AWAITING OWNER REVIEW — NO CANONICAL INTEGRATION OR PRODUCTION OPERATION AUTHORIZED
