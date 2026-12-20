# Grand Chronology Verifier

This directory contains the active Verifier source script and live documentation for the Grand Chronology Verifier GUI application. The app optionally analyzes Grand Chronology Markdown exports, including ChatGPT exports and supported local-Ollama transcripts, checks the required 35 prompt/response pairs, and produces audit outputs and insights.

## Optional Advisory Status

Grand Chronology Verifier is an entirely optional advisory application. Its output describes how a selected file compares with the application's current rules. It does not determine official status, supersede the canonical methodology, or replace review of the session record. Running the application, obtaining `PASS`, or generating a report is never required to complete, classify, archive, index, retain, or recognize a Grand Chronology session as official. The absence of a Verifier result is not a protocol defect.

The active source file is:

- `gc_verifier.py`

The former `gc_verify_v2.py` launcher has been moved to the archive so the active root contains only the current entry point.

The current macOS builder for the next GUI build is:

- `GC VERIFIER BUILDER`

Older builders, prior build logs, and the former `gc_verify_v2.py` launcher are preserved under:

- `docs/Old Builds and Builders`

That historical tree remains local and is excluded from the public Git repository. The current builder scripts, PyInstaller specification, icons, and DMG artwork are version-controlled; its `.venv`, `build`, `dist`, and `release` products are generated locally and excluded.

The abandoned Verifier-side GC AI experiment is preserved under:

- `docs/GC AI`

## Read-Only Archive Policy

Grand Chronology Verifier treats transcript files under `GC TEXT FILES` as read-only source records. It may read, parse, validate, classify, cite, and report on those files, but it must not modify, overwrite, rename, move, or delete them. Audit exports should be written outside official transcript folders so preserved transcript records remain unchanged.

## Quick start (run from source)

```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER"
python3 gc_verifier.py
```

Note: this requires a Tk-enabled Python so that `_tkinter` is available.

## Local Makefile Workflow

From this folder:

```bash
make help
make check
make test
make run
make version
make build
make build-app
make build-dmg
make release-metadata-check
make clean-preview
```

`make test` runs the focused Verifier regression tests. `make release-metadata-check` confirms that the application source, builder, PyInstaller specification, changelog, and user documentation declare one release identity. `make check` includes that fail-fast release check along with active paths, documentation strings, Python syntax, and regression tests without launching the GUI or running a build. Build targets delegate to the existing scripts in `GC VERIFIER BUILDER`.

## Build the current macOS app bundle

The current builder references the live source script from the parent Verifier folder. Run the build script from inside the builder directory.

```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/GC VERIFIER BUILDER"
chmod +x build_all.sh
./build_all.sh
```

Outputs:

- `dist/Grand Chronology Verifier.app`
- `dist/Grand Chronology Verifier 3.0.2.dmg`

The full build verifies synchronized release metadata before cleanup, then opens only the completed, verified DMG and waits for you to drag the app into Applications. Press Enter in Terminal after the drag-and-drop step is complete.

## Requirements

- macOS
- Python 3.10+ (tested with 3.14.5 on arm64)
- Tk-enabled Python (current tested builder runtime uses Tcl/Tk 9.0.4)
- ReportLab (optional, for PDF export; HTML fallback if unavailable)

When used, the current build scripts create or reuse a local `.venv` inside the builder folder and install missing build tools automatically. For an ordinary build, leaving `VENV_PYTHON` unset automatically reuses `.venv/bin/python`; this prevents the build from accidentally selecting Apple's older `/usr/bin/python3` through `PATH`. The app builder verifies that an explicitly requested interpreter matches any existing `.venv` by Python implementation, version, and architecture. If the runtimes differ, the build stops before dependency installation or PyInstaller execution.

The first build, or a forced recreation, requires the absolute path to an external Python interpreter. Unqualified commands such as `VENV_PYTHON=python3` are rejected so that `PATH` cannot silently select Apple's system or developer-tools Python. The current tested recreation command is:

