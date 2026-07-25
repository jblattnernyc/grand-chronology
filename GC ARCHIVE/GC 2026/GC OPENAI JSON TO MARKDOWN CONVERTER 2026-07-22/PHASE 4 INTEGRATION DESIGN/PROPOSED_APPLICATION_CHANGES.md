# Proposed Application Changes

## Architectural Recommendation

Create a production-owned **Grand Chronology OpenAI Export Stager** rather than embedding official-export parsing into the Runner or citation and asset logic into the Verifier. Copy the validated Phase 3 converter into the new production component; do not relocate or modify the Phase 1–3 evidence.

The component boundary should be:

```mermaid
flowchart LR
    R["Runner: prompts, Prompt #35, optional conversation ID"] --> O["Official OpenAI export obtained by operator"]
    O --> S["Export Stager: provenance, ID, conversion, citations, assets, decoder, package"]
    S --> V["Verifier: protocol and Prompt #35 audit"]
    V --> H["Human review and authorization request"]
    H --> A["Separately authorized archive and spreadsheet actions"]
```

## New Stager Responsibilities

1. Accept explicit official ZIP, extraction, exact conversation ID, and new staging destination inputs.
2. Compute and verify ZIP, shard, canonical conversation JSON, and used-asset checksums.
3. Profile the export schema and fail closed on unvalidated visible shapes.
4. Invoke the converter's active-branch and visibility policy.
5. Preserve all six citation-quarantine categories without URL discovery or inference.
6. Resolve assets only inside the same export and preserve the five existing asset categories.
7. Add bounded full decoder validation and new decoder failure categories.
8. Commit READY or diagnostic QUARANTINE packages atomically to new destinations; emit refusal receipts without transcript packages for hard failures.
9. Invoke or guide the separate Verifier handoff and compare its `source_sha256` with the manifest Markdown hash.
10. Generate a manual-review record template and an acceptance-request record.
11. Enforce protected-path and symlink-resolved guards.
12. Keep `authorized_for_gc_text_files: false` throughout Phase 5.

## Proposed Command Surface

A composable future interface could provide:

```text
gc_openai_export_stager inventory --source-zip ZIP --export-dir DIR --record OUT.json
gc_openai_export_stager stage --source-zip ZIP --export-dir DIR --conversation-id ID --package-dir NEW_DIR
gc_openai_export_stager verify-package --package-dir DIR --record NEW.json
gc_openai_export_stager verifier-handoff --package-dir DIR --verifier-json NEW.json
gc_openai_export_stager prepare-review --package-dir DIR --review-record NEW.json
gc_openai_export_stager prepare-acceptance --package-dir DIR --review-record FILE --request NEW.json
```

Phase 5 should not implement an archive-placement or spreadsheet-write command. Those operations should remain manual or separately implemented only after a later authorization and live-pilot design.

## Manifest Version 2 Proposal

Retain all Phase 3 format-version 1.1 fields and add:

- production component version and immutable source identity;
- official ZIP acquisition and integrity record;
- export-member inventory identity;
- schema-profile version and compatibility decision;
- full decoder library, version, limits, per-asset result, dimensions, and frame count;
- explicit terminal outcome `READY`, `QUARANTINE`, or `REFUSED` in the attempt record;
- combined-dimension record with separate converter, Verifier, timestamp, metadata, and factual-review fields;
- authorization-state history; and
- stable batch evidence-unit identifier.

Completed manifests remain immutable; later records reference their checksums.

## Runner Proposal

An optional, backward-compatible Runner change may add:

- `conversation_id` to `RunnerState`;
- a clearly labeled Conversation ID field;
- format validation that permits currently observed OpenAI ID forms without claiming existence;
- Copy ID and Copy Handoff Record actions; and
- an export-handoff summary containing topic, title, Prompt #35 timestamp, and ID.

The Runner must not request exports, scan JSON, run the converter, validate citations or assets, run the Verifier, or write the archive. State migration and canonical prompts must remain unchanged. Because the current Runner working tree contains preexisting user changes, Phase 5 must begin from a new preservation baseline and reconcile them before editing.

## Verifier Proposal

Add a headless single-file JSON interface that calls the existing analysis semantics and emits `source_sha256`, PASS/FAIL, fail reasons, role counts, prompt results, Prompt #35 fields, and timestamp classification. Requirements are semantic parity with the GUI, versioned schema, protected export paths, no overwrite, deterministic exit codes, and unchanged source bytes.

Do not add official-export, citation, asset, converter, filename, folder, spreadsheet, authorization, or factual-accuracy validation to the Verifier.

## No Recommended Changes

No Phase 5 change is presently needed in Grand Chronology NLP, the MCP Server, spreadsheets, or SQLite. Those systems may later ingest additive provenance fields only under separate design and authorization.

## Documentation and Change Control

Each authorized application change must update its nearest `AGENTS.md` when responsibilities change, README, user guide, changelog, tests, version, and builder configuration. Application implementation and documentation should pass first; `GC_GUIDELINES.md` should then be updated to match the validated behavior, consistent with current source-code policy.
