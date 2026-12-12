# The December 11 Custom Instructions decision

[Package guide and source locations](README.md)

**Grand Chronology · December 11, 2026 · Source analysis for John Blattner**

[HTML edition](December%2011%20Conversation%20-%20P10%20and%20P12%20-%202026-12-11.html) · [Source conversation](20261211-1508-ChatGPT-Compare%20Custom%20Instructions%21.md) · [Version catalog](ChatGPT%20Custom%20Instructions%20-%20Version%20Catalog%20-%202026-12-11.md) · [Comparative analysis](Custom%20Instructions%20-%20Comparative%20Analysis%20-%202026-12-11.md) · [Response measures](Response%20measures.md)

## Decision in brief

Revision 1.5 · On December 11, 2026, John Blattner adopted P10 verbatim as Version G for the ChatGPT web account and waived Stage 2 experimentation. P12 was not selected. The live ChatGPT web field and the separate saved settings for Runner and Draft Runner matched G. F remains the last wording in the reviewed sessions. [Implementation verification](IMPLEMENTATION_VERIFICATION.md).

[Version G · exact text](ChatGPT%20Custom%20Instructions%20-%20Version%20G%20-%202026-12-11.txt) · [Evidence register](Evidence%20register.md)

## 1. What the record establishes

The local export contains ten user prompts and ten assistant responses. It is a discussion of account settings, separate from the official 35-prompt research series. The user quotes the existing instructions at line 14 and records them again at line 346. Both passages match F exactly. The heading “CHATGPT CUSTOM INSTRUCTIONS UPDATE” describes the subject of the discussion. The accompanying settings block still contains F.

| Text | Role in this record | Source lines | Characters |
|---|---|---|---:|
| F | Owner’s starting text and closing settings | 14, 346 | 812 |
| P6 | Owner’s proposed revision | 18 | 805 |
| P7 | First complete assistant alternative | 73 | 831 |
| P8 | Qualified accuracy and subject-specific prior knowledge | 175 | 851 |
| P9 | Personal clauses joined, image wording revised | 227 | 860 |
| P10 | Reordered recommendation, final answer and summary | 254, 301, 437 | 860 |
| P12 | Later assessment proposal | Absent from the conversation | 861 |

The three occurrences of P10 are identical. They show that the recommendation stabilized within one discussion. They count as a single recommendation. No answer was generated under a documented P10 or P12 condition in this file. The final summary also says that no account setting was changed. The record establishes neither subsequent adoption nor the current live account state.

The closing metadata identifies GPT-6.2 with High thinking effort, Professional tone, Simple visual answers and web search enabled. Memory and writing-style reference are recorded as disabled. The nickname was populated while occupation and biography were empty. These settings matter because an apparent difference in style or personalization could have several explanations. A response to a request about preferences also has direct access to the preferences quoted in the request.

## 2. How the recommendation developed

### The opening proposal combined two independent edits

F treated factual, historical, scientific and mathematical accuracy as a single list. P6 elevated factual accuracy into a separate sentence. At the same time, it placed an exception after the prohibition on inferring personal characteristics. The first response favored F’s distinction between inference and use. Its proposed P7 retained that distinction and changed only F’s accuracy sentence.

P7 is a useful historical comparison because it is close to F. It places the disciplines under factual accuracy by using “including.” It does not contain “where applicable.” It therefore cannot substitute for a direct test of the final accuracy language.

### The gaming example changed the question

At line 80, the owner explained that routine questions about video games had elicited formulas. The relevant distinction is between **whether a statement is correct** and **whether a mathematical representation helps answer the question**. An instruction can set a high standard for mathematics without asking for a mathematical treatment of every topic.

At line 93, ChatGPT suggested requiring technical terminology, formulas and methodological discussion to be both relevant and necessary. The owner rejected that clause at line 108. This was an important limit on the proposed remedy. A useful example may be optional. A glossary term may clarify a historical dispute even when ordinary prose could convey its outline. A general necessity test might discourage both.