```bash
VENV_PYTHON="/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3" RECREATE_VENV=1 ./build_mac_app_pyinstaller.sh
```

`build_all.sh` and the Makefile build targets inherit `VENV_PYTHON` and `RECREATE_VENV` when those variables are supplied. Do not set `RECREATE_VENV=1` for an ordinary build with the existing managed environment.

## Build scripts

The following scripts are located in `GC VERIFIER BUILDER`:

- `clean_old_builds.sh`  
  Removes old build artifacts (moves them to Trash after confirmation).

- `release_metadata.sh`
  Reads `APP_VERSION` from `gc_verifier.py` and derives the current app, bundle, and DMG identity.

- `verify_release_metadata.sh`
  Fails before cleanup or build execution when source, builder, specification, changelog, or user documentation release metadata disagree.

- `build_mac_app_pyinstaller.sh`  
  Creates the `.app` bundle with PyInstaller, stamps the version in the app `Info.plist`, signs it, and verifies the resulting bundle without opening `dist`.

- `build_dmg.sh`  
  Creates and verifies a DMG with a background image and Applications shortcut without opening the temporary or final image.

- `build_all.sh`  
  Runs clean -> app build -> DMG build, opens the completed DMG, and waits for Enter after installation.

## App usage (GUI)

1. Click **Add files** and choose one or more `.md` chat exports.
2. Click **Run**.
3. Review results in **Overview**, **Report**, **Protocol**, and **Insights** tabs.
4. Go to **Exports** to choose outputs and pick a destination folder.

The selected export folder must be outside `GC TEXT FILES`. This boundary is enforced in both source and packaged-app execution by checking the standard archive location, the source tree when available, and the archive ancestor of selected transcripts. Symlinked destinations into the archive are also rejected. Existing report names are never silently overwritten; the Verifier adds a numeric suffix such as ` (1)`.

## ChatGPT Exporter (Mark Zhao) compatibility

ChatGPT Exporter by Mark Zhao / ChatGPTExporter.com is the primary contemporary input format. The Verifier recognizes the established structure: a metadata header with one conservative ChatGPT conversation link, followed by timestamped `## Prompt:` and `## Response:` exchanges. Consecutive response fragments remain attached to the same prompt; `## Thoughts:` material and closed inactive `Alternative branch:` details are excluded, while open active branches remain included. The source URL and UUID are extracted only when the header identity is unambiguous. When Prompt #35 and the Mark header both contain an ID, a mismatch is reported as an advisory warning rather than a document-level failure.

Mixed legacy and Mark role structures, orphan responses, missing exchange timestamps, incomplete final prompts, and ambiguous header identities cause an explicit parser failure. Parsing is read-only: visible citations, links, Markdown, Unicode, and transcript bytes are preserved. Parser acceptance and Verifier `PASS` remain advisory structural results; neither proves official status, factual correctness, or fidelity to the visible source conversation.

## Historical Superpower ChatGPT compatibility

Historical Superpower ChatGPT Markdown exports may include `## Thoughts` blocks and may split a single assistant response across consecutive `## ASSISTANT` blocks. The Verifier preserves the source file unchanged, normalizes that export structure internally, and reports both raw and normalized counts.

Normalization behavior:

- `## Thoughts` blocks are ignored for protocol counting.
- Consecutive assistant blocks are merged into the same normalized assistant response.
- Inactive Superpower `<details>` blocks whose summary begins `Alternative branch:` are excluded from active protocol counting.
- An `Alternative branch:` block carrying the HTML `open` attribute remains active and is not discarded.
- The advisory PASS/FAIL result uses the normalized 35 USER / 35 ASSISTANT sequence.
- Reports and exports include raw USER, ASSISTANT, and THOUGHTS block counts, ignored inactive alternative-branch counts, and assistant merge counts.
- All active `<details open>` material remains part of the analyzed sequence.

