# Grand Chronology Verifier Changelog

This changelog is compiled from the archived source, build scripts, logs, and documentation in the GRAND CHRONOLOGY directory.

## [Unreleased]

## [3.0.2] - 2026-12-19

John Blattner confirmed satisfactory operation and formally accepted this release on December 19, 2026, at the close of Phase 3B.1.

Patch from 3.0.1. Parser 2026-12-19.1 corrects false rejection of three observed Response timestamp identifiers within the existing format. Accept `gpt-6-2-thinking-wm`, `gpt-6-2` and `gpt-6.3-astra-wm` only in that position. Regression tests confirm both automatic preference labels remain readable through existing extras. No schema, verdict or historical migration change. The application on the disk image and the installed copy passed strict code signature checks. Verifier 3.0.2 replaced 3.0.1 in `/Applications` and passed launch, parser and PDF generation checks.

## [3.0.1] - 2026-12-02

- December 2, 2026. Parser revision `2026-12-02.1` accepts the exact GPT-6.2 exporter timestamp suffix ` · gpt-6-2-thinking` alongside bare timestamps and ` · gpt-6-thinking`.

## [3.0.0] - 2026-10-21

### Changed

- Made ChatGPT Exporter (Mark Zhao) the primary contemporary format in active documentation while retaining historical Superpower parsing and normalization.
- Accepted the exact observed optional ` · gpt-6-thinking` message-timestamp suffix alongside historical bare timestamps; unsupported trailing content remains a parser failure.
- Added offset-preserving fenced-code masking for role detection, counts, source-link examples, and alternative-branch handling. Literal fenced examples remain message content, including backtick and tilde fences; unclosed fences protect the remainder.
- Replaced generic Superpower labels with exporter-neutral `Export normalization` wording in text, Protocol, HTML, and PDF reports.
- Advanced the parser revision to `2026-10-21.1` and source release identity to `3.0.0`.

### Compatibility and validation

- Preserved the existing JSON/CSV schema, legacy `mark_zhao_6.8.1` format identifier, and `superpower_export_normalized` field. The format identifier does not establish installed exporter version.
- Preserved canonical prompt, binary PASS/FAIL, timestamp, Conversation ID, Local Ollama, historical metadata, and source-preservation rules; no new settings-validation profile was introduced.
- Added regression coverage for GPT-6 metadata and timestamps, malformed suffixes, fenced roles and branch/link examples, fence termination, and neutral reports with unchanged machine fields.
- Source implementation only; no build or installation is implied by this release entry.

## [2.6.0] - 2026-08-03

### Added

- Added Prompt #35 `CONVERSATION ID` parsing, canonical lowercase UUID validation, placement and duplicate checks, and structured report/export fields.
- Added advisory comparison with a directly parsed Mark Zhao conversation-header UUID and synthetic match/mismatch regression coverage.

### Compatibility

- Preserved legacy Superpower and other immutable historical transcript behavior: absence of the newer field does not by itself change classification, metadata quality, or document-level status, and no date- or model-based retrospective rule was added.

### Validation

- Added synthetic coverage for valid, blank, placeholder, malformed, misplaced, absent legacy, matching-header, and mismatching-header cases.

### Packaging

- Renamed the active macOS builder directory from `Grand Chronology Verifier Builder` to `GC VERIFIER BUILDER` and synchronized active build paths, generated-artifact exclusions, repository safeguards, and documentation.
- Unified the full build workflow so only the completed, verified DMG opens for installation; removed automatic opening of `dist` and the temporary staging-volume reopen.
- Added isolated local staging that strips File Provider metadata before application signing and DMG creation, strict staged-bundle signature verification, final disk-image verification, cleanup of temporary DMG resources, and an Enter-controlled installation pause after the finished DMG opens.
- Made ordinary builds reuse the existing managed `.venv` interpreter automatically instead of resolving an unqualified `python3` from `PATH`; first-time creation and forced recreation now require an absolute external `VENV_PYTHON`, and Apple system or developer-tools Python runtimes are rejected.
- Synchronized the app bundle and DMG release identity with source version `2.6.0` and DMG name `Grand Chronology Verifier 2.6.0.dmg`.
- Made `APP_VERSION` in `gc_verifier.py` the single release-version authority and added fail-fast checks that reject disagreements among source, builder scripts, the PyInstaller specification, changelog, and user documentation before cleanup or build execution.

