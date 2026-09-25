# Grand Chronology Draft Runner

## Status

Grand Chronology Draft Runner is a personal, nonofficial Python/Tkinter tool for conducting an intentionally abbreviated Grand Chronology draft sequence. It is not part of the official Grand Chronology application stack and does not alter the canonical 35-prompt protocol.

The owner designates this directory as an active private application within `GC APPS/GC RUNNER/docs`. Its tracked source, README, and changelog may be updated only with explicit owner authorization. The Draft Runner remains outside the official application stack and does not create an exception to the append-only preservation policy for `GC ARCHIVE`.

## Provenance

- Personal tool version: `0.8.0-personal`
- Current derivation and interface-parity revision date: `2026-09-24`
- Current parity source: `Grand Chronology Runner v3.0.0`
- Official source: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`
- Official source SHA-256 at derivation: `2cc93cbc35a7d816d5067fc7b5fe74fac4d8da84bdc539a4dc15d8025e54c912`
- Changelog: [`CHANGELOG.md`](CHANGELOG.md)

The personal script is self-contained and does not import the official Runner at runtime.

## Interface

Version `0.2.0-personal` restores the official Runner's principal interface conventions while retaining the six-prompt personal profile. The session-details pane uses the official radio-button groups, compact identity layout, helper text, conditional custom fields, navigation labels, and completion-banner hierarchy. The prompt navigator contains only the six selected canonical identifiers and displays them in one row.

Version `0.2.1-personal` adds the official Runner's final party popper emoji placement to the draft completion title: `Grand Chronology draft sequence complete 🎉`.

Version `0.3.0-personal` brings the settings interface and Prompt #35 metadata into parity with Grand Chronology Runner v2.7.0. It adds **Suggested Prompts** immediately after **Fast Answers** and replaces the three deprecated memory controls with the consolidated **Enable Memory** toggle. The six-prompt personal profile, fixed draft Notes field, conditional custom-field behavior, and retained text in disabled custom fields are unchanged.

Version `0.4.0-personal` brings current Prompt #35 identity and Advanced-setting behavior into parity with Grand Chronology Runner v2.8.0. It adds a persistent **Conversation ID** field with exact canonical UUID validation and a nonfinal blank-state placeholder, adds default-off **Library Search** between **ChatGPT Voice** and **Connector Search**, displays the personal release version in the window title, and preserves the six-prompt profile unchanged.

Version `0.5.0-personal` brings General-setting and Prompt #35 parity into line with Grand Chronology Runner v2.9.0. It adds **Icon Color** between **Accent Color** and **Language**, provides Blue, Green, Yellow, Pink, Orange, Purple, and Black radio-button choices, defaults to **Black**, and preserves the six-prompt profile unchanged.

Version `0.6.0-personal` brings General-setting and Prompt #35 parity into line with Grand Chronology Runner v2.10.0. It removes **Icon Color** because OpenAI removed that setting from General settings in the ChatGPT web interface. Older personal state containing `icon_color` remains readable; the retired field is ignored and omitted on the next personal-state save. The six-prompt profile and fixed draft Notes field remain unchanged.

Version `0.7.0-personal` matches Runner v2.11.0 by adding **Writing** between **Memory** and **Record mode**, with **Reference my writing style** defaulting to **Off**. Prompt #35 records the selected ON/OFF value. The six-prompt profile and fixed draft Notes field remain unchanged.

Version `0.8.0-personal` matches Runner v3.0.0 by generating the complete timestamp line on every Prompt #35 Copy action. It retains personal state schema 6, the six-prompt profile, fixed draft Notes, and current model options.

Because this tool is launched as an unpackaged Python script, the macOS application menu may display `python`, and native colors may differ from the packaged official application. No application packaging or hard-coded replacement theme is used.

## Selected Draft Profile

The tool presents these canonical prompts in their original relative order:

1. Prompt #1: `What is x?`
2. Prompt #2: `Could you please explain x in depth?`
3. Prompt #14: `Could you please provide a timeline of x?`
4. Prompt #30: `What is the historiography of x?`
5. Prompt #31: `Could you please provide a timeline of the historiography of x?`
6. Prompt #35: Current metadata block with a timestamp generated on Copy

The interface displays and optionally copies the original canonical identifiers `1`, `2`, `14`, `30`, `31`, and `35`. It does not renumber them as 1–6.

## Prompt #35

Prompt #35 retains the current GPT-5.6 identity, settings, personalization, and canonical timestamp format. `CONVERSATION ID` appears immediately after `AI-GENERATED TITLE`. If the field is blank, the generated block uses the clear nonfinal placeholder `(ENTER FULL CHATGPT CONVERSATION UUID HERE)`. A nonempty supplied value must use the exact lowercase, hyphenated 8-4-4-4-12 UUID representation before Prompt #35 can be copied or marked complete; the program preserves the supplied text and never silently rewrites it.

The General settings appear in the exact order `APPEARANCE`, `CONTRAST`, `ACCENT COLOR`, `LANGUAGE`, `HIGHER INTELLIGENCE`, `ENABLE DICTATION`. The settings block also includes `SUGGESTED PROMPTS` immediately after `FAST ANSWERS`, a single `ENABLE MEMORY` line in place of the deprecated saved-memory, browser-memory, and chat-history lines, and the exact Advanced order `WEB SEARCH`, `CANVAS`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`. `LIBRARY SEARCH` defaults to `OFF` and is only a manually selected metadata record. The tool does not access, configure, or operate ChatGPT, a browser, ChatGPT Library, account data, files, or an external service.

