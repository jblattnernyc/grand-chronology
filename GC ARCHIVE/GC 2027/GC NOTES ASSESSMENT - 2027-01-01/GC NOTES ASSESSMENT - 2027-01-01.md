# Optional notes in Grand Chronology Runner

**Final coordinated assessment · January 1, 2027**  
Prepared for John Blattner · Official Runner 4.0.0 · Prompt #35

## Private Draft Runner design revision · January 1, 2027

**0.14.0-personal · Source accepted.** John Blattner completed his visual and functional review and accepted the final spacing revision on January 1, 2027. He had authorized a separate extension to the six-prompt Draft Runner after accepting official Runner 4.1.0. This revision supersedes earlier limits on editing supplementary draft notes. It preserves the historical study population, exclusions and Chronological Register.

The shared editor controls only the operator’s additional text. The opening declaration identifies the abbreviated protocol and remains fixed even after Hard reset. This distinction preserves draft identification for readers and tools that see only the first line. A reader must inspect the full prompt to see subsequent paragraphs.

| Selection | Official Runner 4.1.0 | Draft Runner 0.14.0-personal |
|---|---|---|
| None or blank Custom | Omit the section | Preserve the declaration and original spacing |
| Populated Custom | Use the text as the note | Leave exactly one blank line after the declaration within the same field |

**Spacing revision · January 1, 2027.** The initial preview placed the supplementary text directly on the next line. John Blattner approved a blank line to distinguish independent experimental paragraphs from the fixed declaration. The December 16–17 Plate Tectonics trials in the [Chronological Register](<GC CHRONOLOGICAL REGISTER OF FINAL PROMPT NOTES - 2027-01-01.md>) illustrate this layout. Draft Runner trims outer whitespace before inserting the separator. The single `NOTES:` heading and the blank line before the timestamp remain unchanged.

The final Draft Runner source passed 29 tests, including three GUI tests. Across 384 comparisons with the preceding source, the 256 None or blank Custom cases remained identical. Only the separator changed in the 128 populated Custom cases. These results concern the six-prompt draft profile. The official 35-prompt protocol remains unchanged.

Both editors follow CONNECTOR SEARCH and preserve internal paragraphs. None disables the editor without erasing its contents. The private state file retains text and mode through completion, progress resets, new runs, ID changes and restart. Review retained content before Copy. Hard reset clears the editor and selects None. The automatic timestamp and final request remain unchanged. The [closeout](CLOSEOUT.md) records separate source testing and acceptance status.

## Implementation and acceptance addendum · January 1, 2027

**Outcome · COMPLETE.** John Blattner approved the revised design, tested the source application and then tested and accepted the installed Runner 4.1.0. It supersedes 4.0.0 at `/Applications/Grand Chronology Runner.app`. The 4.0.0 designation above identifies the assessment baseline. The following design addendum records the approved behavior. Earlier proposals for a File menu command, ID association, automatic clearing and special validation were superseded.

The source and installed embedded code each passed 48 tests, including five GUI tests. All 44 Verifier tests passed. The comparison with 4.0.0 covered 96 configurations. The disk image and installed application passed their respective integrity checks. Operators should review retained text before each inquiry. See the [project closeout](CLOSEOUT.md) for release evidence, limitations and preservation scope.

## Design addendum · January 1, 2027

**Owner-approved revision for Runner 4.1.0.** John Blattner approved a permanent Notes control following the initial assessment and review of the first unreleased design. This addendum supersedes the earlier interface, storage, validation and release recommendations below. The original assessment remains intact as the record of the earlier reasoning. Its historical findings and the separate [Chronological Register](<GC CHRONOLOGICAL REGISTER OF FINAL PROMPT NOTES - 2027-01-01.md>) remain unchanged.

| Decision | Approved behavior |
|---|---|
| Placement | Always show NOTES after CONNECTOR SEARCH and before the numbering checkbox. Match MORE ABOUT YOU in dimensions, typography, wrapping, scrolling and enabled or disabled appearance. |
| None | Default to None. Display retained text in gray. Omit the complete section from Prompt #35. |
| Custom | Allow multiline editing. Omit blank or whitespace-only input without a warning. Put populated text after `NOTES:` before the automatic timestamp with one blank line on either side. |
| Retention | CHATGPT CUSTOM INSTRUCTIONS, NICKNAME, OCCUPATION, MORE ABOUT YOU and NOTES retain their text and modes across navigation, completion, Reset progress, Start new run, ID changes and restart. Hard reset clears them and selects None. |
| Validation | Remove the File menu command, ID association, separate confirmation, status messages and Notes-specific validation. Preserve general final-action checks. |
| Version | 4.1.0 is a minor source revision to 4.0.0. Visual acceptance, packaging, installation and publication remain separate decisions. |

