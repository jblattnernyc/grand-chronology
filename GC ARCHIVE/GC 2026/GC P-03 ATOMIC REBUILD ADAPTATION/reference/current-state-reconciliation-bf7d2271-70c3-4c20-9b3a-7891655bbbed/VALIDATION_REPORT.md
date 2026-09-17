# Instrumented P-03 diagnosis — validation report

## Outcome and executed results

BLOCKED on unexplained source metadata transitions discovered in postrun evidence review. Five focused readiness tests passed (batch b56dbd6c-bf7f-45c2-8aea-e70c893c3a21), then test_legacy_adoption_preserves_bytes ran exactly once and passed (batch 8ba50253-2fb0-41f3-9ad2-4a3bf80dc1e2). Total: 6 tests, 6 passed, no unittest failures, errors, or skips. Readiness unittest time was 2.478 seconds; adoption unittest time was 1.056 seconds. The separate harness summary durations include recording overhead.

The original postpublication refusal did not recur. However, the preserved source observations show unexplained ctime changes earlier, between seeding and verification after adoption, before the deliberate rewrite. Both source flags changed from 0 to 64. Source bytes, device, inode, size, modification time, permissions, ownership, link count and observed extended attributes matched across these transitions. The existing com.apple.provenance attribute was present on both sides with identical value. No responsible operation or actor is established. No iCloud attribution is made.

## Exact observations

Run: runtime/runs/17d583db-7a2e-4804-9a59-c97f3db16b42.

- sources/GC GPT-4/GC TEST/legacy.txt: device 16777233, inode 72187133, size 65, mtime_ns 1789486869752740706. ctime_ns changed from 1789486869752740706 to 1789486869844117259. SHA-256 4af9fe23381ca76c53cb507bca63ea2b7cf77b4514974923b40a0bb2720dbb7d.
- sources/GC GPT-5.6/GC TEST/synthetic.md: device 16777233, inode 72187128, size 115, mtime_ns 1789486869739851235. ctime_ns changed from 1789486869739851235 to 1789486869826173959. SHA-256 005a804db8ae56f1ccae521481d223c5e72a1fb7c8020d80c7ef0c52899b58ea.

These comparisons concern the original synthetic content before the planned newgenerationmarker rewrite. The subsequent rebuild captures retained consistent identities after that deliberate rewrite. Evidence establishes an association between flag and ctime changes, not the process or mechanism that caused them. Instrumentation changes timing and can change when a race is observed.

## Retention and cleanup limitation

Eight new UUID runs were created: six readiness runs and two adoption runs including their anchors. The harness checked registered ownership and recorded child exits, recorded deletion attempts separately from independently verified absence, and removed all eight. A separate postrun process also verified their absence by exact registered path.

The passing adoption result triggered cleanup before retrospective comparison of its complete source history. Consequently, this run was removed before its unexplained earlier transitions were recognized. This is a material diagnostic-retention gap: within-snapshot checks and existing rebuild comparisons do not detect all transitions across seeding, adoption, verification, and fixture-writing boundaries.

The cleanup evidence preserves 82 completed instrumentation payloads across both batches (74 in the adoption run), 17 legacy capture records (16 in adoption), and predeletion inventories. Raw write-intent journals were inventoried and checksummed but their contents were not copied before successful cleanup. They are unavailable for later attribution. No attempt was made to reconstruct or recover deleted artifacts.

Existing reference packages and historical runtime were left unchanged. Historical runtime was not enumerated, inspected, reused, or cleaned. Previously documented retained runs and earlier remnants remain outside this phase; their current contents were not independently checked.

## Preflight and preservation

Read-only Git preflight used GIT_OPTIONAL_LOCKS=0 and 30-second limits. Root, main, HEAD 524f165e1569511ed79ffc9e28462ebada738b73, clean porcelain status, and no workspace tracking/staging matched. Containment, ordinary parents, availability, case collisions in inspected nonruntime directories, and workspace exclusion were checked. The initial 125-entry checksum manifest matched.

