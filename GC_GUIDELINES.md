# GRAND CHRONOLOGY

For the purposes of compiling an archive of ChatGPT conversations as part of a Grand Chronology. The sessions will follow a fixed 35-prompt template. The chronology will serve as a timeline of the history of everything – encompassing cosmology, astronomy, geology, archaeology, prehistory, and history. Following the examination of eras and timelines related to natural history, the focus will be placed on human history. This effort plans to synthesize the histories of the universe, the Earth, and all of its inhabitants in a concise manner. This Grand Chronology serves as an educational tool that uses generative artificial intelligence to expedite the process of tracing and categorizing the components of our cosmos and the human experience across time. It will track major developments in science and technology that enriched our understanding of matter and everything around us. It will tackle the periodization of eternity and the historiography of millennia.

## PROJECT HISTORY AND RECOGNITION

The Grand Chronology methodology originated in 2023 and developed through a sequence of increasingly standardized AI-assisted research workflows. In 2025, John Blattner developed and submitted a Python software toolchain comprising the Grand Chronology Template Generator, Runner, and Verifier as his Final Project for CS50x, Harvard University's online offering of *CS50: Introduction to Computer Science*.

Grand Chronology was subsequently selected for inclusion in the official [CS50x Gallery of Final Projects](https://cs50.harvard.edu/x/gallery/). The CS50x submission represents a major software-productization and institutional-recognition milestone within the project's longer history; it does not represent the conceptual origin of the Grand Chronology methodology.

## FRAMEWORK

The Grand Chronology will follow a framework that outlines the entirety of the past beginning with the Big Bang. From this starting point, the Grand Chronology will explore the time periods within the following:

- Planck Epoch through the Reionization Epoch (Grand Unification Epoch, Inflationary Epoch, Electroweak Epoch, etc.)
- Epochs of Cosmic Evolution (Particle Epoch, Galactic Epoch, Stellar Epoch, etc.)
- Galaxy Formation and Evolution
- Eras of Planet Formation (Pre-Solar Nebula Era, Asteroid Era. Gas Giant Era, etc.)
- Geologic Time Scale (Hadean, Archean, Proterozoic, Phanerozoic, etc.)
- Prehistory (Stone Age, Bronze Age, Iron Age, etc.)
- History (Antiquity, Middle Ages, Renaissance, Early Modern Period, etc.)
- Future (Degenerate Era, Black Hole Era, Dark Era, etc.)
- Topical History (music, art, technology, etc.)

## DIRECTORIES

There will be multiple directories, each devoted to a particular topic. These folders will contain the `.md` files that make up the current Grand Chronology archive, as well as a spreadsheet listing each conversation’s title, date, ISO 8601 timestamp (serving as a unique identifier), the auto-generated title of the ChatGPT conversation, and the file name. As of July 4, 2026, active human-facing spreadsheet indexes should use Microsoft Excel `.xlsx`; legacy Apple Numbers `.numbers` files are preservation originals or historical migration sources rather than the active spreadsheet format. Preserved legacy `.txt` session files remain part of the historical archive. Directories will be grouped based on topic, theme, era, or geographic location.

Topic-only placeholder rows may be retained only in spreadsheet indexes for the project's current default ChatGPT model generation. The current default ChatGPT model generation is the current model-generation tree identified in `AGENTS.md`. Every placeholder row must contain a nonempty Topic field. Spreadsheet indexes for previous ChatGPT model generations must contain only completed session records and must not retain unused placeholder rows. Rows without a Topic field must not be retained as placeholders in any model generation.

Existing archived Grand Chronology transcript files under `GC TEXT FILES`, including official Markdown exports and preserved legacy text exports, are immutable preservation records. They must not be modified, overwritten, renamed, moved, or deleted by applications, scripts, Makefile targets, or agents. Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation.

Examples:

- `GC COSMOLOGY`
- `GC ASTRONOMY`
- `GC GEOLOGY`
- `GC PREHISTORY`
- `GC MUSIC`

Official topic folders are reserved for protocol-compliant Grand Chronology sessions. A transcript should remain in a topic folder only when the session record satisfies the fixed 35-prompt protocol, includes the required Prompt #35 metadata block, and uses the applicable timestamp convention. Protocol compliance is determined from the session record itself and does not depend on the use of any particular application. The Grand Chronology Verifier is an entirely optional advisory tool. Running it, obtaining `PASS`, or generating a Verifier report is never required to complete, classify, archive, index, retain, or recognize a session as official. For new official sessions, the current Prompt #35 timestamp convention remains required independently of whether the Verifier is used.

Each model-generation folder may also include these non-topic folders:

- `GC EXTRA CHATS`: Legitimate duplicate or test conversations that use the complete 35-prompt sequence, usually to compare behavior across the same model or to preserve additional valid runs. `GC EXTRA CHATS` is not the default location for protocol-error sessions.
- `GC SUPPLEMENTARY MATERIALS`: Authentic project artifacts that should be preserved but should not be treated as protocol-compliant official topic sessions.

Within `GC SUPPLEMENTARY MATERIALS`, use these categories consistently:

- `GC DRAFTS`: Incomplete drafts, partial exports, unfinished experimental runs, or other conversations that were not completed as official 35-prompt sessions.
- `GC PROTOCOL ERRORS`: Completed authentic sessions that were intended to be official Grand Chronology sessions but were invalidated by a protocol defect, including an omitted canonical prompt, malformed Prompt #35 metadata, or a prompt wording error significant enough to require the session to be redone. These transcripts must be preserved as exported and must not be corrected in place.

`GC TEXT FILES/GC INDEX` contains the official local SQLite index package for searching, auditing, and reviewing archived Grand Chronology session files. The index accounts for current `.md` exports and preserved legacy `.txt` session files, including detailed timestamp convention classifications. Its implementation and maintenance instructions are documented locally in that directory. The canonical transcripts, schema, queries, builder, tests, and documentation are version-controlled; the reproducible `gc_text_files.sqlite` catalog is generated locally and excluded from Git. The index package may rebuild generated index artifacts inside `GC TEXT FILES/GC INDEX`; this exception does not authorize changes to archived transcript files elsewhere under `GC TEXT FILES`.

## HISTORICAL PROJECT ARCHIVE

`GC ARCHIVE` preserves historical project material, superseded documentation snapshots, frozen development evidence, source exports retained for provenance, migration records, and finalized historical reports. It is tracked in the private Grand Chronology Git repository as an append-only preservation tree.

Existing tracked files under `GC ARCHIVE` must not be modified, overwritten, renamed, moved, or deleted. New historical records may be added when their provenance and preservation purpose are clear. Generated output does not become eligible for tracking merely because it exists; it must be deliberately retained under `GC ARCHIVE` as fixed historical evidence.

Finder metadata, Python bytecode, dependency caches, and similar disposable filesystem artifacts remain excluded. Git preserves tracked content and paths but does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps. The private Git remote is therefore an additional content-recovery layer, not a substitute for an independent metadata-preserving backup.

## ARCHIVAL IMMUTABILITY OF TRANSCRIPTS

The archived transcript file is the primary evidentiary record of a Grand Chronology session. After a transcript has been placed under `GC TEXT FILES`, it must remain unchanged. Do not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`.

Permitted preservation-safe actions include adding a new transcript through the official archival workflow, adding external errata or annotations, creating a revised session as a separate transcript, updating spreadsheet or index metadata, rebuilding generated SQLite index artifacts inside `GC TEXT FILES/GC INDEX`, and writing supplementary documentation outside the transcript record itself.

## CHAT FORMAT

ChatGPT conversations using this method will follow the 35-prompt template below.

`x` represents the primary topic that is being researched. In the original construction of the template, this topic was usually a period of time or event. Under the universal application of the Grand Chronology template, `x` may represent any subject selected for inclusion in the Grand Chronology.

Chats will begin with the canonical interrogative frame “What is …?” Prompt #1 normally asks “What is x?” but may use a contextually expanded initial-query subject when a qualifier is necessary to distinguish the intended meaning of `x`. For example, a session whose primary topic is “the November Revolution” may begin with “What is the November Revolution in physics?” while prompts #2 through #33 continue to use “the November Revolution.” This controlled Prompt #1 allowance supplies context; it does not authorize a different question form, an empty subject, or unrelated introductory material.

The initial query retains “What is” despite grammatical conventions around plural and collective nouns. Although it is proper to use “are” when referring to collective nouns or plural events (e.g., The Revolutions of 1848), this phrasing has been chosen to prioritize consistency across all conversations and to treat the subject as a singular historical era or unit of inquiry. For instance, asking “What is the Middle Ages?” emphasizes the Medieval period as a unified whole rather than dividing it into the Early, High, and Late Middle Ages, which would be addressed later in the conversation.

The fixed template includes a total of 35 prompts: 33 questions, an outline, and a timestamp.

Chats will conclude with a timestamp in a specific format that preserves metadata about the ChatGPT session for future reference. This metadata includes the auto-generated chat title, an optional custom title or name for the conversation, an optional user name, the AI chatbot and model in use, the developer behind the AI assistant, and multiple live timestamps that serve as both archival reference points and unique identifiers.

## UNIVERSAL APPLICATION OF THE GRAND CHRONOLOGY TEMPLATE

Although the Grand Chronology template was initially constructed for examinations of eras, events, and periods of time, the fixed 35-prompt sequence may be applied to any topic selected for inclusion in the Grand Chronology. In this broader use, `x` may represent not only a time period or event, but also a person, place, civilization, society, organization, institution, technology, scientific field, academic discipline, cultural form, artistic movement, religious tradition, philosophical idea, political system, economic system, natural phenomenon, species, object, concept, abstract noun, linguistic term, or other subject of inquiry.

This universal application is intentional. The Grand Chronology seeks to trace and categorize the components of the cosmos and the human experience across time. For this reason, any subject may be examined as a chronological, historical, conceptual, and historiographical object. The template serves not only as a method for researching events, but also as a method for testing how a subject can be situated within the periodization of eternity and the historiography of millennia.

Except for the controlled contextual expansion permitted within the subject of Prompt #1, the canonical prompts must not be rewritten, softened, clarified, merged, shortened, expanded, or adapted on a topic-by-topic basis. Prompt #1 must still use the exact “What is …?” frame, and prompts #2 through #34 remain canonical. Apparent awkwardness or category mismatch is part of the method. Some prompts may not apply literally to certain topics. For example, questions concerning occurrence, beginning, ending, duration, causes, proposal, or naming may be difficult, uncertain, metaphorical, or inapplicable when applied to abstract concepts, natural objects, ongoing fields, institutions, places, or ordinary nouns.

These cases should be preserved rather than corrected in the prompt sequence. A model’s response to an ill-fitted prompt is part of the archival record. Such responses may reveal whether the model can distinguish established fact from uncertainty, avoid unsupported claims, resist false precision, identify ongoing phenomena, distinguish a thing from its name or concept, and preserve clear periodization and historiographic framing.

Category mismatch is not itself a protocol error, nor is an intentional contextual difference between the subject of Prompt #1 and the primary topic used in prompts #2 through #33. A protocol error concerns the structure of the session, such as an omitted canonical prompt, an invalid Prompt #1 question frame, altered wording in prompts #2 through #34, incorrect prompt order, malformed Prompt #35 identity metadata, entirely missing timestamp metadata, or incomplete export. Recognized former timestamp conventions are timestamp convention classifications rather than automatic whole-document failures, although newly created official sessions should still use the current timestamp convention. By contrast, an awkward, qualified, resistant, or even flawed answer to a difficult prompt is a content-quality issue and should normally be preserved as part of the conversation. If necessary, such issues may be addressed through annotations, errata, source review, supplementary notes, or a later revised session, rather than by altering the original transcript.

The fixed 35-prompt template therefore functions as both a research scaffold and an archival instrument. It creates a consistent method for exploring topics across cosmology, natural history, prehistory, history, topical human developments, speculative futures, and other domains, while also preserving evidence of how generative artificial intelligence responds to standardized chronological and historiographical questioning.

## OFFICIAL 35-PROMPT GRAND CHRONOLOGY TEMPLATE

Fixed template for Grand Chronology sessions:

1. What is x?
2. Could you please explain x in depth?
3. Are there any other terms for x?
4. Why is it known as x?
5. What is the history of x?
6. Could you please provide a timeline of the history of x?
7. Where did x occur?
8. Why did x occur?
9. How did x occur?
10. When did x occur?
11. When did x begin?
12. When did x end?
13. What was the duration of x?
14. Could you please provide a timeline of x?
15. What occurred before x?
16. What occurred during x?
17. What occurred after x?
18. What were the causes of x?
19. What were the main events of x?
20. What were the effects of x?
21. What forms our understanding of x?
22. What are the main concepts of x?
23. What are the main theories of x?
24. When was x proposed?
25. Who proposed x?
26. When was x named?
27. What developments contributed to the naming of x?
28. What is the history of the concept of x?
29. Could you please provide a timeline of the history of the concept of x?
30. What is the historiography of x?
31. Could you please provide a timeline of the historiography of x?
32. What is the significance of x?
33. What is the importance of x?
34. Could you please provide a detailed alphanumeric outline of the topics of this conversation?
35. [TIMESTAMP]

Prompt #1 must use the exact frame `What is <nonempty subject>?`. Its subject may include a contextual qualifier that is not repeated in later prompts. Prompts #2 through #34 must follow their canonical wording and use the primary topic consistently.

Prompt #35 must include this metadata structure:

```text
[TOPIC OF CONVERSATION]

AI-GENERATED TITLE: "Auto-Generated Chat Title"

ASSISTANT: AI Name (Model Name)

DEVELOPER: Name of organization behind AI model

USER: User Name

SETTINGS

GENERAL
APPEARANCE: Appearance setting
CONTRAST: Contrast setting
ACCENT COLOR: Accent color setting
LANGUAGE: Language setting
HIGHER INTELLIGENCE: Higher intelligence setting
ENABLE DICTATION: Enable dictation setting

INTELLIGENCE
MODEL: Model selection
LEVEL: Intelligence level

[ADDITIONAL SETTINGS, PERSONALIZATION OPTIONS, AND FEATURES SPECIFIC TO THE CONVERSATION MAY BE LISTED HERE WHEN APPLICABLE]

[OPTIONAL AND EXTRA INFORMATION MAY BE PLACED HERE WHEN APPLICABLE]

TIMESTAMP: [Full textual representation of the day of the week, Full textual representation of a month Day of the month with an English ordinal suffix, A four-digit representation of a year at Time in 24-hour format with leading zeros, local time zone abbreviation, and UTC offset] - RFC 2822: [RFC 2822 formatted local date-time with numeric UTC offset] - ISO 8601: [ISO 8601 Extended Format converted to UTC (Zulu) Time at second-level precision] - UNIX TIMESTAMP: [Seconds since the Unix Epoch] - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?
```

For standard sessions, `AI-GENERATED TITLE` is required, must contain a non-placeholder value, and must enclose that value in quotation marks. An approved local Ollama session replaces the `AI-GENERATED TITLE` line with the following explicit profile line immediately after the bracketed topic:

```text
SESSION PROFILE: LOCAL_OLLAMA
```

Existing preserved local Ollama transcripts created before the profile field was adopted may remain recognizable through their unambiguous local Ollama runtime metadata. The exception applies only to the AI-generated title; all other required identity and timestamp metadata remains mandatory.

### Example Template: Big Bang

1. What is the Big Bang?
2. Could you please explain the Big Bang in depth?
3. Are there any other terms for the Big Bang?
4. Why is it known as the Big Bang?
5. What is the history of the Big Bang?
6. Could you please provide a timeline of the history of the Big Bang?
7. Where did the Big Bang occur?
8. Why did the Big Bang occur?
9. How did the Big Bang occur?
10. When did the Big Bang occur?
11. When did the Big Bang begin?
12. When did the Big Bang end?
13. What was the duration of the Big Bang?
14. Could you please provide a timeline of the Big Bang?
15. What occurred before the Big Bang?
16. What occurred during the Big Bang?
17. What occurred after the Big Bang?
18. What were the causes of the Big Bang?
19. What were the main events of the Big Bang?
20. What were the effects of the Big Bang?
21. What forms our understanding of the Big Bang?
22. What are the main concepts of the Big Bang?
23. What are the main theories of the Big Bang?
24. When was the Big Bang proposed?
25. Who proposed the Big Bang?
26. When was the Big Bang named?
27. What developments contributed to the naming of the Big Bang?
28. What is the history of the concept of the Big Bang?
29. Could you please provide a timeline of the history of the concept of the Big Bang?
30. What is the historiography of the Big Bang?
31. Could you please provide a timeline of the historiography of the Big Bang?
32. What is the significance of the Big Bang?
33. What is the importance of the Big Bang?
34. Could you please provide a detailed alphanumeric outline of the topics of this conversation?
35. [TIMESTAMP]

```text
[BIG BANG]

AI-GENERATED TITLE: "Big Bang Explained"

ASSISTANT: ChatGPT (GPT-5.6 Sol)

DEVELOPER: OpenAI

USER: John Blattner

SETTINGS

GENERAL
APPEARANCE: SYSTEM
CONTRAST: SYSTEM
ACCENT COLOR: DEFAULT
LANGUAGE: ENGLISH (US)
HIGHER INTELLIGENCE: ON
ENABLE DICTATION: OFF

INTELLIGENCE
MODEL: GPT-5.6 Sol
LEVEL: HIGH

PERSONALIZATION
BASE STYLE AND TONE: PROFESSIONAL

CHARACTERISTICS
WARM: LESS
ENTHUSIASTIC: LESS
HEADERS & LISTS: MORE
EMOJI: LESS
FAST ANSWERS: OFF
SUGGESTED PROMPTS: OFF

CUSTOM INSTRUCTIONS: NONE

PET: DEFAULT

ABOUT YOU
NICKNAME: NONE
OCCUPATION: NONE
MORE ABOUT YOU: NONE

MEMORY
ENABLE MEMORY: OFF

RECORD MODE
REFERENCE RECORD HISTORY: OFF

ADVANCED
WEB SEARCH: ON
CANVAS: OFF
CHATGPT VOICE: OFF
CONNECTOR SEARCH: OFF

TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 EST (-05:00) - RFC 2822: Thu, 01 Jan 2026 04:12:29 -0500 - ISO 8601: 2026-01-01T09:12:29Z - UNIX TIMESTAMP: 1767258749 - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?
```

This first session about the Big Bang will serve as the initial entry in the Grand Chronology, acting as the foundation of the entire project by marking the origin of the universe. This will be followed by entries on the Planck Epoch, Grand Unification Epoch, Inflationary Epoch, Electroweak Epoch, Quark Epoch, and so on.

## HOW TO CREATE LIVE TIMESTAMPS

Timestamps are created using the Time Stamper extension on Google Chrome. The Time Stamper line must be inserted as the final line of Prompt #35. For this reason, the closing summary request remains appended to the `TIMESTAMP:` line.

The terminal timestamp line records local Eastern Time (America/New_York) for the human-readable and RFC 2822 fields, while the ISO 8601 field records the same instant converted to UTC with a terminal `Z` at second-level precision. The `UNIX TIMESTAMP` field records seconds since the Unix Epoch.

Configure Time Stamper's time-zone offset helper as follows:

- During EDT (`-04:00`), set `$1 offset` to `4`.
- During EST (`-05:00`), set `$1 offset` to `5`.
- Set `$1 Format` to:

```text
Y-m-d\TH:i:s\Z
```

Character Format - Custom:

```text
\T\I\M\E\S\T\A\M\P: l, F jS, Y \a\t H:i:s T (P) - \R\F\C 2822: r - \I\S\O 8601: $1 - \U\N\I\X \T\I\M\E\S\T\A\M\P: U - [\T\I\M\E\S\T\A\M\P \A\N\D \C\H\A\T \D\E\T\A\I\L\S \R\E\C\O\R\D\E\D \F\O\R \A\R\C\H\I\V\A\L \R\E\F\E\R\E\N\C\E] - \C\o\u\l\d \y\o\u \p\l\e\a\s\e \p\r\o\v\i\d\e \a \s\u\m\m\a\r\y \o\f \t\h\i\s \c\o\n\v\e\r\s\a\t\i\o\n\?
```

To change the keyboard shortcut used to insert a timestamp, enter this URL into the address bar:

```text
chrome://extensions/shortcuts
```

Keyboard Shortcuts: Time Stamper

- Insert timestamp: option ⌥ + L
- Press option + L to create a timestamp and press Enter to record the timestamp.

## HOW TO ARCHIVE CHATGPT CONVERSATIONS

1. Open ChatGPT with the Superpower ChatGPT Google Chrome extension enabled.
2. Open the conversation that you wish to archive.
3. Scroll to the top using the arrow up button (↑).
4. Click the collapsed menu icon (≡) at the top or the options menu (⋯) next to the chat title.
5. Click Export to open the Export Selected Conversations menu.
6. When asked “In what format do you want to export?” select Markdown from the three options (Markdown, JSON, and Text).
7. Click Export out of the three options (Cancel, Copy to clipboard, and Export).
8. Save the `.zip` export to a temporary working location outside `GC TEXT FILES`.
9. Extract the `.zip` file in that temporary working location.
10. Move the exported `.md` file from the extracted directory into the appropriate topic, supplementary, or protocol-error folder under `GC TEXT FILES`.
11. After confirming that the `.md` file has been preserved in its final archive folder, treat that archived transcript as immutable. The temporary extracted directory and `.zip` file may then be discarded from the temporary working location.
12. With the `.md` file highlighted, press Command + I to open Info.
13. Move the cursor and press within the text box below “Name & Extension:”
14. Press Command + A to Select All and highlight the file name.
15. Press Command + C to Copy the file name.
16. Select Locked to lock the `.md` file in the folder.
17. Record the conversation details in the corresponding Microsoft Excel `.xlsx` spreadsheet:
    - Topic or title of conversation/chat
    - Date in `YYYY-MM-DD` format
    - ISO 8601 timestamp (ISO 8601 Extended Format with UTC (Zulu) Time at second-level precision)
    - Auto-generated/AI-generated title of conversation/chat
    - File name of `.md` file
    - Notes, when applicable
18. Archive the original conversation within ChatGPT. Press three dots (⋯) next to conversation/chat and select Archive.

## OPTIONAL OPENAI EXPORT STAGER PREPARATION WORKFLOW

The validated Grand Chronology OpenAI Export Stager, version `1.0.1-phase5`, is an available local preparation workflow for selecting and faithfully transforming one conversation from an explicitly supplied official OpenAI export ZIP. It supplements, and does not replace or remove, the existing Superpower Markdown-export workflow.

Operational adoption was authorized on July 27, 2026, initially for asset-free sessions only. Asset-bearing operational use remains unauthorized until a separately authorized asset-bearing official pilot has completed the required same-export asset resolution, copy, digest, signature, decoder, package-inventory, verification, and preservation checks.

The Stager requires an explicit source ZIP, an exact conversation ID, and an explicit new output destination. Its four commands are:

- `inspect`: inspect ZIP integrity, all conversation shards, exact conversation identity, associated assets, and schema compatibility.
- `stage`: create a deterministic technical-evidence package for exactly one selected conversation.
- `verify-package`: independently recheck the completed package, retained source authority, inventories, checksums, and technical-fidelity evidence.
- `prepare-review`: create an incomplete-by-default human-review record populated only with known technical evidence.

The Stager must operate only in a dedicated authorized staging location outside `GC TEXT FILES`. It does not write to an official archive folder or spreadsheet, and a Stager evidence package is not itself an archived transcript. It uses no runtime network access and does not retrieve, infer, invent, substitute, repair, transcode, recompress, or reconstruct missing citations or assets. Assets are authoritative only when they are present in the same official export.

The technical outcomes are `READY`, `QUARANTINE`, and `REFUSED`. `READY` means only that the selected official-export conversation was transformed and packaged with the mandatory technical-fidelity gates satisfied. It does not mean that the session is protocol-complete, official, factually reliable, correctly named, correctly classified, correctly placed, entered in a spreadsheet, or authorized for archival placement. A faithfully transformed draft may therefore be technically `READY` while remaining human-classified as `DRAFT`.

The following statuses must remain separate:

- `stager_status`
- `conversion_fidelity_status`
- `citation_status`
- `asset_status`
- `package_integrity_status`
- `protocol_review_status`
- `timestamp_convention_status`
- `session_classification`
- `factual_review_status`
- `archive_authorization_status`
- `optional_advisory_evidence`

Direct human review of the session record determines protocol conformance, timestamp currency, session classification, filename approval, topic placement, spreadsheet values, factual or scholarly review, and whether to request later archival placement. `prepare-review` must leave those human determinations incomplete and must not create or imply an acceptance request.

The Grand Chronology Verifier remains entirely optional. A Verifier report is not required by the Stager, an empty `optional_advisory_evidence` list is valid, and an absent report is not an error, warning, incomplete field, or acceptance blocker. A mismatched generic optional-evidence reference invalidates only that optional association.

Operational adoption does not authorize a live run. The first operational use of the Stager with an official OpenAI export requires a separate, explicit owner authorization and must remain within the asset-free scope unless that scope is later expanded by a distinct owner decision following the required asset-bearing official pilot. Any later placement under `GC TEXT FILES` and any spreadsheet update remain distinct, human-controlled archival actions and are not authorized by a Stager technical result.

## GRAND CHRONOLOGY APPLICATIONS

Application source code is not embedded in this guidelines file. The canonical source for each Grand Chronology application is maintained in `GC APPS`, with app-specific documentation, changelogs, and builders kept beside the relevant application.

This file defines the Grand Chronology methodology and operating contract. If application implementation details change, update the relevant application source and app documentation first, then update this guidelines file only when the methodology, required workflow, or canonical commands change.

A source-code-heavy snapshot of this guidelines file is archived for historical traceability at:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC_GUIDELINES_WITH_EMBEDDED_APP_SOURCE_2026-04-27.md`

### Grand Chronology Template Generator

Purpose: reference helper for generating the fixed 35-prompt list and Prompt #35 metadata template.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/grand_chronology.py`

Status: historical/reference helper. The active session workflow is handled by the Grand Chronology Runner.

### Grand Chronology Runner

Purpose: generate and guide the canonical 35-prompt workflow for official Grand Chronology sessions, including the required prompt sequence and Prompt #35 timestamp/metadata preparation.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/CHANGELOG.md`

Current GUI builder:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER`

Recommended command from repository root:

```bash
python3 "GC APPS/GC RUNNER/gc_runner.py"
```

### Grand Chronology OpenAI Export Stager

Purpose: locally inspect an explicitly supplied official OpenAI export ZIP, select exactly one conversation by exact conversation ID across all shards, and create a deterministic technical-fidelity evidence package for later human review.

Status: operationally adopted local preparation workflow, version `1.0.1-phase5`, limited initially to asset-free sessions. It is not a protocol, timestamp, classification, filename, topic, spreadsheet, factual-review, or archival-placement authority. It never writes `GC TEXT FILES`, and a technical `READY` result is not an official-status or archive-authorization determination. Asset-bearing operational use remains unauthorized pending the separately authorized official pilot required to validate the complete live asset-bearing lifecycle.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC OPENAI EXPORT STAGER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC OPENAI EXPORT STAGER/USER_GUIDE.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC OPENAI EXPORT STAGER/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC OPENAI EXPORT STAGER/CHANGELOG.md`

Command summary from repository root:

```bash
python3 "GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py" --help
python3 "GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py" inspect --source-zip "/absolute/path/to/export.zip" --conversation-id "exact-conversation-id" --record "/authorized/staging/inspect.json"
python3 "GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py" stage --source-zip "/absolute/path/to/export.zip" --conversation-id "exact-conversation-id" --package-dir "/authorized/staging/new-package"
python3 "GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py" verify-package --package-dir "/authorized/staging/new-package" --record "/authorized/staging/verification.json"
python3 "GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py" prepare-review --package-dir "/authorized/staging/new-package" --record "/authorized/staging/review.json"
```

The first operational use with an official OpenAI export remains separately authorization-gated. These commands document the adopted interface; they do not authorize a live run.

### Grand Chronology Verifier

Optional purpose: analyze Grand Chronology Markdown exports for required structure, prompt/response alternation, canonical prompt stems, Prompt #35 identity metadata, timestamp convention status, timestamp consistency, and protocol indicators.

Status: entirely optional and advisory. A Verifier result describes how a selected file compares with the application's current rules. It does not determine official status, supersede the canonical methodology, or replace review of the session record. No Grand Chronology workflow requires the application to be run.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/gc_verifier.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/CHANGELOG.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/USER_GUIDE.md`

Current GUI builder:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/GC VERIFIER BUILDER`

Preserved historical Verifier material:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/docs/Old Builds and Builders`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/docs/GC AI`

Optional launch command from the Verifier directory:

```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER"
python3 gc_verifier.py
```

### Grand Chronology NLP

Purpose: provide local retrieval and question-answering over selected Grand Chronology Markdown transcripts, with grounded answers and source citations.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/gc_nlp.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/CHANGELOG.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/USER_GUIDE.md`

Environment setup from repository root:

```bash
mamba env create -f "GC APPS/GC NLP/environment.yml"
mamba activate gc-nlp
```

Recommended command from repository root:

```bash
python3 "GC APPS/GC NLP/gc_nlp.py"
```

### Grand Chronology MCP Server

Purpose: provide read-only Model Context Protocol access to the Grand Chronology SQLite index, archive metadata, search results, timestamp-audit summaries, duplicate checks, bounded transcript excerpts, and optional Verifier-backed Markdown transcript summaries.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/CHANGELOG.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/USER_GUIDE.md`

Recommended command from repository root:

```bash
python3 "GC APPS/GC MCP SERVER/run_gc_mcp_server.py" --help
```

### Source-Code Policy

1. Do not embed full application source code in this guidelines file.
2. Keep source code in the relevant `GC APPS` application directory.
3. Keep build scripts in the relevant application builder directory.
4. Preserve historical source snapshots through archive files rather than active methodology documentation.
5. Update this guidelines file only for workflow, methodology, canonical path, validation-contract, or high-level project-provenance changes.

## EXAMPLES OF VARIATIONS IN METHODOLOGIES OF HISTORIOGRAPHICAL PERIODIZATION

Variations in how time periods are interpreted, classified, and studied across different schools of thought.

Examples:

- “Dark Ages” across historic and cosmic timelines:
  - Cosmic Dark Ages (~380,000 - 100 million years after the Big Bang)
  - Greek Dark Ages (~1200-800 BCE)
  - Dark Ages (also known as the Early Middle Ages, ~476-1000 CE)
  - Dark Era (~1020 years into the future), etc.
- Classification of ancient civilizations in religious and secular historiography:
  - Four Great Ancient Civilizations (Ancient Egypt, Mesopotamia, Indus Valley, Ancient China)
  - Four Empires of Mesopotamia (Sumerian, Akkadian, Babylonian, Assyrian)
  - Four Kingdoms of Daniel (Babylonian, Medo-Persian, Greek, Roman)
- Time periods related to specific domains or topics:
  - Jazz Age (1920s-1930s)
  - British Invasion (1960s)
  - Album Era (1960s-2000s)
- Time periods related to specific fields of study:
  - Scientific Revolution (1543-1687)
  - November Revolution (1974)
  - Golden Age of Cosmology (1992-present), etc.
- Eras defined by distinct historiographical frameworks or periodization methods:
  - Six Ages of the World (Saint Augustine of Hippo, ~413–426 CE)
  - Vaticinium Eliae (the Prophecy of Elijah, 7th-8th century CE)
  - Three Eras - (Joachim of Fiore, 1190s CE), etc.

## CONCLUSION

The Grand Chronology is meant to be a comprehensive archival project that spans the entire history of the universe – encompassing its origins, the development of life, human history, and speculative futures. From the Big Bang through the distant cosmic future, the Grand Chronology will contribute to a continually expanding tapestry of knowledge and data.

This project not only aims to preserve and categorize vast amounts of information, but also to inspire new insights into how these events are interrelated. The Grand Chronology is more than a static record of the past and future – it is a living document, evolving with the discoveries of today and the possibilities of tomorrow.

The Grand Chronology and the ChatGPT sessions archived within it capture a snapshot of the research process during the formative years of the AI Revolution and the Intelligence Age. This template can be employed in educational and pedagogical settings for the research or exploration of time periods, events, concepts, places, organizations, fields, objects, and other subjects of inquiry. Additionally, this method could serve as a preventive tool in plagiarism detection, as many of the template’s questions align with those frequently asked by students to chatbots or search engines.

The Grand Chronology is not meant to be a creation myth or authoritative historiographical claim. This project seeks the concerted effort to develop a cosmological time scale on par with geological stratigraphy. Between the final quarter of the twentieth century and the first quarter of the twenty-first century, disciplines like Big History and Cosmic Evolution have emerged to ponder events well before the written record. Through interdisciplinary studies, these attempts to define, categorize, and catalog the far-distant past are increasingly being taken seriously by scholars of the humanities and academic historians. Simultaneously, recent advancements in artificial intelligence and machine learning (of which the Grand Chronology is in part a product) render the far future not merely speculative but imminent and at our very doorsteps. Through its structured methodology and commitment to rigor, this project will serve as an enduring resource for future generations. These sessions will foster a reflection on the totality of time and space while continuously building upon the foundation of human knowledge as it has existed for millennia. Ultimately, this exploration into the periodization of everything seeks to push the boundaries of historical inquiry and challenges the frontiers of human understanding.

John Blattner. April 2026.

Ocean Gate, Berkeley Township, Ocean County. New Jersey, United States of America, North America, Earth, Solar System, Milky Way Galaxy, Local Group, Virgo Supercluster, Laniakea Supercluster, Observable Universe.