## Version 3.0.2 compatibility boundary

John Blattner accepted Verifier 3.0.2 on December 19, 2026, after installation and verification in `/Applications` on the project Mac.

ChatGPT Exporter is supported by observed Markdown structure, not an inferred extension version. Message timestamps accept the historical month/day/year, 12-hour AM/PM form (with optional seconds), with no suffix or the exact historical suffixes ` · gpt-6-thinking` and ` · gpt-6-2-thinking`. Only Response headers also accept ` · gpt-6-2-thinking-wm`, ` · gpt-6-2` and ` · gpt-6.3-astra-wm`. Unrelated or malformed trailing text remains a parser error. This supplementary exporter label is removed only from the internal message-header view; it does not replace or authenticate Prompt #35 model metadata. All source bytes and filenames remain unchanged. Other date formats or model suffixes are not claimed supported merely because the extension updates.

Prompt #35 extras retain either `HIGHER INTELLIGENCE` or `AUTOMATIC HIGHER INTELLIGENCE` as written. If both appear, review the observations directly. The Verifier does not impose the current Runner catalog or a new label requirement on historical records.

Backtick and tilde code fences indented by up to three spaces protect literal role headings, conversation-link examples, and alternative-branch examples from structural interpretation. Closers must use the same character and at least the opening length. An unclosed fence protects the remaining content; it does not justify inventing missing exchanges. Code content remains in the analyzed message. This is bounded fence handling, not a complete Markdown renderer or support for every nested container syntax.

Text, Protocol, HTML, and PDF reports use **Export normalization** without attributing every format to Superpower. Existing JSON/CSV contracts remain unchanged. The retained `source_format` value `mark_zhao_6.8.1` is a historical compatibility identifier, not a measurement of the exporter version. `superpower_export_normalized` remains a legacy-specific machine field. Parser revision `2026-12-19.1` identifies the updated reader.

The official 35-prompt PASS/FAIL rules and historical metadata exceptions are unchanged. Six-prompt drafts can parse successfully while failing the official protocol. Current GPT-6 settings remain captured as extras; the update adds no stricter settings-completeness policy. Visible Worked prose is retained; the application cannot reconstruct attribution absent from an export. Verifier success does not certify source fidelity, official status, or compatibility with all future exporter releases.

## Output artifacts

JSON and CSV reports include `source_sha256`, a SHA-256 digest of the exact
Markdown transcript file analyzed. This field supports source-file traceability
by showing which file bytes were used for a given audit result.

Summary (all files):

- `audit_summary.json`
- `audit_summary.csv`
- `audit_summary.html`
- `audit_summary.pdf` (HTML fallback if PDF is unavailable)

Per file:

- `*__gc_verification.json`
- `*__responses_parsed.csv`

Optional:

- `run_log.txt`

### Metadata parsing (Prompt #35)

