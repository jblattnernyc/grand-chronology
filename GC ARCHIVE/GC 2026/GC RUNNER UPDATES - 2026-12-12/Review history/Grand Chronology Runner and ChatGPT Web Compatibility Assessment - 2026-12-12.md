# Grand Chronology Runner and ChatGPT Web compatibility

> **Earlier review.** The [final assessment and closeout](<../FINAL ASSESSMENT AND CLOSEOUT - 2026-12-12.md>) supersedes the recommendations in this document. Its observations are retained for comparison.

**Assessment for John Blattner · December 12, 2026**  
ChatGPT Plus on the web · GPT-6.3 Astra release review · Advisory decision

## Recommendation

**Keep Runner 3.5.0, Draft Runner 0.12.0-personal, and Verifier 3.0.1 unchanged. Continue the GPT-6.2 research program in Chat.** The December 12 captures show one new General setting relevant to this review, **Persistent mode**, switched off. The evidence supports leaving it outside Prompt #35. No other Grand Chronology application, workbook, or archive change is warranted.

**One check matters before the next session.** In Chat, open the thinking-effort control and select the label or arrow above the slider, such as **High ›**. Confirm the checked model, then confirm the effort separately. If the menu shows **GPT-6.2** and the slider shows **High**, the existing Runner preset fits. The five new screenshots show the effort choices but leave the model list closed. A preset or an earlier screenshot cannot establish the model for a new conversation. [OpenAI’s picker instructions](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)

## What changed and why it matters

### GPT-6.3 Astra and the Chat model

OpenAI’s [December 11 release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) place the staged GPT-6.3 Astra rollout in **Work and Codex**. A saved Astra choice can change in Work. The [model guide](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) separately identifies the **GPT-6.2** label in Chat with GPT-6.2 Sol and lists Instant, Medium, and High for Plus Chat. The desktop release therefore gives no reason to add GPT-6.3 Astra to the Chat form, rename the existing GPT-6.2 entry, or advance the archive generation.

The [December 2 menu](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/Screenshot 2026-12-02 at 3.25.20 PM.png>) showed GPT-6.2 checked. On December 12, the [opening composer](<../Screenshot 2026-12-12 at 12.55.29 PM.png>) shows **Chat** selected, **Work** separately available, and High displayed. The [tooltip](<../Screenshot 2026-12-12 at 12.55.40 PM.png>) identifies thinking effort. The next three images show [Instant](<../Screenshot 2026-12-12 at 12.55.48 PM.png>), [Medium](<../Screenshot 2026-12-12 at 12.55.56 PM.png>), and [High](<../Screenshot 2026-12-12 at 12.56.03 PM.png>). The [Account capture](../screencapture-chatgpt-settings-account-2026-12-12-12_56_13.pdf) confirms Plus. None of these images depicts a submitted exchange or identifies the model that answered one.

### General settings

Comparison of the [December 2 General panel](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/screencapture-chatgpt-settings-general-settings-2026-12-02-15_16_26.pdf>) with the [December 12 General panel](../screencapture-chatgpt-settings-general-settings-2026-12-12-12_57_04.pdf) gives the following results.

| Control | December 2 | December 12 | Implication for Prompt #35 |
|---|---|---|---|
| App language and Send message | English, Enter | English, Enter | Record English. The Enter preference governs keyboard input. |
| Higher intelligence | On | On | Retain the separate observed setting. Its position cannot establish automatic reasoning on a given turn. |
| Available reasoning levels | 6 selected | 6 selected | This filters choices shown in the picker. The closed menu does not identify six levels usable in Chat. Keep the three observed effort choices. |
| Persistent mode | Absent from panel | Off | Preserve the observation in this assessment. No new General field or fourth effort choice is justified. |

