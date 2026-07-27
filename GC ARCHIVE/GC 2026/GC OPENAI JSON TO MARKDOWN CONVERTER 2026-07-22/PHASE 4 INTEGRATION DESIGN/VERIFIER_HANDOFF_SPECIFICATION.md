# Verifier Handoff Specification

## Objective

The handoff joins two independent validations without conflating them. The converter establishes official-export derivative fidelity. The Grand Chronology Verifier establishes transcript protocol conformance under its current rules.

## Preconditions

- Package status is `READY`.
- Manifest is complete and immutable.
- `transcript.md` checksum verifies.
- Citation quarantine count is zero.
- Every visible asset is complete and passes header, declared-type, decoder, and copy checks.
- Source checksums are unchanged.

The Verifier must not be used to salvage a converter QUARANTINE or REFUSED outcome.

## Handoff Input

The sole transcript input is the staged package's `transcript.md`. The orchestration record additionally supplies, but does not ask the Verifier to interpret, conversation ID, manifest SHA-256, Markdown SHA-256, converter version, and package status.

## Required Verifier Output

Retain at minimum:

- Verifier version and rule/export schema version;
- analyzed absolute staging path;
- `source_sha256`;
- PASS or FAIL;
- normalized and raw role counts;
- alternation result;
- prompt-stem results;
- Prompt #35 presence and metadata profile;
- identity and placeholder diagnostics;
- timestamp consistency and convention status;
- terminal archival-marker and closing-request results;
- fail reasons and warnings; and
- informational protocol diagnostics.

The orchestration layer must compare `source_sha256` with the converter manifest's Markdown SHA-256. A mismatch is `HANDOFF_HASH_MISMATCH` and invalidates the review regardless of PASS.

## Responsibility Boundary

The Verifier should validate:

- exactly 35 normalized user and 35 normalized assistant entries;
- recognized role order and alternation;
- canonical Prompt #1 frame and Prompts #2–34 stems;
- Prompt #35 identity and metadata structure;
- timestamp syntax, internal consistency, and convention classification;
- terminal archival marker and exact closing summary request; and
- documented response-level protocol indicators.

The Verifier should not validate:

- official ZIP provenance or checksum;
- exact JSON-to-Markdown round trip;
- active-branch reconstruction or hidden-node policy;
- citations or URL provenance;
- asset existence, media signatures, decoding, or sidecar checksums;
- package atomicity or retention completeness;
- filename, topic-folder selection, or spreadsheet contents;
- authorization to write; or
- factual, historical, scientific, or scholarly accuracy.

## Current Compatibility

The existing Verifier parses `## USER` and `## ASSISTANT` role headings and computes `source_sha256`; the Phase 3 converter emits a compatible role-heading structure. Current `analyze_file` therefore supplies the essential analysis semantics, but the application exposes them principally through the GUI.

## Recommended Phase 5 Interface

Add a documented headless mode without changing PASS/FAIL semantics, for example:

```text
gc_verifier.py --headless --input <transcript.md> --json-output <new-file.json>
```

Requirements are one input file per invocation or an unambiguous batch schema, no source mutation, no report path inside `GC TEXT FILES`, no overwrite, stable machine exit codes, and semantic parity with the GUI. If this change is not authorized, Phase 5 may retain a manual GUI handoff and exported JSON.

## Combined Acceptance Record

Store converter package status, content fidelity, citation fidelity, asset/media status, Verifier PASS/FAIL, timestamp-current gate, metadata review, factual-review status, and archive authorization as separate fields. Do not create a single ambiguous `PASS` field.
