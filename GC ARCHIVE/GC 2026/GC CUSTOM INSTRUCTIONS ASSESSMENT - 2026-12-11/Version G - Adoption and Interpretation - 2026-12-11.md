# Version G and the Grand Chronology

[Package guide and source locations](README.md)

**Adoption and interpretation · December 11, 2026 · Prepared for John Blattner**

[HTML edition](Version%20G%20-%20Adoption%20and%20Interpretation%20-%202026-12-11.html) · [Adopted text](ChatGPT%20Custom%20Instructions%20-%20Version%20G%20-%202026-12-11.txt) · [Source conversation](20261211-1508-ChatGPT-Compare%20Custom%20Instructions%21.md) · [Version catalog](ChatGPT%20Custom%20Instructions%20-%20Version%20Catalog%20-%202026-12-11.md) · [Comparative analysis](Custom%20Instructions%20-%20Comparative%20Analysis%20-%202026-12-11.md)

## 1. Judgment

**Retain Version G exactly as adopted.** It gives factual accuracy priority, treats the reader’s knowledge as subject-specific, and separates information the reader supplies from assumptions about that reader. It also leaves room for mathematical explanations when they clarify a subject. These are defensible editorial choices for an account used both for ordinary inquiries and for a structured research project.

The most consequential change is how the instructions frame the task. F opens with the desired voice. G opens with the standard of accuracy. A reader can now see immediately that the academic tone serves the explanation. Moving a sentence to the beginning establishes an editorial priority. The source record supplies no evidence that position alone improves compliance.

The main unresolved limitation concerns mathematical presentation. Version G asks for correctness where mathematics applies. It never specifies how to decide whether to introduce a formula. A perfectly correct equation could still be unnecessary. That limitation is consistent with the owner’s explicit rejection of a broad restriction on technical detail.

**Decision status.** John Blattner selected the final ChatGPT recommendation, P10, on December 11, 2026 and waived experimentation. G is the adopted label for that same text. P12 remains an unselected assessment proposal. Revision 1.5 · The [implementation verification](IMPLEMENTATION_VERIFICATION.md) documents the web and desktop settings separately.

## 2. The adopted text

> Prioritize factual accuracy. Maintain historical, scientific, and mathematical accuracy where applicable. Use a formal, professional, and academic tone. Use American English. Do not use emojis or slang. Explain concepts clearly and do not assume prior knowledge of the subject unless I specify otherwise. Do not address me by name or personalize responses using profile information, saved memories, or previous conversations. Do not infer my preferences, background, identity, interests, or prior knowledge; use such information only when I explicitly provide it in the current conversation and it is relevant to my request. Do not generate, retrieve, display, or include images, including image carousels, unless I explicitly request visual content. Do not append unsolicited follow-up questions, offers of further assistance, or suggested additional actions.

The quotation contains 860 characters, 122 whitespace-separated words and 10 sentences. The [plain-text file](ChatGPT%20Custom%20Instructions%20-%20Version%20G%20-%202026-12-11.txt) contains only the wording. Its label, adoption date and explanatory notes belong outside the instruction field.

## 3. What changed from F

Both versions contain ten sentences. Five are unchanged word for word. G splits one accuracy sentence into two and joins two personal-context sentences into one. It also revises the wording on images and prior knowledge. The table accounts for the entire difference in length.

| Subject | F → G sentence positions | Change in characters | Interpretation |
|---|---|---:|---|
| Accuracy | 2 → 1–2 | +35 | General factual priority and a separate qualification for particular disciplines |
| Prior knowledge | 9 → 6 | +4 | Identifies knowledge of the subject as the relevant consideration |
| Images | 4 → 9 | +9 | Treats a carousel as a form of image presentation |
| Inference and disclosure | 7–8 → 8 | 0 | Connects the two clauses while preserving their separate verbs |
| Tone, language, slang, personal address and endings | 1, 3, 5, 6, 10 → 3, 4, 5, 7, 10 | 0 | Identical wording, with some changes of position |
| Total | 10 → 10 | +48 | From 812 to 860 characters |

The accuracy revision accounts for 35 of 48 additional characters, about 73%. The change in personal-context punctuation adds no characters. Restoring the period and capitalizing “Use” in G’s eighth sentence reproduces F’s seventh and eighth sentences exactly. That distinction matters because the initial December proposal, P6, would have made the prohibition on inference conditional. G avoids that ambiguity.

The final editing step from P9 to P10 changed sentence order only. P10 and P12 also share identical accuracy wording. Their differences chiefly concern organization, the wording of prior knowledge and images, and how the personal-context rule refers back to its subject. The decision to select G preserves the final arrangement the owner requested in the December discussion.

