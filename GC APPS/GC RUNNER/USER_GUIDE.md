# Grand Chronology Runner v3.0.0 User Guide

This guide explains how to use Grand Chronology Runner v3.0.0 to run a 35-prompt ChatGPT session and capture the required metadata for the Grand Chronology archive.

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

- **SETTINGS**
  - **General / Appearance**: System, Dark, or Light. It defaults to **System**.
  - **General / Contrast**: System, Medium, or Increased. It defaults to **System**.
  - **General / Accent color**: Default, Blue, Green, Yellow, Pink, Orange, or Purple. It defaults to **Default**.
  - **General / Language**: Auto-detect or English (US). Output in #35 is uppercase (for example, `AUTO-DETECT`, `ENGLISH (US)`).
  - **General / Higher Intelligence**: Off or On. This records ChatGPT's General Settings toggle that allows Instant to use higher reasoning when required. It defaults to **On**.
  - **General / Enable Dictation**: Off or On. This records ChatGPT's General Settings dictation toggle. It defaults to **Off**.
  - **Intelligence / Model**: GPT-5.5 or GPT-5.6 Sol.
  - **Intelligence / Level**: Instant, Medium, or High.
  - Intelligence defaults are **GPT-5.6 Sol** and **High**.

- **PERSONALIZATION**
  - **Base style and tone**: choose one style (Default/Professional/Friendly/Candid/Quirky/Efficient/Nerdy/Cynical).

- **CHARACTERISTICS**
  - **Warm / Enthusiastic / Headers & Lists / Emoji**: each is a single choice (Default/Less/More).
  - **Fast answers**: Off/On.
  - **Suggested prompts**: Off/On.

- **CUSTOM INSTRUCTIONS**
  - **None / Custom** toggle.
  - When **Custom** is selected, a multi-line box is enabled and its content is included in #35.
  - When **None** is selected, the box remains visible but disabled.

- **PET**
  - Choose Default, Codex, Dewey, Fireball, Hoots, Rocky, Seedy, Stacky, BSOD, or Null Signal.
  - Pet defaults to **Default** and appears between Custom Instructions and About You.

- **ABOUT YOU**
  - **Nickname / Occupation**: None/Custom with a single-line entry.
  - **More about you**: None/Custom with a multi-line entry.

- **MEMORY**
  - **Enable memory**: Off/On.
  - Memory Summary is a management interface in ChatGPT rather than a separate setting, so it is not recorded in #35.

- **WRITING**
  - **Reference my writing style**: Off/On, defaulting to **Off**.
  - Appears between Memory and Record mode in the interface and Prompt #35. The selected value is recorded manually; the Runner does not read or change ChatGPT settings.

- **RECORD MODE**
  - **Reference record history** toggle (Off/On).

- **ADVANCED**
  - **Web search / Canvas / ChatGPT voice / Library search / Connector search** toggles (Off/On), emitted in that exact order.
  - **Library search** defaults to **Off**. It records a manually selected session setting only; the Runner does not access ChatGPT, a browser, ChatGPT Library, account data, files, or an external service.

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
The metadata block is generated automatically for ChatGPT. It contains the quoted `AI-GENERATED TITLE`, followed immediately by `CONVERSATION ID`, then the remaining identity fields and SETTINGS hierarchy. It also includes the GENERAL and INTELLIGENCE subsections, Suggested Prompts, Enable Memory, Writing (Reference my writing style), Pet, the exact Advanced-setting order, and any applicable multi-line values such as Custom Instructions and More About You. The current GENERAL order is Appearance, Contrast, Accent Color, Language, Higher Intelligence, and Enable Dictation. The removed ChatGPT Icon Color setting is not recorded. The default Intelligence metadata records `GPT-5.6 Sol` and `HIGH`. If no ID has been supplied, the block contains:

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

When the Runner loads an older state file, any enabled legacy saved-memory, browser-memory, or chat-history setting migrates to **Enable memory: On**. If all legacy memory settings were off or absent, the new setting defaults to **Off**. An explicit current `enable_memory` value takes precedence. Older states containing the retired `icon_color` key load without error and omit that key on the next save. Older states without `adv_library_search` load **Library search: Off**. Older states without `reference_my_writing_style` load **Reference my writing style: Off**. Its selection persists across restarts; Reset progress retains it and Hard reset restores Off.

## Suggested Workflow
1. Enter the topic in the single **Topic (x)** field.
2. Enter the exact Conversation ID and confirm Assistant/Developer/User values, Intelligence settings, and personalization settings.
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
