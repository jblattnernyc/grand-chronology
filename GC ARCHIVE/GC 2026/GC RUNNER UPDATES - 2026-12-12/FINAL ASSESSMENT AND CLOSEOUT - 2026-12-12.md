# Grand Chronology Runner and ChatGPT Web

**Final compatibility assessment and closeout · December 12, 2026**  
Prepared for John Blattner · ChatGPT Plus · Regular Chat at chatgpt.com in Chrome on macOS

**Status — COMPLETE. Retain the current releases and Prompt #35.** The applications can represent the research configuration observed on December 12. The review found no change that warrants a new field, a revised prompt, an application release or a change of research generation.

This is the definitive assessment for this review. It supersedes recommendations in the five earlier reports. The [canonical methodology](../../../GC_GUIDELINES.md#official-35-prompt-grand-chronology-template) continues to govern official sessions.

## Decisions at a glance

| Component | Final disposition |
|---|---|
| [Grand Chronology Runner](<../../../GC APPS/GC RUNNER/gc_runner.py>) | Retain 3.5.0 and the official 35-prompt sequence. |
| [Private Draft Runner](<../../../GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py>) | Retain 0.12.0-personal, its six-prompt profile, fixed Notes and independent working state. |
| Prompt #35 | Keep **21 settings**. Record two General fields and all 19 applicable ChatGPT Personalization fields. Keep Model and Thinking effort above Settings. |
| Research configuration | Continue GPT-6.2 in regular Chat. High was selected. Retain the approved GPT-6 and GPT-6.2 model choices. |
| Other components | Retain Verifier 3.0.1. No changes to the index, MCP Server, exporter, workbooks, canonical documents or application guides. NLP and Autorunner development remain paused. |

## Why this review closes without a release

The [December 2 closeout](<../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/CLOSEOUT.md>) established the accepted baseline. The relevant question on December 12 was whether the owner’s ordinary web Chat had acquired a setting or selection that the baseline could no longer record faithfully. The desktop introduction of GPT-6.3 Astra prompted the review. The observed Chat menu still showed GPT-6.2 selected.

The owner clarified two different inclusion rules. **General is selective.** Retain preferences that govern the individual session, together with the established interface-language field. **ChatGPT Personalization is comprehensive.** Record the applicable switches, choices and text fields, including Off and verified empty values. Actual use of a capability during a particular answer is a separate question.

The proposal to expand from 21 to 24 settings is withdrawn. The proposal to offer all 67 language entries is also withdrawn. The [October 8 implementation record](<../GC GPT-6 ACTIVATION - 2026-10-08/IMPLEMENTATION STATUS - 2026-10-08.md>) documents that the owner had already reviewed a larger menu and directed retention of Auto-detect and English. The [November 29 closeout](<../GC GPT-6.2 COMPATIBILITY REVIEW - 2026-11-29/CLOSEOUT.md>) independently records the two-model decision. The departing GPT-5.6 menu entry does not reopen that decision or change earlier saved model labels.

## General and composer controls

| December 12 observation | Disposition | Basis |
|---|---|---|
| App language · English | Keep `LANGUAGE` | Preserve interface context and the two approved choices. [OpenAI’s language guide](https://help.openai.com/en/articles/8357869-changing-the-language-of-chatgpts-menus-and-controls) distinguishes menu language from reply language. |
| Send message · Enter | Exclude | Keyboard behavior governs submission. It provides no evidence about processing of the same submitted text. |
| Higher intelligence · On | Keep `HIGHER INTELLIGENCE` | The observed description concerns automatic handling of complex requests. Record the switch without inferring that any particular response received additional computation. |
| Available reasoning levels · six checked | Exclude | The checklist concerns picker visibility. The actual Chat effort is recorded separately. |
| Persistent mode · Off | Exclude | The evidence does not establish an independent effect of this switch on regular GPT-6.2 Chat. |

**Reasoning levels.** The General list contained Light, Medium, High, Extra High, Max and Ultra. The ordinary Chat slider showed Instant, Medium and High. Only Medium and High overlapped. Checking all six did not expose Max or Ultra in this Chat composer. [OpenAI’s Work and Codex guide](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) describes filtering the levels shown. The [model guide](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) identifies the thinking level selected for a Chat request as the control over thinking time. If a picker change alters the effort actually used, record that new effort. The effect of hiding an already selected level was not tested.

**Persistent mode.** OpenAI documents extended execution for [GPT-6.3 Astra in Codex and the Responses API](https://openai.com/index/introducing-gpt-6-3-astra/). The [activation instructions](https://learn.chatgpt.com/docs/long-running-work) distinguish enabling the desktop option from activating it for a supported task. An active persistent task can produce different results. No such activation was observed in ordinary web Chat. A 35-prompt conversation does not by itself establish persistent execution.

**Conflicting evidence.** OpenAI’s model guide described Higher intelligence as unavailable on Plus web. The [December 2 panel](<../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/screencapture-chatgpt-settings-general-settings-2026-12-02-15_16_26.pdf>) and [December 12 panel](<screencapture-chatgpt-settings-general-settings-2026-12-12-12_57_04.pdf>) both show it On. The account evidence establishes the visible value. Its actual effect under High remains uncertain. The same evidentiary limit applies to any assertion that the two excluded preferences could never influence output.

## Personalization and session accuracy

The nineteen fields comprise nine switches, six choice menus and four text fields. The six expanded menus matched both application catalogs in membership and order. The observations below describe December 12. They cannot substitute for the actual settings of another session.

| Group | Fields | Observed state |
|---|---:|---|
| ChatGPT memory | 1 | Enable memory Off |
| Writing | 1 | Reference my writing style Off |
| ChatGPT characteristics | 6 | Base style and tone Professional, Warmth Less, Enthusiasm Less, Emoji Less, Visual answers Simple, Headers and lists More |
| Custom instructions | 4 | ChatGPT custom instructions and Nickname populated. Occupation and More about you appeared blank. |
| Additional ChatGPT settings | 7 | Fast answers Off, Personalized suggestions Off, Reference record history Off, Web search On, ChatGPT Voice Off, Space search Off, Connector search Off |

Retain the distinction between ChatGPT Voice and [separate Voice-page preferences](<../CHATGPT PLUS SETTINGS REVISION - 2026-10-01/CHANGE_SUMMARY.md>). Codex and Dot editors have different intended recipients. Memory management, reference-photo actions, appearance, pets and account administration stay outside this form. Retired controls retain their historical meaning. Do not convert absence into Off.

**The practical risk is an inaccurate value in an existing field.** Fresh and hard-reset forms initialize both instructions and nickname to None. The [December 11 verification](<../GC CUSTOM INSTRUCTIONS ASSESSMENT - 2026-12-11/IMPLEMENTATION_VERIFICATION.md>) established that the 860-character Version G instructions matched the account and both saved files then. It did not verify the current nickname or every future prompt. Apply the [existing verification procedure](../../../USER_GUIDE.md#maintaining-and-verifying-custom-instructions) and record the actual full wording. This review requires no additional standing checklist.

## Evidence, validation and limits

- The source comparison found both Runner programs and their two regression-test files byte-identical to release revision `70a07df`. The 21-field Settings block matched the December 2 guidelines and the current root README. The maintained sources implement the corresponding official and draft sequences.
- The December 2 closeout reports 39 official and 21 private tests passed. The present review used source inspection and documentary checks. It did not rerun those suites, launch the programs, read personal state files or reverify the installed bundle.
- The evidence comprised five PNGs, seven pages across six PDFs and the earlier authorized read-only inspection of ten menus. No choices were activated, prompts submitted or existing conversations opened. No controlled output comparison was performed. This review supports a decision about metadata scope, with no claim of proven zero effect.
- Continue the existing practice of reviewing relevant changes as they appear. Reconsider the decision if ordinary Chat acquires a distinct execution mode, the filter governs reasoning beyond the recorded effort, or an applicable Personalization field or approved choice can no longer be represented.

## Closeout and preservation

John Blattner authorized consolidation and archival placement following acceptance of the no-change disposition. This record preserves the evidence behind that decision and distinguishes intentional exclusions from missing data. The accession destination is `GC ARCHIVE/GC 2026/GC RUNNER UPDATES - 2026-12-12`. Continuing application maintenance remains at the two active source locations linked above.

The final package contains this record, the eleven original captures and five earlier reports in **Review history**. The earlier reports retain their reasoning and original filenames. The only editorial changes to them are a supersession notice and adjusted local links. Checks covered the original capture hashes, report text, local references at the archival location and the expected inventory. No program, personal setting, canonical document or established archive record was revised. Publication remains a separate decision. Some captures contain personal account information.

### Review history

| Earlier report | Contribution to this decision |
|---|---|
| [Initial compatibility assessment](<Review history/Grand Chronology Runner and ChatGPT Web Compatibility Assessment - 2026-12-12.md>) | Distinguished the desktop release from ordinary web Chat. |
| [Technical analysis](<Review history/In-Depth Analysis - ChatGPT Web Settings and Grand Chronology - 2026-12-12.md>) | Examined source behavior, metadata risks and downstream readers. |
| [Account inventory and expanded menus](<Review history/ChatGPT Web Settings and Options - Revised Runner Assessment - 2026-12-12.md>) | Preserved menu choices, including the 67 language entries. |
| [Runner release history](<Review history/Runner Release History and Prompt 35 Settings Decisions - 2026-12-12.md>) | Reconstructed 22 dated official and 13 dated private entries for 2026. |
| [General and Personalization assessment](<Review history/Session-Level General Settings and Comprehensive Personalization - In-Depth Assessment - 2026-12-12.md>) | Evaluated the scope rule and the difference between presets and observed values. |

### Original capture inventory

The links retain the exact supplied filenames. SHA-256 values identify the original bytes for subsequent verification.

| Capture | Bytes | SHA-256 |
|---|---:|---|
| [Chat composer](<Screenshot 2026-12-12 at 12.55.29 PM.png>) | 151602 | `aab3eb4ca583301a78b106224062002e70cfba83fefd50515722bdb42b561bd3` |
| [Composer tooltip](<Screenshot 2026-12-12 at 12.55.40 PM.png>) | 160700 | `d5752b967688fe1557445bd118b10c6ab6af593b030c284db2a451894d8b82b9` |
| [Instant](<Screenshot 2026-12-12 at 12.55.48 PM.png>) | 160194 | `879031beb762e1e81e967a2fe7d78301ed53bad57a6c0e52cbf32c61c80794ef` |
| [Medium](<Screenshot 2026-12-12 at 12.55.56 PM.png>) | 160819 | `4dab57345c8c957e2bb71b55512317e5361a83a4a0fe68141d37a07b0d9c429a` |
| [High](<Screenshot 2026-12-12 at 12.56.03 PM.png>) | 159793 | `e90a7366c943127212c31f965638701ad655de16698ed8533e6b70bcf4e6a17b` |
| [Account](<screencapture-chatgpt-settings-account-2026-12-12-12_56_13.pdf>) | 249376 | `c7556c8c71032a684bb20d40d3e510f9efaf9e705ae561754f09901fe095b071` |
| [General](<screencapture-chatgpt-settings-general-settings-2026-12-12-12_57_04.pdf>) | 258355 | `b3c10d6d8b6f3620cbb21282052de19bc9c3a431f0fceb1498e1828d7583ebb9` |
| [Personalization · two pages](<screencapture-chatgpt-settings-personalization-2026-12-12-12_57_29.pdf>) | 576107 | `9cc2b574c124343db6310c24fd97f953b67d699b088f1392855164d8517dde61` |
| [ChatGPT editor](<screencapture-chatgpt-settings-personalization-2026-12-12-12_57_48.pdf>) | 355506 | `7b741877c320b53ef5cfe71491663fbfb4cccd29da73bdfe394262dc489bbe95` |
| [Codex editor](<screencapture-chatgpt-settings-personalization-2026-12-12-12_58_07.pdf>) | 192729 | `f6a351c7ce9680d576c56570384931709c7ad7e74c42a8a3865b1cffa5bee1ac` |
| [Dot editor](<screencapture-chatgpt-settings-personalization-2026-12-12-12_58_24.pdf>) | 212039 | `4b7e13537a98b357bad239ffd8b221024c79ab2ac078cdbb5c77f1fa936d968f` |
