# Grand Chronology Verifier - User Guide

## Overview

Grand Chronology Verifier is an optional desktop app for analyzing Grand Chronology Markdown exports, including ChatGPT exports and supported local-Ollama transcripts. It checks the required 35 user prompts and 35 assistant responses, examines ordering and metadata, and generates audit outputs, protocol checks, and insights.

Use of the application is entirely optional. Its results describe how a selected file compares with the application's current rules, but they do not determine official status or supersede the canonical methodology. Running the application, obtaining `PASS`, or generating a report is never required to complete, classify, archive, index, retain, or recognize a Grand Chronology session as official.

## System requirements

- macOS (Apple Silicon or Intel)
- Python not required if you run the built app
- If running from source: Python 3.10+ with Tk-enabled Tkinter
- ReportLab is optional for PDF export (HTML fallback if unavailable)
- Source entry point: `gc_verifier.py`

## Install (DMG)

1. Open the DMG file (e.g., Grand Chronology Verifier 3.0.2.dmg).
2. Drag **Grand Chronology Verifier.app** to **Applications**.
3. Eject the DMG and launch the app from Applications.

## Launching the app

Double-click **Grand Chronology Verifier.app** in Applications.

If macOS warns about an unsigned app:
1. Right-click the app in Finder.
2. Choose **Open**.
3. Confirm the prompt.

## Basic workflow

When you choose to use the optional application:

1. Click **Add files** and select one or more `.md` files.
2. Click **Run**.
3. Review results in **Overview**, **Report**, **Protocol**, and **Insights** tabs.
4. Use **Exports** to choose outputs and select a destination folder.

The Verifier supports legacy text behavior, Superpower Markdown, local GPT-OSS/Ollama metadata profiles, and the ChatGPT Exporter (Mark Zhao) `## Prompt:` / `## Response:` structure, including the observed GPT-6 message timestamp suffix. For Mark files, it conservatively validates the header conversation URL and UUID, message timestamps, prompt-response adjacency, response fragments, thoughts, and active versus inactive alternative branches. Malformed, mixed, or ambiguous structures fail explicitly. Visible Markdown, links, citations, Unicode, and source bytes are not rewritten. A parser success or Verifier `PASS` does not prove official status, factual correctness, source fidelity, or authorization for archival placement.

## The interface

### Selected files

- The top list shows the selected files.
- The **Full path** field shows the full path for the selected entry.

Buttons:
- **Add files**: pick one or more `.md` files.
- **Remove selected**: removes highlighted files.
- **Clear**: removes all files.
- **Run**: starts the verification pass.

### Overview tab

This is a summary table for all files.

Columns:
- **File**: file name
- **Status**: PASS / FAIL
- **Norm Users**: normalized user prompt count
- **Norm Assistants**: normalized assistant response count
- **Raw U/A/T**: raw USER / ASSISTANT / THOUGHTS block counts from the export
- **Merges**: consecutive assistant blocks merged during normalization
- **35x35**: yes if both counts are 35
- **Alt**: yes if the conversation alternates correctly
- **#35**: yes if Prompt #35 is present
- **Timestamp**: identified timestamp convention status
- **Fails**: short reason list if failed

### Report tab

Detailed report view with full proofs.

Controls:
- **Report for**: choose a single file or **All files**.
- **Find** and **Find next**: search within the report.
- **Clear**: clears the search and highlights.

### Insights tab

Text and structure metrics for a selected file.

Controls:
- **File** dropdown: choose which file to view.

Top metrics include word counts, sentence counts, lexical diversity, readability, structure totals, timeline density, outline structure, and protocol summary. The full JSON appears below the summary.

### Protocol tab

Protocol checks summarize whether key response requirements were met for each prompt. Use the file selector to view one file or All files, and review missing checks per response.

### Exports tab

Select which artifacts to generate and where to save them.

Sections:
- **Summary exports**: audit summary for all files.
- **Per-file exports**: report data for each file.
- **Other options**: run log.

Steps:
1. Choose export options.
2. Click **Export now** and pick a destination folder when prompted.
3. Review the export log for file paths.

The destination must be outside `GC TEXT FILES`. The packaged application recognizes the standard archive location and can also infer a relocated archive from the selected transcript paths; symlinked destinations into the archive are rejected. If an output name already exists, the Verifier creates a suffixed name such as `audit_summary (1).json`; it does not silently overwrite the earlier report.

## Version 3.0.2 compatibility boundary

John Blattner accepted Verifier 3.0.2 on December 19, 2026, after installation and verification in `/Applications` on the project Mac.