The `WRITING` section appears between `MEMORY` and `RECORD MODE`, with the single field `REFERENCE MY WRITING STYLE: OFF` or `ON`. This is a manually selected metadata record only; it does not read or change ChatGPT settings.

Prompt #35 automatically adds one fixed Notes field:

```text
NOTES: This intentional Grand Chronology draft uses canonical Prompts #1, #2, #14, #30, #31, and #35; it is not an official 35-prompt session.
```

The Notes field is not editable. The tool does not add the specialized status and runtime fields used by noncanonical Ollama incomplete-draft finalization.

Use **Copy** (or the copy-current-prompt shortcut outside text fields) to generate the complete terminal timestamp line from one clock reading. All four fields represent the same instant: Eastern human-readable time with abbreviation and offset, RFC 2822 with numeric offset, UTC ISO 8601 ending in `Z` at second precision, and Unix seconds. Eastern daylight saving time is resolved through `America/New_York`. The existing archival marker and closing summary request remain on the terminal line, after the fixed draft Notes field.

The preview retains `(TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED)` and never presents an earlier timestamp as live. Generated timestamps are not persisted. Paste promptly; if delayed before submission, copy again and replace the unsent block. Copies within one second may agree. The timestamp records copying time, not submission time, and depends on the computer clock. Time Stamper is no longer required when using Draft Runner `0.8.0-personal`; directly selecting preview text does not generate a timestamp.

## Launch

Run the unpackaged Tkinter interface directly:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py"
```

This managed Python runtime provides Python 3.14.5 with Tk 9.0.4. Using the explicit path avoids silently launching the program with an older system Python or Tk runtime. No `.app`, DMG, icon, builder, signing, or installation workflow is provided.

## Self-Tests

Run the embedded non-GUI tests:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py" --self-test
```

