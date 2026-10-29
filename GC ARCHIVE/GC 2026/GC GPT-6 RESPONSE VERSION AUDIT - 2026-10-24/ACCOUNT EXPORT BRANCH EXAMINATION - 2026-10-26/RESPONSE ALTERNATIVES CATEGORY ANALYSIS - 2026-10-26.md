# Proposed supplementary category: response alternatives

Prepared October 26, 2026. Status: analysis and proposed classification, not an adopted policy, template installation, archival placement, or source-conversation operation.

## Recommendation

Establish a dedicated category of supplementary companion records for additional substantive responses reported or established as generated without a user-requested retry, where the occurrence was not presented as an explicit preference comparison. Retain the proposed name **GC RESPONSE ALTERNATIVES**, with a narrow written scope and a mandatory description of user action and evidence. The name describes the material; the record explains the occurrence.

The proposed GPT-6 path is:

`GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC RESPONSE ALTERNATIVES`

The principal archival unit should be a **documented occurrence at a particular user message**, linked to its parent conversation and accepted transcript. It should not be a newly invented official session or a replacement for the original Markdown. One conversation may have more than one occurrence, and an occurrence may contain more than two alternatives.

## What the existing categories actually preserve

Read-only examination found one RTF template in each of the GPT-6 pairwise-comparison and iterative-refinement directories. Neither directory currently contained a completed case record in this inspection.

The pairwise template records the prompt number, an explicit preference solicitation, and the responses chosen and not chosen. The iterative-refinement template records the original answer, rating or feedback, a user reply or highlighted error, a Try again action, and the resulting answer. Thus, the two templates capture different kinds of interaction, rather than merely the existence of multiple texts.

Historical examples inspected in part were the GPT-5.2 musilanguage pairwise record and the GPT-4.1 Big Bang iterative-refinement record. Their openings follow these respective structures. This was an inspection of documentary practice, not a factual review or full validation of those historical records.

That practice provides a strong analogy for a third companion-record category. It also corrects an overly restrictive implication in the preceding recommendation: the new record need not be another complete exporter-produced conversation transcript. A clearly identified documentary companion, analogous to the existing RTF records, is the more appropriate unit.

## Classification distinctions

| Category | Defining interaction | What the companion should preserve |
|---|---|---|
| GC PAIRWISE COMPARISONS | An explicit invitation to compare alternatives and express a preference | Both alternatives, the solicitation, and the actual choice if one was made |
| GC ITERATIVE REFINEMENTS | Intentional feedback, revision, or retry in pursuit of a changed answer | Original answer, intervention, and resulting answer |
| Proposed GC RESPONSE ALTERNATIVES | Additional substantive alternatives without a reported or established user-requested retry, not presented as an explicit preference comparison | Answers, owner observations, source identities, retained continuation, and uncertainty about the technical trigger |

These are proposed operational distinctions informed by the existing templates, not claims that all historic records have been classified against a newly adopted rule. A negative rating is not required for every possible intentional refinement. An explicit preference invitation can exist even if the user declines to vote. Numeric arrows alone establish neither kind of interaction.

The same conversation can contain different occurrence types at different prompts. Classification should therefore attach to the occurrence, not label the whole conversation permanently. If the evidence for a particular occurrence is unresolved, retain it in the audit workspace pending clarification instead of silently treating an unknown user action as an unrequested generation.

## Naming assessment

| Candidate | Benefit | Limitation |
|---|---|---|
| GC RESPONSE ALTERNATIVES | Concise, describes the preserved objects, and avoids asserting a backend mechanism | Broad in ordinary language; needs the narrow scope stated above |
| GC UNREQUESTED RESPONSE ALTERNATIVES | Clearly expresses the distinction from intentional retries | Longer; every record must state the basis for calling the answer unrequested |
| GC AUTOMATIC RESPONSE ALTERNATIVES | Closely reflects the owner's description | Automatic generation also occurs within preference comparisons; the term alone does not separate the categories |
| GC RESPONSE ANOMALIES | Could accommodate a wide variety of unexpected behavior | Too broad and risks implying an established defect |

