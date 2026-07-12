# Grand Chronology Autorunner Changelog

This changelog is compiled from gc_autorunner.py and documentation in the GRAND CHRONOLOGY directory.

## [Archived] - 2026-04-16
### Changed
- Archived the Playwright browser-control Autorunner under `docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`.
- Renamed the archived script copy to `gc_playwright_autorunner.py`.
- Retained this implementation for reference after ChatGPT human-verification and profile-state failures blocked reliable execution.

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
