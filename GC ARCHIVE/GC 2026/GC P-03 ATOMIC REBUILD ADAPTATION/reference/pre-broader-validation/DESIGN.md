# Targeted diagnostic harness design

The underlying catalog algorithm remains an unaccepted synthetic prototype. These changes address diagnostic evidence and failure handling without changing source-identity checks, extraction, schema or saved queries.

## Evidence persistence

P03_DIAGNOSTIC_FRAME_V2 appends complete checksummed JSON frames to the existing evidence files. Legacy baselines and V1 frames remain byte-preserved. The reader streams individually bounded records instead of loading the complete journal into one string. A metadata-signature cache avoids reparsing unchanged files; changed files are revalidated. Advisory file locks coordinate the reader/writer. Append verifies the open identity, writes, fsyncs and checks the exact appended bytes before caching the new payload.

An unterminated, recognizable frame prefix is treated as an interrupted tail. Resuming an append records P03_DIAGNOSTIC_TAIL_DISPOSITION_V2 with the fragment's exact byte count and hash; no bytes are removed. Malformed complete records, unknown formats and checksum mismatches are refused. This is process-interruption handling, not proof of power-loss durability or protection from arbitrary concurrent same-user modification.

Each synthetic frame is limited to 2 MiB and each process to 16 MiB of newly appended evidence. These are local diagnostic guardrails, not production capacity thresholds. New batches retain only the previous batch identifier; earlier records remain in earlier frames rather than being copied into every new update. Batch snapshots deep-copy mutable lists.

## Failure preservation

Fixture objects enter the registry before construction completes, and their root identity is captured immediately after directory creation. Unexpected test failures retain registered new-run contents and write per-run failure inventories under outputs/. A failed main evidence write sets a persistent-in-process failure flag that prevents routine teardown cleanup; per-run records provide an independent diagnostic path. If the filesystem also prevents fallback recording, execution stops and existing artifacts remain. No claim is made that diagnostics can always be written during complete storage failure.

Tests distinguish deliberate failure probes from unexpected failures. Only deliberately injected, positively owned probe fixtures are cleaned during readiness. Historical runtime is never selected. Successful runs retain exact predeletion inventory and process records, with fresh-process absence verification, including the final anchor.

## Source diagnostics and scope

Device, inode, size, mtime and ctime comparisons are unchanged. Capture records preserve exact paths, expected/observed tuples and captured/prior-capture hashes. Namespace inventory still reads metadata only, so no checksum is invented for that earlier inventory instant. A repeated diagnostic failure must preserve its new run for owner disposition. Only readiness and the specified compatibility method are selectable in the diagnostic runner; broad testing remains separately authorized.
