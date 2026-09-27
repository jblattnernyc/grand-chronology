# Grand Chronology Draft Runner

## Status

Grand Chronology Draft Runner is a personal, nonofficial Python/Tkinter tool for conducting an intentionally abbreviated Grand Chronology draft sequence. It is not part of the official Grand Chronology application stack and does not alter the canonical 35-prompt protocol.

The owner designates this directory as an active private application within `GC APPS/GC RUNNER/docs`. Its tracked source, README, and changelog may be updated only with explicit owner authorization. The Draft Runner remains outside the official application stack and does not create an exception to the append-only preservation policy for `GC ARCHIVE`.

## Provenance

- Personal tool version: `0.9.0-personal`
- Current derivation and interface-parity revision date: `2026-09-27`
- Current parity source: `Grand Chronology Runner v3.1.0`
- Official source: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`
- Official source SHA-256 at derivation: `06a99452eb8e50409a22db82fc6d6accfd3c0bcf7ac1e4c70e509cf096906482`
- Changelog: [`CHANGELOG.md`](CHANGELOG.md)

The personal script is self-contained and does not import the official Runner at runtime.

On September 27, 2026, John Blattner ran `gc_draft_runner.py` and accepted the `0.9.0-personal` source interface. He confirmed the current settings order and the fixed draft Notes before the timestamp in a copied Prompt #35 example. The example's four timestamp representations agree to the second. Its title and conversation ID remain placeholders, so it is a review example rather than an archival-ready session record. Personal Custom Instructions and profile values from that example are not reproduced here. This source acceptance does not establish a packaging or installation workflow.

## Interface

Version `0.2.0-personal` restores the official Runner's principal interface conventions while retaining the six-prompt personal profile. The session-details pane uses the official radio-button groups, compact identity layout, helper text, conditional custom fields, navigation labels, and completion-banner hierarchy. The prompt navigator contains only the six selected canonical identifiers and displays them in one row.

Version `0.2.1-personal` adds the official Runner's final party popper emoji placement to the draft completion title: `Grand Chronology draft sequence complete 🎉`.

Version `0.3.0-personal` brings the settings interface and Prompt #35 metadata into parity with Grand Chronology Runner v2.7.0. It adds **Suggested Prompts** immediately after **Fast Answers** and replaces the three deprecated memory controls with the consolidated **Enable Memory** toggle. The six-prompt personal profile, fixed draft Notes field, conditional custom-field behavior, and retained text in disabled custom fields are unchanged.

Version `0.4.0-personal` brings current Prompt #35 identity and Advanced-setting behavior into parity with Grand Chronology Runner v2.8.0. It adds a persistent **Conversation ID** field with exact canonical UUID validation and a nonfinal blank-state placeholder, adds default-off **Library Search** between **ChatGPT Voice** and **Connector Search**, displays the personal release version in the window title, and preserves the six-prompt profile unchanged.

Version `0.5.0-personal` brings General-setting and Prompt #35 parity into line with Grand Chronology Runner v2.9.0. It adds **Icon Color** between **Accent Color** and **Language**, provides Blue, Green, Yellow, Pink, Orange, Purple, and Black radio-button choices, defaults to **Black**, and preserves the six-prompt profile unchanged.

Version `0.6.0-personal` brings General-setting and Prompt #35 parity into line with Grand Chronology Runner v2.10.0. It removes **Icon Color** because OpenAI removed that setting from General settings in the ChatGPT web interface. Older personal state containing `icon_color` remains readable; the retired field is ignored and omitted on the next personal-state save. The six-prompt profile and fixed draft Notes field remain unchanged.

Version `0.7.0-personal` matches Runner v2.11.0 by adding **Writing** between **Memory** and **Record mode**, with **Reference my writing style** defaulting to **Off**. Prompt #35 records the selected ON/OFF value. The six-prompt profile and fixed draft Notes field remain unchanged.

Version `0.8.0-personal` matches Runner v3.0.0 by generating the complete timestamp line on every Prompt #35 Copy action. It retains personal state schema 6, the six-prompt profile, fixed draft Notes, and current model options.

Version `0.9.0-personal` aligns the settings radio groups and Prompt #35 metadata with the owner-accepted Runner v3.1.0 form. It retains the six-prompt profile, fixed draft Notes, two-column layout, None/Custom controls, and copy-time timestamp behavior. The separate personal state advances to schema 7 with lossless handling of retired and unfamiliar values.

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

Prompt #35 retains the current identity and canonical timestamp format. `CONVERSATION ID` appears immediately after `AI-GENERATED TITLE`. If the field is blank, the generated block uses the clear nonfinal placeholder `(ENTER FULL CHATGPT CONVERSATION UUID HERE)`. A nonempty supplied value must use the exact lowercase, hyphenated 8-4-4-4-12 UUID representation before Prompt #35 can be copied or marked complete; the program preserves the supplied text and never silently rewrites it.

`MODEL` and `THINKING EFFORT` follow the identity fields, before `SETTINGS`. The current form uses this order:

1. `GENERAL`: `LANGUAGE`, `ENABLE DICTATION`.
2. `PERSONALIZATION` → `CHATGPT MEMORY`: `ENABLE MEMORY`.
3. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
4. `WRITING`: `REFERENCE MY WRITING STYLE`.
5. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `HEADERS AND LISTS`, `EMOJI`.
6. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `SUGGESTED PROMPTS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`.

The fixed draft Notes line follows those settings and precedes the timestamp. Appearance and Pets are omitted from this Prompt #35 form by scope; Higher Intelligence and Canvas are absent from the observed Plus interface. Retired controls and headings are not emitted as `OFF`. All settings are manually selected metadata; the Draft Runner does not read or change ChatGPT settings, use a browser or external service, or access ChatGPT Library or account data.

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

The embedded tests verify all six canonical identifiers and prompt texts, exact revised Prompt #35 field order and Notes placement, Conversation ID handling, synthetic schema-6 migration, retention of retired and unfamiliar values, English (US) migration, and unsupported model/effort refusal. The graphical-interface smoke test verifies radio groups, all six navigation buttons, the current label order, absence of retired controls, conditional text fields, copy-time timestamps, and unselected radios for unsupported saved session values. It never loads or saves personal state.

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

Version `0.9.0-personal` uses personal state schema 7 and reads earlier personal schemas. Existing topic, six-prompt progress, navigation position, custom-field modes, and saved custom text remain. Saved `English (US)` becomes `English`, emitted as `ENGLISH`; unknown language values remain unchanged. Unsupported saved model and thinking-effort values remain exact, show no selected radio, and block copying or marking Prompt #35 until a supported value is chosen. Other prompts and navigation remain available. Retired settings such as Appearance, Pets, Higher Intelligence, and Canvas, as well as unfamiliar keys, are retained in saved state but omitted from the current form and Prompt #35. Legacy memory fields are retained; if `enable_memory` is absent, any legacy memory value of `ON` migrates the current setting to `ON`, while an explicit `enable_memory` value takes precedence. Missing current fields retain their defined presets; the program does not treat those presets as universal product defaults. Invalid state stops startup without replacing the file. Reset progress retains settings; Hard reset intentionally restores personal defaults.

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
