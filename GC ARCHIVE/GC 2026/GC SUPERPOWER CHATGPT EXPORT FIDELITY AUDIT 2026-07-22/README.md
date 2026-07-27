# Superpower ChatGPT Markdown Export Fidelity Audit

## Purpose

This preservation-safe audit compares Grand Chronology Markdown transcripts against the official OpenAI conversation JSON in the July 21, 2026 data export. Official OpenAI JSON is the primary visible-content reference; paired Superpower JSON is a secondary reference for the two positive controls; Markdown is the evaluated object.

All scripts, generated inventories, reports, logs, tests, and evidence are confined to this directory. Source transcripts, export packages, spreadsheets, SQLite databases, applications, methodology files, Git history, and external services are read-only and outside the write boundary.

Superpower ChatGPT version 8.3.0 is user-supplied provenance. The inspected Superpower manifests do not independently record the extension version.

## Source hierarchy

1. Official OpenAI conversation JSON
2. Superpower JSON, when paired evidence exists
3. Superpower or archived Grand Chronology Markdown

The active branch is reconstructed by following `current_node` through parent relationships. Comparison retains visible user and assistant text, including legitimate assistant preambles and consecutive assistant messages. Hidden system context, reasoning recaps, thoughts, tool calls, and tool results are excluded from visible-content comparison.

## Matching rules

- An embedded official conversation ID is decisive when present in the official export (`HIGH`).
- Without an ID, exact user-sequence fingerprints, title, AI-generated title, first prompt, a fully dated filename time when available, and the Prompt #35 ISO timestamp matched to the official final user-message time are scored as independent corroborating signals. For legacy filenames containing only `HH-MM-SS`, the tool may combine that clock with the preserved human-readable Prompt #35 date and interpret the result in America/New_York; the derived value is recorded explicitly and does not repair or supersede a historically malformed ISO field.
- A unique exact user-sequence fingerprint is `HIGH`; sufficiently separated multi-signal matches are `HIGH` or `MEDIUM` according to the recorded score and runner-up gap.
- Equal or insufficiently separated candidates are `AMBIGUOUS`; low-evidence candidates are `UNMATCHED`. The program never forces a tie.
- GPT-OSS and other non-ChatGPT-provider files are outside the official ChatGPT export scope unless a direct official conversation match independently exists.

## Normalization rules

Strict content comparison normalizes line endings, Unicode NFC, outer blank lines, trailing whitespace, and demonstrable citation wrappers. The formatting-only comparison additionally removes Markdown presentation syntax such as heading markers, list markers, emphasis delimiters, link wrappers, table pipes, and harmless whitespace. It does not normalize dates, names, numbers, word choices, sentence order, or substantive wording.

Citation fidelity remains a separate dimension. Bare `turn…search…`, `turn…view…`, and related internal references; unresolved official citation wrappers; omitted source URLs; and incomplete official URL sets are recorded as citation degradation even when narrative content is otherwise exact.

## Classifications and dimensions

Transcript-content findings support `EXACT`, `FORMATTING_ONLY`, `CONTENT_OMISSION`, `CONTENT_ADDITION`, and `REORDERED_OR_DUPLICATED`. Matching supports `UNMATCHED`, `AMBIGUOUS`, and `OUTSIDE_OFFICIAL_EXPORT_COVERAGE`. `CITATION_DEGRADATION` may coexist with a content finding.

Protocol conformance, metadata quality, match confidence, and citation fidelity are reported independently. A protocol `PASS` in this audit is not a claim of export fidelity, factual accuracy, or scholarly validation, and it is not represented as a Grand Chronology Verifier result.

## Reproduction

Run from this audit directory:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/run_tests.py
python3 scripts/audit_fidelity.py verify-sources
python3 scripts/audit_fidelity.py inventory
python3 scripts/audit_fidelity.py select-pilot --target 26
python3 scripts/audit_fidelity.py run pilot
python3 scripts/audit_fidelity.py gate
python3 scripts/audit_fidelity.py run full
python3 scripts/audit_fidelity.py preservation-check
python3 scripts/generate_reports.py
```

The full command refuses to run unless `results/validation_gate.json` records a successful gate. The gate also requires a completed `evidence/manual_pilot_review.json` covering representative exact, formatting-only, and defective cases and review of normalization and matching rules.

## Preservation controls

- `require_output_path()` rejects generated writes outside this workspace.
- `source_preservation_baseline.json` records source sizes and SHA-256 hashes before the pilot.
- `source_preservation_check.json` compares the baseline with the final source state.
- `AUDIT_ARTIFACT_CHECKSUMS.csv` records SHA-256 checksums for the reproducible audit artifacts, excluding itself and Python bytecode caches.
- The SQLite index subtree is excluded, and no index rebuild is performed.
- Legacy `.txt` transcripts are inventoried but their fidelity audit is deferred pending separate authorization.
