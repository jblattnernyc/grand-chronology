# Experimental rebuild design

This design applies exclusively to the exact P-03 workspace and invented per-run
sources. It preserves schema 5 and extraction rules 2026-08-03.1. The project name
is not a schema-version declaration. It is not a canonical implementation proposal
approved for operation.

## Evidence and assumptions

The source copies independently confirm deletion of the final database and WAL/SHM
sidecars before source loading, direct construction at the published path, generic
sidecar deletion in clean, and unordered sibling rebuild/check prerequisites in the
old Makefile. The MCP and NLP observations are owner-provided prior findings; their
source was not inspected here. P-01 and P-02 handoffs are owner-provided facts, not
independently reopened investigations.

The design assumes an owner-established maintenance window covering all catalog
consumers and source writers, an ordinary local filesystem, and a cooperative run
namespace. A nonblocking advisory flock cannot exclude an arbitrary external SQLite
client, malicious same-user directory replacement, or a writer that ignores the
maintenance protocol. The program checks lexical containment, each component's
case and ordinary status, final-file O_NOFOLLOW, single-link counts, open-file
identity, stable read statistics, and generation identities. These checks are not
a capability sandbox against hostile concurrent namespace mutation. Such mutation
is outside the stopped-consumer and harness-owned execution model. No actual
services are stopped or inspected by this experiment.

## Inputs and ownership

The CLI requires action, absolute --run, --text-root, and --db inputs; there are no
production defaults. A run must be a direct child of the fixed runtime/runs path.
Sources and published database must be the exact sources/ and
catalog/gc_text_files.sqlite paths in that run. Database helpers additionally limit
SQLite inputs to its declared catalog, candidate, recovery, or generated temporary
validation/restore names. External paths are rejected before filesystem inspection.
A RUN_OWNER.json marker records the synthetic profile, exact path, run ID, and UUID
token. The token identifies a harness run; it is not a secret or security credential.
All six run subdirectories must be ordinary directories on one filesystem.

A stable catalog/rebuild.lock file carries the run token. Rebuild/recovery acquires
an exclusive nonblocking flock; cooperating readers and writers hold a shared lock
for their entire multi-query connection lifecycle. The lock inode is never removed
by rebuild or recovery. A missing maintenance assertion or held conflicting lock
causes prompt refusal. Only the harness removes the lock during final cleanup, after
its positively identified children have exited and their connections have closed.

Each rebuild attempt uses a unique run directory. Reusing an occupied candidate,
recovery file, or state file is refused. Recovery can be retried within the same
attempt. This experiment intentionally does not implement continuous production
rotation, migration, or initial-catalog bootstrapping. Missing or invalid initial
catalogs are refused; the harness seeds valid invented initial catalogs explicitly.

## Candidate and validation

1. Validate the existing standalone catalog without changing it. Refuse WAL header
   mode and any WAL, SHM, or journal sidecar; never normalize or repair them. Refuse
   orphan candidate and recovery sidecars as well.
2. Capture every synthetic source file's path, byte length, SHA-256, modification
   time, inode, and device. The complete inventory includes ignored files. Select
   .md/.txt records using the existing hidden-path and GC INDEX exclusion policy.
3. Supply captured immutable bytes and stat information to unchanged extraction
   functions. SnapshotPath supplies ordinary path metadata without reopening source
   files during parsing. Recheck the complete inventory after extraction and before
   preservation, publication, and final verification. Differences cause refusal.
4. Construct candidate/candidate.sqlite, with temp_store=MEMORY and synchronous=FULL,
   using the unchanged SQL schema, insertion routines, parser, and PRAGMA optimize.
   TMPDIR, TMP, TEMP, and SQLITE_TMPDIR explicitly point into the owning run's tmp/.
5. Preserve existing metadata meanings. database_name is the eventual published
   filename, not candidate.sqlite. The extra index_metadata key rebuild_build_id
   is a technical generation UUID, unrelated to any conversation ID. It changes no
   table, extraction rule, source field, or schema/extraction version.
6. Close the construction connection. Require exactly [('ok',)] from integrity_check,
   an empty foreign_key_check, schema user_version 5, exact required structures,
   schema/extraction metadata, expected paths, build identity, count, and complete
   row-by-row agreement with the captured extraction records. Execute every saved
   query. Validate FTS with its external-content integrity-check command and rank=1.
7. The unchanged optimize operation can create sqlite_stat1 and sqlite_stat4. Their
   exact independently observed definitions are allowed; unrecognized structures
   remain refused. Statistics presence is SQLite behavior, not a schema revision.

The FTS integrity command uses SQLite's write-command interface. Initial, recovery,
and published catalogs are therefore copied to an exclusively created tmp/ file
for that check. The original is opened read-only with immutable=1 only after
standalone state checks and maintenance coordination. Copies are checked against
original hashes, and validation must not alter database bytes. Query-only mode
prevents saved queries from writing. The candidate's FTS check runs after commit and
is rolled back before closing. It does not leave a transaction active at publication.