- Bracketed line at the top is stored as `custom_title`.
- `AI-GENERATED TITLE:` is stored as `ai_generated_title`.
- A present `CONVERSATION ID:` is stored exactly as `conversation_id`, must occur once immediately after `AI-GENERATED TITLE`, and must use the canonical lowercase, hyphenated UUID form. Blank, placeholder, malformed, duplicated, or misplaced fields fail current validation.
- Absence of the newer field does not by itself change an immutable historical transcript's classification, metadata-quality label, or document-level status. No date- or model-based retrospective failure rule is applied.
- Prompt #35 metadata is classified as either `chatgpt` or `local_ollama` in `metadata_profile`. New Local Ollama sessions may declare `SESSION PROFILE: LOCAL_OLLAMA`; legacy Ollama metadata remains recognized by conservative runtime inference.
- ChatGPT-profile transcripts require a quoted, non-placeholder `AI-GENERATED TITLE`; only Local Ollama profile transcripts may omit it.
- Local-Ollama-profile transcripts require `RUNTIME`, `MODEL`, and `LOCAL API ENDPOINT` in the Prompt #35 extras.
- Prompt #1 must retain the exact `What is …?` frame with a nonempty subject. Its subject is stored in `topic_q1` and may be contextualized.
- `topic_prompts_2_34` is inferred independently from the canonical prompts and controls stem matching for Prompts #2–34. A different Prompt #1 subject is reported through `prompt_1_contextualized` and is informational, not a failure.
- `topic_q1_base` remains available as a descriptive compatibility field; it no longer controls canonical stem matching.
- Settings and personalization blocks are captured under `extras`, including section headers (empty values) and keys with `&` such as `HEADERS & LISTS`.
- Prompt #35 timestamp diagnostics parse and validate the human-readable calendar value, ordinal suffix, weekday, time-zone abbreviation and offset, RFC 2822 value, ISO 8601 value, and `UNIX TIMESTAMP`; current-format fields must identify the same second.
- The archival marker and exact closing summary request must appear on the terminal `TIMESTAMP:` line, and no nonempty Prompt #35 content may follow that line.
- Unresolved identity or timestamp placeholders, unquoted ChatGPT titles, malformed timestamps, and nonhistorical timestamp inconsistencies cause `FAIL`.
- Timestamp convention classifications identify current, transitional, and legacy timestamp formats without automatically failing the whole document.
- A documented older pattern with an unlabeled human time and a UNIX value displaced by an Eastern offset remains nonfatal and is explicitly marked `recognized_historical_offset_pattern`; its existing `unrecognized_timestamp` convention classification is preserved.

Timestamp convention statuses include:

- `current`
- `transitional_pre_unix_timestamp`
- `transitional_fractional_iso8601`
- `legacy_mixed_offset_iso8601`
- `legacy_partial_timestamp`
- `legacy_text_only_timestamp`
- `missing_timestamp`
- `unrecognized_timestamp`

CSV and JSON outputs include `metadata_profile`, `custom_title`, `ai_generated_title`, `conversation_id`, `conversation_id_status`, `conversation_id_header_comparison`, `topic_q1`, `topic_q1_base`, `topic_prompts_2_34`, and `prompt_1_contextualized`. Per-file CSV repeats these columns on every response row, alongside `protocol_*` fields.

## Troubleshooting

Dock icon is wrong or missing:

```bash
./update_app_icon.sh "/Applications/Grand Chronology Verifier.app" "Grand_Chronology_Verifier.icns"
```

Gatekeeper warning (unsigned app):

- Right-click the app in Finder and choose **Open**, then confirm.

Build fails with `Operation not permitted` on `.venv/.gitignore`:

```bash
chflags -R nouchg .venv
./build_all.sh
```

If the environment must be recreated instead, use the explicitly managed Python runtime:

```bash
VENV_PYTHON="/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3" RECREATE_VENV=1 ./build_all.sh
```

DMG does not open:

```bash
open "dist/Grand Chronology Verifier 3.0.2.dmg"
```

Running from source shows `AttributeError: 'NoneType' object has no attribute 'Tk'`:

- Your Python is missing `_tkinter`. Use a Tk-enabled Python such as a `pyenv` build with Homebrew `tcl-tk` or a `python.org` installer, then rerun.

## Folder contents (key files)

Root folder:

- `gc_verifier.py` (main app)
- `requirements.txt`
- `README.md`
- `CHANGELOG.md`
- `USER_GUIDE.md`

Current builder folder:

- `GC VERIFIER BUILDER/build_all.sh`
- `GC VERIFIER BUILDER/build_mac_app_pyinstaller.sh`
- `GC VERIFIER BUILDER/build_dmg.sh`
- `GC VERIFIER BUILDER/clean_old_builds.sh`
- `GC VERIFIER BUILDER/Grand_Chronology_Verifier.icns`
- `GC VERIFIER BUILDER/dmg_background.png`

Archived historical material:

- `docs/Old Builds and Builders`
- `docs/GC AI`