ChatGPT Exporter is supported by observed Markdown structure, not an inferred extension version. Message timestamps accept the historical month/day/year, 12-hour AM/PM form (with optional seconds), with no suffix or the exact historical suffixes ` · gpt-6-thinking` and ` · gpt-6-2-thinking`. Only Response headers also accept ` · gpt-6-2-thinking-wm`, ` · gpt-6-2` and ` · gpt-6.3-astra-wm`. Unrelated or malformed trailing text remains a parser error. This supplementary exporter label is removed only from the internal message-header view; it does not replace or authenticate Prompt #35 model metadata. All source bytes and filenames remain unchanged. Other date formats or model suffixes are not claimed supported merely because the extension updates.

Prompt #35 extras retain either `HIGHER INTELLIGENCE` or `AUTOMATIC HIGHER INTELLIGENCE` as written. If both appear, review the observations directly. The Verifier does not impose the current Runner catalog or a new label requirement on historical records.

Backtick and tilde code fences indented by up to three spaces protect literal role headings, conversation-link examples, and alternative-branch examples from structural interpretation. Closers must use the same character and at least the opening length. An unclosed fence protects the remaining content; it does not justify inventing missing exchanges. Code content remains in the analyzed message. This is bounded fence handling, not a complete Markdown renderer or support for every nested container syntax.

Text, Protocol, HTML, and PDF reports use **Export normalization** without attributing every format to Superpower. Existing JSON/CSV contracts remain unchanged. The retained `source_format` value `mark_zhao_6.8.1` is a historical compatibility identifier, not a measurement of the exporter version. `superpower_export_normalized` remains a legacy-specific machine field. Parser revision `2026-12-19.1` identifies the updated reader.

The official 35-prompt PASS/FAIL rules and historical metadata exceptions are unchanged. Six-prompt drafts can parse successfully while failing the official protocol. Current GPT-6 settings remain captured as extras; the update adds no stricter settings-completeness policy. Visible Worked prose is retained; the application cannot reconstruct attribution absent from an export. Verifier success does not certify source fidelity, official status, or compatibility with all future exporter releases.

## Output artifacts

Summary (all files):
- `audit_summary.json`
- `audit_summary.csv`
- `audit_summary.html`
- `audit_summary.pdf` (HTML fallback if PDF is not available)

Per file:
- `*__gc_verification.json`
- `*__responses_parsed.csv`

Optional:
- `run_log.txt`

## Prompt #35 metadata (current format)

The verifier parses the #35 block using the following rules:
- The bracketed line at the top is stored as `custom_title`.
- `AI-GENERATED TITLE:` is stored as `ai_generated_title`, together with a flag recording whether it was quoted.
- A present `CONVERSATION ID:` is stored exactly, must appear once immediately after `AI-GENERATED TITLE`, and must be a canonical lowercase, hyphenated UUID. Blank, placeholder, malformed, duplicated, or misplaced values are incomplete or invalid.
- If a directly parsed Mark Zhao header UUID is also available, the Verifier records `match` or reports a mismatch as an advisory warning. A mismatch does not itself change document-level `PASS` or `FAIL`.
- Absence of the newer field in an immutable historical transcript does not by itself change classification, metadata quality, or document status; the Verifier does not apply date- or model-based retrospective rules.
- Prompt #35 metadata is classified as either `chatgpt` or `local_ollama` in `metadata_profile`. Future Local Ollama sessions may explicitly declare `SESSION PROFILE: LOCAL_OLLAMA`; legacy Ollama records remain recognized through their runtime metadata.
- ChatGPT-profile transcripts require a quoted, non-placeholder `AI-GENERATED TITLE`; only Local Ollama profile transcripts may omit it.
- Local-Ollama-profile transcripts require `RUNTIME`, `MODEL`, and `LOCAL API ENDPOINT` in the Prompt #35 extras.
- Prompt #1 must use the exact `What is …?` frame with a nonempty subject. The subject is stored as `topic_q1` and may include context not present in later prompts.
- `topic_prompts_2_34` is inferred independently and controls canonical stem matching for Prompts #2–34. `prompt_1_contextualized` reports a subject difference informationally without causing failure.
- `topic_q1_base` remains a descriptive compatibility field and no longer controls stem matching.
- Settings/Personalization blocks (e.g., `SETTINGS`, `PERSONALIZATION`) are captured under `extras`. Section headers are stored with empty values, and keys with `&` (e.g., `HEADERS & LISTS`) are supported.

The CSV and JSON outputs include `metadata_profile`, `custom_title`, `ai_generated_title`, `conversation_id`, `conversation_id_status`, `conversation_id_header_comparison`, `topic_q1`, `topic_q1_base`, `topic_prompts_2_34`, and `prompt_1_contextualized`. Per-file CSV repeats these columns on every response row, alongside protocol_* fields.

