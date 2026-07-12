# Grand Chronology Assisted Workflow Autorunner Plans

## Archive Status

This directory preserves the previous assisted-copy Autorunner. It is no
longer the active `GC AUTORUNNER` root. The active root now contains the local
`gpt-oss:20b` Ollama Autorunner.

## Purpose

The Grand Chronology Assisted Workflow Autorunner is a reliable assisted-runner
application for official Grand Chronology sessions. Its purpose is to reduce
the repetitive labor of running the fixed 35-prompt protocol while preserving
the reliability of a normal, human-operated ChatGPT session in Google Chrome.

This preserved assisted-workflow Autorunner does not directly automate
ChatGPT's web interface. Instead, it assists the user by preparing prompts,
copying prompts to the clipboard, tracking progress, generating Prompt #35
metadata support, and guiding the post-session archival workflow.

## Background

The previous Playwright browser-control Autorunner was archived under:

`GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`

It was technically able to launch Chrome, but ChatGPT human-verification and
profile-state behavior prevented reliable execution before Prompt #1 could be
submitted. The API implementation was also moved to:

`GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`

This preserved direction remains an assisted workflow based on the existing,
proven Grand Chronology Runner:

`GC APPS/GC RUNNER/gc_runner.py`

## Design Principle

The assisted-workflow Autorunner automates local, deterministic workflow tasks
while leaving ChatGPT operation under direct human control.

This principle has five practical consequences:

1. It must preserve the canonical 35-prompt protocol.
2. It must not attempt to bypass login, human verification, or browser trust
   systems.
3. It must use the ordinary Chrome session already used for Grand Chronology
   work.
4. It must treat the clipboard and local state as the primary automation
   surfaces.
5. It must produce outputs and progress records compatible with the existing
   verifier and archival workflow.

## Scope

The preserved assisted-workflow Autorunner is responsible for:

1. Topic entry and session setup.
2. Canonical prompt generation for prompts 1-34.
3. Prompt #35 metadata-block generation support.
4. Copy-to-clipboard prompt transfer.
5. Progress tracking across all 35 prompts.
6. Resume support after interruptions.
7. A completion checklist for export, archival placement, spreadsheet entry,
   and verifier execution.
8. Reuse of stable logic from `gc_runner.py` where practical.

The preserved assisted-workflow Autorunner is not responsible for:

1. Logging in to ChatGPT.
2. Solving human-verification challenges.
3. Controlling the ChatGPT DOM.
4. Sending prompts through browser automation.
5. Exporting ChatGPT conversations by controlling the web interface.
6. Replacing the Grand Chronology verifier.

## Relationship to `gc_runner.py`

The existing `gc_runner.py` already contains important canonical behavior:

1. The fixed prompt list.
2. Topic substitution.
3. Runner state.
4. Prompt #35 metadata-block construction.
5. Copy-to-clipboard support.
6. Progress tracking.

The preserved assisted-workflow Autorunner should avoid duplicating this logic unless extraction is
necessary. A preferred implementation path is to factor shared protocol logic
into a small reusable module, then have both `gc_runner.py` and
`gc_autorunner.py` import it.

Candidate shared module:

`GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_core.py`

Possible shared contents:

1. `GC_QUESTIONS_BASE`
2. `RunnerState` or a compatible session-state dataclass
3. `replace_x_with_topic`
4. `build_questions`
5. `build_q35_block`
6. Timestamp formatting helpers
7. Filename slug helpers
8. Session checklist helpers

## Proposed User Experience

The preserved assisted workflow supports a direct, low-friction session flow:

1. User enters topic and metadata.
2. Autorunner displays Prompt #1.
3. User clicks "Copy" or presses a keyboard shortcut.
4. User pastes and sends the prompt in normal Chrome ChatGPT.
5. User returns to Autorunner and marks the prompt complete.
6. Autorunner advances to the next prompt.
7. After Prompt #34, Autorunner prepares Prompt #35 metadata support.
8. User completes Prompt #35 in ChatGPT.
9. Autorunner displays the post-session completion checklist.

The application should make the manual step small and repeatable, not invisible.
The reliable workflow is: copy, paste, send, mark complete, advance.

## Interface Plan

The first implementation should be conservative and can be CLI-based or Tkinter
based. Since `gc_runner.py` is already Tkinter-based, a Tkinter implementation
is the most consistent option if GUI behavior is desired.

Minimum interface elements:

