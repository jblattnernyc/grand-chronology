# Successor continuation design — not accepted

## Catalog algorithm

The prototype retains schema 5, extraction rules 2026-08-03.1, 59 extraction/helper functions and record classes, schema SQL, saved queries and FTS definitions. The builder entry point routes into the synthetic coordinator without production defaults. A technical build identity uses the existing metadata table.

Catalog ownership binds UUID, run token, exact catalog/runtime paths, supported record version and lock device/inode. Initialization/adoption takes an exclusive nonblocking lock on the ordinary run directory before inspecting initial state and making validation copies; bootstrap then establishes the persistent catalog lock. Rebuild, recovery and rotation cleanup take the catalog lock. Cooperating consumers hold shared locks. These locks do not prove arbitrary client shutdown or hostile same-user isolation.

Initialization requires empty source/catalog/runtime state. Adoption validates a standalone schema-5 catalog without a build ID, retaining its bytes and recording ownership externally. Ambiguous, malformed, unsupported, WAL and sidecar states are refused rather than repaired. Partial initialization requires disposition.

Namespace inventory excludes hidden content and the root synthetic GC INDEX subtree before traversal. Only eligible .md/.txt bytes are captured. Ignored bytes are not read for inventory. Eligible names and captured device/inode/size/mtime/ctime identities and hashes are compared repeatedly. Source-derived extraction remains unchanged.

Candidates are built and validated in an attempt namespace, with metadata naming the eventual published catalog. Validation covers integrity, schema, versions, complete row agreement, saved queries and FTS external-content checks. Current bytes are preserved before replacement. The algorithm retains the existing recovery until new publication/control verification, then rotates to one steady-state recovery generation. Interrupted recovery recognizes recorded hashes/build identities and refuses unknown/newer bytes.

## Harness changes

Evidence readiness precedes run creation. New run intents and roots are registered in evidence; coordinator entry points require current-batch registration. Python audit hooks journal write intents before relevant operations in owned run outputs. Cleanup compares its observed inventory with registered names, captures identities and hashes, checks recorded process exit, and verifies absence in a fresh process. No historical run is selected.

Raw unittest output is flushed to evidence as it is written; results are fail-fast. Child launch intents, PIDs, output and exit states are persisted. A final anchor verifier uses the workspace as cwd with temporary variables pointing to its own deleted tmp path; that minimal process performs no temporary I/O. Zero-test selections are refused. Bootstrap output-directory creation is a narrow harness-controlled exception before audit registration.

## Unresolved defects and limits

The full suite stopped at an uninjected source-identity discrepancy. Its exception does not disclose the path or which identity component differed. Later diagnostics must preserve that information before any automatic teardown removes a failed fixture. This continuation's failing fixture was cleaned by the configured teardown after recording its inventory; its original identity mismatch cannot now be reproduced from preserved bytes.

Cleanup-recovery processing reused mutable event/cleanup list references across batches. Thus per-batch event totals are not reliable. Durable evidence updates currently use truncate/write/fsync/readback rather than atomic replacement, leaving an interruption window. Persistent launch records narrow but do not eliminate the launch-to-PID-recording interruption window; ambiguous ownership must stop cleanup. These limitations prohibit acceptance and require review before further execution.

## Durability

Candidate failure protection, atomic pathname replacement, process-interruption recovery, fsync behavior, power-loss protection and physical-drive protection are distinct. This incomplete suite does not validate the full algorithm. Successful commits/fsyncs or process exits would not prove complete power-loss durability. Same-filesystem recovery is not an independent backup. Operational storage placement and maintenance procedures remain unresolved; iCloud-managed storage is not approved by this phase. Existing synchronization was neither controlled nor tested. No production sizing threshold is proposed.
