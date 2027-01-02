# Grand Chronology Runner v4.1.0 User Guide

**January 1, 2027 · Runner 4.1.0 accepted.** John Blattner reviewed the source interface, then tested and accepted the installed application at `/Applications/Grand Chronology Runner.app`. Version 4.1.0 supersedes 4.0.0. Review retained [Notes](#optional-session-notes) before copying Prompt #35.

**Previous release · December 19, 2026 · Runner 4.0.0.** John Blattner approved the interface and confirmed operation after installation and verification in `/Applications` on the project Mac.

This guide explains how to use Grand Chronology Runner v4.1.0 to run a 35-prompt ChatGPT session and capture the required metadata for the Grand Chronology archive.

## Overview
Grand Chronology Runner presents the fixed 35-prompt template, tracks progress, and builds metadata block #35 for ChatGPT sessions. Copy generates the complete Prompt #35 timestamp line at the moment of copying.

## Quick Start
1. Launch **Grand Chronology Runner**.
2. In **Session Details**, fill in the topic and metadata.
3. Use **Copy** to paste each prompt into ChatGPT.
4. Click **Mark asked & Next** after each prompt. Before #35, review the retained Notes selection and text.
5. Complete the #35 metadata, then use Copy to generate its timestamp and paste the complete block promptly.

## Session Details (Left Panel)
- **Topic (x)**
  - Enter the single subject used throughout the applicable prompts in the session (for example, `the Big Bang`).

- **Conversation Title [appears in brackets]**
  - The header used in metadata block #35.
  - If blank, the TOPIC is uppercased and used inside `[ ]`.

- **AI-Generated Title (for #35)**
  - The quoted title shown in the **AI-GENERATED TITLE** line.

- **Conversation ID (full ChatGPT UUID)**
  - Enter the exact full lowercase, hyphenated ChatGPT conversation UUID.
  - The Runner preserves the supplied value and never retrieves, infers, generates, normalizes, or fabricates an ID.
  - A blank field produces a clear nonfinal placeholder; a malformed nonempty value is shown as invalid and blocks copying or completing Prompt #35.

- **Assistant / Developer / User**
  - Assistant is fixed to ChatGPT; Developer is fixed to OpenAI. Each has one preselected radio option and no editable identity text field. User remains editable.

- **MODEL / THINKING EFFORT**: radio selections after the shared Developer/User row and before SETTINGS.

GPT-6 became the active routine-workflow generation on October 8, 2026, under the owner-invoked activation authorization, with accepted Runner 3.3.0 and private Draft Runner 0.10.0-personal. John Blattner accepted both source interfaces on October 8, 2026. Runner 3.3.0 was subsequently built, packaged, installed at `/Applications/Grand Chronology Runner.app`, and verified; all 36 tests passed against its installed embedded code using synthetic state. The DMG and installed application passed strict ad-hoc signature verification; the application is not notarized. Draft Runner remains an unpackaged script. John Blattner inspected the installed Runner and updated Draft Runner, confirmed that their interfaces and saved settings appeared correct, and explicitly accepted the completed result for GPT-6 activation on October 8, 2026. The active generation tree is `GC TEXT FILES/GC GPT-6`, containing the eleven previously transitioned workbooks. GPT-5.6 closeout remains accepted and closed; retaining GPT-5.6 Sol as a selectable model does not reopen that cohort. No new-session, exporter, workbook, SQLite, Git, or archival-accession authority follows from this activation.

Historical release record: the owner-authorized Runner `3.2.0` source revision (October 1, 2026) uses the supplied October 1 settings screenshots and the approved design. Source validation is complete, and John Blattner accepted the source interface, including the completed-button color, on October 1, 2026. The source phase is complete. Under separate authorization, the 3.2.0 application and DMG were built and validated across October 1–2, 2026. Runner 3.2.0 was installed from the verified DMG on October 2, 2026; installed version, complete file contents, and strict signature verification passed. The application was not launched during installation. On October 2, 2026, John Blattner confirmed that the installed application displays his saved settings and updated interface correctly, completing owner acceptance. The DMG application also passes strict signature verification. The repository build copy retains the documented macOS metadata-related signature limitation. The previously accepted 3.1.0 application was built on September 26 and installed on September 27, 2026.

The completed revision folder was moved and verified on October 2, 2026, at [GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01>). Its contents are immutable historical evidence; continuing Runner maintenance remains in `GC APPS/GC RUNNER`.

Assistant, Model and Developer remain visible in their existing positions as single-option, preselected radio buttons for `ChatGPT`, `GPT-6.2 Sol` and `OpenAI`. Prompt #35 enforces those identities independently of saved legacy values. The Assistant line retains the fixed model in parentheses, matching the separate `MODEL` line. User remains editable. `MODEL` and `THINKING EFFORT` appear after the identity fields and before `SETTINGS`; they describe composer selections. `GENERAL` records the app UI language followed by Automatic Higher Intelligence. `PERSONALIZATION` contains these groups, in order:

1. `CHATGPT MEMORY`: `ENABLE MEMORY`.
2. `WRITING`: `REFERENCE MY WRITING STYLE`.
3. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `EMOJI`, `VISUAL ANSWERS`, `HEADERS AND LISTS`.
4. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
5. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `PERSONALIZED SUGGESTIONS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `SPACE SEARCH`, `CONNECTOR SEARCH`.

The completed Chat–Work merger experiments used an external handoff and a limited manual timestamp exception. That procedure is closed. The optional Notes control uses Runner’s automatic copy-time timestamp.

Beginning December 19, 2026, the source forms and Prompt #35 use `AUTOMATIC HIGHER INTELLIGENCE` in place of `HIGHER INTELLIGENCE` after LANGUAGE in GENERAL. This renames one of the 21 settings. Preserve historical labels. Record Personalized suggestions after Fast answers. Select On or Off from the observed Web setting. Automatic Higher Intelligence defaults to On and Personalized suggestions defaults to Off. Fresh state and Hard reset use these presets. When loading a working file, a missing, blank, or previously unavailable value takes the preset for that control. An explicit current On or Off is retained. Reopening the same session or resetting progress retains explicit selections. When starting another conversation, check the retained selections against its settings. The current observations use independent keys, `observed_higher_intelligence` and `personalized_suggestions`. The legacy `higher_intelligence` and `suggested_prompts` values remain preserved.

Runner 4.1.0 preserves the accepted interface conventions: radio buttons, uppercase setting labels, the original None/Custom text controls, two-column layout, and existing navigation. Prompt #35 uses uppercase labels and recognized setting values; model names and custom text retain their capitalization. Canvas is omitted from the current form. The former INTELLIGENCE, ABOUT YOU, RECORD MODE, and ADVANCED groupings are retired from this standard form. Appearance and Pets remain supported pages but are excluded by scope; Account settings are also excluded. Memory summary / Manage is an action, not a toggle.

Enable Dictation is on the separate Voice settings page in the October 1 evidence. That page is excluded from the standard Runner form and new Prompt #35 output. The existing `CHATGPT VOICE` toggle under Additional ChatGPT Settings remains included. Codex custom instructions and both reference-photo controls are excluded; `MORE ABOUT YOU` remains supported and is visible in the October 8 evidence. The approved October 8 presets apply only to fresh state, Hard reset, and missing fields; existing supported selections remain unchanged. Screenshot custom instructions and profile text are not imported as defaults.

The saved `assistant_name`, `assistant_model`, `developer_name`, and `enable_dictation` values are retained exactly as inactive compatibility data through loading, unrelated edits, ordinary saves, and Reset progress. They do not control the current identities or produce a dictation metadata line. Hard reset deliberately clears retained data and restores defaults. The revised order and VISUAL ANSWERS field apply prospectively to Runner 3.4.0 and Draft Runner 0.11.0-personal; earlier session records remain unchanged. Draft Runner also adopts the fixed identity controls, inactive dictation preservation, and completed-button color introduced in Runner 3.2.0, while retaining its six-prompt profile and fixed Notes.

Runner 4.1.0 and Draft Runner 0.14.0-personal offer only explicit conversational GPT-6.2 Sol. The first effort row contains Instant and Medium, the second High and Extra High. Fresh state and Hard reset select Extra High with Automatic Higher Intelligence On. Confirm the checked Web model and manual effort independently. Default and Sol Work are outside this selection. Stop on ambiguous or mixed attribution. Neither a picker setting nor an exporter identifier proves which model produced a response.

Language retains the owner-selected subset Auto-detect and English (preset), not the complete ChatGPT language catalog. Base style and tone offers Default, Professional (preset), Friendly, Candid, Quirky, Efficient, and Cynical. Warmth, Enthusiasm, Emoji, and Headers and lists offer More, Default, and Less; their presets are Less, Less, Less, and More, respectively. Visual answers offers Default and Simple (preset). Web search defaults to On. Automatic Higher Intelligence defaults to On and Personalized suggestions defaults to Off. The remaining toggles default to Off. Text inclusion remains None (preset) or Custom with empty initial text. These are the owner's preferred application presets, not universal ChatGPT defaults. Neither application reads or changes ChatGPT settings or accesses an external service.

GPT-6.2 Sol is always selected alongside the fixed ChatGPT and OpenAI controls. Both ASSISTANT and MODEL in Prompt #35 always identify GPT-6.2 Sol. A previous `assistant_model` string remains inactive saved data. It cannot change the radio button, display a model warning or block Copy or Mark asked. This does not establish which model an earlier conversation used. Before finalizing an unfinished session, verify that the actual selection matches the fixed identity. Stop if it differs or cannot be confirmed.

Supported efforts, progress, Custom Instructions and other settings survive reload. A settings-only file with no effort uses Extra High. A started session with no recorded effort opens with no effort selected. Missing or unsupported efforts require a valid choice before final Copy or Mark asked. Reset progress retains settings. Space search uses its own saved key, `adv_space_search`, preset to Off independently of the historical `adv_library_search` value. Visual answers retains the `layout_visuals` key and its saved selection.

Saved `English (US)` and `ENGLISH (US)` migrate to `English`, emitted as `ENGLISH`. Recognized setting spellings normalize to their radio values. Unsupported thinking-effort, base-style, and layout values are retained exactly, with no selected radio; Copy and Mark asked for Prompt #35 show a warning until the owner selects supported values. Other prompts and navigation remain available. The retired Nerdy selection requires a supported replacement before copying or completing Prompt #35. The new saved field is `layout_visuals`; missing values use `SIMPLE`. Unknown language values remain intact and do not become English.

The active Runner provides only the ChatGPT session form. Legacy profile/runtime keys remain inert saved data. Historical Local Ollama metadata rules and preserved transcripts remain unchanged; they do not add a profile selector or local-runtime workflow to the Runner. The dated semantic-contract release remains unchanged. The September 8 semantic contract's General/Advanced ordering is a historical baseline; a separately authorized successor should incorporate this revision.

Custom-instruction fields retain the Runner's None/Custom controls. These are local inclusion controls, not additional ChatGPT toggles. Custom enables the entry or multiline editor and includes its text; None emits NONE while retaining the text in saved state. Do not copy personal screenshot values into new sessions automatically.

- **Include numbering when copying (1-34)**
  - When enabled, prompts 1-34 are copied with their number.
  - This option is off by default.
  - #35 is copied without a leading number.

- **Reset progress**
  - Clears asked status and returns to Question 1.

- **Hard reset**
  - Resets all fields to defaults and clears progress.

## Runner (Right Panel)
- **Progress bar** shows how many prompts are marked asked.
- **Current prompt panel** shows the prompt you should copy next.
- **Copy** copies the current prompt to your clipboard.
- **Mark asked & Next** marks the current prompt and advances.
- **Prev / Next** navigates between prompts.
- **Number grid** lets you jump directly to any prompt.
- **Completion banner** appears when all 35 prompts are marked asked.

## #35 Metadata Block
The ChatGPT block contains the quoted title, immediately following Conversation ID, Assistant, Developer, User, Model, Thinking effort, and the Settings hierarchy listed above. If no ID has been supplied, the block contains:

```text
CONVERSATION ID: (ENTER FULL CHATGPT CONVERSATION UUID HERE)
```

This placeholder is explicitly nonfinal and must be replaced with the exact canonical UUID before final session use. The preview ends with:

```text
(TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED)
```

Beginning with Runner `3.0.0`, each Copy action for Prompt #35 generates the complete terminal timestamp line from one system-clock reading. Eastern Time is derived through `America/New_York`, including automatic daylight saving transitions. The human-readable, RFC 2822, UTC ISO 8601, and Unix fields represent the same instant at second-level precision. The existing archival marker and closing summary request remain on the final line.

Time Stamper is no longer required once you actually use the updated Runner source or application build. Older installed builds retain their previous behavior. The separately maintained private Draft Runner adopts the same copy-time timestamp workflow beginning with `0.8.0-personal`. Use the Runner’s Copy button or its copy-current-prompt shortcut outside text fields, and paste promptly. If delayed before submission, copy again and replace the unsent block. The timestamp records copying time, not submission time. Confirm that the computer clock is correct.

Before submitting Prompt #35, confirm that the pasted terminal line ends with the closing summary request and has no trailing characters. If the pasted block is altered, copy Prompt #35 again, replace the entire unsent block, and check it once more.

The preview retains an explicit copy-time placeholder. Selecting and copying preview text directly does not generate a timestamp. Generated timestamps are never saved as reusable session state or presented as live previews. Copies within the same second may legitimately agree.

## Optional session notes

The table below applies to official Runner. The separately accepted [Draft Runner 0.14.0-personal](<docs/GC DRAFT RUNNER/README.md#draft-notes>) always includes its draft declaration and separates it from populated Custom text with exactly one blank line.

Runner 4.1.0 displays **NOTES** directly below **CONNECTOR SEARCH** and above the numbering checkbox. It has the same two-line, word-wrapped text box and **None / Custom** radio buttons as **MORE ABOUT YOU**. The File menu has no Notes command.

| Selection | Editor | Prompt #35 |
|---|---|---|
| **None** (default) | Disabled, with retained text shown in gray | Omit the entire section |
| **Custom** with blank or whitespace-only text | Editable | Omit the entire section |
| **Custom** with text | Editable | Include one `NOTES:` section before the timestamp |

Enter only the body. Check your wording and paragraph breaks in the preview. For an authorized repeat, the end of the preview could read

```text
CONNECTOR SEARCH: OFF

NOTES: This inquiry intentionally repeats an earlier session to compare reasoning efforts.

(TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED)
```

Choose **None** to omit the note without erasing it. The preceding setting and timestamp then have their ordinary spacing. The four profile fields still emit `NONE` when unused.

**Review retained text before every session.** All five controls keep their text and selections after navigation, Copy, Mark asked, Reset progress, Start new run, a different conversation ID and application restart. A populated Custom note will appear again until you edit it or select None. To erase only the note, choose Custom, delete its contents and select None. Hard reset clears all fields and restores the five None selections.

Notes are submitted to the model and may affect the summary. Avoid duplicate labels, role headings and pasted timestamps. Runner displays no Notes-specific warning. Verify the actual conversation ID and settings as usual. Use Copy again after changes and replace the unsent block. Later corrections belong in a separate record. See the [canonical rule](../../GC_GUIDELINES.md#optional-session-notes-in-prompt-35).

## Keyboard Shortcuts
- **Enter**: Mark asked & Next (only when focus is not in a text field)
- **Left / Right arrows**: Prev / Next
- **Cmd+C / Ctrl+C**: Copy current prompt (only when focus is not in a text field)

## Saving and Resuming
Progress and field values are saved automatically and atomically to:

```text
~/.grand_chronology_state.json
```

If you close and reopen the app, your session resumes from the last prompt.

Ordinary field edits are debounced to avoid unnecessary disk activity. Navigation, progress changes, reset operations, and application close save immediately.

Hard reset replaces the saved state with defaults and synchronizes every visible field, option, text box, and progress indicator.

Runner 4.1.0 reads existing JSON state without changing the file during loading. Existing field keys remain stable: `intelligence_level` now supplies Thinking effort, `warm` supplies Warmth, `enthusiastic` supplies Enthusiasm, and `headers_lists` supplies Headers and Lists. Retired appearance, contrast, accent color, pet, legacy Higher Intelligence, Suggested prompts, and Canvas values remain stored but are not displayed or emitted. Unknown keys, including old memory and icon-color fields, survive subsequent saves. Explicit Enable memory takes precedence; if absent, any ON among the three legacy memory keys yields ON while preserving the original keys. Missing fields use documented Runner presets subject to the model and effort rules above.

Unknown settings and model aliases remain intact. The explicit English migration and recognized enum normalization described above are the only setting-value translations. Malformed JSON, invalid field types or progress, and unrecognized legacy memory values without an explicit current memory setting stop loading before autosave. Reset progress retains settings; Hard reset deliberately clears all state, including retained legacy values. The personal state path remains `~/.grand_chronology_state.json`.

## Suggested Workflow
1. Enter the topic in the single **Topic (x)** field.
2. Enter the exact Conversation ID and confirm Assistant/Developer/User values, Model, Thinking effort, and personalization settings.
3. Copy each question in order.
4. When finished, use Copy on #35 and paste the complete block with its newly generated timestamp.
5. Export and archive the conversation per Grand Chronology guidelines.

## Troubleshooting
- **Copy/Enter does nothing while typing**
  - Click outside a text field and try again. These shortcuts are disabled while typing.

- **Progress looks wrong after editing the topic**
  - Editing the topic updates prompt text but does not reset progress. Use **Reset progress** if you are starting a new run.

- **Custom values show NONE in #35**
  - Ensure the corresponding field is set to **Custom** (not **None**).

- **App opens with old values**
  - The app loads from `~/.grand_chronology_state.json`. Use **Hard reset** to clear it.

## FAQ
**Q: Can the app generate the timestamp automatically?**
A: Yes. Copying #35 generates a fresh timestamp. The preview intentionally retains a placeholder.

**Q: Will changing the topic update already asked prompts?**
A: It updates the displayed text, but asked status remains unchanged.

**Q: Where is the data stored?**
A: `~/.grand_chronology_state.json` in your home directory.

## Completed checklist buttons

Prompts marked asked retain their number and check mark and gain a muted green button face. Unasked buttons retain the native appearance. The same saved progress controls both the check mark and color; Reset progress restores the original appearance. The six-column arrangement, dimensions, spacing, and click-to-navigate behavior are preserved. A style limited to completed checklist buttons supplies the color because the native macOS button face ignores background-color settings. The application theme and ttk.Button widgets remain unchanged.

Shared interface policy (owner-confirmed October 8, 2026): Draft Runner must match official Runner in shared appearance and behavior. Differences are limited to the six-prompt workflow and its identification, the draft-specific final prompt, and required state and operational separation. The October 1 accepted Runner conventions remain the baseline. Radio groups retain their established maximum columns and reflow only when necessary to fit; long custom-instruction captions wrap at narrow widths. Prompt viewers fit the available right pane. The common closing guidance retains its explicit sentence break. The applications remain independently maintained; regression checks compare their shared controls without importing Runner into the Draft application at runtime.
