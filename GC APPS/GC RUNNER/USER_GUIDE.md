# Grand Chronology Runner v3.1.0 User Guide

This guide explains how to use Grand Chronology Runner v3.1.0 to run a 35-prompt ChatGPT session and capture the required metadata for the Grand Chronology archive.

## Overview
Grand Chronology Runner presents the fixed 35-prompt template, tracks progress, and builds metadata block #35 for ChatGPT sessions. Copy generates the complete Prompt #35 timestamp line at the moment of copying.

## Quick Start
1. Launch **Grand Chronology Runner**.
2. In **Session Details**, fill in the topic and metadata.
3. Use **Copy** to paste each prompt into ChatGPT.
4. Click **Mark asked & Next** after each prompt.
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
  - These populate the metadata block for archival reference.

- **MODEL / THINKING EFFORT**: radio selections after the shared Developer/User row and before SETTINGS.

The owner-approved Runner `3.1.0` source revision (September 26, 2026) updates the standard ChatGPT Plus form using the September 25 account-interface evidence and the approved field selections. John Blattner accepted the Runner 3.1.0 source interface on September 26, 2026 after running gc_runner.py and supplying three review screenshots. The Runner 3.1.0 macOS bundle was built and validated on September 26, 2026, and the verified application was installed on September 27, 2026. `MODEL` and `THINKING EFFORT` appear after the identity fields and before `SETTINGS`; they describe composer selections. `GENERAL` contains `LANGUAGE` and `ENABLE DICTATION`. `PERSONALIZATION` contains these groups, in order:

1. `CHATGPT MEMORY`: `ENABLE MEMORY`.
2. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
3. `WRITING`: `REFERENCE MY WRITING STYLE`.
4. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `HEADERS AND LISTS`, `EMOJI`.
5. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `SUGGESTED PROMPTS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`.

Runner 3.1.0 preserves the accepted 3.0.0 interface conventions: radio buttons, uppercase setting labels, the original None/Custom text controls, two-column layout, and existing navigation. Prompt #35 uses uppercase labels and recognized setting values; model names and custom text retain their capitalization. Higher Intelligence and Canvas are absent from the observed Plus settings and are omitted, not recorded as OFF. The former INTELLIGENCE, ABOUT YOU, RECORD MODE, and ADVANCED groupings are retired from this standard form. Appearance and Pets remain supported pages but are excluded by scope; Account settings are also excluded. Memory summary / Manage is an action, not a toggle.

All values are manually recorded. The approved radio choices are Model: GPT-5.5 or GPT-5.6 Sol (preset); Thinking effort: Instant, Medium, or High (preset); Language: Auto-detect or English (preset). Base style and tone offers Default (preset), Professional, Friendly, Candid, Quirky, Efficient, Nerdy, and Cynical. Characteristics offer Default (preset), Less, and More. Supported toggles use Off (preset) or On; text inclusion uses None (preset) or Custom. These are Runner presets, not universal ChatGPT defaults or an exhaustive product catalog. The Runner does not read or change ChatGPT settings or access an external service.

Saved `English (US)` and `ENGLISH (US)` migrate to `English`, emitted as `ENGLISH`. Recognized setting spellings normalize to their radio values. Unsupported model and thinking-effort values are retained exactly, with no selected radio; Copy and Mark asked for Prompt #35 show a warning until the owner selects supported values. Other prompts and navigation remain available. No model alias silently becomes a newer model. Unknown language values remain intact and do not become English.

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

Runner 3.1.0 reads existing JSON state without changing the file during loading. Existing field keys remain stable: `intelligence_level` now supplies Thinking effort, `warm` supplies Warmth, `enthusiastic` supplies Enthusiasm, and `headers_lists` supplies Headers and Lists. Retired appearance, contrast, accent color, pet, Higher Intelligence, and Canvas values remain stored but are not displayed or emitted. Unknown keys, including old memory and icon-color fields, survive subsequent saves. Explicit Enable memory takes precedence; if absent, any ON among the three legacy memory keys yields ON while preserving the original keys. Missing fields use documented Runner presets.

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