The first name remains the best fit for a durable category if its definition accompanies it. The second is reasonable if the owner prefers the folder name itself to carry the narrower scope. This is a naming judgment, not an evidentiary finding. Avoid names asserting an A/B test, software bug, or browser-refresh cause.

## Proposed category definition

> GC RESPONSE ALTERNATIVES preserves supplementary companion records of distinct substantive answers associated with the same user message when an additional answer was reported or established as generated without a user-requested retry and the occurrence was not presented as an explicit pairwise preference comparison. Each record identifies the source conversation, affected prompt, response versions, basis for the reported user action, and available preservation evidence. It distinguishes observation from technical inference and does not alter the accepted transcript or confer official-session status on an alternative branch.

This definition accepts owner testimony as evidence about intent and action; it does not require unavailable backend logs before the occurrence can be documented. It does require the wording to identify that testimony as its source. An unknown internal trigger is compatible with preserving a well-supported occurrence.

## Inclusion and exclusion rules

Include an occurrence when there are distinct substantive response texts associated with the same user message, sufficient source identification to distinguish them, and a documented basis for the unrequested classification. An account-export graph is strong evidence but should not become a universal prerequisite: directly observed versions and faithful retained text may suffice, with the limits stated.

Do not include as another substantive answer a preliminary plan, progress update, tool result, reasoning recap, citation-rendering difference, or byte-identical duplicate. Do not count intentionally repeated prompts in separate conversations as alternatives to the same actual user message. A response that progressively develops in place is not automatically a separate retained version.

Do not infer that the uncontinued answer was rejected, that the continued answer was preferred, or that the shorter answer was a correction. Record actual choices only when supported. Avoid a fixed two-answer template: use one response block per retained alternative.

For a mixed occurrence involving both unsolicited alternatives and a subsequent deliberate refinement, document the sequence explicitly and cross-reference companion records if needed. Do not duplicate entire conversations across categories merely to satisfy overlapping labels.

## Application to proto-music

The audited case is a strong initial candidate. The export confirms two distinct substantive answers descending from the same Prompt #13 user node in conversation `6ad6e886-e5e4-83ea-90c2-61b7b101350a`. The owner explicitly reports automatic generation without activating the offered retry control; refresh made the alternatives apparent. He distinguishes this from his familiar simultaneous preference-choice interface.

The earlier answer is preserved in the accepted Markdown and followed by Prompt #14 in the exported path. The later answer has no retained continuation. The live version panel corroborates availability of distinctive text from the later answer, but the earlier live inspection did not perform a complete paragraph-by-paragraph transcription of that answer.

Appropriate labels are therefore **earlier answer / preserved in accepted Markdown / continued path** and **later answer / additional retained alternative / no retained continuation**. The observed panel label Version 1 should be recorded separately; it must not replace message IDs or be interpreted as chronological ordering.

The case qualifies conceptually for the proposed category without a causal diagnosis. Its final companion record still requires faithful content preparation and owner acceptance. No additional occurrences should be entered solely because the owner reports recurrence; each needs an identifiable record or a separately labeled recollection, retained as such in the audit.

## Relationship to official status and preservation

The graph contains an extra branch, not necessarily an extra turn on the accepted linear path. An occurrence of this kind does not itself invalidate a complete canonical session. The original Markdown stays at its existing location with its exact filename and bytes. There is no current basis for moving it into the new category or declaring the entire session a protocol error.

The supplementary record should contain enough of both answers and their shared prompt to support direct comparison, with a reference to the accepted transcript. It should not reproduce the entire 35-prompt session unless a separate preservation purpose justifies that duplication. This avoids inflating session counts and confusing a companion record with a second official session.

The full ZIP, extraction evidence, scripts, research findings, screenshots, and causal analysis belong in the audit workspace and its eventual separately authorized historical accession. The proposed category should contain concise accepted companion records and its template, following the existing RTF practice. It should not become a repository for generated investigation reports.