1. Topic field.
2. Conversation title field.
3. AI-generated title field.
4. Metadata fields used by Prompt #35.
5. Current prompt display.
6. Copy button.
7. Mark complete and advance button.
8. Previous and next controls.
9. Prompt index buttons or list.
10. Progress indicator.
11. Completion checklist panel.

Keyboard support should include:

1. Copy current prompt.
2. Mark complete and advance.
3. Move previous.
4. Move next.
5. Save state.

## State Model

The Autorunner should persist state so that interrupted sessions can resume.

Required state fields:

1. Topic.
2. Conversation title.
3. AI-generated title.
4. Assistant metadata.
5. Developer metadata.
6. User metadata.
7. Settings and personalization metadata.
8. Prompt completion flags for prompts 1-35.
9. Current prompt index.
10. Include-numbering preference.
11. Session start timestamp, if available.
12. Session completion checklist state.

Recommended state location:

`~/.grand_chronology_autorunner_state.json`

The state file should be human-readable JSON and should avoid storing sensitive
credentials.

## Prompt #35 Plan

Prompt #35 is the most important metadata-sensitive part of the workflow. The
preserved assisted-workflow Autorunner should assist, but not invent
unverifiable session facts.

The Prompt #35 workflow should:

1. Build the metadata block from user-provided fields.
2. Generate or insert the current UTC timestamp in all required formats.
3. Include the required closing phrase:
   `Could you please provide a summary of this conversation?`
4. Copy the full block to the clipboard.
5. Mark Prompt #35 separately from prompts 1-34.

Timestamp output must include:

1. Human-readable UTC date-time.
2. RFC 2822 timestamp.
3. ISO 8601 timestamp with UTC `Z` and zero-padded microseconds.

## Completion Checklist

After all prompts are marked complete, the Autorunner should display a checklist:

1. Prompt #35 completed in ChatGPT.
2. Conversation summary received.
3. Chat exported as Markdown.
4. Markdown file renamed with timestamp-leading filename.
5. Transcript moved into the correct topic directory under `GC TEXT FILES`.
6. Spreadsheet metadata updated.
7. Verifier run against the exported transcript.
8. Verifier passed or issues documented.

The checklist should be advisory and stateful. It should not silently alter
official transcripts.

## File and Directory Policy

The preserved implementation remains at:

`GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py`

Planning and documentation for this preserved implementation remain in:

`GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`

Historical implementations should remain in:

`GC APPS/GC AUTORUNNER/docs`

The Playwright and API implementations should not be deleted unless explicitly
authorized. They are archival references.

## Implementation Phases

### Phase 1: Foundation - Implemented 2026-04-16

1. Define the active Autorunner architecture.
2. Decide whether to extract shared protocol logic from `gc_runner.py`.
3. Implement reusable canonical prompt and Prompt #35 helpers.
4. Preserve the top-level `--status` behavior.

Implemented as `gc_autorunner_core.py` plus status integration in
`gc_autorunner.py`.

### Phase 2: Assisted Session Runner - Implemented 2026-04-16

1. Implement topic and metadata input.
2. Generate prompts 1-35.
3. Implement copy-to-clipboard.
4. Implement mark-complete and navigation controls.
5. Persist and reload session state.

Implemented as a conservative CLI workflow in `gc_autorunner.py`, backed by
core state helpers in `gc_autorunner_core.py`. The Phase 2 CLI supports:

1. User-provided topic and Prompt #35 metadata fields through command-line
   options.
2. Current-prompt display and full prompt-list generation.
3. Copy-current support for manual paste into a normal Chrome ChatGPT session.
4. Mark-complete, previous, next, set-index, and reset-progress controls.
5. Readable JSON state persistence at
   `~/.grand_chronology_autorunner_state.json`, with `--state-path` override.

Phase 2 deliberately remains local and assisted. It does not automate Chrome,
control the ChatGPT DOM, submit prompts through an API, store credentials, or
modify official transcripts.

### Phase 3: Prompt #35 Review and Warning Support - Implemented 2026-04-16

1. Live UTC timestamp generation is available in `gc_autorunner_core.py`.
2. Prompt #35 preview and copy support are available through the Phase 2 CLI.
3. Prompt #35 metadata validation helpers are available in
   `gc_autorunner_core.py`.
4. Prompt #35 validation warnings are surfaced in the assisted CLI when Prompt
   #35 is current or when `--validate-prompt35` is used.

Implemented warnings identify missing or placeholder metadata fields and
timestamp-format errors. The warnings are advisory: they do not automate
ChatGPT, block copying, submit prompts, or modify official transcripts.