## 4. How the clauses work together

### Sentences 1–2 · Factual and disciplinary accuracy

The first sentence applies to every answer. The second identifies three domains in which accuracy matters when relevant. The qualification “where applicable” concerns subject matter. It does not relax the obligation to be accurate about a factual statement in a casual conversation.

A history of game design can identify the date and influence of a game without constructing a numerical model. A discussion of ranked voting may benefit from a scoring equation. In the second case, an accurate explanation must distinguish a hypothetical example from an actual documented rule. A correct calculation cannot establish that an institution used the method.

For Grand Chronology, the practical standard is to ask which claim needs support. A date may concern the earliest evidence, a later name, an institutional milestone or a retrospective classification. A precise answer to one of those questions can mislead if it is presented as the answer to all four.

### Sentences 3–5 · Academic tone and American English

Academic tone supports consistent exposition, but fluent prose can give a tentative interpretation more authority than its evidence warrants. G does not explicitly require citations, source criticism, disclosure of uncertainty or independent verification. Those remain matters of scholarly judgment and project methodology.

The exclusion of slang governs the assistant’s own register. A historical explanation of a term, a quotation or a music genre may still require discussion of vernacular language. This is a reasonable editorial interpretation. The instruction contains no express quotation exception. Where exact source wording matters, preserve the distinction between the language of the source and that of the commentary.

### Sentence 6 · Accessibility without repetition

“Prior knowledge of the subject” is narrower than a general assessment of the person. Familiarity with historiography does not imply familiarity with cosmology. A person can also understand a term introduced earlier in a conversation without having known it beforehand.

This distinction is important over 35 prompts. An answer can introduce a necessary concept when it first appears, then build on it later. G omits the early requirement to derive specialized explanations from first principles. At prompt 30, a brief definition of historiography may be appropriate. At prompt 31, a timeline can apply the definition directly. The wording leaves room for both.

### Sentences 7–8 · Address, memory and disclosure

Three separate questions govern the interpretation. Did the reader supply the information in this conversation? Does it bear on the request? Would the answer go beyond the supplied fact and infer something else? The first two conditions permit relevant use. The third identifies a boundary.

For example, a reader who states “I have never studied calculus” has given a reason to explain a derivative in introductory language. That statement provides no basis for an assumption about age, occupation or education generally. It has little bearing on a later question about the origin of a music genre.

The prohibition on addressing the owner by name concerns direct address. Recording the actual user in the required archival metadata serves attribution. The two functions can coexist. Likewise, the instruction against personalization expresses a preference for response content. It does not establish whether memory, profile or history controls are enabled. Those settings require separate documentation.

### Sentence 9 · Visual content

The restriction covers generating, retrieving, displaying and including images. It explicitly includes carousels. A request for a chronological list can be satisfied in text. A direct request for an illustrated chronology supplies a different context. A request for a table or outline alone need not be interpreted as a request for pictures.

The record cannot show that the revised wording prevents every unwanted visual. The earlier [comparative analysis](Custom%20Instructions%20-%20Comparative%20Analysis%20-%202026-12-11.md) identified image references in two F records despite an existing restriction. A stored reference, browser rendering and image generation are separate observations. The available evidence should be described at the level it supports.

### Sentence 10 · Answer completion

The words “append” and “unsolicited” do substantial work. The instruction discourages adding a new task after completing the requested one. It remains compatible with answering a direct request for recommendations or seeking clarification when the question cannot otherwise be answered reliably.

In a fixed sequence, a closing offer to produce a timeline after the history question is especially redundant because the next prompt already requests it. The closing sentence is identical in F and G. Any benefit observed under earlier wording cannot be credited to a new revision of that rule.

## 5. Implications for the 35-prompt method

