# What belongs in Grand Chronology Runner and Prompt #35?

> **Earlier review.** The [final assessment and closeout](<../FINAL ASSESSMENT AND CLOSEOUT - 2026-12-12.md>) supersedes the recommendations in this document. Its observations are retained for comparison.

**Historical review and recommended ChatGPT Web settings policy**  
Prepared for John Blattner · December 12, 2026 · Assessment only

## Decision

**Retain the current 21 settings in Runner and Prompt #35.** The December 12 evidence supports two General fields and all 19 ChatGPT Personalization fields. Model and Thinking effort remain separate composer selections above Settings. The three other General controls do not warrant new fields.

I previously applied the requirement for comprehensive Personalization coverage to every General preference. John Blattner clarified that General is selective. This correction withdraws the 24-field proposal and the proposed rename of `LANGUAGE`. The [current template](<../../../../GC_GUIDELINES.md#official-35-prompt-grand-chronology-template>) already describes the observed session configuration.

| Area | Inclusion rule | Decision |
|---|---|---|
| General | Include a setting when it governs an individual regular Chat session. Preserve the existing interface-language field as documented session context. | Keep Language and Higher intelligence. Exclude Send message, Available reasoning levels and Persistent mode from both Runners and Prompt #35. |
| ChatGPT Personalization | Cover every applicable ChatGPT setting, including disabled switches and empty profile fields. A particular response need not demonstrate use. | Retain all 19 fields across five groups. Continue excluding other products’ editors and management actions. |
| Composer | Record the actual model and effort selected for the conversation. | The observed GPT-6.2 and High are already supported. |
| Available choices | Compare the choices for each included field with the account. Record the selected value in Prompt #35. | The language list warrants a separate Runner option review. The two-model approval remains in force. Neither issue adds a metadata field. |

The [December 12 account inventory](<ChatGPT Web Settings and Options - Revised Runner Assessment - 2026-12-12.md>) preserves the expanded menus and the full language list. The distinction matters because a menu can change even when the settings required for an individual session remain the same.

## 1. What the release history establishes

I reconciled the [official changelog](<../../../../GC APPS/GC RUNNER/CHANGELOG.md>) and [private Draft changelog](<../../../../GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/CHANGELOG.md>) with the relevant 2026 project records and source history. The tables cover all **22 dated official releases and 13 dated private releases in 2026**. Dates refer to changelog entries. Installation and archive dates sometimes follow later. The [December versioning review](<../../GC SOFTWARE VERSIONING STANDARDIZATION - 2026-12-04/Grand Chronology Application Versioning Assessment.md>) provides a separate check on the application histories.

### From a repeatable sequence to documented research conditions

The early 0.x labels describe overlapping work on templates, command-line generation, metadata and the graphical prototype. Version 1.0.0 on August 25, 2025 consolidated the guided workflow, identity, saved progress and copying. The October 2 CS50x milestone documents that lineage. The [project history, sections 6.4 and 7.1](<../../GC HISTORY/2026-7-12 16-8-6-A_History_of_the_Grand_Chronology_Project.md>) explains the research problem. When memory and instructions changed together, the surviving record could not isolate their individual effects. Recording independent settings improves later comparisons. It still cannot establish what caused a particular answer.

| 2026 date | Official version | Consequence for the record |
|---|---|---|
| Jan 2 | 2.0.0 | Expanded settings and multiline metadata. Language already used a limited choice of Auto-detect and English (US). The form was selective from the outset. |
| Feb 22 | 2.0.1 and 2.0.2 | Historical and provenance revisions. Neither supplies authority for another active setting. |
| Mar 5 | 2.1.0 | Updated GPT-5.4 support and narrowed Advanced to Web search, Canvas, ChatGPT Voice and Connector search. |
| Mar 20 | 2.2.0 | Restored Advanced Voice. Its later removal demonstrates that a previously restored control can retire again. |
| Apr 23 | 2.3.0 | Added GPT-5.5 and Fast answers. Prompt numbering was a local copying choice. It did not describe the ChatGPT account. |
| Jun 11 | 2.4.0 | Separated the model and intelligence level within the earlier structure. Clarified Unix time. |
| Jun 17 | 2.5.0 | Added Higher intelligence and Enable Dictation. Both later left General for different reasons. |
| Jul 10 | 2.5.1 and 2.5.2 | The first explored Local Ollama, subject qualification and completion checks. The second restored the compact ChatGPT workflow. Historical experiment fields carry no standing authority in the active form. |

The [earlier embedded source](<../../GC_GUIDELINES.txt>) and [April 27 snapshot](<../../GC_GUIDELINES_WITH_EMBEDDED_APP_SOURCE_2026-04-27.md>) preserve settings such as Code and earlier voice controls. Their evidentiary value is to explain older outputs. The [July 11 assessment](<../../CODEX GC ASSESSMENT 2026-07-11.txt>) proposed explicit schema and session-profile labels. Those proposals did not become mandatory web settings.

### Changes measured in the actual Prompt #35 formatter

I compared the labels emitted by `build_q35_block` and the field lists it references at each available official source revision from July onward. The count includes profile and instruction fields, excludes group headings, identity, model, effort, Notes and the timestamp, and counts a renamed setting once. It measures the fields available in the format. Some individual outputs can omit an unavailable control.

| Date | Version and Git revision | Fields | What changed |
|---|---|---:|---|
| Jul 10 | 2.6.0 · `746fe9c` | 25 | Added Appearance, Contrast, Accent color and Pet. Removed Advanced Voice. Supported GPT-5.5 and GPT-5.6 Sol. |
| Jul 20 | 2.7.0 · `ef6e853` | 24 | Replaced saved memories, browser memories and chat history with Enable memory. Added Suggested prompts. |
| Aug 3 | 2.8.0 · `8aea9fd` | 25 | Added Library search. Conversation UUID became part of identity and is excluded from this count. |
| Aug 7 | 2.9.0 · `d2ae08a` | 26 | Added Icon color while visible. |
| Aug 30 | 2.10.0 · `7b3a897` | 25 | Removed Icon color when it disappeared. |
| Sep 8 | 2.11.0 · `524f165` | 26 | Added Reference my writing style independently of memory. |
| Sep 24 | 3.0.0 · `78e6f4e` | 26 | Corrected the terminal timestamp and generated the four forms from one instant at Copy. The provisional 2.12 designation adds no separate accepted release. |
| Sep 26 | 3.1.0 · `261dc7a` | 20 | Removed six fields. Moved model and effort ahead of Settings. Revised labels, grouping and order. |
| Oct 1 | 3.2.0 · `8d78ff4` | 19 | Removed Enable Dictation. Fixed Assistant and Developer identities. Retained ChatGPT Voice. |
| Oct 8 | 3.3.0 · `c0cb1cf` | 20 | Added Layout and visuals, dropped Nerdy from style choices, updated order and activated GPT-6 support. |
| Nov 29 | 3.4.0 · `63fe344` | 20 | Changed Layout and visuals to Visual answers. Replaced Library search with independently stored Space search. Added GPT-6.2 alongside GPT-6. |
| Dec 2 | 3.5.0 · `70a07df` | 21 | Recorded Higher intelligence again and replaced Suggested prompts with Personalized suggestions. Both current observations have independent keys. |

The **26 → 20 → 19** reduction is the strongest evidence against simply collecting every preference that remains accessible. The **20 → 20** change in November is equally important. A stable field count can conceal both a straightforward rename and a change in meaning.

### Private Draft Runner

| 2026 date | Personal versions | Relationship to the official form |
|---|---|---|
| Jul 19 | 0.1.0, 0.2.0, 0.2.1 | Established and refined the six-prompt draft workflow, layout and completion behavior. |
| Jul 21, Aug 3, Aug 7 | 0.3.0, 0.4.0, 0.5.0 | Followed the memory consolidation, UUID and Library search, then Icon color. Counts were 24, 25 and 26. |
| Aug 30, Sep 9, Sep 24, Sep 27 | 0.6.0 through 0.9.0 | Followed Icon color removal, writing style, timestamp repair and the September reorganization. Counts were 25, 26, 26 and 20. |
| Oct 8, Nov 29, Dec 2 | 0.10.0, 0.11.0, 0.12.0 | Combined the October 1 and October 8 changes, then followed both model and settings revisions. Counts were 20, 20 and 21. |

The ten distinct Draft source versions available from 0.3.0 onward corroborate this sequence. The relocation at `33b9509` preserved 0.5.0. The [official](<../../../../GC APPS/GC RUNNER/gc_runner.py>) and [private](<../../../../GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py>) sources now agree on the settings. Maintain that agreement while preserving separate state, draft Notes and the nonofficial status of the private profile.

## 2. Which archived decisions still govern?

The [September 8 semantic contract](<../../GC PROTOCOL AND METADATA SEMANTIC CONTRACT/SEMANTIC_CONTRACT.md>) treats settings as manually reported information. Its older field order dates the record. The current guidelines control new output. Where a preliminary assessment, an attempted design and an accepted release differ, the final accepted behavior provides the baseline.

| Evidence | Decision and continuing significance |
|---|---|
| September 26 [owner authorization](<../../GC RUNNER CHATGPT PLUS SETTINGS REVISION - 2026-09-26/GC RUNNER CHATGPT PLUS SETTINGS REVISION - 2026-09-26 AUTHORIZATION PROMPT.md>), [field comparison](<../../GC RUNNER CHATGPT PLUS SETTINGS REVISION - 2026-09-26/ASSESSMENT.md>) and [implementation decisions](<../../GC RUNNER CHATGPT PLUS SETTINGS REVISION - 2026-09-26/IMPLEMENTATION_DECISIONS.md>) | Appearance, Contrast, Accent color and Pet moved outside the chosen scope. Canvas and Higher intelligence were absent from the observed form. These are different reasons for omission. The accepted 3.1.0 correction restored the familiar radio buttons and None/Custom editors after an attempted 4.0.0 redesign. |
| October 1 [change summary](<../../CHATGPT PLUS SETTINGS REVISION - 2026-10-01/CHANGE_SUMMARY.md>) and [closeout](<../../CHATGPT PLUS SETTINGS REVISION - 2026-10-01/CLOSEOUT.md>) | Dictation still existed on the separate Voice page. Its relocation justified removal. ChatGPT Voice remained under Personalization. A word shared by two labels does not establish equivalent controls. |
| October 8 [activation authorization](<../../GC GPT-6 ACTIVATION - 2026-10-08/Grand Chronology GPT-6 Activation Authorization - 2026-10-08.md>) and [closeout](<../../GC GPT-6 ACTIVATION - 2026-10-08/CLOSEOUT.md>) | Distinguish available choices, owner presets, saved representations and emitted values. This supports checking expanded menus even when the selected value looks unchanged. |
| October 21 [Verifier closeout](<../../GC RUNNER V3 UPDATE - 2026-10-21/Verifier 3.0.0 Official Closeout Report - 2026-10-21.md>) and October 30 [editorial closeout](<../../GC DOCUMENTATION EDITORIAL ASSESSMENT - 2026-10-30/CLOSEOUT - 2026-10-30.md>) | Despite its folder name, the former records Verifier 3.0.0. The latter clarifies the real USER requirement. Neither introduces a Runner preference. |
| November 29 [assessment](<../../GC GPT-6.2 COMPATIBILITY REVIEW - 2026-11-29/GPT-6.2 Compatibility Assessment.md>) and [accepted result](<../../GC GPT-6.2 COMPATIBILITY REVIEW - 2026-11-29/CLOSEOUT.md>) | The closed six-level count was insufficient to name the choices. The accepted form retained one actual composer effort. Two models were selectable. [Generation closeout](<../../GC GPT-6.0 CLOSEOUT - 2026-11-29/CLOSEOUT.md>) separately governed routine use. |
| December 2 [assessment](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/ChatGPT Web Settings and Grand Chronology Compatibility Assessment.md>) and [closeout](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/CLOSEOUT.md>) | Enter and six selected were visible but omitted. The release adopted two binary settings with owner presets of On for Higher intelligence and Off for Personalized suggestions. Earlier proposals for additional status choices do not govern the released switches. |
| December 11 [verification](<../../GC CUSTOM INSTRUCTIONS ASSESSMENT - 2026-12-11/IMPLEMENTATION_VERIFICATION.md>) and [closeout](<../../GC CUSTOM INSTRUCTIONS ASSESSMENT - 2026-12-11/CLOSEOUT.md>) | The 860-character Version G instructions matched the account and both working files at that check. Record the complete applicable text. The check does not certify all other profile values or future sessions. |

## 3. Recommended field decisions

### Composer and General

The [General capture](../screencapture-chatgpt-settings-general-settings-2026-12-12-12_57_04.pdf) and [expanded-menu record](<ChatGPT Web Settings and Options - Revised Runner Assessment - 2026-12-12.md>) establish what was presented to this Plus account. The page briefly displayed five selections before settling at six. The repeated observation resolves that discrepancy. A loading screen is weak evidence of removal.

| Control | What Runner should show | What Prompt #35 should record for the observed configuration |
|---|---|---|
| Model | Keep the approved GPT-6 and GPT-6.2 options. Retain the departing GPT-5.6 entry in dated evidence. | GPT-6.2, also matching the Assistant line. |
| Thinking effort | Instant, Medium, High for the documented Chat configuration. Recheck after a model change. | High. Record the actual selection once. |
| App language | Retain Language. Review the gap between the two approved options and the 67 observed entries independently of the metadata schema. | `LANGUAGE: ENGLISH` records the interface language. |
| Send message | Exclude. This governs which keystroke submits the input. | Omit. The choice of submission shortcut adds no information about how ChatGPT processes the submitted prompt. |
| Higher intelligence | Keep the observed On or Off switch when available. | `HIGHER INTELLIGENCE: ON` records a preference that may affect reasoning. It cannot establish that additional computation occurred. |
| Available reasoning levels | Exclude. The filter determines which choices may appear in supported pickers. | Omit both the count and the list. The conversation’s actual effort is recorded above Settings. |
| Persistent mode | Exclude. The available evidence concerns longer-running Codex work. | Omit even when Off. Reassess if verified evidence shows it governs ordinary web Chat sessions. |

**Language is a narrow precedent.** The canonical specification explicitly records the interface language. [OpenAI’s language guide](https://help.openai.com/en/articles/8357869-changing-the-language-of-chatgpts-menus-and-controls) distinguishes menu language from the language of the reply. The field documents the interface used for the session. It gives no basis to infer the response language or to include every other interface preference. English is already supported. To represent every verified language choice, expand the Runner selectors in a future authorized revision while retaining the existing output label.

Three distinctions prevent misleading records.

1. **Availability and selection.** [OpenAI’s picker guidance](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) explains that a model can offer fewer levels than General lists. The photographed [Instant](<../Screenshot 2026-12-12 at 12.55.48 PM.png>), [Medium](<../Screenshot 2026-12-12 at 12.55.56 PM.png>) and [High](<../Screenshot 2026-12-12 at 12.56.03 PM.png>) positions establish the Chat choices. Instant is absent from the filter. Mapping it to Light would invent an equivalence.
2. **Observation and effect.** [OpenAI’s model guide](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) describes Higher intelligence as unavailable on Plus web. The [December 2 capture](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/screencapture-chatgpt-settings-general-settings-2026-12-02-15_16_26.pdf>) and December 12 evidence show it On. Preserve the observation and leave its effect unresolved. [OpenAI’s long-running work guide](https://learn.chatgpt.com/docs/long-running-work) describes enabling Persistent mode and activating it in desktop Codex. That documentation provides no basis to claim an ordinary web Chat ran persistently.
3. **Visible model and approved generation.** The [December 2 model menu](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/Screenshot 2026-12-02 at 3.25.20 PM.png>) showed GPT-5.6 Sol. The December 12 menu showed GPT-5.6. Preserve both historical spellings without assuming equivalence. Keep GPT-6.2 active. Neither a departing choice nor a desktop GPT-6.3 announcement warrants reopening a cohort or introducing another regular Chat model.

### ChatGPT Personalization

**Retain all 19 fields in both forms.** The [two-page Personalization capture](../screencapture-chatgpt-settings-personalization-2026-12-12-12_57_29.pdf), [ChatGPT editor](../screencapture-chatgpt-settings-personalization-2026-12-12-12_57_48.pdf) and six expanded style menus support the current structure. The following values describe the observation date. Verify them for each conversation.

| Group | Retain and record | Why keep these distinct? |
|---|---|---|
| ChatGPT memory · 1 | Enable memory Off | The present switch supersedes three older controls. It cannot reconstruct their individual states. |
| Writing · 1 | Reference my writing style Off | Independent of memory and the explicit tone selections. |
| ChatGPT characteristics · 6 | Base style and tone Professional, Warmth Less, Enthusiasm Less, Emoji Less, Visual answers Simple, Headers and lists More | The six current choice lists agree with the programs. A formatting preference cannot prove that a response contained or omitted particular elements. |
| Custom instructions · 4 | Full ChatGPT custom instructions, actual Nickname, Occupation and More about you. The first two appeared populated and the latter two blank. | Follow the [instruction procedure](<../../../../USER_GUIDE.md#maintaining-and-verifying-custom-instructions>). Use the established `NONE` convention for verified empty fields. A nickname cannot substitute for USER. Keep personal text out of software defaults. |
| Additional ChatGPT settings · 7 | Fast answers Off, Personalized suggestions Off, Reference record history Off, Web search On, ChatGPT Voice Off, Space search Off, Connector search Off | Record each permission or preference separately. For example, Web search On cannot establish that the assistant searched or cited a source. |

## 4. Explicit exclusions

| Exclude from active Chat settings and new Prompt #35 records | Treatment and reason |
|---|---|
| Appearance, Contrast, Accent color and Pet | Preserve the September scope decision. A dedicated appearance or pet page can remain accessible without entering the research record. Icon color was separately removed in August. |
| Separate Voice page, including Enable Dictation, and former Advanced Voice | Preserve the October distinction. Dictation concerns input on a separately excluded page. Retain the distinct Personalization toggle ChatGPT Voice. |
| Canvas, Code and other absent historical controls | Keep historical labels interpretable. Reconsider only after current account evidence establishes a relevant control. Omission cannot be converted to Off. |
| Saved memories, browser memories and chat history as three additional switches | Preserve supported historical state and the approved migration behavior. Never expand one observed Enable memory value into three inferred observations. |
| Suggested prompts, Library search, Layout and visuals, Nerdy and superseded headings | Keep earlier labels and choices in their historical context. Do not duplicate current fields. Retiring About You and Record Mode as headings did not retire the underlying profile and record-history values. |
| [Codex](../screencapture-chatgpt-settings-personalization-2026-12-12-12_58_07.pdf) and [Dot](../screencapture-chatgpt-settings-personalization-2026-12-12-12_58_24.pdf) instruction editors, Work selectors and product-specific settings | Keep separate product context out of ordinary Chat instructions. Codex has an explicit precedent. Extending that principle to Dot is my recommendation. Placeholder text provides no evidence of an active instruction. |
| Reference photos, Add, Manage, memory summaries and Use default | An action has no lasting On or Off value of its own. Exclude personal images and memory contents. Record the resulting in-scope setting only when observed. |
| Account identity details, plan administration, payment, security, privacy administration and connected-service inventories | Keep the account tier in dated evidence where useful. Omit private account details, connection lists and unrelated preferences. Preserve required USER and the in-scope search toggles. |
| Runner display, checklist, shortcuts, copying preferences, exporter settings, local runtime fields and inferred backend activity | These describe local tools, other workflows or unobserved processes. No extra Prompt #35 settings follow from them. Historical Local Ollama provisions remain confined to their documented scope. |

**Keep the inventory separate from the session record.** Preserve the filter’s checked names, counts, keyboard choices, Persistent mode observation and model departure notice in the dated web review. They require no additional Runner widgets, saved-state keys or Prompt #35 lines.

## 5. How to keep future records accurate

1. **Verify before a new session and again before Prompt #35.** Compare regular Chat, General and both parts of Personalization with the dated inventory. Expand changed or uncertain menus after loading settles. If an option disappears, establish whether it moved, changed name or ceased to be available. If a setting changes during a session, document the known timing separately and resolve any ambiguity before finalizing Prompt #35. Keep the private draft’s fixed Notes intact. A final screenshot cannot describe every earlier turn.
2. **Decide whether a change affects choices, meaning or scope.** A newly available language changes a menu. A genuinely new preference may change the template. A control moved to an excluded page warrants a scope review. Retain the earlier comparison and record the effective date of any accepted revision.
3. **Protect existing state.** Visual answers retained `layout_visuals`. Space search uses `adv_space_search` independently of `adv_library_search`. The current `observed_higher_intelligence` and `personalized_suggestions` are independent of `higher_intelligence` and `suggested_prompts`. Apply that same care to new fields. Preserve the existing December 2 preset rules. A started file missing a newly introduced observation should prompt for confirmation before completion. Never supply historical facts from today’s presets.
4. **Validate any future option change.** Check regional language variants, a retired model and an unrecognized saved value. Verify round trips through both programs and confirm older records remain readable. Preserve title, UUID, actual USER, complete instructions, prompt order, timestamp and closing request.
5. **Keep review and deployment separate.** No settings-schema change is indicated. A future language-menu expansion or change to model eligibility would require a separate decision. The [December 4 model-transition assessment](<../../GC SOFTWARE VERSIONING STANDARDIZATION - 2026-12-04/OpenAI Model Transitions and Version Decisions for Runner and Verifier.md>) supports independent version decisions for Runner and Verifier. Apply the [release versioning policy](<../../../../GC_GUIDELINES.md#runner-and-verifier-release-versioning>) to the accepted output changes. Preserve the historical contracts and transcripts unchanged.

### Impact on other applications

The [Verifier](<../../../../GC APPS/GC VERIFIER/gc_verifier.py>) requires no change for the current form. If additional languages become selectable, check their representation in both Runners and verify that readers preserve them. The [index schema](<../../../../GC TEXT FILES/GC INDEX/gc_schema.sql>) and [MCP reader](<../../../../GC APPS/GC MCP SERVER/src/gc_mcp_server/index_store.py>) need no new field unless a separate requirement calls for structured queries by preference. Leave NLP and Autorunner development [paused](<../../../../AGENTS.md#paused-development>). No exporter, workbook, database rebuild or generation transition follows from this recommendation.

### Evidence limits

This review covers the release entries, available source revisions and related historical decisions identified above. Early behavior relies on dated documents and embedded snapshots where a separate source revision was unavailable. The source comparison examined formatting logic without executing the applications. It did not inspect personal saved files or independently verify installed bundles. The account evidence comes from the 11 supplied captures and the authorized December 12 menu inspection. Unselected combinations and future availability remain unverified. A manually maintained Runner can document a checked configuration at a specific time. Continuous synchronization would require a separate design and authorization.