### Documentation

- Defined the Verifier as an entirely optional advisory application whose PASS/FAIL results do not determine session completion, classification, archival placement, indexing, retention, or official status.

### Validation

- Confirmed the renamed builder path, recreated local builder environment, Verifier regression tests, and project-level non-packaging checks pass.

## [2.5.0] - 2026-07-31

### Added

- Added backward-compatible parsing for the verified Mark Zhao / ChatGPTExporter.com `6.8.1` heading, timestamp, and exchange structure.
- Added conservative extraction of one unambiguous source conversation URL and UUID.
- Added synthetic regression coverage for Mark prompt-response adjacency, legitimate response fragments, visible links and Unicode, thoughts, inactive and active branches, malformed structures, and mixed-format refusal.

### Changed

- Preserved legacy text, Superpower Markdown, and local GPT-OSS/Ollama behavior while making malformed or ambiguous Mark structures explicit document failures.
- Clarified that parser acceptance and Verifier `PASS` do not prove official status, factual correctness, or fidelity to the visible source conversation.

## [2.4.3] - 2026-07-10

### Fixed

- Corrected export-boundary discovery in the packaged macOS application so it no longer derives the transcript archive from the application bundle's `__file__` location.
- Added archive discovery from the standard Documents location, the live source tree when available, and selected transcript paths for relocated project trees.
- Ensured direct writer functions and GUI exports validate the destination before creating a directory or opening an output file.
- Preserved rejection of symlinked destinations that resolve inside `GC TEXT FILES`.

### Validation

- Added regression tests for source execution, simulated packaged execution, relocated archives, direct writers, symlink resolution, and valid external destinations.
- Preserved all GUI layout, transcript-validation, timestamp, metadata-profile, and PASS/FAIL behavior from 2.4.2.

## [2.4.2] - 2026-07-10

### Added

- Added independent topic inference for Prompts #2–34 and informational `topic_prompts_2_34` and `prompt_1_contextualized` report fields.
- Added explicit `SESSION PROFILE: LOCAL_OLLAMA` support while retaining legacy Ollama-profile inference.
- Added strict Prompt #35 checks for quoted titles, unresolved placeholders, the archival marker, and placement of the closing summary request on the terminal `TIMESTAMP:` line.
- Added full human-readable timestamp parsing, including weekday, ordinal suffix, calendar validity, time-zone abbreviation, UTC offset, and America/New_York consistency checks.
- Added safe export-directory enforcement outside `GC TEXT FILES` and collision-safe report filenames.
- Added regression coverage for contextual Prompt #1, explicit and legacy Ollama profiles, strict Prompt #35 failures, historical timestamp classifications, `<details open>` handling, export boundaries, and non-overwriting exports.

### Changed

- Prompt #1 now passes only when it retains the exact `What is …?` frame with a nonempty subject; the subject may differ from the canonical topic used in Prompts #2–34.
- Malformed and nonhistorical inconsistent timestamp metadata now causes document-level `FAIL`.
- Preserved nonfatal classification of former timestamp conventions, including the documented unlabeled-time/offset-UNIX historical pattern.
- Closed `Alternative branch:` details remain excluded, while any `<details open>` block remains active.
- GUI exports now use non-overwriting filenames by default and reject destinations inside the transcript archive.

### Documentation

- Updated the README and user guide for strict metadata validation, contextual Prompt #1 behavior, Local Ollama profile declaration, historical timestamp handling, active details blocks, and export safety.

## [2.4.1] - 2026-07-07

### Added

- Added focused regression tests for inactive Superpower alternative-branch handling and deeper Markdown role-heading parsing.
- Added a `test` Makefile target and included the regression suite in `make check`.

### Changed

- Excluded inactive Superpower `<details>` blocks whose summary begins `Alternative branch:` from active 35x35 protocol counting.
- Preserved raw export diagnostics for ignored inactive alternative branches, including ignored USER, ASSISTANT, and THOUGHTS role-heading counts.
- Continued to count active `<details open>` current-branch material as part of the analyzed transcript sequence.

### Documentation

- Updated Verifier documentation to describe inactive alternative-branch normalization and regression-test coverage.

### Packaging

- Updated source and builder version metadata for the `2.4.1` GUI build.
- Updated GUI build references for the `2.4.1` DMG.

