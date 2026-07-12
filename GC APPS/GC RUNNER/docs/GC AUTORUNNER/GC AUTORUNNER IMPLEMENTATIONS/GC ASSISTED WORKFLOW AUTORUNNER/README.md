# Grand Chronology Autorunner

## Historical Status

This implementation is preserved solely for historical reference under
`docs/GC HISTORICAL IMPLEMENTATIONS`. It is not the active `gpt-oss:20b`
Ollama Autorunner, should not be used for official Grand Chronology transcript
generation, and should not be pointed at `GC TEXT FILES`.

Archived assisted-workflow implementation for Grand Chronology sessions.

This directory preserves the previous assisted-copy Autorunner. It prepares
prompts, supports clipboard-based manual ChatGPT use, tracks progress, and
supports archive/verifier review. It is no longer the active `GC AUTORUNNER`
root. The active root now contains the local `gpt-oss:20b` Ollama Autorunner.

This implementation was reorganized around the reliable workflow already proven
by `GC APPS/GC RUNNER/gc_runner.py`: the user operates a normal, trusted Google
Chrome ChatGPT session, while the local tool reduces repetitive Grand
Chronology labor through prompt preparation, clipboard support, progress
tracking, Prompt #35 assistance, and archival readiness.

## Current Status

Phase 8 production hardening and migration review was completed before this
implementation was archived. The preserved assisted-workflow Autorunner passed
the full core, CLI, archive, and GUI import/smoke regression suite and remains
available for auxiliary use.

The persistent Tkinter interface is built on `gc_autorunner_core.py`. It
displays the current prompt, copies the prompt for manual paste into Chrome
ChatGPT, tracks prompt completion, validates Prompt #35 when current, presents
the post-session archival checklist, validates exported Markdown transcript
paths, runs local verifier analysis on explicitly selected transcripts, and
prepares spreadsheet-ready metadata for manual Numbers entry.

`gc_runner.py` remains the manual Grand Chronology Runner baseline. It should
not be deleted or modified as part of this archive. This preserved assisted
workflow uses its own state file at
`~/.grand_chronology_autorunner_state.json`. The legacy `gc_runner.py` state
file at `~/.grand_chronology_state.json` is documented separately and is not
imported automatically. Manual review is preferred because automatic state
migration is unnecessary after archival reclassification.

The reusable core module remains the source of canonical prompt generation,
Prompt #35 metadata construction, UTC timestamp formatting, session-state
metadata, validation helpers, readable JSON state persistence, progress
tracking, and checklist state. The CLI remains available for scripted or
terminal-based assisted use.

- Preserved entry point:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py`
- Persistent interface:
  `python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui`
- Protocol and state core module:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_core.py`
- Archival and verifier helper module:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_archive.py`
- Tkinter interface module:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_gui.py`
- Implementation plan:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/PLANS.md`
- Agent/contributor operating standard:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/AGENTS.md`
- Manual Runner baseline:
  `GC APPS/GC RUNNER/gc_runner.py`
- Archived Playwright implementation:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER/gc_playwright_autorunner.py`
- Archived API implementation:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API/gc_autorunner_api.py`

The Playwright browser-control Autorunner is archived because ChatGPT
human-verification blocked reliable execution before Prompt #1 could be
submitted. It remains available for reference, but it is no longer the active
implementation path.

## Preserved Direction

This preserved implementation is an assisted workflow rather than a direct
browser-control workflow.

Core principles:

1. Use the canonical 35-prompt Grand Chronology protocol.
2. Preserve the ordinary human-operated Chrome ChatGPT session.
3. Avoid direct automation of ChatGPT login, human verification, or browser DOM
   controls.
4. Reduce manual repetition through deterministic local tooling.
5. Preserve compatibility with the existing verifier and archival workflow.

## Archived Assisted Use

To run the preserved assisted workflow directly, use:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui
```

This command is preserved for auxiliary or comparative use. The active
`GC AUTORUNNER` root now contains the local `gpt-oss:20b` Ollama Autorunner,
while `gc_runner.py` remains the manual Runner baseline.

State paths are intentionally separate:

```text
~/.grand_chronology_autorunner_state.json
~/.grand_chronology_state.json
```

Phase 8 did not perform automatic legacy-state import. The old state file can
be left in place for use with `gc_runner.py`.

## Reliable Features

- Topic entry and canonical prompt generation.
- Persistent Tkinter interface for practical assisted use.
- Prompt-by-prompt copy-to-clipboard workflow.
- Progress tracking across all 35 prompts.
- Resume support after interruptions through readable JSON state.
- Prompt #35 metadata, timestamp assistance, and validation warnings.
- Session checklist for export, archival placement, spreadsheet entry, and
  verifier execution.
- Exported Markdown transcript path validation.
- Timestamp-leading filename validation.
- Topic-directory placement guidance under `GC TEXT FILES`.
- Explicit local verifier analysis for selected transcripts.
- Spreadsheet-ready metadata output for manual entry.
- CLI access to the same protocol and state helpers.

## Archived Implementations

Historical implementations are retained under `docs/` for reference:

- `docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`
  - Browser-control implementation using Playwright.
  - Archived after verification and profile-lock failures prevented reliable
    use with ChatGPT.
- `docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`
  - API-driven implementation.
  - Not the active browser-based reliable workflow.

## Current Command

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --status
```

