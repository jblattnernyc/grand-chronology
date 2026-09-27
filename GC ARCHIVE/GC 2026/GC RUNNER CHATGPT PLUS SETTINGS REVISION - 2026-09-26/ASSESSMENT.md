# Runner ChatGPT Plus settings assessment

Date: September 26, 2026. Owner: John Blattner.

## Corrective disposition

Status: COMPLETE — OWNER-ACCEPTED SOURCE REVISION. The attempted 4.0.0 implementation was not accepted. Its ten active files and 15 earlier workspace records were preserved and byte-verified in attempted-4.0.0-preservation before corrective editing. The owner subsequently approved the targeted 3.1.0 design and authorized its bounded implementation. The prior evidence observations below describe the original assessment; this corrective phase did not access ChatGPT or repeat browser verification.

## Authority and evidence

The authorization prompt in this workspace expressly permits the breaking schema revision, evidence movement, active Runner changes, tests, and synchronized documentation. GC_GUIDELINES.md, root AGENTS.md, Runner AGENTS.md, the repository skill, active source/tests/guides, and the Verifier's local instructions and relevant parser were reviewed. The active source baseline was Runner 3.0.0 on the existing main checkout. The unrelated GPT-5.6 closeout workspace was present before this work and was not changed.

The authorization and nine supplied evidence files were moved from the repository root following exact and case-insensitive collision checks. Names, sizes, and SHA-256 values are recorded in evidence-inventory.json. Every destination was checked against its pre-move bytes and each source path was confirmed absent. All six PDFs have one page and were rendered and visually inspected; all three PNGs were inspected. Personal instruction and account values are not transcribed here or used as test data.

The September 25 General screenshot establishes Language and Enable Dictation. The complete Personalization screenshot establishes the group/field sequence below. The custom-instructions screenshot establishes the editor title, Nickname, and Occupation; More about you is below its captured content and is supported by the owner's explicit scope and the existing Runner field. Composer screenshots establish Thinking effort, the displayed High selection, and model choices GPT-5.6 Sol and GPT-5.5. The GPT-5.5 departure notice is historical interface evidence, not a rule to change a saved model automatically.

Appearance and Pets screenshots establish separate settings pages. Their omission is a scope decision. Account evidence is excluded from standard metadata; private account details are not reproduced.

## Current-to-revised mapping

| Runner 3.0.0 field or group | Runner 3.1.0 placement and label | Treatment |
|---|---|---|
| Bracketed topic; title; Conversation ID; Assistant; Developer; User | Same identity sequence | Retained; ChatGPT ID remains immediately after quoted title |
| INTELLIGENCE / MODEL | MODEL after identity and before SETTINGS | Relocated composer selection; no alias upgrades or fallback coercion |
| INTELLIGENCE / LEVEL (`intelligence_level`) | THINKING EFFORT beside MODEL | Renamed and relocated; saved key retained; recognized spelling normalized; unsupported value retained exactly |
| GENERAL / APPEARANCE, CONTRAST, ACCENT COLOR | Not emitted | Appearance page is outside standard-form scope; old values remain saved |
| GENERAL / LANGUAGE | GENERAL / LANGUAGE | Retained; preset English; English (US) explicitly migrates to English |
| GENERAL / HIGHER INTELLIGENCE | Not emitted | Absent from observed Plus settings; old value remains saved |
| GENERAL / ENABLE DICTATION | GENERAL / ENABLE DICTATION | Retained, after Language |
| MEMORY / ENABLE MEMORY | PERSONALIZATION / CHATGPT MEMORY / ENABLE MEMORY | Relocated to first Personalization group |
| Memory summary / Manage | No metadata field | Management action, not on/off state |
| CUSTOM INSTRUCTIONS text | CUSTOM INSTRUCTIONS / CHATGPT CUSTOM INSTRUCTIONS | Group and explicit text label |
| ABOUT YOU / NICKNAME, OCCUPATION, MORE ABOUT YOU | CUSTOM INSTRUCTIONS / same three fields | Relocated immediately after instruction text |
| PET | Not emitted | Pets page is outside standard-form scope; old value remains saved |
| WRITING / REFERENCE MY WRITING STYLE | Third Personalization group, same field | Retained after Custom instructions |
| PERSONALIZATION / BASE STYLE AND TONE | CHATGPT CHARACTERISTICS / BASE STYLE AND TONE | Relocated |
| CHARACTERISTICS / WARM | CHATGPT CHARACTERISTICS / WARMTH | Renamed; `warm` key retained |
| CHARACTERISTICS / ENTHUSIASTIC | CHATGPT CHARACTERISTICS / ENTHUSIASM | Renamed; `enthusiastic` key retained |
| CHARACTERISTICS / HEADERS & LISTS | CHATGPT CHARACTERISTICS / HEADERS AND LISTS | Renamed; `headers_lists` key retained |
| CHARACTERISTICS / EMOJI | CHATGPT CHARACTERISTICS / EMOJI | Retained |
| CHARACTERISTICS / FAST ANSWERS, SUGGESTED PROMPTS | ADDITIONAL CHATGPT SETTINGS / first two fields | Relocated |
| RECORD MODE / REFERENCE RECORD HISTORY | ADDITIONAL CHATGPT SETTINGS / third field | Relocated; RECORD MODE retired |
| ADVANCED / WEB SEARCH, CHATGPT VOICE, LIBRARY SEARCH, CONNECTOR SEARCH | ADDITIONAL CHATGPT SETTINGS / final four fields, in that order | Retained and relocated; ADVANCED retired |
| ADVANCED / CANVAS | Not emitted | Absent from observed Plus settings; old value remains saved |
| Account fields | No standard metadata | Excluded |
| Attempted Local Ollama controls | No active Runner controls or output branch | Existing profile/runtime keys retained as inert data; historical metadata contract left unchanged |
| Terminal timestamp and summary request | Same canonical final line | Unchanged; one clock reading per copy |

