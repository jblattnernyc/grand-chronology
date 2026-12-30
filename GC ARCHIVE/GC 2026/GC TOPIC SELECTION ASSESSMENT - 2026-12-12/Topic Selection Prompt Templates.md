# Topic selection prompt templates

> **Version 0.2 · Earlier proposal.** Originally labeled Experimental Version 1.0. The instructions below are preserved for reference. For the current proposal, see the [Version 1 assessment and short prompts](<Topic Selection Assessment - Version 1.md>). See also the [Version 0 recommendations](<Topic Selection Recommendations - Version 0.md>).

**Grand Chronology Topic Selection Protocol — Version 0.2**  
December 12, 2026 · Optional preliminary research

[Method and worked examples](<Proposed Topic Selection Protocol.md>) · [Trial register](<Topic Selection Experimental Evaluation.md>) · [Historical assessment](<Grand Chronology Topic Selection Assessment.md>)

Open a separate planning conversation. Copy one block at a time, replace bracketed text and wait for the answer. Keep numbering and instructions outside the copied prompt. Record your original interest before reading recommendations.

> I want to understand ___. A study that never addressed ___ would leave my question unanswered.

| Starting point | Use | Attach [GC_GUIDELINES.md](../GC_GUIDELINES.md) |
|---|---|---|
| Two expressions for an already defined subject | [Five prompts](#five-prompts) | At A3 |
| Uncertain historical subject, name or scope | [Seven prompts](#seven-prompts) | At C5 |
| A material question remains at C7 | [Nine prompts](#nine-prompts), consisting of C1–C7 plus C8–C9 | At C5 only |

## Five prompts

### A1 · Compare meanings

```text
I want to study [intended meaning]. Do “[term A]” and “[term B]” refer to the same subject in this context? What is the difference?
```

### A2 · Examine usage

```text
Which expression is better supported by historical and academic usage? Please analyze in depth and identify the sources supporting your conclusion.
```

If the alternatives lead to different research questions, switch to C1 as soon as the difference becomes clear, using what you learned. Record the change of procedure. Do not force a choice between distinct subjects.

### A3 · Choose the wording

Attach the current guidelines with this question.

```text
Based on the attached guidelines for my Grand Chronology project, which expression should I use as the topic (x)?
```

### A4 · Check the choice

```text
Could you please analyze your recommendation in depth, including its compatibility with the 35-prompt template and any risk of changing my intended meaning?
```

### A5 · Final recommendation

```text
What should the final topic (x) be? Please give the exact wording, the opening question and the decisive reason for your choice.
```

## Seven prompts

### C1 · Initial inquiry

```text
What is [initial subject of interest]?
```

For a past event, “What was” is also suitable here in the planning chat. If a particular element must remain central, state it in this opening turn.

### C2 · Investigation

```text
Could you please analyze it in depth?
```

### C3 · Terminology

```text
What are the most formal, historically accurate, and academically accepted terms for it?
```

### C4 · Compare alternatives

```text
Could you please analyze these terms in depth, including their historical usage, academic acceptance, and conceptual distinctions?
```

Check whether the cited evidence supports the proposed term itself or only the underlying phenomenon. If the assistant has supplied a descriptive phrase, record it as such.

### C5 · Project recommendation

Attach the current guidelines with this question. Include a relevant queue entry or earlier opening if you want it compared.

```text
Based on the attached guidelines for my Grand Chronology project, what should the topic (x) be?
```

### C6 · Critical review

```text
Could you please analyze your recommendation in depth, including its compatibility with the Grand Chronology template and any potentially superior alternatives?
```

Compare the answer with the sentence you completed before C1. Consider whether an excellent answer could still omit the essential element.

### C7 · Decision

```text
What should the final topic (x) or topics (x) be, taking into consideration my original research interest?
```

Stop if the recommendation is adequate for an owner decision. If multiple topics are proposed, establish what each would contribute. If a crucial source is missing, deferral is a valid outcome.

## Nine prompts

Start with [C1–C7](#seven-prompts) exactly as above. Continue in the same planning chat without repeating them.

### C8 · Resolve one outstanding issue

```text
Could you please critically reassess your recommendation, specifically addressing [unresolved issue]?
```

Possible substitutions include “whether the proposed history could omit Usenet entirely,” “whether the evidence establishes a demonstration” or “whether the dates belong only in the opening question.” Choose the objection that matters to your inquiry.

### C9 · Final resolution

```text
What should the final topic (x) or topics (x) be?
```

## Record the owner’s decision

Use one entry per retained subject in the [evaluation record](<Topic Selection Experimental Evaluation.md#case-record>). Record a deferral once if no subject is ready. The owner can accept, revise, split, defer or decline a recommendation.

The planning answers do not count toward a draft or an official session. Begin any subsequent research in a separate conversation. Official Prompt #1 always uses “What is …?” An approved opening qualifier may be prepared manually outside Runner. Keep the repeated subject stable for Prompts #2–33. Leave actual conversation identity, settings and timestamp to the subsequent session.
