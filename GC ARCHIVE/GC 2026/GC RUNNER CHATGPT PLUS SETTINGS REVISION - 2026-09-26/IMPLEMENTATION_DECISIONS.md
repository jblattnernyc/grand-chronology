# Runner 3.1.0 implementation decisions

## Authority and scope

The owner approved the 3.1.0 design, including English (US) → English migration and unsupported saved model/effort handling, and subsequently authorized implementation under the bounded execution plan. That authorization supersedes the attempted UI redesign and major-version designation. Implementation stopped at the authorized visual-acceptance checkpoint. The owner subsequently accepted the source interface and authorized this documentation-only closeout. Final status: **COMPLETE — OWNER-ACCEPTED SOURCE REVISION**.

Exactly the ten active files listed in changed-files.txt were changed. Active source remains in GC APPS/GC RUNNER. Read-only Git inspection established baseline commit fdba9359244f5d24116e41223c0622fbce818b42 with accepted Runner 3.0.0 source. No Git mutation, build, installation, Draft Runner change, archive accession, or immutable flag operation is authorized or performed.

## Preservation and restoration

Before corrective edits, attempted-4.0.0-preservation captured all ten attempted active files and 15 earlier workspace records. Its inventory records paths, sizes, and SHA-256. Original authorization and screenshot evidence remain byte-identical. The original 4.0.0 changelog entry is preserved there; the active changelog documents the unaccepted attempt in the new 3.1.0 entry and retains accepted release entries unchanged.

The 3.0.0 field/radio/text helpers, right pane, menu, keyboard handling, scrolling, and progress presentation were reused. Model and Thinking Effort now follow Developer/User. The approved headings and setting labels are the only layout-related changes. Removed dropdowns, profile selector, local-runtime fields, and added explanatory UI paragraph. No new persistent warning or help paragraph was added.

## Exact form and output order

Form identity: Topic; Conversation Title; AI-Generated Title; Conversation ID; Assistant; shared Developer/User row; MODEL; THINKING EFFORT.

Prompt #35 identity: bracketed conversation title (topic fallback); AI-GENERATED TITLE; CONVERSATION ID; ASSISTANT; DEVELOPER; USER; MODEL; THINKING EFFORT.

Both use the following settings order:

1. SETTINGS → GENERAL: LANGUAGE; ENABLE DICTATION.
2. PERSONALIZATION → CHATGPT MEMORY: ENABLE MEMORY.
3. CUSTOM INSTRUCTIONS: CHATGPT CUSTOM INSTRUCTIONS; NICKNAME; OCCUPATION; MORE ABOUT YOU.
4. WRITING: REFERENCE MY WRITING STYLE.
5. CHATGPT CHARACTERISTICS: BASE STYLE AND TONE; WARMTH; ENTHUSIASM; HEADERS AND LISTS; EMOJI.
6. ADDITIONAL CHATGPT SETTINGS: FAST ANSWERS; SUGGESTED PROMPTS; REFERENCE RECORD HISTORY; WEB SEARCH; CHATGPT VOICE; LIBRARY SEARCH; CONNECTOR SEARCH.

The form then retains numbering, reset buttons, and original copy guidance. Prompt #35 ends with the unchanged canonical timestamp and closing summary request. Prompts 1–34 are unchanged.

## Choices and presets

Model: GPT-5.5 / GPT-5.6 Sol (preset). Thinking effort: Instant / Medium / High (preset). Language: Auto-detect / English (preset). Base style: Default (preset), Professional, Friendly, Candid, Quirky, Efficient, Nerdy, Cynical. Characteristics: Default (preset), Less, More. Toggles: Off (preset), On. Text inclusion: None (preset), Custom. These are approved Runner selections, not claims of universal product defaults.

## State migration

- Keep the personal state path and stable field keys. Development never reads or writes that personal file; tests and preview substitute temporary synthetic paths before constructing App.
- Translate English (US) and its uppercase form to English; output ENGLISH. Normalize recognized enum spellings to their radio values. Preserve unfamiliar languages and other unsupported strings exactly.
- Retain unsupported model/effort values without a selected radio. Copy and Mark asked for #35 show an ordinary warning dialog until both selections are supported. Other prompts and navigation work. No alias becomes a newer model.
- Preserve retired fields and unknown JSON keys through resaving, including legacy memory keys, icon_color, and a persisted key literally named extra_state. Legacy session_profile and runtime keys are inert data with no UI or output effect.
- Explicit enable_memory wins. Without it, recognized legacy ON values yield ON; all OFF/absent yield OFF. Unrecognized legacy memory values stop loading rather than silently becoming OFF.
- Malformed JSON, wrong known-field types, invalid inclusion modes, or invalid progress stop loading before autosave. Loading itself does not write state.
- Reset progress preserves details and retained data. Hard reset deliberately clears them and restores defaults.

## Version and historical boundaries

Use owner-designated 3.1.0 despite the approved breaking metadata label/order change. APP_VERSION remains the release authority; the specification and active guides match derived bundle identity com.johnblattner.grandchronology.v3_1. No bundle was produced during the source implementation phase; a later, separately authorized bundle build is recorded in BUILD_VALIDATION_REPORT.md.

Verifier passes synthetic old and revised sessions without source changes. The dated September 8 semantic contract remains a historical release with older field ordering. A separately authorized successor is proposed; it was not edited. Historical Local Ollama rules are preserved without adding support to the active Runner.

## September 26 owner visual acceptance evidence

The owner supplied `Screenshot 2026-09-26 at 10.55.25 PM.png`, `Screenshot 2026-09-26 at 10.55.44 PM.png`, and `Screenshot 2026-09-26 at 10.55.52 PM.png` in evidence/. They were inventoried in place with byte counts and SHA-256, without modification. Personal custom-instruction and profile contents are not reproduced in this report.

The screenshots show the restored two-column layout, radio selections, original None/Custom controls, approved field grouping and order, English labeling, matching visible Prompt #35 values, and expected copy-time timestamp placeholder. Fields set to None emit NONE while retaining disabled editor text. No unintended overlap or horizontal clipping is apparent at the captured size. The owner's explicit acceptance establishes visual approval; screenshots alone do not independently establish saved-state migration or clipboard behavior. Earlier synthetic test results remain the technical validation evidence.

Acceptance recording changed documentation and inventories only. No application code, tests, builder specification, screenshot bytes, or preserved attempt records changed. No Git command, application launch, build, installation, Draft Runner operation, personal-state access, or archival accession was performed in this phase. The workspace remains at its existing active path. Build, installation, and accession remain separate decisions.