A manually assembled companion must be labeled as such. It is not a raw Mark Zhao export. The exact-exporter-filename policy must continue to govern actual exports; a separately approved documentary filename convention would govern new companions. Export-derived raw tokens, unresolved citations, and differences between raw and displayed text must remain explicit rather than silently repaired. Do not claim rendered fidelity based solely on extraction from JSON.

RTF is the strongest compatibility choice because both analogous templates use it. Markdown may be useful for audit analysis, but no format change or conversion of existing records follows from this proposal. A new workbook is not automatically necessary: neither inspected GPT-6 comparison directory contains one. If an index is later desired, its purpose and schema should be decided separately rather than invented as part of folder creation. SQLite behavior for a new category or RTF companions has not been assessed here.

## Proposed companion template content

The final layout can follow the existing RTF templates while replacing preference and refinement fields with the following content:

1. **Identity:** model as recorded, topic, conversation title and UUID/link, affected protocol prompt number and exact text, and documentary record date.
2. **Occurrence:** owner account, whether a retry control appeared, whether it was activated, what refresh revealed, and whether a preference solicitation was presented. Record unknown values explicitly.
3. **Response blocks:** one per alternative, with stable message ID where available, exported timestamp at supported precision, observed interface label, exact preserved text or clearly labeled rendition, and evidence source.
4. **Conversation continuation:** which answer the retained path continues from, which answer appears in the accepted Markdown, and any explicit preference or rating actually recorded. Continuation is not a preference vote.
5. **Provenance:** exact parent transcript path, source ZIP identity and relevant member or evidence reference, and the applicable audit-record reference. A hash may refer to the source or evidence register without requiring a large technical appendix in the human-facing record.
6. **Review and limits:** who prepared the companion, what was compared, date of owner acceptance if granted, unresolved rendering issues, and the unknown generation trigger.

Keep the generation date, exported timestamp, discovery date, and companion preparation date separate. Do not reconstruct a missing timestamp or assign a later model identity to an older event. For a six-prompt draft, distinguish the actual turn position from the corresponding canonical prompt number instead of assuming every record is #n/35.

## Concrete implementation proposal for a later owner decision

**Before:** GPT-6 has pairwise and iterative RTF templates; the proto-music alternative exists in audit evidence but has no dedicated accepted supplementary companion. The canonical directory section explicitly defines drafts and protocol errors but does not currently define these two comparison categories or the proposed third category.

**After, if approved:** create the exact proposed folder; add an RTF template suited to unrequested response alternatives; prepare one proto-music companion for direct owner review; and add concise, consistent definitions of the three comparison-related categories to the canonical directory guidance and user guide. Existing historical records and templates would remain unchanged. Their existence supports the design but does not automatically amend canonical policy.

Preparing a companion is distinct from accepting and placing it. Folder creation does not authorize a fresh browser export, changes to the original conversation, workbook or index updates, archival accession, or Git operations. No application changes are presently justified merely to introduce the category. If the final record's file type falls outside the existing explicit filesystem-protection scope, settle that scope in the proposed policy update rather than silently extending or assuming it.

The next decision is the name and narrow definition. After that decision, the useful deliverable is one reviewable template and one faithful companion, rather than further speculative investigation into the backend cause.

## Inspection and preservation scope

Read-only sources included the relevant directory, preservation, and exporter guidance in GC_GUIDELINES.md; directory inventories; both complete GPT-6 RTF templates converted to standard output with macOS textutil; and opening sections of the two historical RTF examples identified above. No conversion output was saved beside the preserved files. No exporter, browser, application, index, or Git operation was performed.

This analysis and its checksum/verification files were written only in the authorized audit supplement. Existing supplement files and the selected governing documents and GPT-6 templates were hashed before and after report creation; that is a bounded check, not an archive-wide verification. No category directory, template, official transcript, canonical guideline, or workbook was changed.
