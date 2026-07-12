# Grand Chronology Autorunner API Changelog

This changelog is compiled from gc_autorunner_api.py and documentation in the GRAND CHRONOLOGY directory.

## [Archived] - 2026-04-16
### Changed
- Retained the API-driven Autorunner under `docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API` as a reference implementation.
- Updated README command paths to match the archived `docs/` location.

## [1.0.0] - 2026-01-21
### Added
- API-driven Autorunner that submits GC prompts 1-34 to the OpenAI API and writes a markdown transcript.
- Output formatting with `## USER` and `## ASSISTANT` blocks and a header containing the topic and model.
- CLI options for model selection, reasoning effort (optional), max output tokens, temperature, delay, start index, and output path.
- Timestamped default output path under `GC AUTORUNNER API/outputs`.