### Phase 4: Completion Workflow - Implemented 2026-04-16

1. Add the post-session checklist.
2. Add links or command hints for verifier use.
3. Add filename guidance.
4. Add optional export-placement notes.

Implemented as a stateful advisory checklist in `gc_autorunner.py`, backed by
ordered checklist helpers in `gc_autorunner_core.py`. The Phase 4 CLI supports:

1. `--show-checklist` to display the post-session archival checklist.
2. `--list-checklist-items` to list accepted checklist keys.
3. `--check ITEM` and `--uncheck ITEM` to update checklist state.
4. `--reset-checklist` to clear checklist state.
5. Automatic checklist display after all 35 prompts are marked complete.

The checklist includes export, filename, transcript-placement, spreadsheet, and
verifier-review guidance. It remains advisory and non-destructive: it does not
move files, rename transcripts, edit spreadsheets, run the verifier, or modify
official archival records.

### Phase 5: Quality Assurance - Implemented 2026-04-16

1. Add unit tests for prompt generation.
2. Add unit tests for Prompt #35 formatting.
3. Add unit tests for timestamp formatting.
4. Add state-load and state-save tests.
5. Confirm compatibility with `gc_verify_v2.py` expectations.

Implemented as QA consolidation across core and CLI tests. The Phase 5 suite
covers:

1. Canonical prompt count, prompt order, and topic substitution.
2. Prompt #35 metadata construction, complete metadata validation, incomplete
   metadata detection, and malformed timestamp rejection.
3. State save/load behavior, corrupted state-file fallback, progress reset, and
   navigation bounds.
4. Checklist defaults, key normalization, persistence, reset behavior, invalid
   checklist error handling, and automatic post-completion display.
5. CLI metadata persistence, no-save behavior, Prompt #35 warning/pass output,
   mark-complete advancement, status reporting, and checklist commands.

Verifier compatibility is addressed at the protocol-contract level: the test
suite asserts the canonical 35-prompt structure, prompt stems, Prompt #35
required metadata, required summary phrase, and timestamp formats expected by
the Grand Chronology verifier. The Autorunner still does not run the verifier or
modify exported transcripts.

### Phase 6: Interface Replacement - Implemented 2026-04-16

Phase 6 made the assisted-workflow Autorunner practically usable as an
alternative to `gc_runner.py` while preserving the human-operated Chrome
workflow.