## [2.4.0] - 2026-07-01
### Added
- Added a local `Makefile` with `help`, `run`, `check`, `python-check`, `docs-check`, `build`, `build-app`, `build-dmg`, `version`, `clean-preview`, and `clean` targets for conservative source maintenance and builder-script delegation.
- Documented the read-only archive policy for source transcript files under `GC TEXT FILES`.
- Added `source_sha256` to file-level and summary JSON reports as a SHA-256
  digest of the exact Markdown transcript file analyzed.
- Added `source_sha256` to summary CSV exports.
- Added a focused unit test for file-level source checksum reporting.

### Packaging
- Added `RECREATE_VENV` handling to the active PyInstaller builder.
- The active builder now refuses to reuse an existing `.venv` when its Python implementation, version, or architecture differs from the requested interpreter.
- Updated source and builder version metadata for the `2.4.0` GUI build.
- Adjusted routine builder cleanup so PyInstaller `.spec` files are preserved.

### Documentation
- Updated the tested Python builder runtime to Python 3.14.5 on arm64.
- Documented the explicit virtual-environment rebuild command for current app packaging.
- Updated GUI build references for the `2.4.0` DMG.

## [2.3.0] - 2026-06-29
### Added
- Added Prompt #35 metadata profile detection for `chatgpt` and `local_ollama` sessions.
- Added support for completed local-Ollama Prompt #35 metadata that omits `AI-GENERATED TITLE` when required local runtime metadata is present.
- Added focused unit tests for Prompt #35 metadata profile behavior.

### Changed
- ChatGPT-profile transcripts still require `AI-GENERATED TITLE`; only local-Ollama-profile transcripts may omit it.
- CSV and JSON exports now include `metadata_profile`.

### Documentation
- Updated user-facing Verifier documentation for local-Ollama transcript metadata support.
- Updated source and builder version metadata for the `2.3.0` GUI build.

## [2.2.2] - 2026-05-14
### Added
- Added explicit Prompt #35 timestamp convention classifications: `current`, `transitional_pre_unix_timestamp`, `transitional_fractional_iso8601`, `legacy_mixed_offset_iso8601`, `legacy_partial_timestamp`, `legacy_text_only_timestamp`, `missing_timestamp`, and `unrecognized_timestamp`.
- Added timestamp consistency and current-convention fields to reports, HTML/PDF summaries, JSON, and CSV exports.
- Added a Timestamp column to the Overview table so recognized timestamp conventions are visible without opening the full report.

### Changed
- Whole-document status remains binary PASS/FAIL, but recognized former timestamp conventions no longer automatically cause document-level FAIL.
- Missing Prompt #35 identity metadata and entirely missing timestamp metadata remain document-level failure conditions.
- Transitional metadata lacking `UNIX TIMESTAMP` is now classified rather than treated as an automatic failure.

### Documentation
- Updated README and user guide language to distinguish document-level PASS/FAIL from timestamp convention classification.

## [2.2.1] - 2026-05-04
### Changed
- Updated Prompt #35 timestamp diagnostics to parse and require `UNIX TIMESTAMP`, then validate it against the RFC 2822 and UTC ISO 8601 fields at second-level precision.
- Documented the current Time Stamper-compatible timestamp contract for Verifier metadata diagnostics.

## [2.2.0] - 2026-04-26
### Added
- Renamed the active Verifier source entry point to `gc_verifier.py` to match the other Grand Chronology applications.
- Archived the former `gc_verify_v2.py` launcher outside the active Verifier root.
- Added internal normalization for current Superpower ChatGPT Markdown exports:
  - `## Thoughts` blocks are ignored for protocol counting.
  - Consecutive `## ASSISTANT` blocks are merged into one normalized assistant response.
  - Raw transcript files remain unchanged.
- Added raw export counts and normalized protocol counts to reports and exports.
- Added Prompt #35 timestamp diagnostics with statuses including `utc_consistent`, `offset_consistent`, `mixed_offset_iso`, `unparseable`, and `missing`.
### Changed
- PASS/FAIL 35x35 and alternation checks now operate on the normalized protocol sequence while preserving raw export diagnostics.
- Summary and per-response CSV exports now include normalization and timestamp diagnostic fields.
- Renamed the current macOS builder folder to `Grand Chronology Verifier Builder` under the active Verifier root.
- Preserved older builders, prior build logs, and the former `gc_verify_v2.py` launcher in `docs/Old Builds and Builders`.
- Preserved the abandoned Verifier-side GC AI experiment in `docs/GC AI`.
- Hardened the DMG builder so it does not overwrite the already staged background image inside the mounted image, detaches the temporary image on failure, and removes the staging folder after successful DMG conversion.

