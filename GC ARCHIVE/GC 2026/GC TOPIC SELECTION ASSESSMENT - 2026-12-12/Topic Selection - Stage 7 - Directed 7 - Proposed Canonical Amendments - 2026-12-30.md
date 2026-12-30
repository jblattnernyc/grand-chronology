# Directed 7 · Proposed canonical documentation amendments · Withdrawn

> **Withdrawn December 30, 2026.** John Blattner adopted Directed 7 for optional Grand Chronology topic selection. He directed that its documentation remain exclusively in this side project. The withdrawal applies to the proposed changes to the root guidelines, user guide and agent instructions. The draft below is preserved as historical evidence. It grants no authority to implement changes. See the [Stage 7 decision](README.md#stage-7).

---

**December 30, 2026 · Review copy only · No canonical file has been edited**

[Implementation proposal](<Topic Selection - Stage 7 - Directed 7 - Implementation Proposal - 2026-12-30.md>) · [Definitive workspace template](<Topic Selection - Stage 7 - Directed 7 - Seven-Prompt Template - 2026-12-30.md>)

Each fenced Markdown passage is proposed insertion or replacement text. Links inside it are written for the future repository-root document. The surrounding placement notes stay in this review copy.

## 1. GC_GUIDELINES.md

Insert immediately before [CHAT FORMAT](../GC_GUIDELINES.md#chat-format), following the routine Sol policy. Leave the official chapters intact.

~~~~markdown
## OPTIONAL TOPIC SELECTION

On December 30, 2026, John Blattner adopted Directed 7 as the standard optional Grand Chronology topic-selection procedure. A settled topic may proceed directly to ordinary session preparation.

Directed 7 uses a separate planning conversation to identify a defensible primary topic (`x`) for the original inquiry. Follow the [seven planning prompts](USER_GUIDE.md#directed-7). The first prompt is the inquiry in the owner’s own words. Prompts #2–7 have fixed wording. Attach the current GC_GUIDELINES.md only with planning Prompt #5. Prompt #6 tests suitability for the original inquiry. Prompt #7 requests exact wording and ends the procedure.

The owner decides whether to use the recommendation. Planning does not establish research coverage, official status or archival eligibility. A planning conversation is separate from an official session and from a private draft. No planning exchange counts toward the 35 prompts. Any official investigation begins in a new conversation under the following rules, including the existing limited disambiguation allowance for Prompt #1.
~~~~

## 2. USER_GUIDE.md

In [section 4](../USER_GUIDE.md#4-before-starting-a-session), replace only the first numbered item beginning “Select a topic” with the following item.

~~~~markdown
1. Select a topic from the current research plan or established scholarly priorities. If its scope or wording is uncertain, you may first use [Directed 7](#directed-7). Skip planning when the topic is settled.
~~~~

After the generation-tree block at the end of section 4 and before [section 5](../USER_GUIDE.md#5-running-an-official-session), insert this subsection.

~~~~markdown
### Directed 7

[Optional topic selection](GC_GUIDELINES.md#optional-topic-selection) helps identify the primary subject (`x`). Open a fresh, unbranched planning conversation outside the Runners. Follow the [routine model policy](GC_GUIDELINES.md#routine-sol-model-policy). State the inquiry naturally, including any essential event, relationship, place or period.

Send one block at a time and wait for the complete response. Replace only the first block. Keep the literal `(x)` in #5 and #7. Send no headings, extra comments, private notes, earlier conversations or additional attachments.

**Prompt #1** · Replace the entire placeholder with your question.

```text
[Your original inquiry]
```

**Prompt #2**

```text
Could you please analyze the subject in depth?
```

**Prompt #3**

```text
What is the most formal and academically accepted term for this subject, if any?
```

**Prompt #4**

```text
Could you please analyze the terminology in depth?
```

**Prompt #5** · Attach [GC_GUIDELINES.md](GC_GUIDELINES.md) now.

```text
Based on the attached guidelines, what topic (x) would you recommend for my Grand Chronology project?
```

**Prompt #6**

```text
Could you please analyze this topic's suitability for my original inquiry in depth?
```

**Prompt #7**

```text
What exact wording should I use for the topic (x)?
```

**Stop after response #7.** Do not add clarification turns, regenerate answers, branch or extend the sequence. If interrupted, verify the conversation, branch, last completed response and settings before resuming. Pause if the attachment, identity or completeness is uncertain.

Compare the recommended wording with the original inquiry. Check its historical or scientific basis, scope and competing meanings. A descriptive subject may be defensible even if no standard technical term exists. If there is no clear recommendation, leave the result unresolved. The owner may accept, revise or decline the wording. Keep any owner revision distinct from the exact recommendation.

For a subsequent official session, start a new conversation with the selected subject in the Topic field. Exclude the planning dialogue and attachment. Keep the planning and research conversation IDs distinct. Resume the ordinary preparation checklist and follow the [official template](GC_GUIDELINES.md#official-35-prompt-grand-chronology-template). The existing controlled Prompt #1 allowance is unchanged.
~~~~

## 3. Root AGENTS.md

In [Required Session Workflow](../AGENTS.md#required-session-workflow), replace only item 1. Retain items 2–8 and the official definition of done.

~~~~markdown
1. Select a topic from the current research plan or established scholarly priorities. When the owner requests help selecting a primary topic, follow the [optional topic-selection policy](GC_GUIDELINES.md#optional-topic-selection) and [Directed 7 instructions](USER_GUIDE.md#directed-7). Keep planning separate from official research and private drafts. Do not require planning, extend the seven prompts or infer permission to initiate a conversation, export, place or index a record.
~~~~
