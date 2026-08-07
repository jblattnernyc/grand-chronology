# Grand Chronology Draft Runner

## Status

Grand Chronology Draft Runner is a personal, nonofficial Python/Tkinter tool for conducting an intentionally abbreviated Grand Chronology draft sequence. It is not part of the official Grand Chronology application stack and does not alter the canonical 35-prompt protocol.

The owner designates this directory as an active private-program exception within `GC ARCHIVE`. Its tracked source, README, and changelog may be updated only with explicit owner authorization. The exception does not extend to any other archived record and does not permit deletion, renaming, or movement of the Draft Runner files. Git tracks the source content, while an independent metadata-preserving backup remains required for filesystem metadata that Git does not preserve.

## Provenance

- Personal tool version: `0.5.0-personal`
- Current derivation and interface-parity revision date: `2026-08-07`
- Current parity source: `Grand Chronology Runner v2.9.0`
- Official source: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`
- Official source SHA-256 at derivation: `308e3b86df41563a508fdb2510e8ff6310546e64ca180a0088dde2f91e334b21`
- Changelog: [`CHANGELOG.md`](CHANGELOG.md)

The personal script is self-contained and does not import the official Runner at runtime.

## Interface

Version `0.2.0-personal` restores the official Runner's principal interface conventions while retaining the six-prompt personal profile. The session-details pane uses the official radio-button groups, compact identity layout, helper text, conditional custom fields, navigation labels, and completion-banner hierarchy. The prompt navigator contains only the six selected canonical identifiers and displays them in one row.

Version `0.2.1-personal` adds the official Runner's final party popper emoji placement to the draft completion title: `Grand Chronology draft sequence complete 🎉`.

Version `0.3.0-personal` brings the settings interface and Prompt #35 metadata into parity with Grand Chronology Runner v2.7.0. It adds **Suggested Prompts** immediately after **Fast Answers** and replaces the three deprecated memory controls with the consolidated **Enable Memory** toggle. The six-prompt personal profile, fixed draft Notes field, conditional custom-field behavior, and retained text in disabled custom fields are unchanged.

Version `0.4.0-personal` brings current Prompt #35 identity and Advanced-setting behavior into parity with Grand Chronology Runner v2.8.0. It adds a persistent **Conversation ID** field with exact canonical UUID validation and a nonfinal blank-state placeholder, adds default-off **Library Search** between **ChatGPT Voice** and **Connector Search**, displays the personal release version in the window title, and preserves the six-prompt profile unchanged.

Version `0.5.0-personal` brings General-setting and Prompt #35 parity into line with Grand Chronology Runner v2.9.0. It adds **Icon Color** between **Accent Color** and **Language**, provides Blue, Green, Yellow, Pink, Orange, Purple, and Black radio-button choices, defaults to **Black**, and preserves the six-prompt profile unchanged.

Because this tool is launched as an unpackaged Python script, the macOS application menu may display `python`, and native colors may differ from the packaged official application. No application packaging or hard-coded replacement theme is used.

## Selected Draft Profile

The tool presents these canonical prompts in their original relative order:

1. Prompt #1: `What is x?`
2. Prompt #2: `Could you please explain x in depth?`
3. Prompt #14: `Could you please provide a timeline of x?`
4. Prompt #30: `What is the historiography of x?`
5. Prompt #31: `Could you please provide a timeline of the historiography of x?`
6. Prompt #35: Current metadata block and timestamp placeholder

The interface displays and optionally copies the original canonical identifiers `1`, `2`, `14`, `30`, `31`, and `35`. It does not renumber them as 1–6.

## Prompt #35

Prompt #35 retains the current GPT-5.6 identity, settings, personalization, and timestamp-placeholder structure. `CONVERSATION ID` appears immediately after `AI-GENERATED TITLE`. If the field is blank, the generated block uses the clear nonfinal placeholder `(ENTER FULL CHATGPT CONVERSATION UUID HERE)`. A nonempty supplied value must use the exact lowercase, hyphenated 8-4-4-4-12 UUID representation before Prompt #35 can be copied or marked complete; the program preserves the supplied text and never silently rewrites it.

The settings block includes `ICON COLOR` between `ACCENT COLOR` and `LANGUAGE`, `SUGGESTED PROMPTS` immediately after `FAST ANSWERS`, a single `ENABLE MEMORY` line in place of the deprecated saved-memory, browser-memory, and chat-history lines, and the exact Advanced order `WEB SEARCH`, `CANVAS`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`. `ICON COLOR` defaults to `BLACK`. `LIBRARY SEARCH` defaults to `OFF` and is only a manually selected metadata record. The tool does not access, configure, or operate ChatGPT, a browser, ChatGPT Library, account data, files, or an external service.

Prompt #35 automatically adds one fixed Notes field:

```text
NOTES: This intentional Grand Chronology draft uses canonical Prompts #1, #2, #14, #30, #31, and #35; it is not an official 35-prompt session.
```

The Notes field is not editable. The tool does not add the specialized status and runtime fields used by noncanonical Ollama incomplete-draft finalization.

Replace `(ENTER TIMESTAMP HERE)` manually with the current Grand Chronology Time Stamper line before submitting Prompt #35.

## Launch

Run the unpackaged Tkinter interface directly:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC DRAFT RUNNER/gc_draft_runner.py"
```

This managed Python runtime provides Python 3.14.5 with Tk 9.0.4. Using the explicit path avoids silently launching the program with an older system Python or Tk runtime. No `.app`, DMG, icon, builder, signing, or installation workflow is provided.

## Self-Tests

Run the embedded non-GUI tests:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC DRAFT RUNNER/gc_draft_runner.py" --self-test
```

Run the Tkinter construction smoke test without saving personal state:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC DRAFT RUNNER/gc_draft_runner.py" --ui-smoke-test
```

The embedded tests verify Conversation ID placement, placeholder behavior, exact validation, state persistence, schema-1 memory migration, explicit current-value precedence, Black migration for older state without Icon Color, default-off migration for older state without Library Search, invalid Icon Color fallback, removal of deprecated keys on the next save, preservation of draft progress and custom values, and exact Prompt #35 General and Advanced-setting order. The graphical-interface smoke test also confirms that the settings use radio-button groups rather than dropdown menus, that all six canonical navigation buttons are present, that **Conversation ID**, **Icon Color**, **Suggested Prompts**, **Enable Memory**, and **Library Search** are displayed, that the deprecated memory controls are absent, and that default conditional fields are disabled.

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

Version `0.5.0-personal` uses personal state schema 4. Existing schema-1, schema-2, and schema-3 state remains readable. `conversation_id` defaults to blank, `icon_color` defaults to `BLACK`, and `adv_library_search` defaults to `OFF` when the applicable field is absent; no identifier is inferred, generated, reconstructed, or backfilled. Unsupported Icon Color values also fall back to `BLACK`. An explicit `enable_memory` value still takes precedence during legacy memory migration. Otherwise, any enabled legacy `memory_saved`, `memory_browser`, or `memory_chat` value migrates to `enable_memory: ON`; if all three values were off or absent, the current setting defaults to `OFF`. The next personal-state save writes only the current schema and omits deprecated keys. Topic, progress, navigation position, custom-field modes, and saved custom text are preserved.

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

This personal derivative is maintained independently. It does not automatically inherit future changes to the official Runner or Prompt #35 settings schema. If the canonical metadata contract changes, review the official Runner and Grand Chronology guidelines, obtain explicit owner authorization for this active private-program exception, update this personal copy deliberately, and record the new provenance in this README.