The Verifier records timestamp diagnostics and timestamp convention classifications for Prompt #35.

Timestamp diagnostic statuses include:
- `utc_consistent`
- `offset_consistent`
- `mixed_offset_iso`
- `unparseable`
- `missing`

Timestamp convention statuses include:
- `current`
- `transitional_pre_unix_timestamp`
- `transitional_fractional_iso8601`
- `legacy_mixed_offset_iso8601`
- `legacy_partial_timestamp`
- `legacy_text_only_timestamp`
- `missing_timestamp`
- `unrecognized_timestamp`

Timestamp diagnostics validate the human-readable calendar value, English ordinal suffix, weekday, time-zone abbreviation and offset, RFC 2822 value, UTC ISO 8601 value, and `UNIX TIMESTAMP`. Current fields must identify the same second. The exact summary request and archival marker must be on the final nonempty `TIMESTAMP:` line.

Recognized former timestamp conventions remain convention classifications rather than automatic document-level failures. A known older pattern in which an unlabeled human/RFC/ISO wall time agrees but the UNIX value differs by an Eastern offset remains nonfatal; the diagnostic sets `recognized_historical_offset_pattern` while preserving the existing `unrecognized_timestamp` convention label. Other malformed or inconsistent timestamps fail. The Verifier does not rewrite the transcript.

## Historical Superpower ChatGPT compatibility

Historical Superpower ChatGPT Markdown exports may contain `## Thoughts` blocks and may split one assistant answer into multiple consecutive `## ASSISTANT` blocks.

The Verifier preserves the exported file unchanged and validates an internal normalized sequence:
- `## Thoughts` blocks are ignored for protocol counting.
- Consecutive assistant blocks are merged into one assistant response.
- Inactive Superpower `<details>` blocks whose summary begins `Alternative branch:` are ignored for active protocol counting.
- An `Alternative branch:` block with the HTML `open` attribute remains active and is not ignored.
- USER blocks are not merged or rewritten.
- PASS/FAIL uses the normalized sequence.
- All active `<details open>` material remains part of the analyzed sequence.

Reports and exports include both raw export counts and normalized protocol counts. When inactive alternative branches are present, reports identify the number of ignored alternative branch blocks and the ignored USER, ASSISTANT, and THOUGHTS role-heading counts.

## PASS/FAIL rules (high level)

`PASS` and `FAIL` are advisory application outputs, not determinations of official Grand Chronology status. The absence of a Verifier result is not a protocol defect.

PASS requires:
- 35 normalized user prompts and 35 normalized assistant responses
- Correct normalized alternation
- Exact canonical Prompt #2–34 stems and the exact `What is …?` frame for Prompt #1
- Prompt #35 is present
- Required Prompt #35 identity metadata is present, quoted where required, and free of unresolved placeholders
- Any present Conversation ID is singular, correctly positioned, and a canonical UUID; historical absence alone remains nonfatal
- Prompt #35 includes parseable, internally valid timestamp metadata or a specifically recognized historical convention
- The archival marker and closing summary request end the terminal Prompt #35 `TIMESTAMP:` line
Protocol checks are informational and do not change PASS/FAIL.

FAIL examples:
- Wrong prompt/response counts
- Missing or malformed #35 identity metadata block
- Missing Prompt #35 timestamp metadata
- Unquoted ChatGPT title or unresolved Prompt #35 placeholder values
- A present blank, placeholder, malformed, duplicated, or misplaced Conversation ID
- Malformed or nonhistorical inconsistent timestamp fields
- A summary request outside the terminal `TIMESTAMP:` line
- Alternation errors

Recognized former timestamp conventions, including transitional timestamps without `UNIX TIMESTAMP`, are classified but do not automatically cause whole-document FAIL.

## Working with multiple files

When multiple files are loaded:
- **Overview** shows all files at once.
- **Report** and **Insights** let you switch between files via dropdowns.
- Exports include summary + per-file artifacts.

## Troubleshooting

App icon is wrong in the Dock:
```bash
./update_app_icon.sh "/Applications/Grand Chronology Verifier.app" "Grand_Chronology_Verifier.icns"
```

No output files:
- Make sure you selected an output folder before exporting.
- Confirm at least one export option is checked.

PDF export failed:
- The app falls back to HTML automatically.

Tk error when running from source (AttributeError: 'NoneType' object has no attribute 'Tk'):
- Your Python is missing `_tkinter`. Use a Tk-enabled Python and rerun.

## Support

If you want adjustments to the outputs, UI layout, or export options, send the relevant screenshots and sample files for review. A short run log is also helpful for diagnosing issues.
