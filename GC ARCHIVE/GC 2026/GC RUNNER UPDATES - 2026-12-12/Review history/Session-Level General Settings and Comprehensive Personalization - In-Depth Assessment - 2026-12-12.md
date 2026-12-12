# Which ChatGPT Web settings belong in a Grand Chronology session?

> **Earlier review.** The [final assessment and closeout](<../FINAL ASSESSMENT AND CLOSEOUT - 2026-12-12.md>) supersedes the recommendations in this document. Its observations are retained for comparison.

**In-depth assessment for John Blattner · December 12, 2026**  
Regular Chat on chatgpt.com · Plus account · Runner 3.5.0 and Draft Runner 0.12.0-personal

## Decision

**Keep the current Prompt #35 structure. Both Runners can record the 21 in-scope settings as observed.** Two are General fields and 19 are ChatGPT Personalization fields. Model and Thinking effort remain separate selections above Settings. The web evidence does not justify adding Send message, Available reasoning levels or Persistent mode to either program.

The most consequential finding concerns **the values entered in the existing fields**. Starting from a fresh or hard-reset form, 19 of the 21 presets appear to match the observed configuration. The two exceptions are ChatGPT custom instructions and Nickname. Both appeared populated on the web. Both programs start with those fields set to None. The December 11 verification provides affirmative evidence that the saved instructions were correct then. The comparison with fresh presets does not establish an error in either current working file.

| Decision | Recommendation |
|---|---|
| Change the canonical metadata? | No. Retain the existing labels, grouping and order. |
| Update either application immediately? | No change is needed to record the configuration shown. Check the two text fields before relying on a newly initialized form. |
| What merits future Runner work? | If the objective is complete choice coverage for an included field, extend the Language selector in both programs. The current two-choice restriction was deliberate. The metadata already has a place for the selection. |
| What could change the decision? | Evidence that a new General control changes how an ordinary Chat session proceeds, a new ChatGPT Personalization value, or a supported choice the current form cannot faithfully represent. |

This report applies the owner’s clarification to the [release history](<Runner Release History and Prompt 35 Settings Decisions - 2026-12-12.md>) and [verified account inventory](<ChatGPT Web Settings and Options - Revised Runner Assessment - 2026-12-12.md>). It distinguishes the form’s scope, the available choices within that scope and the values used in a particular conversation.

## 1. Why the two settings pages require different decisions

**General is selective.** Ask what changes when the same user submits the same message in ordinary web Chat with the same model and effort. A preference that can change how ChatGPT handles that message warrants consideration. A preference that merely changes how the user submits the message or locates an option usually adds no information about the resulting session. The canonical form also preserves one explicit item of interface context, Language.

**Personalization is comprehensive within ChatGPT.** Record each applicable preference even if it is Off, blank, or never visibly exercised. A search permission or writing preference can matter to later comparisons. Requiring proof of use would selectively omit negative observations and make sessions harder to compare. Comprehensive coverage includes the four fields inside the ChatGPT editor. It does not require copying unrelated product settings, stored memories or personal images.

**The composer records the choice actually made.** A user can see several effort levels, select High and allow automatic reasoning behavior. These are distinct observations. Prompt #35 already records the selected effort and the applicable automatic preference. It cannot certify which internal operations occurred on a particular turn.