## Publication and recovery

The recovery-state record is written to an exclusively created tmp/ JSON file,
fsynced, replaced into catalog/recovery_state.json, and followed by directory fsync.
It records owner token, build ID, old and candidate hashes, phase, and source inventory.
Phases are building, validated, preserved, publishing, published, verified,
recovering, and recovered.

After candidate validation and synchronization, copy the old catalog byte-for-byte
into recovery/previous.sqlite, validate that copy independently, compare its hash,
and synchronize the recovery directory. Record preserved and then publishing.
Recheck source inventory and both catalog identities immediately before replacement.
Use os.replace on the closed candidate and published path. Synchronize both affected
directories, record published, and verify using fresh connections and an isolated
FTS-validation copy. Only then record verified and return SUCCESS.

Any exception or process termination preserves available evidence; no exception
handler deletes the published catalog, repairs sidecars, or blindly restores an
old generation. Explicit recovery, under the same coordination protocol, compares
the current bytes with the recorded old and candidate hashes. If the old generation
is already present and valid, recovery reports RECOVERY_NOT_NEEDED. If the known
candidate is present in a publication-eligible state, verify previous.sqlite against
the recorded old hash, create and validate a standalone restore copy, and replace
the candidate only after a final identity check. Preserve previous.sqlite throughout.
Verify again before reporting RECOVERED. An invalid header, unknown/newer generation,
unrecognized owner/state, or wrong recovery hash causes refusal without overwrite.
A corrupt published file with changed bytes is unidentified and requires separate
owner disposition; it is not automatically restored.

Recovery is intentionally conservative. A process interruption before the first
state record leaves the initial catalog unchanged. An interruption after pathname
replacement but before the next state update is recognized from the publishing
state plus hashes. Recovery does not resume candidate construction. Old or candidate
artifacts may remain until the harness records their identities and performs bounded
cleanup. An old catalog restored before the final state update is recognized as
already present on a subsequent recovery attempt; phase text can remain recovering.

## Cleanup and Make

Cleanup belongs to fixture_factory.py, not a generic production clean target. It
requires the exact in-memory harness ownership registry, matching owner token,
closed children, expected file/directory names, and no unexplained entry. It records
an inventory before deletion, treats links as entries rather than traversing them,
and permits only links whose targets remain in the same run. Unknown entries or
injected cleanup failure cause refusal and retention. The harness may then retry
only after the specific owned injection is identified and diagnostic evidence saved.

Make rebuild-check depends on check, which depends on rebuild when rebuild or
rebuild-check is requested. Combined goals share one dependency node, ensuring one
rebuild before verification under GNU Make 3.81 with -j1 or -j4. Standalone check
requires an already verified synthetic catalog and performs no implicit rebuild.
The clean target refuses generic deletion. The test target runs only this harness.

## Durability distinctions and limitations

| Property | What this phase establishes | Limit |
|---|---|---|
| Candidate-failure protection | Injected construction/validation failures preserve the prior catalog | Synthetic runs only |
| Atomic pathname replacement | Closed candidate is published with same-filesystem os.replace | This is a pathname operation, not a multi-client generation protocol |
| Process-interruption recovery | Exact old/candidate identities select safe recovery after tested exits | No power interruption or reboot was performed |
| Synchronization | Normal file/directory os.fsync calls and SQLite FULL commits succeed in the tested environment; injected failures are reported | No F_FULLFSYNC, controller-cache, storage-firmware, or complete power-loss guarantee |
| Physical-drive protection | One prior generation remains on the same filesystem until test cleanup | No independent backup or protection from physical-drive loss |

No benchmark or actual-corpus performance claim is made. Workloads are small and
invented. Python, linked SQLite, SQLite CLI, Make, and macOS versions are recorded
in SOURCE_INVENTORY.json. APFS remains a prior observation; filesystem type was not
independently re-queried in this phase. The runtime enforces same-device directories.

## Deferred work and later integration proposal

No parser defect is repaired. Existing replacement decoding of invalid UTF-8,
metadata fallbacks, timestamp edge cases, branch handling, and Local Ollama extraction
remain as copied. P-02's declarative meanings are not converted into new cutoffs,
thresholds, placeholder rules, title requirements, or historical reclassifications.
Unexpected Ollama ID text alone remains informational at the policy level; this
experiment adds no semantic interpretation or new classification field.

A separately authorized integration could target the canonical index builder, a
reviewed atomic-rebuild module, the index Makefile, focused tests, and corresponding
README, USER_GUIDE, and CHANGELOG. Root Make integration and an operational
maintenance/recovery procedure would need review. Schema and saved queries should
remain unchanged unless a distinct later decision authorizes semantic/schema work.
Production path handling and successive recovery-generation rotation require a new
bounded design; the fixed workspace restriction must not simply be removed.
MCP multi-query consistency belongs to later application work. Applications, NLP,
pre-push hook, production catalog, transcripts, workbooks, and policy files are not
integration targets applied by this phase.