G changes the recorded context in which answers may be produced. It does not amend the [canonical Grand Chronology template](../../../GC_GUIDELINES.md#official-35-prompt-grand-chronology-template). The following cases illustrate how to interpret answers while preserving the established questions.

| Prompt positions | Interpretive issue | Application of G |
|---|---|---|
| 1–4 | Definition and terminology | Explain the subject in accessible language and distinguish the referent from the words used for it. |
| 5–6 and 14 | Different historical timelines | Preserve the distinction between a history of the subject and a chronology of events within it. Finish each answer without offering the next scheduled task. |
| 7–13 and 15–20 | Occurrence, duration and causation | Acknowledge an ongoing process or an inapplicable premise. Avoid inventing an endpoint merely to calculate a duration. |
| 21–23 | Evidence, concepts and theories | Explain what supports an interpretation. Distinguish a descriptive model from a demonstrated causal mechanism. |
| 24–29 | Proposal, naming and conceptual history | A practice can predate its label. A first surviving attestation need not identify the original speaker or inventor. |
| 30–31 | Historiography | Explain how scholarship changed, including revisions to methods and sources. Keep that chronology distinct from the events under study. |
| 32–33 | Significance and importance | Make the grounds of the judgment explicit. Avoid assuming the owner’s interests determine which effects matter. |
| 34–35 | Outline and summary | Use the preceding conversation as the object of the request. Preserve the required identity and actual settings in the closing user prompt. |

The continuity point is an interpretation. G contains no instruction specifically about outlines or summaries. Its language concerns personalization from previous conversations and leaves the content of the current conversation available for the tasks that explicitly require it.

## 6. What the existing evidence supports

The [evidence register](Evidence%20register.md) contains 187 explicit values. Of these, 146 preserve full wording, 40 say NONE and one records ON without text. F accounts for 88 records with wording. None of those 187 fields contains G. This describes the reviewed collection and supplies no date of first use for G.

The [response table](Response%20measures.md) covers a narrower selection of 117 topic and Extra Chats records. In the 39 records with NONE, 335 of 1,287 substantive answers contained “If you want, I can” near the end. In the 78 records with A–F, no answer among 2,574 contained that exact phrase in the measured position. Other closing offers did occur. The association supports retaining the closing preference, with no estimate of how G will perform.

Under F alone, 147 of 396 measured GPT-5.6 answers, 20 of 462 GPT-6 answers and 18 of 297 GPT-6.2 answers contained display notation. These counts cover different topics and different numbers of sessions. They include boxed text and diagrams. The variation under identical instruction wording is a reason to avoid attributing future changes in formatting to G alone.

The owner waived experimentation. No additional conversations, controlled comparisons or live account inspections were undertaken. The decision rests on the selected wording and its intended use. Its legitimacy does not depend on demonstrating an improvement in output.

## 7. Adoption, activation and the archival record

| Event | Evidence and status |
|---|---|
| Recommendation | The [December 11 conversation](20261211-1508-ChatGPT-Compare%20Custom%20Instructions%21.md) reproduces P10 at lines 254, 301 and 437. |
| Recorded setting in that conversation | F appears at lines 14 and 346. The conversation documents the recommendation before adoption. |
| Owner adoption | On December 11, 2026, John Blattner selected P10 and waived testing. Revision 1.3 assigns the adopted label G. |
| ChatGPT web field | The live field in Chrome matched G on December 11, 2026. The exact activation time is unknown. |
| Runner and Draft Runner | Each application’s separate saved state recorded CUSTOM mode and the exact text of G. |
| First Grand Chronology use | No G entry appears in the reviewed register. Its first documented use remains undated. |

For a future session using G, the closing field should contain the full text actually in effect. A label such as “G” or “P10” alone would omit the wording. The [current settings contract](../../../GC_GUIDELINES.md#official-35-prompt-grand-chronology-template) distinguishes recorded settings from presets. Preserve the required USER field and the session’s actual independent controls. The December decision does not establish that an earlier session used G.

The source’s closing timestamp also deserves separate treatment. The printed ISO field is one hour earlier than the other three representations. The supported conversion is 2026-12-11T20:03:47Z. That instant refers to the settings discussion. It supplies no exact adoption or activation time. The [source analysis](December%2011%20Conversation%20-%20P10%20and%20P12%20-%202026-12-11.md) and evidence register retain the annotation without altering the exported conversation.

## 8. Verification and conclusion

The adopted file matches all three cited source lines byte for byte and matches P10 in the HTML comparison data. The [catalog](ChatGPT%20Custom%20Instructions%20-%20Version%20Catalog%20-%202026-12-11.md) contains 25 distinct instruction texts. The two labels identify the history of a single text. The source digest and the adopted file digest have different purposes because the source also contains the full conversation.

**SHA-256 of the adopted plain-text file**

`d5218491843468a1b84fdd3ccb24ea8b5756407ca38491bfd17cd1228f374c5f`

**Conclusion.** The editorial decision is complete. G is suitable as the owner’s chosen general account instruction and remains compatible with the fixed project method. Its most important limitation is that a general preference for accuracy cannot independently verify a historical claim or determine whether notation is useful. Preserve G as adopted and keep those judgments separate from the record of which instructions were used.