The owner prioritized consistency with the existing controls and the ability to reuse text. This shifts review of retained notes to the operator. A Custom note can carry into an unrelated conversation, including one with a different ID. Before Copy, verify that the note still applies, inspect the full preview for conflicting labels and select None if the note should be omitted. The ordinary timestamp and summary request remain unchanged.

The [Runner user guide](<../GC APPS/GC RUNNER/USER_GUIDE.md#optional-session-notes>) describes the revised behavior. The earlier proposals and acceptance criteria below apply only as historical context where they conflict with this addendum.

## Recommendation

**Add a session-specific, multiline Notes field if Runner is to support occasional annotated sessions. Keep it off by default and accessible from the existing File menu.** With Notes off, the main window, preview and copied prompt should remain exactly as they are today. With Notes on, place one `NOTES:` section after the last setting and before the automatic timestamp.

**Only one of 347 files with closing metadata in user turn 35 contains an explicit `NOTES:` heading (0.29%).** The other two precedents belong to an earlier 32-turn format. Across both periods, **three of 469 eligible transcript files (0.64%)** contain an explicit user-authored `NOTES:` section in the closing metadata. All three are in extra-chat directories. None establishes a routine requirement for official topic sessions. The benefit is the ability to document an exceptional circumstance without manually editing the final prompt or disturbing its timestamp. The evidence does not justify permanently occupying space on the form.

The [chronological register](<GC CHRONOLOGICAL REGISTER OF FINAL PROMPT NOTES - 2027-01-01.md#part-i>) preserves the actual passages and source locations. Use its [variation count](<GC CHRONOLOGICAL REGISTER OF FINAL PROMPT NOTES - 2027-01-01.md#counts>) to distinguish wording from frequency. The [design specification](#specification) and [decision summary](#decision) below are recommendations for owner review.

<a id="definitions"></a>

## Definitions and scope

A **session note** is supplementary text in a closing user message that documents a circumstance, purpose or observation specific to that inquiry. An **explicit note** carries the literal heading `NOTES:`. A source list supplies bibliographic information under `SOURCES:`. Settings describe the configuration. Experimental fields name and describe a study. A later editorial annotation records what became known or was decided after submission. These distinctions preserve who recorded the information and when.

An **occurrence** counts one file containing the specified heading in its closing metadata. A **distinct block** counts each different wording and layout once, including any accompanying experiment paragraphs. A **closing turn** is the position of the metadata-bearing user message among visible user messages. Position 35 alone cannot establish official status, complete alternation or export fidelity.

The assessment uses **469 eligible files** to evaluate official Runner use. The register includes drafts and Autorunner records for identification. Across all **551 filed session records**, it finds **80 explicit occurrences and 21 distinct blocks**. Of those 80 occurrences, 77 come from drafts, two from the early 32-turn format and one from turn 35. Among the 347 eligible files closing at turn 35, 19 have a separate source list and one has an explicit note. The groups do not overlap. Together they account for **20 of 347 files (5.76%)**. The remaining 327 contain neither heading.

<a id="timeline"></a>

## Consolidated historical timeline

Session dates follow the recorded UTC value. Dates of methodology documents identify the cited snapshots. The register separates the historical comparisons, drafts and Autorunner records from the principal examples.

| Date or period | Recorded development | Significance |
|---|---|---|
| May 2023 | Selected templates progress from an outline to a closing record of model and time. | Establishes the historical context for session metadata. These templates are outside the transcript counts. |
| May 21 and 24, 2024 | Two GPT-4 Extra Chats record the opening query, PDF and citation under `NOTES:` at turn 32. | The closing message documents an input absent from the visible opening text. |
| December 8–31, 2024 | Nineteen GPT-4 records use `SOURCES:` at turn 35. | Nine distinct references document two sequences of inquiries. |
| March 7 and April 25, 2025 | Two shorter historical conversations record observations about platform behavior and performance. | Both are outside the generation-folder counts. |
| May 18–June 20, 2025 | Five drafts propose changes in terminology or context. | Four later full inquiries use the revised wording. One revision first appears in another draft. |
| December 28, 2025 | The preserved template places the timestamp immediately after the user name. | This snapshot gives a baseline for the next documented template change. |
| April 16–24, 2026 | Five of six ChatGPT Autorunner drafts describe test procedures in `NOTES:`. | These statements concern automation. |
| April 27, 2026 | A guidelines snapshot expressly reserves space before the timestamp for optional information. | Establishes that the provision existed by this date. |
| June 29–July 4, 2026 | Five incomplete Ollama records document preservation or interruption. Two 35-turn runs lack separate notes. | A finalization statement may have been added without model submission. |
| July 19–December 11, 2026 | Sixty filed drafts carry the same standalone declaration. | Repetition explains most of the heading count. |
| December 16–17, 2026 | Four filed drafts add experimental paragraphs to that declaration. | The complete text distinguishes trials that share a first line. |
| December 20, 2026 | The Postmodern Music Extra Chat documents an intentional repetition at turn 35. | The only literal full-session example in the principal review. |

## What the record shows

### 2023–2024 · How the closing message acquired an archival function

The [May 11, 2023 Grand Unification Epoch template](<../GC ARCHIVE/GC 2023/2023-05-11 TEMPLATE - GRAND UNIFICATION EPOCH.docx>) ends with an outline request. The [May 17 Electroweak Epoch template](<../GC ARCHIVE/GC 2023/2023-05-17 - TEMPLATE - ELECTROWEAK EPOCH.docx>) goes further. It documents the ChatGPT version, model selection and several representations of the time. The [Quark Epoch template preserved in the 2024 archive](<../GC ARCHIVE/GC 2024/2023-05-27 QUARK EPOCH TEMPLATE.docx>) likewise records model and timing information. These examples show that preserving the circumstances of an inquiry was an early project concern. They are selected historical documents, outside the transcript count. They do not establish the first use of a timestamp across the entire project.

The [preserved GPT-4 template generator](<../GC ARCHIVE/GC 2024/gctemplate.py>) provides fields for the topic, generated title, AI, user and time. Its metadata output contains no Notes field. The two conversations below therefore document an enrichment beyond what that surviving template displays. The records do not establish which tool produced either prompt or whether the generator predates those conversations.

### May 2024 · Documenting what the model received

Two GPT-4 conversations preserve an early use of notes. In each, the user entered a standalone `NOTES:` heading, reproduced the initial question with a PDF indicator, named the attachment and supplied a bibliographic citation. Both identify a work by Eric J. Chaisson. A later reader can distinguish an inquiry accompanied by source material from the same question presented alone.

| Closing timestamp in UTC | Preserved conversation | Attachment identified in the note |
|---|---|---|
| May 21, 2024, 00:31:35 | [Particle Epoch, line 568](<../GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/2024-5-20 23-24-57-Particle_Epoch__Early_Cosmic_Evolution.md>) | `advanced_track_part.pdf`, Epoch 1, Particle Evolution |
| May 24, 2024, 16:45:22 | [Future Epoch, line 788](<../GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/2024-5-24 12-23-49-Future_Epoch_Speculation.md>) | `advanced_track_fut.pdf`, Epoch 8, Future Evolution |

The Particle Epoch filename begins with May 20. The table uses the UTC date recorded in the closing message. These early messages begin with `TIMESTAMP:` and place the notes before the actual date and time. Reading only the text preceding that label would miss both examples. Their historical form does not establish permission to change the current initial question or attach material in a standard session.

**What would be lost without the note?** In both exports, the first visible user turn contains the question alone. The closing note explicitly associates it with an attachment and supplies a filename. A researcher reading only the opening text could overlook that context. The note documents what the operator reported. It cannot independently establish that the file was processed, which pages were available or how it influenced any answer.

Both closing messages occupy user turn 32. Each assistant subsequently reformatted the note as part of an archival acknowledgment. The repetition explains why counting every occurrence of the word “notes” would inflate the result. It also shows that these accounts served a different purpose from the present closing request for a substantive summary.

### December 2024 through April 2026 · Sources and optional metadata

Nineteen GPT-4 records dated December 8–31, 2024, UTC, in `EARLY GPT-4 DIRECTORY` use a separate `SOURCES:` heading. The [December Particle Epoch record](<../GC TEXT FILES/GC GPT-4/EARLY GPT-4 DIRECTORY/22-32-16-Particle_Epoch_Overview.txt>) cites the same Chaisson work as the May note. A citation establishes which work was identified. By itself it cannot establish that a PDF was supplied. Counting these nineteen bibliographies as notes would overstate the historical demand for a general text box.

The [December 28, 2025 guidelines](<../GC ARCHIVE/GC 2025/GC GUIDELINES - 2025-12-28.txt>) show the user name followed directly by the timestamp. By the [April 27, 2026 snapshot](<../GC ARCHIVE/GC 2026/GC_GUIDELINES_WITH_EMBEDDED_APP_SOURCE_2026-04-27.md>), the template expressly reserved space for optional information before the timestamp. These snapshots establish the documented positions on those dates, without identifying the first day the provision appeared.

All nineteen source lists occur in user turn 35. Eight identify Chaisson and eleven identify Sten F. Odenwald. Their concentration in one directory and one month suggests a particular documentation practice within that group. It provides little basis for forecasting a recurring need across disciplines. If the purpose is to record whether a source accompanied the initial question, a factual sentence identifying that relationship is more informative than a bare citation.

### December 2026 · Explaining a deliberate repetition

The [December 6 Postmodern Music session](<../GC TEXT FILES/GC GPT-6.2/GC MUSIC - GENRES/20261206-0016-ChatGPT-Postmodern Music Explained.md>) and the [December 20 Extra Chat](<../GC TEXT FILES/GC GPT-6.2/GC EXTRA CHATS/20261220-0038-ChatGPT-Postmodern Music Explained.md>) share an AI-generated title. Only the latter explains in `NOTES:` that the full sequence was deliberately repeated for an experiment. Two further paragraphs, `EXPERIMENT:` and `EXPERIMENT DESCRIPTION:`, identify the comparison and its purpose. The [December 19 preparation record](<../GC ARCHIVE/GC 2026/GC CHAT CODEX MERGE ASSESSMENT - 2026-11-01/Phase 3C - Postmodern Music Prompt 35 - 2026-12-19.md>) corroborates that intent. These are three distinct labels in one closing prompt, counted as one use of Notes.

This case illustrates two different kinds of annotation. The purpose of the repeat was known at submission. A timestamp discrepancy became apparent afterward. The posted ISO value was `04:32:41Z`, while the other representations indicate `05:32:41Z`. The [preservation review](<../GC ARCHIVE/GC 2026/GC CHAT CODEX MERGE ASSESSMENT - 2026-11-01/Phase 3C - Staged Export Preservation Readiness - 2026-12-20.md>) records owner acceptance as an Extra Chat by individual exception and specifies an editorial explanation for the workbook. The original remains unchanged.

The discrepancy arose in the experiment’s manual timestamp workflow. There is no evidence that the note caused it. Runner should preserve automatic timestamp generation for annotated sessions. A later correction belongs in a separately authorized annotation or index entry.

### What the paired Postmodern Music records can establish

| Dimension | December 6 | December 20 |
|---|---|---|
| Filing context | Music genres | Extra Chats |
| Recorded model and effort | GPT-6.2, High | GPT-6.2 Sol, Extra High |
| Recorded intelligence setting | HIGHER INTELLIGENCE, On | AUTOMATIC HIGHER INTELLIGENCE, On |
| Context after the settings | No intervening text | Purpose of duplicate, experiment name and description |
| Interpretation | Earlier inquiry on the same topic | Deliberate comparison with its purpose recorded in the prompt |

The December 20 answer lists the experiment in its opening table and devotes section 15 to experimental and archival considerations. It also explains the limits of its own verification. The extra material therefore became part of the answer as well as the record. The comparison cannot isolate the effect of the word `NOTES`. The sessions differ in date, recorded configuration and preceding responses, and the later prompt included two additional experimental paragraphs.

**Implication for comparative research.** Notes introduced at #35 cannot retroactively affect the first 34 responses. They can change what the final summary emphasizes. When comparing summaries across conditions, use the same neutral contextual wording where the circumstances truly match. Keep hypotheses, expected results and the operator’s evaluation outside the conversation. If the comparison depends on a summary written without knowledge of the experiment, leave Notes off and document the design independently.

## Scope and strength of the evidence

The review counted one file per preserved Markdown or legacy text transcript under the generation folders in `GC TEXT FILES`. It retained early tests, extra chats and three protocol-error records to capture exceptional uses. The figures describe preserved files, without assuming unique conversations or certifying official status.

| Generation | Closing messages examined | Explicit NOTES | Separate SOURCES |
|---|---:|---:|---:|
| GPT-4 | 274 | 2 | 19 |
| GPT-4.1 | 44 | 0 | 0 |
| GPT-5.0 | 11 | 0 | 0 |
| GPT-5.2 | 34 | 0 | 0 |
| GPT-5.4 | 21 | 0 | 0 |
| GPT-5.5 | 26 | 0 | 0 |
| GPT-5.6 | 16 | 0 | 0 |
| GPT-6 | 14 | 0 | 0 |
| GPT-6.2 | 29 | 1 | 0 |
| **Total** | **469** | **3** | **19** |

Of 558 Markdown and text files, the review excluded 80 drafts, seven supplementary response records and two remaining Autorunner records. The review used the user turn containing the closing archival marker, accounting for changes in role headings and timestamp placement. It checked singular and plural note wording, inspected the matches in context and compared the interval after `CONNECTOR SEARCH` in all 140 prompts containing that setting. Only the December 20 duplicate added material there. An alternative branch appended to the June 11, 2026 *What is nothing* export illustrates why the last user heading alone is an unreliable locator.

Assistant restatements, workbook comments, historical copies of exports and project planning documents did not contribute to the counts. Historical documents supplied context. The results measure explicit labeling in the local collection. They cannot establish how often an operator wanted to add a note, identify every equivalent passage in unlabeled prose, or predict future use.

### A second count based on the position of the closing message

The distinction between a historical final prompt and today’s Prompt #35 materially changes the interpretation. A second pass separated user and assistant turns before locating the timestamp and archival marker. All 469 files yielded one such user turn. The following groups are mutually exclusive.

| Position of closing user turn | Files | With NOTES | Interpretation |
|---|---:|---:|---|
| 25 | 77 | 0 | Early GPT-4 records |
| 26, 31 or 33 | 3 | 0 | One GPT-4 record at each position |
| 32 | 41 | 2 | Both attachment examples |
| 34 | 1 | 0 | [Military AI protocol-error record](<../GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/2026-4-22 20-4-32-Military_AI_Overview.md>) |
| 35 without the current summary phrase | 140 | 0 | Includes all nineteen source lists |
| 35 with the summary phrase | 207 | 1 | Includes the deliberate December repetition |
| **Total** | **469** | **3** | **347 at position 35** |

“Summary phrase” means the words “summary of this conversation” occur in the closing user turn. This test does not certify every character of the closing request. The counting pass recognized legacy `>> USER:` and `>> ASSISTANT:` boundaries, Markdown role headings at levels two and three, and paired `## Prompt:` and `## Response:` headings. It counted visible user headings through the closing turn. This is a reproducible description of file structure, separate from a determination of canonical compliance or normalized turn counts.

**Which denominator applies to the decision?**

- **Historical practice.** Three of 469 files contain the heading. The corpus comprises 261 text files and 208 Markdown files.
- **Current task shape.** One of 207 files with a 35th-turn closing message and summary phrase contains it (0.48%). This is more relevant to the proposed control than the two earlier archival acknowledgments.
- **Current generation.** One of 29 eligible GPT-6.2 files contains it. That file is the sole Extra Chat. The other 28 contain no explicit note.
- **Filing context.** Of 347 files closing at turn 35, 52 are in extra-chat directories, 30 in the early test directory and two in protocol-error directories. None of the remaining 263 contains the heading. The remaining group is defined by path and turn position, without conferring official status.

These are overlapping views of the same records. They should never be added together. The archive documents actual practice under earlier tools and rules. It does not measure demand for a control that was unavailable. The most persuasive reason to add it is the value of an occasional accurate explanation, especially when two conversations otherwise look alike.

<a id="classification"></a>

## Classification and editorial placement

Use the proposed field when a fact is known before submission, helps a future reader interpret the session, lacks an adequate dedicated field and may appropriately be shown to the model. The categories below describe purpose. They can overlap and do not imply nine controls or nine mutually exclusive statistical groups.

| Purpose | What the record establishes | Recommended placement |
|---|---|---|
| Source documentation | Identifies what material was actually supplied and how it was used | Conditional. Use Notes for a verified connection to an authorized input. Retain historical `SOURCES:` blocks under their own heading. |
| Contextual clarification | Explains a circumstance that would otherwise be unclear | Use Notes when the circumstance affects interpretation and disclosure is appropriate. |
| Experimental documentation | Identifies a study, trial or comparison | Use neutral facts in Notes when disclosure is compatible with the design. Keep evaluation criteria outside a blinded comparison. |
| Duplicate-session documentation | Explains a deliberate repeat | Use Notes to explain the purpose. Preserve the separate conversation identities and applicable filing decision. |
| Technical documentation | Describes an interruption or other verified operating condition | Include only relevant facts known at submission. Place detailed diagnostics in a technical record. |
| Prospective research instructions | Suggests a different question or term for later work | Retain with draft or research planning material. |
| Retrospective editorial annotation | Records a later correction, export issue or acceptance decision | Use a separately authorized workbook entry, erratum or supporting record. |
| Draft classification | Identifies an abbreviated inquiry | Keep within the draft workflow. |
| Automation documentation | Records supervision, execution or finalization | Retain with the relevant historical test or run. Exclude from the official Runner feature. |

Model, effort, conversation ID and personal instructions belong in their dedicated fields. Resolve uncertainty about identity before finalization. Notes cannot replace missing metadata. Preserve lengthy bibliographies and alternative responses in appropriate supporting records.

The same circumstance can justify two different records. For example, an operator may explain a deliberate duplicate to the model and later record the archival disposition in Excel. The second entry should reflect the later decision. Automatically copying the first into the second would collapse those two dates and purposes.

<a id="specification"></a>

## Consolidated design specification

**Proposed scope · Official Runner only.** The [current template](../GC_GUIDELINES.md#official-35-prompt-grand-chronology-template) provides an optional location. The [Runner source](<../GC APPS/GC RUNNER/gc_runner.py>) supplies a useful editing pattern in `CHATGPT CUSTOM INSTRUCTIONS` and `MORE ABOUT YOU`. Their helpers can emit `NONE`, which would change the ordinary prompt.

| Property | Recommended behavior |
|---|---|
| Field and activation | A checkable **File → Include Notes** command controls one `NOTES:` section. |
| Default | Off for fresh state, older files without the feature and a different conversation. |
| Editor | When enabled, reveal a word-wrapped, scrolling multiline editor immediately below Additional ChatGPT Settings. |
| Off | Hide the entire row. Leave no reserved space, heading, `NONE`, extra whitespace or preview change. |
| On | Show the body in the preview. Place `NOTES:` and its first line after the last setting and before the timestamp. Preserve internal paragraphs. |
| Blank or ambiguous input | Omit an empty heading from preview. Block final Copy and Mark asked until corrected or disabled. Preserve the text for correction. |
| Persistence | Save enabled text only for a confirmed, unfinished conversation. Associate it with the exact operator-supplied conversation ID. |
| Disable or reset | Remove disabled text from saved state. Permit temporary undo in memory for the same conversation. Hard reset clears all note state. Reset progress retains eligibility only for the same unfinished conversation. |
| Timestamp | Keep the existing placeholder in preview. Generate all four time representations from one clock reading at each Copy. Preserve the terminal marker and summary request. |
| Compatibility | Preserve Prompts #1–#34, existing metadata order, supported settings and historical records. No automatic workbook transfer or changes to other applications. |

The File menu command is the sole new item visible when that menu is opened. This interpretation of “off” keeps the ordinary workspace unchanged while giving the operator a way to enable the feature. The proposed state rules require owner approval. The [current saved-state rules](<../GC APPS/GC RUNNER/README.md#saved-state-compatibility>) retain settings across progress resets, which makes simple reuse of profile storage risky for session-specific text.

An illustrative excerpt for a future authorized comparison follows. The timestamp placeholder represents the existing preview behavior.

```text
CONNECTOR SEARCH: OFF

NOTES: This session intentionally repeats an earlier inquiry to compare responses at a different reasoning effort.

(TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED)
```

Keep the note factual and limited to circumstances known before submission. It becomes part of the message seen by the model and may influence the summary. Omit private reminders, judgments about the preferred outcome, requests for additional analysis and information unsuitable for publication. A note cannot cure missing metadata, resolve uncertain attribution or confer official status. One multiline field is sufficient for the observed needs. There is little evidence for dedicated experiment or bibliography controls.

## Design alternatives and technical consequences

### Visibility and editing

| Approach | Ordinary session | Annotated session | Assessment |
|---|---|---|---|
| Continue preparing special blocks externally | No interface change | Requires transferring text and checking its location and timestamp separately | Reasonable if no further annotated sessions are anticipated |
| Always show a None/Custom row and disabled editor | Adds a caption, choices and a box | Familiar controls | Conflicts with the requested off state |
| Always show a collapsed Notes row | Adds one visible row | Easy to discover | Suitable only if an additional row is acceptable |
| Checkable File menu item with conditional inline editor | Main form is unchanged | Note remains visible while the operator reviews settings | **Preferred** |
| Separate dialog opened from a menu | Main form is unchanged | More space for long passages, but the operator must reopen it to edit | Reserve for a demonstrated need for lengthy entries |

The preferred design borrows word wrapping and editing behavior from the existing text boxes. It changes the method of activation. In Runner, `_radio_with_text` creates a two-line editor with a visible caption and None/Custom choices. A disabled copy of that widget would still occupy space. The proposed editor should appear below Additional ChatGPT Settings, visually separate from the account settings. Enabling it should scroll the editor into view and move keyboard focus there. Disabling it should remove the whole row and return focus to a visible control.

The two early notes contain three paragraphs apiece. The December note itself contains one sentence of 117 characters, followed by two separately labeled experimental paragraphs. A three- or four-line wrapping editor with vertical scrolling is a reasonable starting point for visual review. Let the right-hand preview show the complete result. Do not impose a character limit based on three examples. A concise first sentence should communicate the central fact independently.

### The output contract

Construct the optional section as a separate unit after the existing settings list. With Notes off, use the existing output path unchanged. With Notes on, omit leading and trailing blank lines, put the first substantive line after `NOTES: `, preserve internal paragraphs and supply a single blank line on each side of the section. The operator should enter the body only. Detect a pasted duplicate heading and show where to correct it. Preserve ordinary punctuation, accents and capitalization.

For example, a two-paragraph note could read as follows if both statements were independently established.

```text
NOTES: This conversation intentionally repeats an earlier inquiry on the same topic.

The earlier conversation used a different reasoning effort. Both records are being retained for comparison.
```

This example is illustrative. The heading appears once. No generated bibliography, separate experiment fields, boilerplate disclaimer or additional question is necessary. The final summary request remains the only request in the closing block.

### Saved state and conversation identity

The significant risk is accidental reuse. A personal preference can apply to many conversations. A statement about a particular attachment or duplicate can become false in the next one. The two Postmodern Music sessions demonstrate why matching on title and topic would be insufficient.

The [Runner implementation](<../GC APPS/GC RUNNER/gc_runner.py>) records edits in a shared state object, schedules a save after 400 milliseconds and saves immediately on close. Reset progress resets the checklist and current position. Hard reset replaces the state object. The loader preserves unknown keys. A future implementation must address what reaches disk during ordinary editing as well as what appears in the copied text.

| Event | Inclusion and persistence rule |
|---|---|
| Before the ID is known | Allow composition in memory. Show a warning inside the enabled editor that the text will be lost on exit. Require explicit association with the operator-confirmed ID before annotated Copy or Mark asked. Leave the existing off-state behavior intact. |
| Save or reload | Save enabled text and its exact ID together for an unfinished session. Restore only when the ID matches and the operator has confirmed the source. Never rely on topic, title or UUID syntax alone. |
| ID temporarily cleared or edited | Suspend inclusion immediately. Retain the previous text in memory during correction. Restore eligibility if the original ID returns. Block annotated final actions while identity is unresolved. |
| Different conversation confirmed | Discard the previous association and temporary recovery text. Start off with an empty editor. Never transfer text automatically, even between identical titles. |
| Notes switched off | Remove the text from the prompt and saved state immediately. Cancel pending writes that could restore it. Allow undo in memory for the same conversation until a change of identity, completion, Hard reset or close. |
| Progress reset | Retain an enabled note only for the same unfinished conversation. A reset after completion starts with Notes off. Preserve unrelated settings. |
| Completion or Hard reset | Clear the active association, inclusion flag, saved note and temporary recovery text. Preserve the submitted record through the ordinary archival workflow. |
| Close without completion | Save only an enabled note associated with the confirmed conversation. Discard disabled or unassociated text after warning about any unsaved composition. |

Recheck association at load and immediately before both final actions. A previous Runner version may preserve unfamiliar keys even when other details change. The operator remains responsible for source verification. Runner must never retrieve the ID. Disabling cannot retract clipboard contents or text already pasted into ChatGPT.

Keeping every note in memory until exit would simplify storage at the cost of losing unfinished work. The preferred design supports resumption for the same confirmed conversation. It creates no independent notes archive.

### Verifier interpretation and interoperability

The [Verifier 3.0.2 source](<../GC APPS/GC VERIFIER/gc_verifier.py>) distinguishes the raw 35th user block from extracted fields. Its `parse_prompt_35_meta` routine reads additional labels one line at a time, normalizes whitespace and assigns a value by key. These choices have specific consequences for free text.

| Input pattern | Expected result from source inspection | Design consequence |
|---|---|---|
| `NOTES: Intentional comparison.` | The same-line value becomes an extra field | Put the essential fact on the first line |
| A second paragraph of ordinary prose | Remains in the raw block, without automatic attachment to the parsed Notes value | Review the full prompt for completeness |
| Standalone `NOTES:` followed by unlabeled text | No same-line value for the extra-field expression | Avoid the early heading-only style in new output |
| A continuation beginning with `MODEL:` | A later extra value can replace the earlier parsed value | Identify collisions with settings labels before copying |
| A second `CONVERSATION ID:` line | Multiple ID fields produce an invalid status | Reject duplicate identity fields |
| A line declaring `SESSION PROFILE:` | Can change profile classification | Keep profile declarations out of Notes |
| An embedded ISO or Unix timestamp label followed by a value | A whole-block search can select it before the genuine terminal value | Check embedded timestamp fragments as well as line beginnings |

The technical distinction is important. Preserving a paragraph in the transcript and exposing that entire paragraph as one searchable Notes value are separate requirements. The proposed Runner feature can satisfy the former without promising the latter. If complete structured extraction becomes necessary, define that separately and test the Verifier’s raw block, parsed values and report exports. Existing optional Verifier use should remain optional.

Validation should be specific enough to permit ordinary prose such as “The earlier discussion concerned model selection.” It should identify the exact conflicting line in a pasted metadata block, retain the operator’s text for correction and avoid silent rewriting. A blanket prohibition on colons would interfere with legitimate titles and citations. Test role-like lines in each supported export format because a false turn boundary can affect the entire transcript.

### Operator review and release scope

The ordinary Copy action generates a new timestamp. The preview carries only a placeholder. An edit after copying changes the preview while leaving the old clipboard content intact. The operator must copy again and replace the unsent message. A small indication inside the enabled editor that the text has changed since the last copy would be useful if it can be shown without altering the off state. Runner cannot verify submission or determine whether the operator pasted the latest version.

The [Runner component rules](<../GC APPS/GC RUNNER/AGENTS.md>) require explicit approval for prompt changes. The [release policy](../GC_GUIDELINES.md#runner-and-verifier-release-versioning) classifies changes according to the supported contract. A compatible addition in the existing optional slot could support a minor release if the owner expressly accepts that interpretation. A break in the supported output or state contract requires a major release. A patch would misclassify a new capability. No version is assigned by this assessment. Shared interface conventions deserve review, while the proposed control concerns the official final prompt only.

## Acceptance criteria for a future change

1. Compare the off state against the existing form, preview and copied text using the same clock instant. Require identical output, including spacing, and unchanged Prompts #1–#34.
2. Exercise a short note and a multi-paragraph source description. Verify one heading, the original order of settings and one terminal timestamp with the exact archival marker and summary request. Repeat Copy with a later clock reading.
3. Test pasted text containing apparent metadata labels, role headings or a second timestamp. Prevent ambiguous output and explain the conflicting line without silently rewriting the note. Check compatibility with the Verifier’s parsing rules.
4. Test keyboard entry, narrow windows, enable and disable, reload, both resets, older state and two conversations sharing a title. Confirm that a previous note cannot enter a new conversation.
5. Obtain approval for the output and state rules before implementation. Document the optional field and its limits, then obtain visual acceptance before packaging. Keep workbook entries and later editorial notes independent.

**Evidence limits.** The application findings come from reading the source. No live state file, installed application, workbook, database or browser session was inspected. The transcript review used local preserved text. It did not compare exports with live conversations or independently verify the contents of the cited PDFs.

<a id="decision"></a>

## Final decision summary

| Status | Conclusion |
|---|---|
| Historical finding | The only literal example at turn 35 documents an intentional Extra Chat. Routine use in official topic sessions is unsubstantiated. |
| Recommended design | Offer one optional, default-off editor with conversation-specific storage and unchanged automatic timestamps. Deferral remains reasonable if no annotated sessions are expected. |
| Owner decisions outstanding | Approve or revise the menu placement, output format, handling of blank or conflicting text, association with the conversation ID, and clearing rules. Decide separately whether to authorize implementation. |
| Future validation | If authorized, verify off-state equivalence, ID changes, resumption, parser compatibility and visibility. Obtain owner acceptance of the interface before packaging. |
| Revision completed | The two assessment documents have been reconciled. No application, canonical document, workflow, version or archival record has been changed. |

The proposed behavior has not been implemented or tested.