The [October 8 authorization](<../../GC GPT-6 ACTIVATION - 2026-10-08/Grand Chronology GPT-6 Activation Authorization - 2026-10-08.md>) separated choices, presets, stored values and output. The [November 29 assessment](<../../GC GPT-6.2 COMPATIBILITY REVIEW - 2026-11-29/GPT-6.2 Compatibility Assessment.md>) addressed the six-level filter. The [December 2 review](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/ChatGPT Web Settings and Grand Chronology Compatibility Assessment.md>) distinguished the returning Higher intelligence switch from the keyboard rule and filter already visible. The [current canonical template](<../../../../GC_GUIDELINES.md#official-35-prompt-grand-chronology-template>) incorporates the accepted result.

## 2. Five General controls, two metadata fields

The [General capture](../screencapture-chatgpt-settings-general-settings-2026-12-12-12_57_04.pdf) includes descriptions as well as values. These descriptions help distinguish a control over a request from a control over the interface. The examples below are analytical comparisons. No account settings were changed to test them.

| Web control and observation | What would change? | Decision for both Runners and Prompt #35 |
|---|---|---|
| App language · English | The menus and controls appear in a selected language. A reply can use a different language. | **Retain** the established `LANGUAGE` field as session context. |
| Send message · Enter | Enter can submit a message or insert a new line, depending on the selected shortcut. Once the same text is submitted, the shortcut adds no known processing instruction. | **Exclude.** A truncated prompt would be a protocol problem. Recording the keyboard preference would neither prove nor correct truncation. |
| Higher intelligence · On | The account describes automatic use of higher intelligence for a complex question. The potential decision occurs after a request arrives. | **Retain** the observed switch. Do not infer that it activated, particularly with High already selected. |
| Available reasoning levels · six checked | The user determines which levels may appear in supported pickers. Two users can display different lists and still choose High. | **Exclude** the list and count. Retain the actual effort in the composer fields. |
| Persistent mode · Off | The description refers to continuing long-running tasks. The evidence does not establish that this switch governs the ordinary 35-turn Chat workflow. | **Exclude** pending evidence of ordinary Chat applicability. A long conversation alone is insufficient. |

### Language is the narrow exception

[OpenAI’s language guide](https://help.openai.com/en/articles/8357869-changing-the-language-of-chatgpts-menus-and-controls) identifies App language as the language of menus and controls. The [September 26 authorization](<../../GC RUNNER CHATGPT PLUS SETTINGS REVISION - 2026-09-26/GC RUNNER CHATGPT PLUS SETTINGS REVISION - 2026-09-26 AUTHORIZATION PROMPT.md>) explicitly retained Language, as does the current contract. These facts support keeping the established field while limiting the claim attached to it.

If the future criterion becomes strictly **demonstrated effects on answer generation**, Language would be the first existing General field to reconsider. That narrower interpretation would change the accepted protocol. I recommend preserving the existing record of the interface language. For example, an English-language researcher using French menus should record the selected interface language even if the entire exchange is in English. Auto detect should be recorded as the selected mode without guessing which locale the browser resolved.

### Higher intelligence and the six-level filter

[OpenAI’s model guide](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) describes Higher intelligence for Business with Instant and says it is unavailable on Plus web. John’s [December 2 capture](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/screencapture-chatgpt-settings-general-settings-2026-12-02-15_16_26.pdf>) and December 12 evidence show the switch On. The account is the stronger source for what the user saw. The general documentation limits what can be inferred about its effect. Keep the On observation without extrapolating Business behavior to this Plus conversation.

The six checks were Light, Medium, High, Extra High, Max and Ultra. The documented regular Chat slider offered [Instant](<../Screenshot 2026-12-12 at 12.55.48 PM.png>), [Medium](<../Screenshot 2026-12-12 at 12.55.56 PM.png>) and [High](<../Screenshot 2026-12-12 at 12.56.03 PM.png>). Only Medium and High overlap. Treating the filter as the session choice would omit a real Chat option and introduce four unsupported alternatives for this observed slider. [OpenAI’s picker guidance](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) explains why model-specific choices may be narrower. Instant cannot be inferred from Light.

### Persistent mode and the limits of the evidence

[OpenAI’s long-running work guide](https://learn.chatgpt.com/docs/long-running-work) distinguishes making Persistent mode available from activating it for a Codex task. The web capture establishes that a switch existed. It does not establish its effect on a regular Chat request. Reopen this decision if OpenAI documents that connection or a regular Chat control explicitly indicates that a conversation runs under this preference. A general change in task duration would be inconclusive.

## 3. Personalization coverage, field by field

The [Personalization capture](../screencapture-chatgpt-settings-personalization-2026-12-12-12_57_29.pdf) spans two pages. The second page supplies four easily missed controls. The [ChatGPT editor](../screencapture-chatgpt-settings-personalization-2026-12-12-12_57_48.pdf) supplies four more fields behind one Edit button. Counting visible rows alone would produce the wrong total.

| # | Personalization field | December 12 evidence | What the record preserves |
|---:|---|---|---|
| 1 | Enable memory | Off | Permission to personalize through memory. This does not establish deletion of previously saved information. |
| 2 | Reference my writing style | Off | Whether earlier writing may inform style independently of explicit tone choices. |
| 3 | Base style and tone | Professional | The overall response style. Preserve the selected name. |
| 4 | Warmth | Less | An independent adjustment to friendliness. |
| 5 | Enthusiasm | Less | An independent adjustment to the energy of the writing. |
| 6 | Emoji | Less | A frequency preference. It cannot certify that no emoji appeared. |
| 7 | Visual answers | Simple | The presentation preference. It cannot determine whether a particular response included a visual. |
| 8 | Headers and lists | More | The selected structural preference, distinct from a prompt’s formatting instructions. |
| 9 | ChatGPT custom instructions | Populated | The full applicable wording. A version label alone cannot reconstruct it from the session. |
| 10 | Nickname | Populated | The actual profile text. The required USER identity has a separate purpose. |
| 11 | Occupation | Appears blank | Record `NONE` after confirming the field is empty. Never infer occupation from the research topic. |
| 12 | More about you | Appears blank | Preserve the independent field and any applicable multiline text. |
| 13 | Fast answers | Off | Preference for a response pathway described separately from the selected thinking effort. |
| 14 | Personalized suggestions | Off | A ChatGPT preference retained even if no suggestion appears during the session. |
| 15 | Reference record history | Off | Permission to draw on previous recording transcripts and notes. |
| 16 | Web search | On | Automatic web-search permission. Actual searches and citations require separate evidence. |
| 17 | ChatGPT Voice | Off | The documented ChatGPT capability within Personalization. Separate Voice-page options remain outside scope. |
| 18 | Space search | Off | Permission to search Space files. Preserve independently of former Library search state. |
| 19 | Connector search | Off | Permission to search connected sources. No connected-service inventory belongs here. |

### What comprehensive coverage means in the interface

The 19 fields consist of **nine switches, six choice menus and four text fields**. Both source catalogs match all six expanded Personalization menus in membership and order.

| Menu | Verified alternatives |
|---|---|
| Base style and tone | Default, Professional, Friendly, Candid, Quirky, Efficient, Cynical |
| Warmth, Enthusiasm, Emoji, Headers and lists | More, Default, Less in each of four separate menus |
| Visual answers | Default, Simple |

[OpenAI’s characteristics guide](https://help.openai.com/en/articles/20001038-characteristics-in-chatgpt) explains the three-way adjustments. Default is a positive selection. Substituting Less for Default or omitting a default selection would lose information. The four text fields use Runner’s None and Custom controls to express absence or supplied content. These local controls do not create eight additional web choices.

Three boundary cases deserve explicit treatment.

- **ChatGPT Voice stays.** The [October 1 change summary](<../../CHATGPT PLUS SETTINGS REVISION - 2026-10-01/CHANGE_SUMMARY.md>) retained this toggle while removing Enable Dictation after its move to the separate Voice page. Similarly, Personalized suggestions stays because it is an applicable ChatGPT Personalization preference even when its impact on a particular answer cannot be measured.
- **Manage and Add remain outside the form.** Manage opens memory information. The two reference-photo rows offered Add actions. [OpenAI’s image documentation](https://help.openai.com/en/articles/11084440-images-in-chatgpt) describes reference photos as reusable image inputs. Neither an Add button nor a stored image supplies a binary research preference. Do not record Off, embed personal images or copy the memory summary.
- **The target product matters.** The [Codex](../screencapture-chatgpt-settings-personalization-2026-12-12-12_58_07.pdf) and [Dot](../screencapture-chatgpt-settings-personalization-2026-12-12-12_58_24.pdf) editors share the page with ChatGPT. Their text has a different intended recipient. Retain only the ChatGPT editor in an ordinary Chat record.

## 4. Where an inaccurate record could still arise

### A correct form can produce the wrong session description

I compared the same 21 source presets in each program with the supplied web evidence. All 17 nontext selections matched. The two apparently blank profile fields correspond to None, giving 19 matches if both are confirmed blank. The two populated fields require deliberate inclusion. Model and effort also matched their fresh presets and are outside this count.

| Situation | Consequence for the record | Recommended check |
|---|---|---|
| Fresh state or Hard reset | Custom instructions and Nickname can both print `NONE` while populated on the web. | Confirm Custom and compare both emitted values with the account. Keep private text out of distributed defaults. |
| Reset progress or reopening a file | Explicit earlier selections can survive into a different conversation. | Compare the retained values with the new conversation before relying on them. |
| Custom mode with empty or whitespace-only text | The formatter emits `NONE`. Selecting Custom alone is insufficient. | Inspect the resulting Prompt #35 text. |
| Earlier state lacks the December 2 settings | Missing, blank or formerly unavailable entries may take the approved On and Off presets. | Confirm Higher intelligence and Personalized suggestions directly. A preset cannot establish a historical observation. |
| A switch disappears during a future rollout | The accepted interface offers only On and Off for those two switches. Neither accurately describes a verified absence. | Recheck the settled page and document the discrepancy. Resolve it before asserting a value. Preserve prior state and archived output. |

The [December 11 verification](<../../GC CUSTOM INSTRUCTIONS ASSESSMENT - 2026-12-11/IMPLEMENTATION_VERIFICATION.md>) confirmed all 860 characters of Version G in the account and both saved files at that time. It did not certify the nickname or future output. [OpenAI’s Custom Instructions guide](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) explains that updated instructions can apply immediately in existing conversations. The [project procedure](<../../../../USER_GUIDE.md#maintaining-and-verifying-custom-instructions>) therefore favors changing instructions between conversations. If they change mid-session, establish when the change occurred before describing the session. A final snapshot cannot establish that all 35 prompts used the final wording.

### Option coverage and validation are separate questions

The [Runner documentation](<../../../../GC APPS/GC RUNNER/README.md#current-session-behavior>) identifies Auto-detect and English as an owner-selected subset. The verified web list contains Auto detect and 66 named entries. Treating the two Auto spellings as the same choice leaves **65 additional named choices** unavailable through normal Runner selection. This is an actual limitation for other locales. It does not prevent an accurate English entry today.

Both programs preserve unfamiliar saved language strings. The [official migration test](<../../../../GC APPS/GC RUNNER/test_gc_runner.py>) includes Français. Preservation alone does not make a value selectable or establish that it matches the current regional options. French in Canada and French in France illustrate why a bare historical language name should never be assigned a region automatically.

The shared selection check covers model, effort, base style, Higher intelligence, Personalized suggestions and Visual answers. It does not compare Language, the other characteristic values or actual instruction text with the web account. **Successful copying cannot certify a complete match.** This is a limit of manual recording. No copying failure was demonstrated.

For a later authorized revision, I recommend offering the verified language list in both programs, preserving the current label `LANGUAGE`, existing English behavior and historical spellings. Keep English readily accessible. Verify that regional choices remain distinct after saving, reopening and generating the prompt. Use the [full dated menu](<ChatGPT Web Settings and Options - Revised Runner Assessment - 2026-12-12.md>) as a comparison point and recheck it before implementation.

Model coverage has a separate constraint. The account offered GPT-6.2, GPT-6 and a departing GPT-5.6 option. The [November 29 decision](<../../GC GPT-6.2 COMPATIBILITY REVIEW - 2026-11-29/CLOSEOUT.md>) authorized two selectable models. Retain that limit and the GPT-6.2 research generation. A change to eligible models requires a separate decision. The departing label supplies no reason to rewrite older GPT-5.6 Sol records.

## 5. Practical decision for the next session

1. **At the start**, confirm the ordinary Chat model and effort. Verify Language and Higher intelligence. Check all five Personalization groups, including the second page and the ChatGPT editor. Give particular attention to text retained or cleared by a reset.
2. **Before Prompt #35**, inspect the generated block against the actual session. Confirm the Assistant and Model entries agree. Check the full instruction wording, nickname and genuinely empty fields. Resolve any observed change in configuration before treating one value as representative of the session.
3. **When the web interface changes**, first classify the change. A new choice within an existing field calls for a menu comparison. A new persistent ChatGPT Personalization preference merits inclusion review. A new General control needs evidence that it governs regular Chat. A moved button or renamed heading may require no metadata change.

No present evidence warrants a Verifier, index, MCP, NLP, Autorunner, exporter or workbook change. A future language extension should be checked against existing readers before release. These recommendations do not amend the canonical protocol.

## Evidence and limits

I inspected the [official source](<../../../../GC APPS/GC RUNNER/gc_runner.py>) and [private Draft source](<../../../../GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py>) as text and parsed their declarations without running the programs. I compared their setting labels and order with the canonical template, their choices and presets with each other, and the presets with the observed account. I also checked the 34 official question texts and the private six-prompt selection against the template. The visible account evidence comes from the supplied captures and the earlier authorized ten-menu inspection. This analysis adds no new signed-in inspection, personal-state access, live behavior test or installed-application verification.
