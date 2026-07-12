# Grand Chronology Autorunner Changelog

This changelog is compiled from gc_autorunner.py and documentation in the GRAND CHRONOLOGY directory.

## [2.8.2] - 2026-04-22
### Changed
- Updated archived assisted-workflow documentation and preserved status output
  to describe the active `GC APPS/GC AUTORUNNER` root as the supervised desktop
  automation project for Chrome ChatGPT web sessions or the native ChatGPT
  macOS application, rather than as a ChatGPT.app-only path.
- Updated the archived assisted-workflow CLI regression expectation to match
  the revised archive-status wording.

### Preserved
- This remained an archival consistency correction only; no assisted-workflow
  runtime behavior, protocol logic, state format, clipboard workflow, Prompt
  #35 handling, archive validation, or verifier integration changed.

## [2.8.1] - 2026-04-16
### Changed
- Reclassified this implementation as the archived Assisted Workflow Autorunner.
- Moved the implementation from the active `GC APPS/GC AUTORUNNER` root to
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`.
- Updated status output and documentation to indicate that the active
  `GC AUTORUNNER` root is now reserved for supervised native ChatGPT macOS app
  automation.
- Updated internal project-root path calculations for the preserved archive
  location.

### Preserved
- Assisted prompt generation, clipboard workflow, Prompt #35 validation,
  checklist behavior, archive validation, verifier analysis, and spreadsheet
  metadata helpers remain preserved for auxiliary use.
- The archived Playwright and API implementations remain separate.

## [2.8.0] - 2026-04-16
### Added
- Completed Phase 8 production hardening and migration review.
- Added status output that identified the assisted workflow as the practical
  production recommendation before its later archival reclassification.
- Added explicit status and README documentation for separate active and legacy state paths:
  `~/.grand_chronology_autorunner_state.json` and `~/.grand_chronology_state.json`.
- Added regression coverage for the Phase 8 status contract and migration-policy text.

### Changed
- Updated `gc_autorunner.py --status` and `gc_autorunner_core.py` to report Phase 8 production hardening and migration review.
- Updated README production guidance to recommend `gc_autorunner.py --gui` for
  ordinary assisted sessions at that stage of development.
- Updated `PLANS.md` to mark Phase 8 implemented.

### Reviewed
- Ran regression and smoke checks for prompt generation, Prompt #35 validation, archive validation, verifier analysis, spreadsheet metadata extraction, and GUI import readiness.
- Reviewed state compatibility and chose documentation over automatic legacy-state import.

### Preserved
- `gc_runner.py` remained unchanged as the manual Runner baseline.
- Archived Playwright and API implementations remain inactive and are not deleted.
- The active Autorunner still does not control ChatGPT through Playwright, Selenium, browser debugging, direct DOM automation, or API prompt submission.
- No credentials, cookies, API keys, browser sessions, or tokens are stored.

## [2.7.0] - 2026-04-16
### Added
- Implemented Phase 7 archival and verifier integration in `gc_autorunner_archive.py`.
- Added exported Markdown transcript path validation and timestamp-leading filename validation.
- Added topic-directory placement guidance under `GC TEXT FILES`.
- Added verifier command guidance and explicit local verifier analysis for selected transcripts.
- Added spreadsheet-ready metadata extraction and tab-separated output for manual Numbers entry.
- Added archival controls to the Tkinter GUI for transcript selection, topic-directory selection, archive validation, verifier analysis, and spreadsheet metadata copying.
- Added CLI options `--transcript-path`, `--topic-directory`, `--show-archive-guidance`, `--validate-archive`, `--show-spreadsheet-metadata`, `--copy-spreadsheet-metadata`, and `--run-verifier`.
- Added unit tests for filename validation, transcript metadata extraction, spreadsheet metadata formatting, archival placement guidance, verifier command construction, archive CLI output, and explicit verifier-run behavior.

### Changed
- Updated `gc_autorunner.py --status` and `gc_autorunner_core.py` to report Phase 7 status.
- Extended session state with transcript path and topic-directory fields.
- Updated README and `PLANS.md` for Phase 7.

### Preserved
- The Autorunner does not rename, move, or rewrite official transcripts.
- Spreadsheet metadata output is prepared for manual entry only; spreadsheets are not edited.
- Verifier-result review remains an explicit checklist item and is not marked complete automatically.
- Archived Playwright and API implementations remain inactive.

## [2.6.0] - 2026-04-16
### Added
- Implemented Phase 6 interface replacement with a persistent Tkinter GUI in `gc_autorunner_gui.py`.
- Added `--gui` to launch the persistent assisted-runner interface from `gc_autorunner.py`.
- Added topic, conversation-title, AI-generated-title, Prompt #35 metadata, current-prompt, copy-current, mark-complete-and-advance, previous/next, prompt-grid, progress, Prompt #35 validation, checklist, reset-progress, and reset-checklist controls.
- Added `--gui-smoke-test` for a non-blocking GUI readiness check in environments where Tkinter or display access may be unavailable.
- Added CLI test coverage for Phase 6 status output and the non-blocking GUI smoke-test command.

### Changed
- Updated `gc_autorunner.py --status` and `gc_autorunner_core.py` to report Phase 6 interface replacement status.
- Updated README documentation to identify the GUI as the intended practical
  assisted-runner path before later archival reclassification.
- Updated `PLANS.md` to mark Phase 6 implemented.

### Preserved
- The active workflow remains human-operated Chrome ChatGPT use: copy, paste, send, mark complete, advance.
- The implementation does not reactivate Playwright, Selenium, browser debugging, direct ChatGPT DOM control, or API prompt submission.
- The CLI assisted-runner behavior remains available.

## [2.5.0] - 2026-04-16
### Added
- Completed Phase 5 quality assurance consolidation.
- Added tests for corrupted state-file fallback, malformed timestamp rejection, prompt-sequence length failures, canonical prompt drift detection, base prompt validation, and unknown checklist key handling.
- Added CLI tests for invalid checklist-item error handling and Phase 5 status output.
- Added README documentation for the complete supported manual session loop.

### Changed
- Updated `gc_autorunner.py --status` and `gc_autorunner_core.py` to report Phase 5 quality assurance status.
- Updated README verification language for Phase 5.
- Updated `PLANS.md` to mark Phase 5 implemented and summarize the final QA coverage.

## [2.4.0] - 2026-04-16
### Added
- Implemented Phase 4 completion workflow as a stateful advisory archival checklist.
- Added ordered checklist labels and guidance for Prompt #35 completion, assistant summary receipt, Markdown export, timestamp-leading filename, transcript placement, spreadsheet update, verifier run, and verifier-result review.
- Added `--show-checklist`, `--list-checklist-items`, `--check`, `--uncheck`, and `--reset-checklist` to the assisted CLI.
- Added automatic checklist display after all 35 prompts are marked complete.
- Added core and CLI unit tests for checklist defaults, key normalization, persistence, reset behavior, display behavior, and automatic post-completion display.

### Changed
- Updated `gc_autorunner.py --status` to report Phase 4 completion-workflow availability.
- Updated README examples and verification language for Phase 4.
- Updated `PLANS.md` to mark Phase 4 implemented.

## [2.3.0] - 2026-04-16
### Added
- Implemented Phase 3 Prompt #35 warning support in the assisted CLI.
- Added `--validate-prompt35` to explicitly validate Prompt #35 metadata.
- Added automatic Prompt #35 validation output when the current prompt is Prompt #35.
- Added advisory warning output for missing or placeholder Prompt #35 metadata fields and timestamp-format errors.
- Added CLI-level unit tests for metadata persistence, no-save behavior, Prompt #35 warnings, Prompt #35 pass output, and mark-complete state advancement.

### Changed
- Updated `gc_autorunner.py --status` to report Phase 3 Prompt #35 warning support.
- Updated README examples and verification language for Phase 3.
- Updated `PLANS.md` to mark Phase 3 implemented.

## [2.2.0] - 2026-04-16
### Added
- Implemented Phase 2 assisted CLI runner behavior in the active `gc_autorunner.py` entry point.
- Added command-line metadata input for topic, Prompt #35 title fields, assistant, developer, user, personalization, memory, and advanced settings.
- Added readable JSON state persistence at `~/.grand_chronology_autorunner_state.json`, with `--state-path` override.
- Added current-prompt display, full prompt-list display, previous/next navigation, set-index navigation, progress reset, and mark-complete advancement.
- Added copy-current support for manual paste into a normal Chrome ChatGPT session.
- Added state load/save, prompt navigation, progress-count, current-prompt, and reset helpers to `gc_autorunner_core.py`.
- Added unit tests for state persistence, current-prompt formatting, navigation bounds, mark-complete behavior, and progress reset.

### Changed
- Updated `gc_autorunner.py --status` to report Phase 2 assisted-runner availability.
- Updated README command examples and verification section for Phase 2.
- Updated `PLANS.md` to mark Phase 1 and Phase 2 implemented and clarify remaining Phase 3 Prompt #35 warning work.

## [2.1.0] - 2026-04-16
### Added
- Added `gc_autorunner_core.py` as the Phase 1 reusable protocol foundation for the reliable assisted Autorunner.
- Implemented the canonical Grand Chronology prompts 1-34 and full 35-prompt sequence generation.
- Implemented standalone lowercase `x` topic substitution without altering unrelated words such as `index`.
- Implemented Prompt #35 metadata-block construction with required metadata fields and the required summary request phrase.
- Implemented UTC timestamp formatting with human-readable UTC, RFC 2822, and ISO 8601 formats with zero-padded microseconds.
- Added a session-state dataclass and validation helpers for protocol-critical prompt sequence and Prompt #35 metadata checks.
- Added focused unit tests for canonical prompt generation, topic substitution, Prompt #35 metadata, timestamp formatting, and validation behavior.

### Changed
- Updated the active `gc_autorunner.py` status CLI to import the Phase 1 core module and report protocol-helper availability.
- Updated README status and verification instructions for the Phase 1 protocol foundation.

## [2.0.0] - 2026-04-16
### Changed
- Reorganized `GC APPS/GC AUTORUNNER` around a reliable assisted-runner direction rather than direct ChatGPT browser control.
- Replaced the active top-level `gc_autorunner.py` with a reliable assisted-runner entry point placeholder.
- Archived the Playwright implementation under `docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER/gc_playwright_autorunner.py`.
- Moved Playwright screenshots into `docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`.
- Updated the top-level README to identify `gc_runner.py` as the production
  baseline and the assisted workflow as the then-planned reliable implementation.
- Added `PLANS.md` as the implementation plan for the new reliable assisted Autorunner.
- Added `AGENTS.md` as the local agent and contributor operating standard for the Autorunner.

### Archived
- Playwright browser-control implementation after repeated ChatGPT human-verification and profile-state failures prevented reliable execution.

## [1.1.0] - 2026-04-15
### Added
- Bounded-run support through `--limit` and `--stop-after` for smoke testing before a full 34-prompt session.
- Startup configuration logging for topic, base URL, browser channel, profile directory, headless mode, start index, limit, timeout settings, and auto-continue settings.
- `--max-continues` option to cap automatic continue-button clicks per response.
- Clear missing-dependency message when Playwright is not installed.
- `--manual-profile-setup` mode to open ChatGPT in normal Chrome with the Autorunner profile for manual login or human verification before automation.

### Updated
- Hardened ChatGPT prompt-box detection with additional ChatGPT-specific, role-based, placeholder, textarea, and contenteditable selectors.
- Hardened response-completion detection by checking multiple stop-generation controls and requiring assistant text to stabilize.
- Broadened continue-response handling to support several continue-button labels and selectors.
- Broadened login and human-verification detection.
- Updated README setup instructions, smoke-test workflow, current command paths, and common options.

## [1.0.0] - 2026-01-21
### Added
- Playwright-based Autorunner that opens a new ChatGPT thread and submits GC prompts 1-34 with x substitution.
- Response-completion waiting logic using assistant message counts and the "Stop generating" control.
- Persistent browser profile support (default `~/.gc_playwright_profile`) to reuse ChatGPT login state.
- CLI options for topic, start index, response timeout, post delay, auto-continue, browser channel, and headless mode.
- Autorunner README with install and run instructions plus common option examples.
### Updated
- Autorunner pauses when login or human-verification screens are detected so you can complete them manually.