The resulting common clause, first restated on its own at line 117, is narrower.

> Prioritize factual accuracy. Maintain historical, scientific, and mathematical accuracy where applicable.

“Where applicable” qualifies the subject matter. It does not direct the assistant to prefer prose, limit notation or explain why an equation is useful. That is its strength as a general account instruction and its limitation as a remedy for unwanted formulas.

### The concern about “such information” was a question of scope

At line 182, the owner asked whether a separate sentence could disconnect “such information” from its antecedent. F’s preceding sentence is close enough to identify the intended list. P6 creates the larger interpretive problem because “unless” can be read as permitting inference when a fact is disclosed. Disclosing one fact does not authorize guesses about other facts.

P10 uses a semicolon to keep the two operations distinct within one sentence. Its punctuation links them visually, while “such information” points back to the five named categories. P12 uses two sentences and repeats the category in broader language, “personal details about me.” That wording is easier to read independently, although “personal details” may cover more than the original list. P10 thus has a genuine advantage in precise reference. P12 has an advantage in making the second sentence self-contained.

For example, “I have never studied calculus” can justify explaining a derivative without assuming prior coursework. It supplies no evidence about the reader’s age, occupation or intelligence. In an unrelated question about the origin of a musical genre, that same disclosure may have no bearing on the answer. This is the distinction a trial should examine.

### The last revisions were mainly editorial

P8 replaces “prior background knowledge” with “prior knowledge of the subject.” The new phrase more clearly identifies what the reader may be unfamiliar with. P9 joins the personal clauses and recasts carousels as an example of image presentation. The visual exception still depends on an explicit request. Neither edit establishes stronger compliance.

P10 rearranges P9’s ten sentences without changing a word. Read against P9, their order is 2, 3, 1, 4, 6, 9, 7, 8, 5, 10. P10 puts accuracy first, groups tone and language, moves explanatory clarity closer to assumptions about the reader, and leaves unsolicited endings last. This is a strong editorial arrangement. The conversation itself cautions at line 264 that reordering is unlikely to produce a substantial behavioral change.

## 3. Choosing between complete versions

| Decision point | F | P10 | P12 |
|---|---|---|---|
| Evidence | Filed operational wording | ChatGPT recommendation | Assessment recommendation |
| Opening | Tone | Accuracy | Tone |
| Accuracy | One unqualified list | General rule first, followed by a qualified domain rule | Same two sentences after tone |
| Reader knowledge | Prior background knowledge | Prior knowledge of the subject | Retains F |
| Personal context | Two sentences with “such information” | Linked clauses with “such information” | Two sentences with “personal details about me” |
| Images | Images or image carousels | Images, including image carousels | Retains F |
| Closing offers | Prohibited when unsolicited | Identical to F | Identical to F |
| Exact sentences retained from F | 10 of 10 | 5 of 10 | 8 of 10 |
| Words and characters | 116 / 812 | 122 / 860 | 122 / 861 |

Word counts use whitespace-separated units. Character counts include spaces and punctuation. Sentence matching ignores position but requires identical wording and punctuation after splitting at sentence boundaries. Joining two clauses changes the match count even when both ideas survive.

**For a general-purpose account**, P10 has the clearest thematic organization and a more precise description of subject knowledge. **For continuity with Grand Chronology**, P12 changes fewer passages. The one-character difference between the candidates is immaterial. Neither has demonstrated superior factual accuracy. The owner selected P10. Its comparative performance remains untested.

## 4. What the historical results can and cannot establish

F appears in 88 filed records, including 34 topic records and 52 drafts. The remaining two are an extra chat and a protocol-error record. This is substantial evidence of use. The collection supplies no experimental comparison with the December candidates.