reference/pre-instrumented-diagnosis contains 28 byte-identical copies of current reports, evidence, implementation, and tests, plus PRESERVATION_INVENTORY.json with source paths, copy paths, sizes, and SHA-256 checksums. Preservation payload total: 76,991,394 bytes. Existing evidence journal prefixes remain byte-identical. Prior failures remain in earlier frames and preservation packages.

## Implementation

Changed implementation/atomic_rebuild.py, tests/fixture_factory.py, and tests/test_cleanup.py.

Diagnostic records contain run ownership, process-local sequence, phase, wall-clock and monotonic timestamps, process/thread identity, operation arguments and outcomes, source identity/checksum observations, permissions, flags, uid/gid, link count and bounded extended-attribute values/hashes. Source fixture writes and state/catalog replacements have explicit begin/completion/failure records. Phase records delimit database construction and validation work.

Each completed diagnostic payload is checksum-framed, exclusively staged under the owning run tmp directory, synchronized, atomically replaced into outputs, and read back. Interrupted staging entries remain owned diagnostics. Per-process/run limits are 2,048 records and 8 MiB; individual frames also obey the existing 2 MiB bound. Intent journals have an 8 MiB limit. Native Darwin read-only no-follow xattr calls avoid unregistered helper processes.

Intent journals add timestamps, phase, sequence and bounded argument representations, and recognize additional Python metadata mutation events. They remain intent-only, not outcome records or an OS-wide audit. Direct native calls, arbitrary external clients, unsupported descriptor-only operations, timing between observations, and global audit-hook concurrency remain limitations. Not every native SQLite operation has an individual completion record. Synchronization and atomic replacement do not establish power-loss durability.

Readiness covered completed-record publication, an owned child exiting before replacement, malformed-record refusal, budget refusal, metadata and checksum fields, operation pairing, fixture/recording failures, failure retention, and independently verified child/run cleanup. It did not cover full-lifetime transition detection before cleanup, which is now the blocking gap.

The builder file is byte-identical to the pre-instrumented source. The original 59 retained extraction/helper definitions remain identical to canonical references; the earlier synthetic-only entry point adaptation remains unchanged. Schema and queries remain byte-identical to canonical references. Schema version 5 and extraction rules 2026-08-03.1 remain unchanged.

## Resources

Readiness: sampled peak live runtime 29,451 bytes; main peak RSS 47,906,816 bytes; child peak RSS 39,665,664 bytes; 1,325,293 newly written evidence bytes reported before its resource frame.

Adoption: sampled peak live runtime 2,038,874 bytes; main peak RSS 50,708,480 bytes; child peak RSS 17,072,128 bytes; 231,195 newly written evidence bytes reported before its resource frame.

Disk measurements sample owned runs at hooks/test boundaries/cleanup and can miss intermediate peaks. RSS figures are per-process high-water measurements, not simultaneous aggregate memory. Captured bytes, validation copies, live/candidate/recovery databases, temporary work and logs are included when sampled. No storage-capacity concern was observed; about 32.2 GB was available initially. No production threshold or durability approval is inferred.

## Boundaries and next phase

No broader test group, canonical integration, production operation, actual transcript inspection, application/service change, network activity, Git mutation, backup operation, storage-provider control, or archival accession occurred. No canonical or accepted-workspace code was executed or written. Canonical Git status is checked; the accepted workspace was not independently inventoried in this phase.

Recommended next authorization: preserve these revised sources and results; repair full-lifetime source-transition evaluation and preserve raw intent journals before any cleanup; verify with deliberately injected metadata observations and retention tests using only new UUID runs. Preserve existing runtime and reference packages. Do not rerun adoption or broader validation within that repair-only phase. Source-identity safeguards must remain unchanged.

Operational storage suitability, external maintenance coordination, current backup coverage, complete power-loss durability, and canonical integration remain unresolved. Same-filesystem recovery is not an independent backup.

P-03 SUCCESSOR SYNTHETIC PHASE BLOCKED — OWNER DIRECTION REQUIRED
