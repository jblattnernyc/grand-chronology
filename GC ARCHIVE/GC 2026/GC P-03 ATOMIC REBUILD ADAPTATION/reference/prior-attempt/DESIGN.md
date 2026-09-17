# Successor design — unvalidated implementation

This document describes intended behavior of the authored prototype, not demonstrated acceptance. The first suite failed in its evidence harness. Recovery and safety properties require a repaired, separately dispositioned continuation before reliance.

## Ownership and initial state

Each UUID run holds an explicit synthetic RUN_OWNER.json. CATALOG_OWNER.json binds a catalog UUID, exact published path, exact runtime root, run token, supported version 1, and stable lock device/inode. Nonblocking exclusive locks cover initialization, adoption, rebuild, recovery, and rotation cleanup. Cooperating consumers retain shared locks throughout multi-query operations. Ownership initialization is explicit; partial or missing ownership/control records are refused conservatively rather than repaired.

Initialization requires empty sources and catalog directories and an empty runtime namespace. Adoption validates a standalone schema-5 catalog without a rebuild ID and records its identity externally. WAL headers and sidecars are rejected without repair, normalization, checkpointing, or deletion. Initial interruptions may leave deliberately ambiguous state requiring disposition; automatic bootstrap resumption is not implemented.

## Source capture and candidate validation

The namespace inventory examines eligible names and metadata before opening eligible bytes. Hidden names and the root GC INDEX subtree are excluded before traversal. Noneligible binary bytes are not read for source inventory. Changes to ignored bytes are intentionally ignored; newly eligible names are detected by subsequent inventory passes. Eligible additions, disappearance, identity changes, and byte changes are checked repeatedly. Symbolic traversal, hard-link aliases, lexical escapes, case mismatch, and injected dataless state are refusal cases.

Captured SnapshotPath objects supply immutable bytes and captured stat data to unchanged build_record extraction. Database construction uses the unchanged schema and insertion functions, temp_store=MEMORY, and synchronous=FULL. Metadata retains the eventual published filename. A technical rebuild_build_id key does not change schema or source-derived meanings.

Validation intends exact integrity success, expected schema and version values, complete source-to-row agreement, FTS rank=1 external-content checks, all 19 saved SQL statements, and generation/filename metadata. FTS checks on existing catalogs use isolated copies. Validation copies are retained for diagnostic cleanup. Fresh connections verify publication.

## Publication, rotation, and recovery

Control records identify current and recovery generations by UUID, SHA-256, and build ID. Each attempt has its own owner/state/candidate namespace. State is written through exclusively created temporary JSON records and same-filesystem replacement. The current catalog is preserved before candidate publication. The old recovery remains until new publication and control verification; two recovery generations can coexist temporarily. Verified attempt records identify a retired generation eligible for rotation cleanup.

Interrupted publication recovery recognizes recorded old or candidate bytes and refuses unknown/newer bytes. Restoration uses an isolated validated copy. Retried recovery recognizes an already restored old generation. A ready verified control yields no-op recovery and rotation completion; this prototype does not provide arbitrary rollback of a completed successful publication. Ambiguous initial state remains a refusal.

## Harness and Make limitations

The copied canonical root and index graphs were adapted to workspace-only Make entry points with one shared submake dispatch and ordered rebuild/check dependencies. No production Makefile was executed. Serial, parallel, and combined goal tests were authored, but accepted outcomes are unavailable.

The harness intended to record exact cleanup entries/identities before deletion, require exited owned children, and use a fresh process to verify absence. The missing evidence-directory setup prevented its recording contract. Its unittest runner also continued after errors and stored raw output only in memory. This is a blocking harness defect. Additional review must require pre-execution evidence readiness, immediate stop on evidence/ownership failures, durable raw output, stricter expected-entry registration, and independently verified cleanup of every owning run, including the verifier anchor. No cleanup success is claimed.

## Durability and storage

Candidate-failure protection, atomic pathname replacement, process-interruption recovery, synchronization behavior, power-loss durability, and physical-drive protection are distinct. This failed suite proves none as an accepted successor result. Successful SQLite commit, fsync, replacement, or process-exit observations alone would not establish complete power-loss protection. Same-filesystem recovery is not an independent backup. Physical-disk filling, power interruption, reboot, storage-provider controls, and actual services were not operated.

Production storage placement and maintenance procedures remain unresolved. This phase does not approve iCloud-managed storage for SQLite. Existing synchronization is not a controlled or tested durability mechanism. Backup coverage remains unverified.
