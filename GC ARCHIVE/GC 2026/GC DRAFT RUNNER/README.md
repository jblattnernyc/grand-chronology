# Grand Chronology Draft Runner

## Status

Grand Chronology Draft Runner is a personal, nonofficial Python/Tkinter tool for conducting an intentionally abbreviated Grand Chronology draft sequence. It is not part of the official Grand Chronology application stack and does not alter the canonical 35-prompt protocol.

The tool is stored under `GC ARCHIVE`, which is excluded from the private Grand Chronology Git repository. It therefore requires separate backup coverage.

## Provenance

- Personal tool version: `0.3.0-personal`
- Current derivation and interface-parity revision date: `2026-07-21`
- Current parity source: `Grand Chronology Runner v2.7.0`
- Official source: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`
- Official source SHA-256 at derivation: `f126163cdd3e4956b1f6c948f1da0e54a0cb2532f81e0d1c920ddffafbe48e9f`
- Changelog: [`CHANGELOG.md`](CHANGELOG.md)

The personal script is self-contained and does not import the official Runner at runtime.

## Interface

Version `0.2.0-personal` restores the official Runner's principal interface conventions while retaining the six-prompt personal profile. The session-details pane uses the official radio-button groups, compact identity layout, helper text, conditional custom fields, navigation labels, and completion-banner hierarchy. The prompt navigator contains only the six selected canonical identifiers and displays them in one row.

Version `0.2.1-personal` adds the official Runner's final party popper emoji placement to the draft completion title: `Grand Chronology draft sequence complete 🎉`.

Version `0.3.0-personal` brings the settings interface and Prompt #35 metadata into parity with Grand Chronology Runner v2.7.0. It adds **Suggested Prompts** immediately after **Fast Answers** and replaces the three deprecated memory controls with the consolidated **Enable Memory** toggle. The six-prompt personal profile, fixed draft Notes field, conditional custom-field behavior, and retained text in disabled custom fields are unchanged.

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

Prompt #35 retains the current GPT-5.6 identity, settings, personalization, and timestamp-placeholder structure. Its settings block includes `SUGGESTED PROMPTS` immediately after `FAST ANSWERS` and a single `ENABLE MEMORY` line in place of the deprecated saved-memory, browser-memory, and chat-history lines. It automatically adds one fixed Notes field:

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

The embedded tests verify the schema-1 memory migration, explicit current-value precedence, removal of deprecated keys on the next save, preservation of draft progress and custom values, and Prompt #35 field ordering. The graphical-interface smoke test also confirms that the settings use radio-button groups rather than dropdown menus, that all six canonical navigation buttons are present, that **Suggested Prompts** and **Enable Memory** are displayed, that the deprecated memory controls are absent, and that default conditional fields are disabled.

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

Version `0.3.0-personal` uses personal state schema 2. When it reads older personal state, an explicit `enable_memory` value takes precedence. Otherwise, any enabled legacy `memory_saved`, `memory_browser`, or `memory_chat` value migrates to `enable_memory: ON`; if all three values were off or absent, the new setting defaults to `OFF`. The next personal-state save writes only the current schema and omits the deprecated keys. Topic, progress, navigation position, custom-field modes, and saved custom text are preserved.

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

It cannot and must not:

- Submit prompts automatically.
- Control ChatGPT.
- Export conversations.
- Modify archived transcripts.
- Write into `GC TEXT FILES`.
- Update spreadsheets.
- Run the Grand Chronology Verifier.
- Rebuild the SQLite index.
- Modify or replace the official Runner.

## Maintenance

This personal derivative is maintained independently. It does not automatically inherit future changes to the official Runner or Prompt #35 settings schema. If the canonical metadata contract changes, review the official Runner and Grand Chronology guidelines, update this personal copy deliberately, and record the new provenance in this README.
