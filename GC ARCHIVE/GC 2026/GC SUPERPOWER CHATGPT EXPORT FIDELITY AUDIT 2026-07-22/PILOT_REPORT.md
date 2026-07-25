# Pilot Report

## Scope and result

The stratified pilot examined 26 Markdown transcripts, including both user-designated positive controls. It represented seven ChatGPT model-generation folders; official topic sessions, drafts, extra chats, experimental/test material, and a protocol-error session; direct-ID and conservative reconciled matches; web-cited and non-web sessions; and short, medium, and long response sets. Twelve pilot items used title/time reconciliation corroborated by prompt or content evidence.

All 26 pilot transcripts matched an official conversation. Narrative-content results were 16 `EXACT`, 2 `FORMATTING_ONLY`, and 8 defective. The pilot detected 3 omissions, 5 additions, and 9 citation-degraded transcripts. Multiple findings may apply to one transcript.

## Positive controls

| Control | Conversation ID | Superpower JSON visible text exact | Markdown deleted tokens | Unresolved internal refs | Official URLs surviving |
| --- | --- | --- | --- | --- | --- |
| Battles of Lexington and Concord | 6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908 | Yes | 805 | 25 | 0/61 |
| Battle of Bunker Hill | 6a5fb132-a034-83ea-ba7e-5dd245f14940 | Yes | 713 | 30 | 0/70 |

Both controls independently reproduced the prior finding: visible user/assistant role and text content in Superpower JSON exactly equals the official OpenAI JSON after active-branch filtering, while Superpower Markdown omits substantive passages and degrades citations. The Superpower manifests do not record the extension version; 8.3.0 is user-supplied provenance.

## Manual review

- Exact representative: the GPT-5.0 Planck Epoch transcript contains 70 visible messages and is surface-exact after documented citation-wrapper normalization.
- Formatting-only representative: the GPT-5.5 clarification transcript differs by a harmless double-space versus single-space change, without semantic or structural loss.
- Defective representatives: both controls omit hundreds of semantic tokens. An early GPT-4 test transcript also includes hidden `## Thoughts` material that is absent from the official visible branch, establishing an addition pattern independent of truncation.

The review confirmed that normalization removes only demonstrably presentational syntax and does not remove names, dates, numbers, word choices, or prose. Match ties remain ambiguous rather than forced.

## Validation gate

| Gate condition | Status |
| --- | --- |
| Both Controls Matched In Pilot | PASS |
| Control Json Visible Text Exact | PASS |
| Documented Control Omissions And Citation Defects Detected | PASS |
| Manual Representative Review Complete | PASS |
| Match And Normalization Rules Reproducible | PASS |
| Official Package Checksum And Integrity | PASS |
| Source Preservation Check Pass | PASS |

The gate passed. The baseline preservation comparison covered 1618 source files and found no changed, missing, or added source file. Expansion to the full Markdown census was therefore authorized under the user's instructions.

## Protocol and metadata distinction

The pilot's supplementary protocol audit is independent of export fidelity. It does not invoke or claim a Grand Chronology Verifier result. Drafts, test material, the six-turn controls, historical timestamp conventions, and known protocol errors predictably differ from current official-session requirements. A structurally valid transcript can still be export-defective, and an exact export can still be protocol-incomplete.
