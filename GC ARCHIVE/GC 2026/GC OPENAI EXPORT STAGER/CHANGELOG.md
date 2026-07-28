# Changelog

## 1.0.1-phase5 — 2026-07-24

- Bound `verify-package` to the retained source by independently re-extracting
  the ZIP, rerunning the checksum-identified Phase 3 engine, comparing exact
  Markdown and conversion evidence, and repeating bounded full decoding for
  source and destination assets.
- Added coherent-tampering rejection tests for transcript forgery,
  citation-quarantine erasure and status promotion, and fabricated decoder
  identity and results.
- Corrected the AT-039 and AT-040 ISO/UNIX equivalence fixtures and strengthened
  AT-041 with parsed month derivation, a unique-name case, and a safe collision
  refusal case.
- Replaced transient macOS `UF_IMMUTABLE` flags with persistent, enforced
  no-write/no-delete deny ACLs plus read-only file modes, and added current-state
  ACL validation.

## 1.0.0-phase5 — 2026-07-24

- Established the production-owned Grand Chronology OpenAI Export Stager as a
  copy-derived descendant of the validated Phase 3 converter.
- Added the bounded local `inspect`, `stage`, `verify-package`, and
  `prepare-review` commands.
- Added exact-ID selection across all shards, ZIP integrity and bounded safe
  extraction, schema compatibility, active-branch reconstruction, ordered
  round-trip fidelity, six-category citation quarantine, same-export asset
  authority, full Pillow decoder validation, deterministic technical outcomes,
  atomic no-overwrite packaging, immutable manifests, additive review records,
  and protected-path guards.
- Added explicit separation of technical, human-review, classification, factual,
  and archive-authorization statuses.
- Added schemas, synthetic fixtures, unit tests, integration tests, CLI tests,
  validation-evidence tooling, and operator documentation.
- Enforced Verifier independence and a valid empty generic
  `optional_advisory_evidence` list.
- Remediated independent-review findings by rejecting a symlinked internal
  working root; verifying manifest schema, provenance, transcript, inventory
  rows, lifecycle, assets, statuses, directories, and all package symlinks;
  retaining refusal pre/post hashes and lifecycle evidence; requiring
  checksum-backed generic optional records; and strengthening timestamp,
  filename, retention, and adversarial acceptance evidence.
