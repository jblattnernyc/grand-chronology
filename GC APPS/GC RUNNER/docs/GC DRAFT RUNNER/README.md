# Grand Chronology Draft Runner

**January 1, 2027 · Draft Runner 0.14.0-personal accepted.** John Blattner tested the revised source and accepted its appearance and operation, including the final blank line between the declaration and supplementary text. This private release remains source-only.

**December 19, 2026 · Draft Runner 0.13.0-personal accepted.** John Blattner approved the interface and confirmed operation. Draft Runner remains private and source-only.

## Status

Grand Chronology Draft Runner is a personal, nonofficial Python/Tkinter tool for conducting an intentionally abbreviated Grand Chronology draft sequence. It is not part of the official Grand Chronology application stack and does not alter the canonical 35-prompt protocol.

The owner designates this directory as an active private application within `GC APPS/GC RUNNER/docs`. Its tracked source, README, and changelog may be updated only with explicit owner authorization. The Draft Runner remains outside the official application stack and does not create an exception to the append-only preservation policy for `GC ARCHIVE`.

## Provenance

- Personal tool version: `0.14.0-personal`
- Current derivation and interface-parity revision date: `2027-01-01`
- Current parity source: `Grand Chronology Runner v4.1.0`
- Official source: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`
- Official source SHA-256 at derivation: `89563060b685dd797f07a184998467a6efd47fbfe93d1dc60847a349a751fcd5`
- Changelog: [`CHANGELOG.md`](CHANGELOG.md)

The personal script is self-contained and does not import the official Runner at runtime.

On September 27, 2026, John Blattner ran `gc_draft_runner.py` and accepted the `0.9.0-personal` source interface. He confirmed the current settings order and the fixed draft Notes before the timestamp in a copied Prompt #35 example. The example's four timestamp representations agree to the second. Its title and conversation ID remain placeholders, so it is a review example rather than an archival-ready session record. Personal Custom Instructions and profile values from that example are not reproduced here. This source acceptance does not establish a packaging or installation workflow.

## Current preparation status

GPT-6 became the active routine-workflow generation on October 8, 2026, under the owner-invoked activation authorization, with accepted Runner 3.3.0 and private Draft Runner 0.10.0-personal. John Blattner accepted both source interfaces on October 8, 2026. Runner 3.3.0 was subsequently built, packaged, installed at `/Applications/Grand Chronology Runner.app`, and verified; all 36 tests passed against its installed embedded code using synthetic state. The DMG and installed application passed strict ad-hoc signature verification; the application is not notarized. Draft Runner remains an unpackaged script. John Blattner inspected the installed Runner and updated Draft Runner, confirmed that their interfaces and saved settings appeared correct, and explicitly accepted the completed result for GPT-6 activation on October 8, 2026. The active generation tree is `GC TEXT FILES/GC GPT-6`, containing the eleven previously transitioned workbooks. GPT-5.6 closeout remains accepted and closed; retaining GPT-5.6 Sol as a selectable model does not reopen that cohort. No new-session, exporter, workbook, SQLite, Git, or archival-accession authority follows from this activation.

Runner 4.1.0 and Draft Runner 0.14.0-personal offer only explicit conversational GPT-6.2 Sol. The first effort row contains Instant and Medium, the second High and Extra High. Fresh state and Hard reset select Extra High with Automatic Higher Intelligence On. Confirm the checked Web model and manual effort independently. Default and Sol Work are outside this selection. Stop on ambiguous or mixed attribution. Neither a picker setting nor an exporter identifier proves which model produced a response.

Language retains the owner-selected subset Auto-detect and English (preset), not the complete ChatGPT language catalog. Base style and tone offers Default, Professional (preset), Friendly, Candid, Quirky, Efficient, and Cynical. Warmth, Enthusiasm, Emoji, and Headers and lists offer More, Default, and Less; their presets are Less, Less, Less, and More, respectively. Visual answers offers Default and Simple (preset). Web search defaults to On. Automatic Higher Intelligence defaults to On and Personalized suggestions defaults to Off. The remaining toggles default to Off. Text inclusion remains None (preset) or Custom with empty initial text. These are the owner's preferred application presets, not universal ChatGPT defaults. Neither application reads or changes ChatGPT settings or accesses an external service.

GPT-6.2 Sol is always selected alongside the fixed ChatGPT and OpenAI controls. Both ASSISTANT and MODEL in Prompt #35 always identify GPT-6.2 Sol. A previous `assistant_model` string remains inactive saved data. It cannot change the radio button, display a model warning or block Copy or Mark asked. This does not establish which model an earlier conversation used. Before finalizing an unfinished session, verify that the actual selection matches the fixed identity. Stop if it differs or cannot be confirmed.

Supported efforts, progress, Custom Instructions and other settings survive reload. A settings-only file with no effort uses Extra High. A started session with no recorded effort opens with no effort selected. Missing or unsupported efforts require a valid choice before final Copy or Mark asked. Reset progress retains settings. Space search uses its own saved key, `adv_space_search`, preset to Off independently of the historical `adv_library_search` value. Visual answers retains the `layout_visuals` key and its saved selection.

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

`GENERAL` records Language followed by Automatic Higher Intelligence. Under `PERSONALIZATION`:

1. `CHATGPT MEMORY`: `ENABLE MEMORY`.
2. `WRITING`: `REFERENCE MY WRITING STYLE`.
3. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `EMOJI`, `VISUAL ANSWERS`, `HEADERS AND LISTS`.
4. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
5. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `PERSONALIZED SUGGESTIONS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `SPACE SEARCH`, `CONNECTOR SEARCH`.

The manual timestamp exception ended with the Chat–Work merger experiments. Copy generates the timestamp automatically.