Run the Tkinter construction smoke test without saving personal state:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py" --ui-smoke-test
```

The embedded tests verify Conversation ID placement, placeholder behavior, exact validation, state persistence, schema-1 memory migration, explicit current-value precedence, nondestructive schema-4 migration with the retired `icon_color` key, default-off migration for older state without Library Search, removal of retired and deprecated keys on the next save, preservation of draft progress and custom values, and exact Prompt #35 General and Advanced-setting order. The graphical-interface smoke test also confirms that the settings use radio-button groups rather than dropdown menus, that all six canonical navigation buttons are present, that **Conversation ID**, **Suggested Prompts**, **Enable Memory**, and **Library Search** are displayed, that **Icon Color** and the deprecated memory controls are absent, and that default conditional fields are disabled.

Writing regression checks cover OFF/ON metadata values and exact placement, schema-5 migration, preservation of unrelated state, and save/load round trips. The interface smoke test also checks the Writing heading, control, and default.

Run the focused timestamp regressions from this directory:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 -m unittest test_gc_draft_runner.py
```

They cover exact formatting, agreement among all four fields, both Eastern daylight saving transitions, date/year rollover, ordinal suffixes, repeated copying, preview/state preservation, unchanged numbered draft prompts, and generation failure before clipboard clearing. The UI smoke test also invokes the real Copy button with a mocked clipboard, without saving state.

The program fails closed if its prompt-profile self-tests fail.

## State

Personal settings and progress are stored atomically in:

```text
~/.grand_chronology_draft_runner_state.json
```

The tool refuses to use the official Runner state file:

```text
~/.grand_chronology_state.json
```

`Reset progress` clears the six progress values while retaining session details. `Hard reset` restores all personal draft Runner fields to their defaults.

If the personal state cannot be saved because of a filesystem error, the interface displays a controlled warning and leaves the official Runner state untouched. The personal and official state files are never shared automatically.

Version `0.8.0-personal` retains personal state schema 6. Existing schema-1 through schema-5 state remains readable. Older states without `reference_my_writing_style` default to `OFF`; the selected value persists across restarts, Reset progress retains it, and Hard reset restores Off. A legacy schema-4 `icon_color` value is ignored without affecting unrelated state and is omitted on the next personal-state save. `conversation_id` defaults to blank and `adv_library_search` defaults to `OFF` when the applicable field is absent; no identifier is inferred, generated, reconstructed, or backfilled. An explicit `enable_memory` value still takes precedence during legacy memory migration. Otherwise, any enabled legacy `memory_saved`, `memory_browser`, or `memory_chat` value migrates to `enable_memory: ON`; if all three values were off or absent, the current setting defaults to `OFF`. The next personal-state save writes only the current schema and omits retired and deprecated keys. Topic, progress, navigation position, custom-field modes, and saved custom text are preserved.

## Archival Classification

Transcripts produced through this profile are intentional drafts. They belong in the appropriate model-generation directory under:

```text
GC SUPPLEMENTARY MATERIALS/GC DRAFTS
```

They are not eligible for an official topic folder, `GC EXTRA CHATS`, or an official Grand Chronology Verifier `PASS`. If a topic later receives an official session, conduct a new complete 35-prompt conversation with a new timestamp and filename.

Once a transcript has been placed under `GC TEXT FILES`, it is an immutable preservation record.

## Scope and Safety

The tool can:

- Generate the six selected prompts.
- Generate Prompt #35 metadata.
- Track personal progress.
- Copy prompt text to the clipboard.
- Save personal interface state.
- Validate a manually supplied Conversation ID syntactically without rewriting it.

It cannot and must not:

- Submit prompts automatically.
- Control ChatGPT.
- Retrieve, infer, generate, alter, normalize, reconstruct, or fabricate a Conversation ID.
- Access ChatGPT Library, a browser, account data, files, or any external service.
- Export conversations.
- Modify archived transcripts.
- Write into `GC TEXT FILES`.
- Update spreadsheets.
- Run the Grand Chronology Verifier.
- Rebuild the SQLite index.
- Modify or replace the official Runner.

## Maintenance

This personal derivative is maintained independently. It does not automatically inherit future changes to the official Runner or Prompt #35 settings schema. If the canonical metadata contract changes, review the official Runner and Grand Chronology guidelines, obtain explicit owner authorization for this active private application, update this personal copy deliberately, and record the new provenance in this README.