The UI preserves the accepted 3.0.0 uppercase setting-label convention and original radio and None/Custom widgets. Prompt #35 uses uppercase labels and recognized enumerated values; model names and custom text retain their capitalization.

## Terminology verification and limits

Chrome was initially closed. Opening it restored the existing General settings page. A live screenshot showed the same Language and Enable Dictation labels, with a light appearance rather than the supplied dark capture. Appearance is outside this revision; no material General-schema difference was observed. The accessibility tree exposed browser chrome but no webpage controls. Attempting to expand Language returned `noWindowsAvailable`; rebinding and raising the window did not expose the controls. No account setting was changed and no message was submitted. Live Personalization and composer menus were not independently reverified.

The supplied screenshots show selected values rather than expanded language, style, or characteristic menus. Only High is named in the effort capture. Instant/Medium, the other existing style choices, Default/Less/More, and Auto-detect remain documented Runner conveniences inherited from the prior release, not a verified exhaustive current product catalog. The corrective 3.1.0 specification uses approved radio choices. Unsupported saved model/effort values remain intact with no radio selected and block Copy/Mark for #35 until explicitly replaced; no editable dropdown or persistent explanatory paragraph is added. More about you remains supported as expressly requested, with its screenshot limitation recorded above.

The official [Settings documentation](https://learn.chatgpt.com/docs/reference/settings), opened September 26, describes the desktop app rather than this Plus web schema. It does not establish the missing web dropdown choices and was not used to override the account evidence. API reasoning-effort terminology was likewise not substituted for composer terminology.

## Dated semantic contract

The September 8 released contract at docs/semantic_contract/SEMANTIC_CONTRACT.md, section 6, still describes the older General and Advanced field order. Its released specification and fixtures were left unchanged. A separately authorized successor should establish the September 26 schema's prospective applicability, preserve the earlier schema for historical records, and add synthetic old/new setting-order cases. This revision does not create that successor or integrate the released design into applications.

## September 26 owner visual acceptance evidence

The owner supplied `Screenshot 2026-09-26 at 10.55.25 PM.png`, `Screenshot 2026-09-26 at 10.55.44 PM.png`, and `Screenshot 2026-09-26 at 10.55.52 PM.png` in evidence/. They were inventoried in place with byte counts and SHA-256, without modification. Personal custom-instruction and profile contents are not reproduced in this report.

The screenshots show the restored two-column layout, radio selections, original None/Custom controls, approved field grouping and order, English labeling, matching visible Prompt #35 values, and expected copy-time timestamp placeholder. Fields set to None emit NONE while retaining disabled editor text. No unintended overlap or horizontal clipping is apparent at the captured size. The owner's explicit acceptance establishes visual approval; screenshots alone do not independently establish saved-state migration or clipboard behavior. Earlier synthetic test results remain the technical validation evidence.

Acceptance recording changed documentation and inventories only. No application code, tests, builder specification, screenshot bytes, or preserved attempt records changed. No Git command, application launch, build, installation, Draft Runner operation, personal-state access, or archival accession was performed in this phase. The workspace remains at its existing active path. Build, installation, and accession remain separate decisions.