Implemented as `gc_autorunner_gui.py`, launched from the preserved entry point
with:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui
```

The Tkinter GUI is built on `gc_autorunner_core.py` and implements:

1. Persistent application window or persistent terminal loop.
2. Topic, conversation-title, and AI-generated-title controls.
3. Prompt #35 metadata controls for assistant, developer, user, settings,
   personalization, memory, and advanced fields.
4. Current-prompt display.
5. Copy-current control.
6. Mark-complete-and-advance control.
7. Previous and next navigation.
8. Prompt index or prompt grid covering prompts 1-35.
9. Progress display.
10. Prompt #35 validation display.
11. Post-session checklist panel.
12. Saved-state integration through `gc_autorunner_core.py`.

The Phase 6 GUI preserves the reliable assisted-runner direction. It prepares
and copies prompts, persists progress, validates Prompt #35, and tracks the
post-session checklist. It does not introduce Playwright, Selenium, browser
debugging, direct ChatGPT DOM control, API prompt submission, credential
storage, cookie storage, or automated browser interaction. The required
workflow remains: copy, paste, send, mark complete, advance.

The CLI remains available for terminal-based assisted use, and
`--gui-smoke-test` provides a non-blocking GUI readiness check for environments
where Tkinter or display access may be unavailable.

### Phase 7: Archival and Verifier Integration - Implemented 2026-04-16

Phase 7 strengthens the post-session workflow after Prompt #35 without
silently modifying official archival records.

Implemented as `gc_autorunner_archive.py`, exposed through both the CLI and the
Tkinter GUI. Phase 7 implements:

1. Exported Markdown file selection or path entry.
2. Timestamp-leading filename validation.
3. Topic-directory placement guidance under `GC TEXT FILES`.
4. Verifier command construction for the selected transcript.
5. Optional verifier execution when the user explicitly selects a transcript.
6. Display of verifier pass, warning, or failure output.
7. Spreadsheet-ready metadata output for manual entry.
8. Checklist updates tied to explicit user action or local validation results.

The Phase 7 CLI adds:

1. `--transcript-path`
2. `--topic-directory`
3. `--show-archive-guidance`
4. `--validate-archive`
5. `--show-spreadsheet-metadata`
6. `--copy-spreadsheet-metadata`
7. `--run-verifier`

The Phase 7 GUI adds transcript and topic-directory selectors, archive
validation, explicit verifier analysis, and spreadsheet metadata copying. The
integration imports the existing verifier analysis function for selected
transcripts and displays the result locally.

Phase 7 does not automatically rewrite transcripts, move official files, edit
spreadsheets, or declare a session complete without verifier review. Any future
spreadsheet automation should be treated as a separate explicitly authorized
extension.

### Phase 8: Production Hardening and Migration - Implemented 2026-04-16

Phase 8 determined that this reliable assisted-workflow Autorunner was ready
for ordinary assisted Grand Chronology sessions before it was later preserved
as an auxiliary archived implementation.

Implemented Phase 8 outcomes:

1. Ran the full regression suite for core, CLI, archive, and GUI import/smoke
   behavior.
2. Ran non-destructive smoke checks for status output, GUI import readiness,
   prompt generation, Prompt #35 validation, archive validation, verifier
   analysis, and spreadsheet metadata extraction using a temporary Markdown
   fixture.
3. Updated status output to identify Phase 8 completion and the assisted
   workflow recommendation that applied before archival reclassification.
4. Documented the state compatibility decision:
   `~/.grand_chronology_autorunner_state.json` remains this preserved
   assisted workflow's state path, while `~/.grand_chronology_state.json`
   remains the legacy
   `gc_runner.py` state path.
5. Chose documentation rather than automatic legacy-state import. The two state
   files are similar enough to review manually but should remain separate from
   the manual Runner baseline.
6. Updated README and changelog documentation for production readiness.
7. Confirmed that archived Playwright and API implementations remain inactive.
8. Confirmed that Phase 8 adds no credential, cookie, API-key, browser-session,
   or token storage.

Phase 8 did not delete, modify, or deprecate `gc_runner.py`. The later archive
reclassification superseded the Phase 8 recommendation: `gc_runner.py` remains
the manual Runner baseline, while this assisted workflow is preserved for
auxiliary or comparative use.

## Verification Requirements

Before considering this preserved assisted-workflow Autorunner complete, verify:

1. It generates exactly 35 prompts.
2. Prompts 1-34 match the canonical sequence after topic substitution.
3. Prompt #35 contains required metadata fields.
4. Prompt #35 contains the required summary request phrase.
5. Timestamp formatting matches project requirements.
6. State can be saved, reloaded, and resumed.
7. Clipboard copy functions correctly.
8. No direct ChatGPT browser automation is used.
9. The final interface is at least as usable as `gc_runner.py` for ordinary
   official sessions.
10. The post-session archival workflow supports verifier review without
   silently altering official records.

## Risk Register

### Risk: Logic Divergence from `gc_runner.py`

If the Autorunner duplicates protocol logic, it may drift from the canonical
runner. Mitigation: extract shared helpers or add tests that compare outputs.

### Risk: Incomplete Prompt #35 Metadata

Prompt #35 has strict metadata requirements. Mitigation: validate required
fields before allowing the session to be marked complete.

### Risk: Over-Automation

Adding browser control would reintroduce the failure mode that caused the
Playwright implementation to be archived. Mitigation: keep Chrome operation
human-controlled.

### Risk: State Corruption

Interrupted sessions may leave inconsistent progress state. Mitigation: use
simple JSON state, normalize prompt completion arrays, and provide reset/export
options.

### Risk: Tkinter Environment Issues

The current system Python may not include Tkinter in some environments.
Mitigation: design core logic independently from the GUI and allow a CLI mode
or fallback if needed.

## Definition of Done

The reliable Grand Chronology Autorunner is complete when:

1. It supports a complete assisted 35-prompt session.
2. It preserves normal human-operated ChatGPT usage.
3. It generates and copies all canonical prompts.
4. It generates a compliant Prompt #35 metadata block.
5. It persists and resumes progress.
6. It presents a completion checklist aligned with the Grand Chronology
   archival workflow.
7. Its canonical prompt and metadata output can be tested independently.
8. It provides a persistent GUI or persistent interactive loop suitable for
   replacing `gc_runner.py` in ordinary production use.
9. It supports verifier-oriented post-session review without silently editing
   archival records.
10. Documentation clearly distinguishes the active assisted Autorunner from the
   archived Playwright and API implementations.