## [2.1.1] - 2026-02-22
### Added
- Provenance linkage to the newly documented project-history artifacts for cross-application consistency:
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-9-39-Grand_Chronology_Master_Chronology_Report.md`
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-24-36-Grand_Chronology_Evidence_Ledger.csv`
- Documentation note that the Verifier's 35x35 and Prompt #35 checks operationalize standards that were methodologically developed before the Verifier codebase existed.
### Clarification
- No runtime behavior changes in 2.1.1; this release records historical and provenance context only.

## [2.1.0] - 2026-01-06
### Added
- Rules-first Protocol checks per prompt (timeline, location, temporal, causes/effects, evidence, concepts/theories, outline).
- Protocol metrics in Insights plus per-response protocol fields in JSON/CSV exports.
- Protocol tab with per-file summaries (All files selector) to review protocol checks.
### Clarification
- In 2.1.0, quality-assurance checks are labeled Protocol (formerly "QA") to avoid confusion with question answering. Later, QA was clarified to mean question answering, which is why the 2.0.x experiment added an Answering pipeline.
### Changed
- Renamed QA fields/labels to Protocol across UI, exports, and internal data (protocol_* fields).
- Broadened protocol cause detection to handle punctuation/quotes and cause headings with lists.
### Removed
- Citation marker metrics and CSV column (citation counts were never populated).
- Bullet-aware sentence splitting for list items in response proofs.
- Headings total from Insights structure totals and summary line.
- Output folder pre-selection UI; export now always prompts for a destination.
- Support for selecting multiple files with the same basename in one run.
- Unused helpers in the GUI script (outline_lines_sample, parse_paths_input, run_analysis).
### Packaging
- PyInstaller macOS build via build_all.sh produced dist/Grand Chronology Verifier.app and Grand Chronology Verifier 2.1.0.dmg.
- Info.plist stamped CFBundleShortVersionString/CFBundleVersion = 2.1.0 (Finder shows 2.1.0).
- PDF export validated with ReportLab (audit_summary.pdf present alongside JSON/CSV/HTML and per-file exports).
### Validation
- Mac app run generated audit_summary.{json,csv,html,pdf}, per-file __gc_verification.json, per-file __responses_parsed.csv, and run_log.txt in outputs.
- Protocol pass rate 1.0 (19 checks) for all three sample files; no warnings recorded in run_log.txt.

## [2.0.x] - Abandoned (experimental; not released)
These features were implemented and then removed due to packaging/runtime complexity. Kept here for future reference.
### Added
- Always-on semantic alignment using local sentence-transformer embeddings (prompt and topic alignment, summary/outline alignment).
- Semantic scores exported per response (CSV/JSON) and surfaced in Insights and Report summaries.
- Question-answering pipeline (transformers/torch): extractive answers, answer-coverage scoring, reference answers from local sources, and NLI entailment/contradiction scoring.
- RAG-style supporting snippets: passage splitting, top-k retrieval, and support/contradiction scoring per question.
- Q/A index export (`qa_index.json`) with question/answer embeddings for search.
- New GUI tabs: Protocol and Answering, with per-file selectors and formatted summaries.
- Reference harvesting from GC guidelines and other selected files’ assistant responses.
- Answering fields added to responses: `qa_answer`, `qa_answer_score`, `qa_entailment_score`, `qa_coverage_score`, `qa_pass`, `qa_reference_answer`, `qa_reference_score`, `qa_reference_alignment`.
- Answering summaries included coverage pass rate, reference alignment mean, and reference answer rate.
- Model constants and defaults:
  - Embeddings: `all-MiniLM-L6-v2`
  - QA: `deepset/minilm-uncased-squad2`
  - NLI: `cross-encoder/nli-deberta-v3-base`
  - `QA_TOP_K=4`, `QA_REF_CONTEXTS=3`, `QA_COVERAGE_THRESHOLD=0.5`, `QA_MAX_CONTEXT_CHARS=5000`