Beginning December 19, 2026, the source forms and Prompt #35 use `AUTOMATIC HIGHER INTELLIGENCE` in place of `HIGHER INTELLIGENCE` after LANGUAGE in GENERAL. This renames one of the 21 settings. Preserve historical labels. Record Personalized suggestions after Fast answers. Select On or Off from the observed Web setting. Automatic Higher Intelligence defaults to On and Personalized suggestions defaults to Off. Fresh state and Hard reset use these presets. When loading a working file, a missing, blank, or previously unavailable value takes the preset for that control. An explicit current On or Off is retained. Reopening the same session or resetting progress retains explicit selections. When starting another conversation, check the retained selections against its settings. The current observations use independent keys, `observed_higher_intelligence` and `personalized_suggestions`. The legacy `higher_intelligence` and `suggested_prompts` values remain preserved.

The draft Notes field follows those settings and precedes the timestamp. Appearance and Pets are omitted from this Prompt #35 form by scope; Canvas is absent from the observed Plus interface. Retired controls and headings are not emitted as `OFF`. All settings are manually selected metadata; the Draft Runner does not read or change ChatGPT settings, use a browser or external service, or access ChatGPT Library or account data.

### Draft notes

The permanent **NOTES** editor follows **CONNECTOR SEARCH** and precedes the numbering option. Prompt #35 always includes this declaration, even after Hard reset.

```text
NOTES: This intentional Grand Chronology draft uses canonical Prompts #1, #2, #14, #30, #31, and #35; it is not an official 35-prompt session.
```

Select **Custom** and enter only the supplementary text. Draft Runner inserts exactly one blank line between the declaration and the supplementary text under the same heading. Leave the spacing to the application. The application trims outer whitespace and preserves internal paragraph breaks. **None** retains the text in gray and excludes it from the prompt. Empty or whitespace-only Custom text also leaves the original declaration and spacing intact.

All five None/Custom controls retain their mode and text through completion, Reset progress, Start new run, conversation ID changes and restart. Hard reset clears all five and selects None. Review retained text before copying. Avoid repeated headings, private reminders and timestamp fragments. No separate confirmation or Notes validation occurs.

The declaration cannot be edited. The tool does not add the specialized status and runtime fields used by noncanonical Ollama incomplete-draft finalization.

Use **Copy** (or the copy-current-prompt shortcut outside text fields) to generate the complete terminal timestamp line from one clock reading. All four fields represent the same instant: Eastern human-readable time with abbreviation and offset, RFC 2822 with numeric offset, UTC ISO 8601 ending in `Z` at second precision, and Unix seconds. Eastern daylight saving time is resolved through `America/New_York`. The existing archival marker and closing summary request remain on the terminal line, after the complete draft Notes field.

The preview retains `(TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED)` and never presents an earlier timestamp as live. Generated timestamps are not persisted. Paste promptly; if delayed before submission, copy again and replace the unsent block. Copies within one second may agree. The timestamp records copying time, not submission time, and depends on the computer clock. Time Stamper is no longer required when using Draft Runner `0.8.0-personal`; directly selecting preview text does not generate a timestamp.

Assistant and Developer use fixed, single-option ChatGPT/OpenAI radio buttons. Saved `assistant_name`, `developer_name`, and `enable_dictation` remain exact inactive data through loading, edits, saves, and Reset progress. They do not affect current identities or emit dictation metadata. The new `layout_visuals` field defaults to `SIMPLE` only when missing or deliberately reset. GPT-5.5 and Nerdy remain preserved unsupported selections requiring explicit replacement for Prompt #35. Completed buttons retain their canonical numbers and gain the Runner 3.2.0 muted green face.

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

The embedded tests verify all six canonical identifiers and prompt texts, exact revised Prompt #35 field order and Notes placement, Conversation ID handling, synthetic schema-6 migration, retention of retired and unfamiliar values, English (US) migration, and fixed model output and unsupported effort refusal. The graphical-interface smoke test verifies radio groups, all six navigation buttons, the current label order, absence of retired controls, conditional text fields, copy-time timestamps, and a selected Sol radio with unsupported saved efforts left unselected. It never loads or saves personal state.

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

Version `0.14.0-personal` uses personal state schema 11 and reads earlier personal schemas. Missing `notes_mode` and `notes_text` default to `NONE` and empty text. Existing topic, six-prompt progress, navigation position, custom-field modes, and saved custom text remain. Saved `English (US)` becomes `English`, emitted as `ENGLISH`; unknown language values remain unchanged. Unsupported saved thinking-effort, base-style, and layout values remain exact, show no selected radio, and block copying or marking Prompt #35 until a supported value is chosen. Other prompts and navigation remain available. Retired settings such as Appearance, Pets, legacy Higher Intelligence, Suggested prompts, and Canvas, as well as unfamiliar keys, are retained in saved state but omitted from the current form and Prompt #35. Legacy memory fields are retained; if `enable_memory` is absent, any legacy memory value of `ON` migrates the current setting to `ON`, while an explicit `enable_memory` value takes precedence. Except for the model and effort rules above, missing current fields retain their defined presets; the program does not treat those presets as universal product defaults. Invalid state stops startup without replacing the file. Reset progress retains settings; Hard reset intentionally restores personal defaults.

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

Shared interface policy (owner-confirmed October 8, 2026): Draft Runner must match official Runner in shared appearance and behavior. Differences are limited to the six-prompt workflow and its identification, the draft-specific final prompt, and required state and operational separation. The October 1 accepted Runner conventions remain the baseline. Radio groups retain their established maximum columns and reflow only when necessary to fit; long custom-instruction captions wrap at narrow widths. Prompt viewers fit the available right pane. The common closing guidance retains its explicit sentence break. The applications remain independently maintained; regression checks compare their shared controls without importing Runner into the Draft application at runtime.