## Phase 6 GUI

Launch the persistent assisted-runner interface:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui
```

The interface includes:

1. Topic, conversation-title, and AI-generated-title fields.
2. Prompt #35 metadata fields for assistant, developer, user, settings,
   personalization, memory, record mode, and advanced settings.
3. Current prompt display with Copy Current, Mark Complete and Advance,
   Previous, and Next controls.
4. Prompt index buttons for prompts 1-35.
5. Progress display and persistent state at
   `~/.grand_chronology_autorunner_state.json`.
6. Prompt #35 validation display when Prompt #35 is current.
7. Post-session checklist with reset controls.
8. Archival and verifier controls for transcript selection, topic-directory
   selection, archive validation, verifier analysis, and spreadsheet metadata
   copying.

The GUI does not automate Chrome or ChatGPT. The intended workflow remains:
copy the current prompt, paste and send it manually in the normal Chrome
ChatGPT session, return to the Autorunner, mark the prompt complete, and
advance.

Run a non-blocking GUI readiness check:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui-smoke-test
```

Tkinter is required for the GUI. On this machine, the active Homebrew
`python3` supports Tkinter after installing the matching package:

```bash
brew install python-tk@3.14
```

If another Python build lacks Tkinter, the GUI command reports that limitation
and the CLI remains available. On macOS, `/usr/bin/python3` may still provide
Tkinter as a fallback:

```bash
/usr/bin/python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui
```

## Phase 7 Archival and Verifier Workflow

The Phase 7 workflow is advisory and explicit. It does not rename, move, or
rewrite transcripts, does not edit spreadsheets, and does not mark verifier
review complete automatically.

Validate an exported Markdown transcript and its filename:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" \
  --transcript-path "/path/to/2026-1-1 4-12-29-Big_Bang.md" \
  --validate-archive
```

Validate placement against a topic directory under `GC TEXT FILES`:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" \
  --transcript-path "/path/to/2026-1-1 4-12-29-Big_Bang.md" \
  --topic-directory "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY" \
  --validate-archive
```

Display spreadsheet-ready metadata for manual entry:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" \
  --transcript-path "/path/to/2026-1-1 4-12-29-Big_Bang.md" \
  --show-spreadsheet-metadata
```

Copy the same metadata as a tab-separated row:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" \
  --transcript-path "/path/to/2026-1-1 4-12-29-Big_Bang.md" \
  --copy-spreadsheet-metadata
```

Run local verifier analysis on an explicitly selected transcript:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" \
  --transcript-path "/path/to/2026-1-1 4-12-29-Big_Bang.md" \
  --run-verifier
```

The verifier integration imports the existing verifier analysis function and
reports pass, warning, failure, or error output in the Autorunner. The separate
verifier GUI remains available with:

```bash
python3 "GC APPS/GC VERIFIER/gc_verify_v2.py"
```

## CLI Examples

Start or update an assisted session and show the current prompt:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" \
  --topic "the Big Bang" \
  --conversation-title "BIG BANG" \
  --ai-generated-title "Big Bang Explained"
```

Copy the current prompt for manual paste into Chrome ChatGPT:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --copy-current
```

After manually sending the prompt in ChatGPT, mark it complete and advance:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --mark-complete
```

Navigate without marking a prompt complete:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --previous
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --next
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --set-index 35
```

Validate Prompt #35 metadata explicitly:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --set-index 35 --validate-prompt35
```

Prompt #35 validation warnings also appear automatically when the current
prompt is Prompt #35. Warnings identify missing or placeholder metadata fields,
such as an unset `AI-GENERATED TITLE`, and timestamp-format problems.

Show the post-session archival checklist:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --show-checklist
```

List checklist item keys:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --list-checklist-items
```

Mark checklist items complete or incomplete:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --check markdown_exported
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --uncheck markdown_exported
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --reset-checklist
```

The checklist is advisory. It displays archival tasks and command hints, but it
does not move files, rename transcripts, edit spreadsheets, run the verifier, or
modify official transcripts.

## Supported Manual Session Loop

1. Start or update the local assisted session:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" \
  --new-session \
  --topic "the Big Bang" \
  --conversation-title "BIG BANG" \
  --ai-generated-title "Big Bang Explained"
```

2. Copy the current prompt:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --copy-current
```

3. Paste and send the prompt manually in the normal Chrome ChatGPT session.

4. Mark the prompt complete and advance:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --mark-complete
```

5. Repeat copy, manual paste/send, and mark-complete through Prompt #34.

6. Move to Prompt #35, review validation output, and copy Prompt #35:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --set-index 35 --validate-prompt35
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --copy-current
```

7. Paste and send Prompt #35 manually in ChatGPT.

8. Track the archival checklist:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --show-checklist
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --check prompt_35_completed
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --check assistant_summary_received
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --check markdown_exported
```

The default state file is:

```text
~/.grand_chronology_autorunner_state.json
```

## Phase 8 Verification

```bash
python3 -m py_compile "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py"
python3 -m py_compile "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_core.py"
python3 -m py_compile "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_archive.py"
python3 -m py_compile "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_gui.py"
python3 -m unittest discover "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER"
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --status
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui-smoke-test
```