- Local model bundle support (no runtime downloads) with expected subfolders:
  - `models/all-MiniLM-L6-v2`
  - `models/deepset-minilm-uncased-squad2`
  - `models/cross-encoder-nli-deberta-v3-base`
### Changed
- Renamed quality-assurance checks to Protocol Checks (protocol_* fields, summary keys, and UI labels).
- PyInstaller resource root resolution for bundled model paths.
### Implementation notes
- Added guarded imports and error capture for `sentence_transformers`, `torch`, and `transformers` (graceful disable + warnings when unavailable).
- Added `FileReport.answering` payload and per-file Answering summaries.
- Added guideline discovery (searches for `GC ARCHIVE/GC 2026/GC GUIDELINES.txt`) and reference passage splitting for retrieval.
- Answering used two sources: GC guidelines + assistant responses from other selected files.
- Resource helper and QA/NLI helpers were introduced (function names used in code):
  - `_resource_root`, `_load_qa_pipeline`, `_load_nli_model`, `_qa_answer_from_context`, `_nli_scores`, `_trim_text`
  - `_find_guidelines_path`, `_split_passages`, `_build_reference_passages`, `_retrieve_passages`, `_apply_question_answering`
  - `format_protocol_report`, `format_answering_report`, `_build_protocol_tab`, `_build_answering_tab`
- New Answering and Protocol tab state was stored per file to support the per-file selector dropdowns.
- Semantic alignment used local embeddings when available; otherwise warnings were shown and semantic scores were skipped.
### Exports
- Added QA/Protocol fields to per-response CSV/JSON (coverage, alignment, reference answers, entailment scores).
- Added answering summaries to report output.
- Added `qa_index.json` export for Q/A embedding search.
### Export field details
- Per-response CSV/JSON gained protocol fields: `protocol_missing`, `protocol_checks`, `protocol_score`.
- Per-response CSV/JSON gained answering fields: `qa_answer`, `qa_answer_score`, `qa_entailment_score`, `qa_coverage_score`, `qa_pass`, `qa_reference_answer`, `qa_reference_score`, `qa_reference_alignment`.
### UI labels
- Tabs added: "Protocol" and "Answering".
- Report summary section added: "Question Answering Summary".
### Packaging
- Added ML/NLP deps: sentence-transformers, torch, transformers, tokenizers, safetensors, huggingface-hub, sentencepiece.
- PyInstaller build collected sentence-transformers/torch/transformers and bundled the local models folder.
### Notes
- Removed after causing setup/packaging friction (Tk/venv issues, large deps, offline model bundling).
- The AI/ML/QA/NLP features were later spun into `gc_ai.py` and abandoned due to slow performance, crashes, large model sizes, and overall complexity.
- Initial "QA" requests were interpreted as quality-assurance rule checks; later clarified as question answering, which is why the Answering pipeline was added in this experimental branch.
- The Protocol rename was done specifically to avoid confusion between quality-assurance checks and question-answering features.
### Deferred planning notes (discussion-only)
- Implementation was planned in steps; Step 1 focused on the compact local stack (sentence-transformers + QA/NLI) and the Protocol/Answering UI. Later steps were deferred and not committed to code.
- Preference: no separate modes or flags; features should integrate into the existing GUI without extra toggles.
- Requirement: keep the GUI as a standalone app (packaging constraints were a primary concern).
- Models were intended to live in a dedicated `models/` folder separate from the builder scripts.
- Additional AI/ML/NLP dependencies were acceptable only if they could be bundled for offline, standalone use.
### Build/environment notes (session)
- Homebrew `python@3.14` disables `_tkinter`; Tk-based GUI requires a Tk-enabled interpreter (python.org or pyenv build).
- `pyenv` + Homebrew `tcl-tk` (9.0) successfully produced a Tk-enabled Python (TkVersion 9.0).
- `/usr/bin/python3` reported Tk 8.5 but was not usable on this macOS build (`macOS 26 or later required`).
- Packaging friction: model size + Tk availability were the main blockers for the experimental 2.0.x branch.