OpenAI’s [Work and Codex guide](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) explains that a model may offer fewer reasoning levels than the settings list. Its [Astra announcement](https://openai.com/index/introducing-gpt-6-3-astra/) describes Persistent mode for Codex and the Responses API. In the [desktop instructions](https://learn.chatgpt.com/docs/long-running-work), enabling the General switch exposes an infinity button. Selecting that button for Astra activates extended work on a single request and fixes reasoning effort while active. The web panel establishes that the preference is visible. Its effect on ordinary Plus Chat remains unverified. A conversation containing 35 individually submitted prompts does not require Persistent mode.

**Higher intelligence requires a qualification.** OpenAI’s [September 14 release entry](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) announced removal for Plus and Pro web users. Its [current model guide](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) also describes the switch as unavailable there. Both dated captures show it On for this account. Use the observed value while the switch is visible, without inferring that it changed the model or effort. If the switch disappears, neither an inherited On nor an invented Off is reliable. Both Runners currently require a binary choice. Resolve that discrepancy before finalizing affected metadata.

### Personalization and Custom Instructions

The [December 2 baseline](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/screencapture-chatgpt-settings-personalization-2026-12-02-15_17_06.pdf>) and [December 12 Personalization capture](../screencapture-chatgpt-settings-personalization-2026-12-12-12_57_29.pdf) agree on the settings already represented in both Runners.

| Group | Observed December 12 |
|---|---|
| Memory and writing | Enable memory and Reference my writing style both Off |
| Characteristics | Professional tone, Less warmth, enthusiasm and emoji, Simple visual answers, More headers and lists |
| Additional settings, page 1 | Fast answers, Personalized suggestions and Reference record history Off |
| Additional settings, page 2 | **Web search On** in the first row, followed by ChatGPT Voice, Space search and Connector search Off |

The Web search switch permits automatic search. Evidence that a specific answer used search is a separate question. [OpenAI’s search guide](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt)

The [ChatGPT editor](../screencapture-chatgpt-settings-personalization-2026-12-12-12_57_48.pdf) visually agrees with [Version G](<../../GC CUSTOM INSTRUCTIONS ASSESSMENT - 2026-12-11/ChatGPT Custom Instructions - Version G - 2026-12-11.txt>). Nickname shows John Blattner. Occupation and More about you appear empty. The [Codex Cloud](../screencapture-chatgpt-settings-personalization-2026-12-12-12_58_07.pdf) and [Dot](../screencapture-chatgpt-settings-personalization-2026-12-12-12_58_24.pdf) editors show placeholders. Keep those separate from the ChatGPT text. [OpenAI’s ChatGPT instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) identify the applicable editor.

The [December 11 verification](<../../GC CUSTOM INSTRUCTIONS ASSESSMENT - 2026-12-11/IMPLEMENTATION_VERIFICATION.md>) established an exact 860-character match across the account and both independently saved Runner settings on that date. Today’s visual review cannot repeat that exact comparison. Follow the [unified policy](<../../../../GC_GUIDELINES.md#unified-chatgpt-custom-instructions>) and [verification procedure](<../../../../USER_GUIDE.md#maintaining-and-verifying-custom-instructions>). Use Custom with the complete wording in effect. A Hard reset clears it and restores None. Reset progress retains it. Entering “Version G” alone would lose the wording.

## Application decisions

| Component | Decision and supporting evidence |
|---|---|
| [Runner 3.5.0](<../../../../GC APPS/GC RUNNER/gc_runner.py>) and [private Draft Runner 0.12.0-personal](<../../../../GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py>) | Retain GPT-6 and GPT-6.2, the GPT-6.2 / High preset, existing settings order and separate saved states. The [December 2 closeout](<../../GC GPT-6.2 COMPATIBILITY REVIEW 2 - 2026-12-02/CLOSEOUT.md>) records the installed official release and source-only draft release. Both cover the observed Chat settings within the [canonical form](<../../../../GC_GUIDELINES.md#official-35-prompt-grand-chronology-template>). |
| [Verifier 3.0.1](<../../../../GC APPS/GC VERIFIER/gc_verifier.py>) | Retain the optional structural checks. The metadata parser collects additional labels, while the message timestamp parser recognizes specific formats. This evidence contains no changed export to justify expanding the parser. A PASS cannot verify the model selected on the web. |
| [SQLite index](<../../../../GC TEXT FILES/GC INDEX/build_gc_text_index.py>) and [MCP Server](<../../../../GC APPS/GC MCP SERVER/src/gc_mcp_server/transcript_parser.py>) | No schema change, rebuild or service revision. Like Verifier, these parsers recognize bare message timestamps and the exact suffixes ` · gpt-6-thinking` and ` · gpt-6-2-thinking`. Do not predict a new suffix from a release name. |
| [GC NLP](<../../../../GC APPS/GC NLP/gc_nlp.py>) and [Autorunners](<../../../../AGENTS.md#paused-development>) | NLP’s Mark-format timestamp pattern still expects a bare timestamp. This preexisting retrieval limitation remains separate from the settings review. Both development pauses remain in force. |
| Generation, workbooks and preservation | The [November 29 application acceptance](<../../GC GPT-6.2 COMPATIBILITY REVIEW - 2026-11-29/CLOSEOUT.md>) and [cohort activation](<../../GC GPT-6.0 CLOSEOUT - 2026-11-29/CLOSEOUT.md>) were separate decisions. Keep GPT-6.2 active. Preserve prior records, workbook structure, exporter policy and direct human comparison requirements. |

## When to reconsider

1. **A new Chat choice or missing required control.** Capture the expanded model menu and applicable settings in the same Chat context. If the current form cannot describe the session accurately, resolve the mapping before proceeding. Never substitute the nearest model. Review both Runners together and preserve historical selections.
2. **Persistent mode affects ordinary Chat.** Reconsider the field if OpenAI documents that use or the account demonstrates a Chat-specific activation. Distinguish permission to show a control from actual activation. Determine whether effort can still be represented accurately before changing Prompt #35.
3. **Chat and Work converge on this account, or an export changes.** Revisit the [November 1 continuity analysis](<../../../../docs/GC CHAT CODEX MERGE ASSESSMENT - 2026-11-01/Full 35-Prompt Sessions on ChatGPT Plus After the Chat-Work Merge - 2026-11-01.md>). Check that one identifiable conversation preserves all 35 ordered exchanges, the intended response versions and the complete visible record. Use an authorized, representative export to test affected parsers if its format changes.

Under the [December 4 versioning rule](<../../../../GC_GUIDELINES.md#runner-and-verifier-release-versioning>), each application advances only for a qualifying change. A future backward-compatible model addition alone would ordinarily take Runner from 3.5.0 to 3.6.0. A change to the required output contract needs its own compatibility assessment. No version increment follows from this review.

---

**Evidence and limits.** Reviewed all five PNGs and seven pages across six PDFs supplied on December 12, selected project records and application source, and the linked OpenAI publications as accessed December 12, 2026. No live account, personal state, installed binary, export or database was inspected. No applications were run or modified. The account and profile captures contain personal information. This assessment remains in the untracked workspace, outside canonical Git backup and public release.
