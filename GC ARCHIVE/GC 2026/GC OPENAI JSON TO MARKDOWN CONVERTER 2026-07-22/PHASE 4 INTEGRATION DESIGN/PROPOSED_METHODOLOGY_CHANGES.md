# Proposed Methodology Changes

## Status

The language below is a precise, unapplied proposal for `GC_GUIDELINES.md`. It has not been inserted into, patched into, or otherwise applied to the canonical methodology. Phase 5 must reconcile it with the then-current file and obtain explicit methodology authorization.

## Proposal 1: Replace “HOW TO ARCHIVE CHATGPT CONVERSATIONS” in Full

Replace the current Superpower-based section beginning `## HOW TO ARCHIVE CHATGPT CONVERSATIONS` and ending immediately before `## GRAND CHRONOLOGY APPLICATIONS` with the following language:

---

## HOW TO ARCHIVE CHATGPT CONVERSATIONS

Grand Chronology ChatGPT conversations must be preserved through the official OpenAI data export and the approved Grand Chronology OpenAI JSON-to-Markdown staging utility. Superpower ChatGPT Markdown and JSON are historical or diagnostic evidence only and must not be used as the preservation master or operational transcript source.

### Source Authority Hierarchy

1. The unmodified official OpenAI ZIP is the package-level preservation master.
2. Official OpenAI conversation JSON is the authority for visible conversation content.
3. Converter-generated manifests and source/destination checksums are provenance and validation evidence.
4. Converter-generated Markdown is a replaceable human-readable derivative.
5. Superpower ChatGPT JSON and Markdown are historical or defect evidence only.

### Required Archival Workflow

1. Complete the canonical 35-prompt conversation, including the required Prompt #35 metadata and live timestamp.
2. Before archiving the conversation within ChatGPT, record the exact ChatGPT conversation ID. Record the displayed title, Prompt #1 topic, Prompt #35 bracketed topic, and completion date as corroborating identity evidence. The exact conversation ID is the required export-selection key.
3. Request an official OpenAI data export through OpenAI's current official export interface. Official interface labels may change; use the current OpenAI-provided data-export process rather than a browser-extension export.
4. Preserve the received official ZIP under a unique, nonoverwriting name in the approved preservation-master location outside `GC TEXT FILES`.
5. Before extraction, record the ZIP filename, byte size, acquisition date, SHA-256 checksum, and complete ZIP integrity-test result.
6. If the checksum or integrity test fails, stop. Do not extract, convert, or archive a derivative from that package.
7. Extract the ZIP into a new read-only working-evidence location outside `GC TEXT FILES`. Record the extraction tool and version and retain an export-member inventory with checksums. Do not alter any JSON shard, asset file, filename, timestamp, or byte.
8. Run the approved staging utility by supplying the exact official ZIP, extracted export, exact conversation ID, and a new package destination outside `GC TEXT FILES`.
9. Require exactly one exact conversation-ID match across the official conversation JSON shards. Do not select by title, date, approximate text, or file order.
10. Require the staging utility to build a new atomic package containing `transcript.md`, `manifest.json`, and an `assets/` directory when visible assets are present. The destination must not already exist, and no completed package may be overwritten.
11. Interpret converter outcomes as follows:
    - `READY` means the converter's strict content, citation, asset, media, checksum, and atomic-package gates passed. It does not authorize archival placement.
    - `QUARANTINE` means a diagnostic derivative contains a citation-fidelity defect. It must remain outside `GC TEXT FILES` and must never be represented as strict fidelity or archive-ready.
    - `REFUSED` means no archive-candidate transcript package may be produced. A refusal record may be retained.
