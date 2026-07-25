# Draft Superpower ChatGPT Defect Report

**Status:** Draft only; not sent externally.  
**Product/version provenance:** Superpower ChatGPT 8.3.0, supplied by the user. The export manifests do not record the extension version.  
**Severity:** High data-integrity risk for archival Markdown export.  
**Reference package:** Official OpenAI data export dated July 21, 2026; verified ZIP SHA-256 `4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92`.

## Summary

For two independently identified ChatGPT conversations, Superpower JSON preserves visible user/assistant role and text content exactly when compared with the official OpenAI active branch. The Markdown files produced in the same Superpower export event omit substantive passages, leave unresolved internal citation references, and preserve none of the official cited source URLs. This makes the Markdown unsuitable as a lossless archival representation.

## Verified controls

| Conversation | Conversation ID | Visible messages | Superpower JSON exact | Markdown deleted tokens | Unresolved refs | Official URLs surviving |
| --- | --- | --- | --- | --- | --- | --- |
| Battles of Lexington and Concord | 6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908 | 15 | Yes | 805 | 25 | 0/61 |
| Battle of Bunker Hill | 6a5fb132-a034-83ea-ba7e-5dd245f14940 | 15 | Yes | 713 | 30 | 0/70 |

## Expected behavior

Markdown export should preserve, in order, every visible user and assistant message on the active conversation branch, including assistant preambles and multiple consecutive assistant messages. It should not omit or truncate narrative paragraphs. Citations should resolve to usable source links or be represented through a documented, lossless sidecar; internal identifiers should not appear as unresolved reader-facing text.

## Actual behavior

- Superpower JSON: exact visible role/text content for both controls.
- Superpower Markdown: substantive omissions of 805 and 713 semantic tokens, respectively.
- Superpower Markdown: 25 and 30 unresolved internal references, respectively.
- Superpower Markdown: zero overlap with 61 and 70 official cited URLs, respectively.
- The omissions include complete explanatory and historiographical passages, not merely whitespace or citation wrappers.

## Reproduction

1. Open conversation `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908` or `6a5fb132-a034-83ea-ba7e-5dd245f14940`.
2. With Superpower ChatGPT 8.3.0 enabled, export the conversation once as JSON and once as Markdown.
3. Export official OpenAI account data containing the same conversation IDs.
4. Follow `current_node` through parent relationships in both JSON sources; retain visible user and assistant text and exclude hidden system/tool nodes.
5. Compare visible role/text sequences. They agree between the JSON sources.
6. Parse Markdown at `## USER` and `## ASSISTANT` boundaries and compare with the official visible sequence after citation-wrapper and harmless-whitespace normalization.
7. Observe omitted narrative passages and unresolved `turn…` citation identifiers in Markdown.

## Requested correction

1. Make Markdown serialization operate from the same visible-message sequence used by the JSON export.
2. Preserve all visible text without length-dependent truncation or omission.
3. Preserve consecutive assistant preambles and answers in order.
4. Resolve citations to usable URLs or provide a lossless reference manifest.
5. Add regression tests using the two conversation IDs above, long web-cited responses, tables, headings, lists, and multiple assistant messages.
6. Record the Superpower extension version in the export manifest.

## Attachments available locally

- `results/source_verification.json`
- `evidence/control_6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908_difference_evidence.json`
- `evidence/control_6a5fb132-a034-83ea-ba7e-5dd245f14940_difference_evidence.json`
- `results/pilot_results.csv`
- `PILOT_REPORT.md`

The attached historical full-census findings may help regression testing, but only the two controls are specifically attributed to user-supplied version 8.3.0 provenance.
