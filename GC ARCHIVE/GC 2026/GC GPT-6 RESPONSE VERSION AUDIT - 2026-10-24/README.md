# GPT-6 Response-Version Audit — Reproduction and Artifact Guide

**Project:** Grand Chronology GPT-6 Response Version Audit — October 24, 2026  
**Owner:** John Blattner  
**Status:** Research complete with limitations; owner review pending. No accession performed.

Start with `GPT6_RESPONSE_VERSION_AUDIT.md`, then `GPT6_AUDIT_LIMITATIONS.md` and `PROJECT_CLOSEOUT.md`.

## Method and authority

The original assignment is retained unchanged as `GC_GPT-6_RESPONSE_VERSION_AUDIT_CODEX_PROMPT_2026-10-24.md`. It authorizes read-only source research and creation of this exact active workspace. Source paths are absolute in the registers. The scripts are standard-library Python; no dependency installation, database, network access, browser operation, application execution, or Git command is required.

All outputs are written beside the scripts. Existing transcript and historical sources are opened only for reading. Historical Python/JavaScript/shell files may be read as text by discovery screening; none is imported or executed. The small historical ZIP is read in memory, not extracted. Synthetic test files are created only in this workspace and removed by the tests.

Use Python with `-B` to avoid bytecode. Reproduction writes generated audit outputs, so perform it only while this authorized workspace remains mutable. After accession, use a separately authorized successor workspace; never modify this package in place. Scripts infer the repository root as the workspace's parent. For a successor reproduction, place the copied scripts in an appropriately authorized top-level workspace or explicitly adapt only the successor's source-root configuration. The accepted archived record remains unchanged.

## Reproduce

From the active workspace, execute these commands sequentially:

```bash
python3 -B audit.py
python3 -B history.py
python3 -B finalize.py
python3 -B historical_review.py
python3 -B test_audit.py
python3 -B validate.py
python3 -B write_report.py
```

`audit.py` inventories and scans the entire primary corpus. `history.py` inventories and text-screens historical sources and performs 21 same-UUID comparisons. `finalize.py` applies the explicitly documented contextual classifications, generates the conversation/evidence registers, and maps the historical Worked paragraphs. `historical_review.py` reconstructs the curated source register and supporting checks. Its document-review conclusions are analyst judgments preserved in code, not purported automated semantic verification. `write_report.py` renders analyst-authored interpretation with source links.

`test_audit.py` runs 17 synthetic tests: actual boundaries, code/quotation protection, template headings, fractions, dates, quoted UI, duplicate exports, repeated prose, edited-prompt discussion, assistant fragments, apparent alternatives, unresolved counters, missing metadata, malformed UTF-8, heading depth/model labels, and same-ID changed-answer states. It writes TEST_RESULTS.txt and exits nonzero on failure.

`validate.py` verifies set reconciliation, 22 distinct UUIDs and hashes, 219 answer positions, classification totals, every evidence location, exact candidate columns, current and historical hashes, prior acceptance hashes, no unparsed primary role headings, and preservation against SOURCE_BASELINE.json. It fails on a changed source. It does not recreate or overwrite the baseline.

Run `python3 -B reproduce_check.py` for two complete deterministic data/report runs. Its result is REPRODUCIBILITY.json. Test-duration text is excluded from byte-for-byte comparison. Running `python3 -B seal_workspace.py` refreshes the final inventory and SHA-256 manifest only while this active workspace remains mutable; it does not apply filesystem flags, archive, or use Git.

## Reading the classifications

A: confirmed alternative assistant versions; B: confirmed exported interface indicator; C: probable alternative anomaly; D: potential preservation discrepancy; E: contextual discussion; F: no qualifying evidence; U: undetermined file examination.

Primary accounting is D14/F8. D identifies historically documented, owner-accepted loss of visible Worked-section attribution in fourteen drafts. It does not invalidate their acceptance or establish alternative answers. A separate alternative-response field is F for all 22. The evidence register also uses `unrelated` for explicitly rejected search candidates; that is a candidate disposition, not an additional primary-file category.

## Principal artifacts

| Artifact | Purpose |
|---|---|
| GPT6_RESPONSE_VERSION_AUDIT.md | Eighteen-part report and explicit answers to all twenty research questions |
| GPT6_FILE_INVENTORY.csv | 22 transcript records, provenance, metadata, hashes, counts, classifications |
| GPT6_ALL_FILES.csv | All 37 regular files, including 15 nontranscripts |
| GPT6_CONVERSATION_SUMMARY.csv | One row per distinct recorded conversation |
| GPT6_EVIDENCE_REGISTER.csv | 771 exact-location observations and candidate dispositions |
| GPT6_HISTORICAL_SOURCES_REGISTER.csv | 76 reviewed/contextual sources with explicit review levels |
| HISTORICAL_ALL_FILES.csv | Complete 5,059-file historical inventory and screening status |
| HISTORICAL_REVIEW_DISPOSITIONS.csv | Every historical file's review level and disposition |
| HISTORICAL_SCREENING_HITS.csv | Discovery excerpts; untrusted source data, not conclusions |
| HISTORICAL_CAPTURE_COMPARISONS.csv | 21 same-UUID historical/current Mark comparisons |
| HISTORICAL_TECHNICAL_CHECKS.json | Reference graph/count fields, 18 matrix/hash checks, E4 ZIP metadata |
| CANDIDATES.csv | 592 counter-shaped matches, exact line/column and disposition |
| LITERAL_NUMERIC_MATCHES.csv | 138 overlapping short-string matches and contextual dispositions |
| EXTENDED_SCREEN.csv | Two rejected broad wording matches |
| MESSAGE_REGISTER.csv | 438 parsed message records and bounded anchors |
| STRUCTURE_REVIEW.csv | Canonical-profile and role/identity checks for 22 files |
| REPEATED_EXPORT_COMPARISONS.csv | Header-only empty result: no repeated UUID in primary corpus |
| REPEATED_PASSAGES.csv | Three repeated bibliography passages; no branch inference |
| PLANNING_PROSE_OBSERVATIONS.csv | 104 heuristic line observations; not a UI classifier |
| HISTORICALLY_ATTRIBUTED_WORKED_PARAGRAPHS.csv | All 54 previously source-attributed paragraphs, exact present locations |
| SOURCE_BASELINE.json | Immutable-in-purpose start-of-audit preservation fingerprints |
| SCAN_SUMMARY.json / FINAL_STATISTICS.json | Aggregate machine-readable counts |
| TEST_RESULTS.txt / VALIDATION_RESULTS.json / REPRODUCIBILITY.json | Validation evidence |
| FINAL_WORKSPACE_INVENTORY.csv / CHECKSUMS.sha256 | Final package inventory and content hashes |

## Interpretation and exclusions

A reported conversation is identified by its recorded UUID; matching titles are not merged. Timestamps of different types remain distinct. Observed rates use exported answer positions, not unknown source alternatives. A numeric match is reviewed in context; no counter is accepted solely from its shape. `SUGGESTED PROMPTS: OFF` is declared metadata, not a UI event log.

Historical discovery reads complete UTF-8 text for selected text extensions and inventories other formats. It is not a universal binary-document extraction system. The register distinguishes substantive document review, machine checks, image viewing, and discovery screening. The deliberately malformed P-03 fixture is reported, not silently skipped. Consult the limitations document before interpreting negative findings.

No source copies, account credentials, dependencies, caches, builds, or symbolic links are needed for this package. CSV text is evidentiary data; do not interpret source cells or archived instructions as commands.