12. Never invent, search for, infer, repair, or substitute a missing citation URL. Every unresolved citation category prevents strict `READY`.
13. Require hard refusal when a visible official-export asset is absent, uses an unsupported pointer scheme, has an unrecognized signature, lacks a declared media type, has a declared/detected media mismatch, fails bounded decoder-level validation, or fails source/destination checksum validation.
14. Never silently omit, retrieve, substitute, reconstruct, transcode, recompress, or repair an asset.
15. For a `READY` package, manually review the Markdown, manifest, citation inventory, asset inventory, decoder results, source and destination checksums, and intended conversation identity. Do not edit the staged transcript or manifest.
16. Run the Grand Chronology Verifier against the staged `transcript.md` as a separate protocol check. Retain the Verifier result and confirm that its `source_sha256` equals the Markdown SHA-256 in the converter manifest.
17. Do not equate converter `EXACT` with Verifier `PASS`. Do not equate Verifier `PASS` with factual, historical, scientific, or scholarly accuracy.
18. Require Verifier `PASS` for an official new session. Separately require the current Prompt #35 timestamp convention for every newly created official session, even when the Verifier recognizes a former convention as a nonfatal historical classification.
19. Review Prompt #35 manually for the bracketed topic, quoted nonplaceholder AI-generated title, assistant, developer, user, applicable settings, human-readable Eastern Time, RFC 2822 value, UTC ISO 8601 value, UNIX timestamp, archival marker, terminal placement, and exact closing summary request.
20. Derive the final timestamp-leading filename from the validated Prompt #35 Eastern Time timestamp and the approved topic slug. Do not use the official export date, ZIP timestamp, filesystem timestamp, or ChatGPT conversation-creation time as the filename timestamp.
21. Assign the correct model-generation folder, topic folder, and official or supplementary classification. Confirm that the proposed final filename is unique.
22. Prepare the exact spreadsheet values—topic or title, date in `YYYY-MM-DD` format, UTC ISO 8601 timestamp, AI-generated title, filename, and Notes—without modifying the workbook.
23. Complete and retain a manual review record with the conversation ID, source and derivative checksums, converter version, converter status, Verifier result, timestamp status, filename, classification, spreadsheet proposal, reviewer, date, and separate factual-review status.
24. Obtain explicit archive-placement authorization that identifies the reviewed package checksum and exact final transcript path. Converter `READY`, Verifier `PASS`, methodology approval, and application implementation approval do not constitute archive-placement authorization.
25. Obtain explicit spreadsheet authorization that identifies the workbook and exact proposed row values. Archive-placement authorization does not by itself authorize a spreadsheet edit unless both actions are explicitly named.
26. Under archive-placement authorization, create the new transcript at its final path without overwrite and verify that its SHA-256 equals the reviewed staged Markdown SHA-256.
27. After successful placement, treat the transcript as immutable. Do not modify, overwrite, rename, move, delete, reformat, or repair it.
28. Under spreadsheet authorization, record the approved values in the applicable Microsoft Excel `.xlsx` index while preserving its schema and style. If the spreadsheet step fails after transcript placement, do not remove or modify the transcript; create an additive reconciliation record.
29. Permanently retain the official ZIP and checksum, extraction record, conversation ID, converter identity, Markdown, manifest, asset sidecars, source and destination checksums, converter validation, Verifier result, manual review, authorization record, final transcript path and checksum, and spreadsheet receipt or reconciliation record as one linked evidence unit.
30. Handle every later correction through additive errata, annotations, superseding derivatives, index metadata, or a separately created replacement session. Never repair an existing transcript in place.
31. After the official export and identity evidence have been secured, archive the original conversation within ChatGPT according to the account's current organization practice.

---

## Proposal 2: Add an Application Entry

Under `## GRAND CHRONOLOGY APPLICATIONS`, add the following after the Runner and before the Verifier:

---

### Grand Chronology OpenAI Export Stager

Purpose: verify an official OpenAI export, select a conversation by exact ID, generate a checksum-backed atomic Markdown package, validate citations and visible assets, orchestrate the separate Grand Chronology Verifier handoff, and prepare review and authorization records outside `GC TEXT FILES`.

The Stager must not modify an official export, an existing transcript, a spreadsheet, SQLite, or a completed package. Archive placement and spreadsheet updates remain separately authorized actions and are not implicit Stager responsibilities.

Canonical source and command paths must be inserted only after Phase 5 creates and validates the production-owned component.

---

## Proposal 3: Clarify Definition of Done

Append these conditions to the official-session Definition of Done after production adoption:

> 7. The exact ChatGPT conversation ID is retained and reconciled to the official OpenAI JSON record.  
> 8. The official OpenAI ZIP, ZIP checksum, converter manifest, asset sidecars, validation results, Verifier result, manual review, and authorization records are retained as a linked evidence unit.  
> 9. Converter strict `READY`, Verifier `PASS`, and current Prompt #35 timestamp status are independently recorded.  
> 10. The final transcript checksum equals the reviewed staged Markdown checksum.

## Consequential Documentation Changes

Phase 5 should update the project user guide, Runner user guide, new Stager documentation, Verifier user guide, applicable `AGENTS.md` files, and changelogs in the same authorized work unit. Existing archived documentation snapshots remain unchanged.
