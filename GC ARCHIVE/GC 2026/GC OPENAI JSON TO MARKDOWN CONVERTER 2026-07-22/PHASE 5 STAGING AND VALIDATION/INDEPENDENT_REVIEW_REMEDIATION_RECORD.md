# Independent Review Remediation Record

## Status

`REMEDIATION COMPLETE — PENDING INDEPENDENT POST-REMEDIATION REVIEW`

This additive record responds to
`INDEPENDENT_IMPLEMENTATION_EVIDENCE_REVIEW.md` without altering that preserved
NO-GO review.

## Remediated Findings

### P5-IR-001 — Package Verification

Remediated. `verify-package` now:

- rejects every package symlink and every unexpected directory;
- verifies every checksum-inventory path and hash;
- verifies every package-inventory row path, size, and hash;
- validates the manifest against the versioned schema;
- reconciles manifest and transcript size and SHA-256;
- verifies the retained source ZIP SHA-256, CRC integrity, every member's
  metadata and decompressed SHA-256, the exact-ID match across all shards, the
  selected shard hash, canonical conversation JSON hash, and `current_node`;
- verifies the copied Phase 3 identities;
- recomputes technical and citation status from conversion evidence;
- verifies every asset path, size, source/destination hash, same-export member
  hash, signature, declared/detected media type, decoder result, and prohibited
  behavior flag;
- binds the immutable lifecycle creation event to the manifest, transcript,
  ZIP, conversation, status, version, and authorization;
- rejects owner-writable files; and
- on macOS, requires the user-immutable flag on every package file.

Adversarial tests now cover an unlisted symlink and a coherently rehashed
manifest whose transcript hash is false.

### P5-IR-002 — Working-Evidence Root Symlink

Remediated. The internal root is checked before `mkdir` and `mkdtemp`; a
symlink, non-directory, incorrect parent, changed resolution, or extraction
outside the validated root produces `WORKING_EVIDENCE_ROOT_UNSAFE`.
A synthetic symlink-redirection test verifies that no redirected child is
created.

### P5-IR-003 — Acceptance Evidence Sufficiency

Remediated.

- AT-039 uses a concrete current Prompt #35 timestamp with local offset, RFC
  2822, UTC ISO 8601, and UNIX evidence, while confirming Stager status remains
  independently READY.
- AT-040 uses a concrete recognized historical timestamp fixture, records the
  direct-review noncurrent status, explicitly blocks a new archive request, and
  confirms conversion fidelity remains EXACT.
- AT-041 derives the proposed filename fields from the reviewed Prompt #35
  Eastern Time fixture and confirms that `prepare-review` itself leaves the
  filename blank and unauthorized.
- AT-046 verifies every package-inventory row against actual bytes and verifies
  an actual linked generic advisory record path and checksum.

The final manual surface set additionally retains current-timestamp,
historical-timestamp, technically-READY-but-DRAFT, generic declared-FAIL,
source-hash-mismatch, no-asset, all supported asset, multi-asset, citation, and
missing-asset evidence.

The final acceptance-report builder requires identifier-specific evidence and
the traceability builder requires both a passing outcome and verified evidence
sufficiency rather than test-name success alone.

### P5-IR-004 — Optional Evidence Checksum

Remediated. A nonempty association now requires a lowercase SHA-256, an
absolute nonsymlink regular-file path inside the authorized Phase 5 evidence
root, actual record bytes matching the checksum, and an analyzed-source hash
matching the reviewed Markdown. An invalid reference changes only its
association.

### P5-IR-005 — Schema-Profile Checksums

Corrected additively in `SCHEMA_COMPATIBILITY_RECORD_FINAL.md`. The original
pre-review record remains unchanged.

### P5-IR-006 — Refusal Source and Lifecycle Evidence

Remediated. Source post-hashing now occurs through the extraction context's
`finally` path even when downstream processing raises. Refusals retain explicit
pre/post hashes, unchanged status, available extraction and selection evidence,
responsible role, authorization identifier, and a terminal refusal lifecycle
event.

### P5-IR-007 — Release Source Identity

Remediated. `RELEASE_CHECKSUMS.sha256` contains and successfully verifies 31
sorted application entries, excluding only itself as explicitly documented.
The release checksum file SHA-256 is
`3729dfe846105ffbd3006d08d6734b1e0c04d00d944a97386befbcee21ebfb5b`.

## Post-Remediation Evidence

| Evidence | SHA-256 |
|---|---|
| `stager.py` | `f72cb0253555139bebc61ad4e2dde833a26120abc60df4e06cdc6306cefb5d46` |
| Acceptance tests | `52f3ca2c0d194bfb881c0a9d79dd5f0d83a09ab1beb32f18d28cf30d536863c8` |
| Unit tests | `2f3a9a96b984481deef6042a79694a252711bb0106ea7e36c0e49f8cadcc3e59` |
| Automated test evidence | `17046c1ee9020fd5057f37024d8b73be0700278aaa50b20e76127e592d8f64f7` |
| Static boundary audit | `efb0564bbc7fecb4d0fe6421052c761a134fc40d9413afdfc07364ff7a1b44dc` |
| Application inventory | `febe2e3b8723a686e36b9d80cb8543385d878afe7909264fc1a331edbea8f56c` |
| Final manual inspection | `647b1bd4ef45ab7a7918ec6d281852ae77adaac331c3b5eefe41f1a716f8b2a1` |
| Corrected schema record | `ed22d6b5ca1fd3c845e682d64e4730556254b60134604ff3bb46d9bbdaac6b98` |

Automated post-remediation result: `67 passed, 0 failed, 0 errors, 0 skipped`;
all 49 pre-preservation acceptance identifiers passed.

## Boundary

This remediation does not authorize methodology adoption, a live pilot,
archive placement, spreadsheet activity, or operational adoption. No
Grand Chronology Verifier execution occurred.