## [2.0.0] - 2026-01-02
### Added
- Tkinter GUI app for verifying ChatGPT markdown exports with Overview, Report, Insights, and Exports tabs.
- Validation rules for 35 user prompts and 35 assistant responses, strict alternation, and prompt stem checks for #1-34.
- #35 metadata parsing with custom_title, ai_generated_title, topic_q1, topic_q1_base, and extras (SETTINGS and PERSONALIZATION blocks; keys with & supported).
- Q1 topic inference now accepts extended-topic strings; topic_q1_base trims trailing context for stem matching, and Q1 stem checks allow extra text after the topic.
- Prompt #35 summary request detection now enforced for PASS/FAIL.
- Citation-token stripping/counting to avoid skewing sentence and structure metrics in AI-generated outputs.
- Export artifacts: audit_summary.json, audit_summary.csv, audit_summary.html, audit_summary.pdf (HTML fallback), per-file __gc_verification.json, per-file __responses_parsed.csv, and optional run_log.txt.
- Insights metrics (word/sentence counts, lexical diversity, readability, structure totals, timeline density, outline structure).
- Optional PDF export through ReportLab with automatic HTML fallback when PDF is unavailable.
- CLI (Rich) and TUI (Textual) variants of the verifier core.
### Packaging
- PyInstaller build with Info.plist version stamping (2.0.0) and bundle ID com.johnblattner.grandchronology.verifier.
- DMG builder with background image and Applications shortcut.
- Clean-old-builds and app icon update scripts.
### Documentation
- v2 README and User Guide added.

## [2.0.0] Development milestones
- 2026-01-02: Release build and DMG creation recorded; v2 docs updated.
- 2026-01-02: Build log captured .venv immutable-flag issue and recovery (chflags nouchg + venv rebuild).
- 2026-01-02: GC GUIDELINES snapshot embedded the gc_verify_v2.py source.
- 2025-12-28: First v2 build-all run recorded.
- 2025-12-28: GC GUIDELINES snapshot embedded the gc_verify.py source.
- 2025-12-27: CLI and Textual variants created alongside the v2 core.
- 2025-12-27: Legacy gc_verify.py run captured for baseline comparison before v2 packaging.

## CS50x Final Project submission milestone - 2025-10-02

- The Grand Chronology Verifier was submitted with the Template Generator and Runner as part of John Blattner's Final Project for CS50x, Harvard University's online offering of *CS50: Introduction to Computer Science*.
- The submitted Verifier operationalized the project's 35-by-35 structure, alternation, canonical prompt-stem, Prompt #35 metadata, and response-metric review workflow.
- Grand Chronology was subsequently selected for inclusion in the official [CS50x Gallery of Final Projects](https://cs50.harvard.edu/x/gallery/).

## [1.0.0] - 2025-08-21
### Added
- Console verifier (gc_verify.py) with 35x35 checks, strict alternation, prompt stem validation, and #35 timestamp parsing (text, RFC 2822, ISO 8601, Unix) including offset proofs.
- Detailed response proofs (word/sentence/paragraph counts, bullets, headings) and per-prompt stem checks.
- Batch scanning with JSON/CSV exports and summary tables plus full-proof console output (color PASS/FAIL and per-stem matrix).
- GUI prototypes: PySide6 GUI and Tkinter GUI with batch processing, per-file drilldown, first/last sentence previews, full #34 outline display, and #35 timestamp proof.
### Packaging
- CLI wrapper build and PyInstaller GUI build scripts; initial app bundle build logged.
- macOS icon update tooling and icon asset refresh.

## [1.0.0] Development milestones
- 2025-08-09: Big Bang test run logged with full timestamp proof (text/RFC/ISO/Unix) and offset validation.
- 2025-08-21: Multi-file batch test run logged (24 files) with #35 metadata breakdown and response proof summaries.
- 2025-08-21: CLI-wrapper app bundle built from the console verifier binary.

## [0.9.x] Iteration phase - 2025-08-08 to 2025-08-19
- Initial auditor (gc_audit.py) focused on alternation and prompt-count checks with JSON/CSV summaries; supports headings/metadata modes, ignores fenced code blocks, and skips timestamp validation.
- Multiple refinements (gc_verify_overhauled, gc_verify_refined, gc_verify_refined_v2, gc_verify_refined_v2_1, gc_verify_patched) iterating on prompt stem matching, timestamp handling, and reporting.
- AI/heuristics companion (gc_verify_ai.py) experimenting with transcript analysis, Q1 topic extraction, and extra metrics exported as JSON.

## [0.8.x] App polish - 2025-08-27 to 2025-08-28
- macOS icon updates and refresh attempts recorded; iconset and icns assets updated.