The archived gaming examples make the presentation problem concrete. The [Game AI conversation](../../../GC%20TEXT%20FILES/GC%20GPT-5.6/GC%20AI/20260922-1536-ChatGPT-Game%20AI%20Definition.md) contains 294 paired display blocks in 26 of its first 33 answers. The same version F appears in [GTA Clones](../../../GC%20TEXT%20FILES/GC%20GPT-6/GC%20VIDEO%20GAMES/20261128-1933-ChatGPT-GTA%20Clones%20Explained.md) and [GTA music](../../../GC%20TEXT%20FILES/GC%20GPT-6/GC%20VIDEO%20GAMES/20261128-1934-ChatGPT-Explain%20GTA%20music.md), which have no such blocks in the corresponding answers. The model generation and topic also differ. The December conversation does not identify the particular gaming discussions that prompted the complaint.

A conceptual inventory of perception, world representation, decision-making and action can be written as a list. A plus sign between those components can imply a quantitative relationship that the explanation never establishes. By contrast, a [radio countdown](../../../GC%20TEXT%20FILES/GC%20GPT-6.2/GC%20MUSIC%20-%20RADIO/20261209-1754-ChatGPT-Indie%20Rock%20Radio%20Countdowns.md) example shows how a proposed ranking rule maps first place to 40 points and fortieth place to one. That relation is easy to verify, and the answer labels the scoring system as illustrative. Eliminating both presentations would lose useful information.

The earlier 15-session GPT-5.6 comparison adds another caution. Eight sessions contained displayed notation by the second answer. In those sessions it recurred in 210 of 240 answers at positions 4–33. The seven other sessions had none in 210 later answers. This is an exploratory pattern. It makes repeated answers within one conversation poor substitutes for independent trials. Record the number of conversations as well as the number of affected answers.

The prior closing-offer study is relevant to a different decision. The exact phrase “If you want, I can” disappeared from the measured answer endings once written instructions appeared, although equivalent offers survived. F, P10 and P12 share the same closing sentence. The observed benefit supports preserving that rule and checking for regressions. It supplies no reason to rank the three candidates.

## 5. Owner disposition

The decision was made in the subsequent assessment discussion. The exported conversation itself records F as the original setting and P10 as the recommendation. The owner waived experimentation and chose P10 without edits. The proposed comparisons were not run. A separate inspection later confirmed the configured wording. The reviewed sessions do not establish first use of G.

## 6. Source integrity and chronology

**Location of the source.** The [local conversation](20261211-1508-ChatGPT-Compare%20Custom%20Instructions%21.md) is now in this assessment folder. Revision 1.3 redirects 14 references in six earlier documents to this local export. The source file remains unchanged.

The source is the local Markdown export of *Compare Custom Instructions!* The conversation identifier is `6b1c54c6-f2bc-83ea-b838-6fde88a95e09`. The header reports export at 15:08:08 on December 11, 2026. The closing settings message was recorded earlier, at 15:03:47 Eastern. These are different events.

**Timestamp discrepancy at line 360.** Three representations agree. The printed ISO value is one hour earlier.

| Source field | Recorded value | Interpretation |
|---|---|---|
| Eastern | 2026-12-11 15:03:47 EST, UTC−05:00 | 20:03:47 UTC |
| RFC 2822 | Fri, 11 Dec 2026 15:03:47 -0500 | 20:03:47 UTC |
| Unix seconds | 1797019427 | 20:03:47 UTC |
| ISO 8601 | 2026-12-11T19:03:47Z | 14:03:47 EST |

The best-supported UTC representation is `2026-12-11T20:03:47Z`. This is a derived annotation. The source is preserved as supplied. The discrepancy does not change the calendar day, order of revisions or identity of P10. The record does not establish the cause of the offset error. This ten-prompt settings discussion has no bearing on the protocol status of the official topic sessions.

The source file’s SHA-256 digest at review was `4b64c4a87f64f248eb37b731170be4417110945cd5d4128339cafa023139780e`. This identifies the copy examined. Without a prior digest, it cannot establish byte-for-byte identity with an earlier copy. The wording matches and source line references were checked against the local file. No account access or configuration change was involved.
