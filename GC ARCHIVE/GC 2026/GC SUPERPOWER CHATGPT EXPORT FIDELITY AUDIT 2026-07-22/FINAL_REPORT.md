# Final Report

## Executive finding

Superpower ChatGPT Markdown is not sufficiently reliable to remain the sole or default Grand Chronology preservation exporter. Among 161 confidently matched archived ChatGPT Markdown transcripts, only 57 (35.4%) are narrative-content exact and 10 (6.2%) differ only presentationally; 94 (58.4%) contain substantive content defects. Citation fidelity is worse: all 107 citation-bearing matched transcripts are degraded. Only 53 (32.9%) are exact or formatting-only and also free of citation degradation.

The two Superpower 8.3.0 controls provide especially strong evidence. Their Superpower JSON visible content exactly matches official OpenAI JSON, but their Markdown omits 805 and 713 semantic tokens, preserves zero of 61 and 70 official cited URLs, and leaves 25 and 30 unresolved internal references. This establishes a current Markdown defect independently of historical archive patterns.

## Corpus and official-export coverage

- Archive inventory: 171 Markdown transcripts and 261 legacy `.txt` transcripts. Legacy text files were inventoried and deferred, as directed.
- Eligible ChatGPT Markdown: 164. Seven GPT-OSS files were classified outside official ChatGPT export coverage because no independent official ChatGPT match exists.
- Confident matches: 161 of 164 (98.2%).
- Match confidence: 150 high and 11 medium. There are no ambiguous forced matches.
- Match method: 97 direct conversation-ID matches and 64 conservative content/title/time reconciliations.
- Unresolved: 3 unmatched ChatGPT Markdown transcripts (1.8%); no archive-wide fidelity conclusion is assigned to them.

Unmatched records:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-4.1/GC AI/23-26-5-Dartmouth_AI_Workshop_Summary.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.0/GC AI/22-43-12-AI_Boom_Overview.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.0/GC COSMOLOGY/23-49-46-Planck_Epoch_explanation.md`

The official ZIP SHA-256 is `4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92`; it equals the supplied expected value and passes a complete ZIP integrity test. The July 21 export contains 25 shards and 2,465 unique IDs, with no duplicate or blank IDs. It retains all 2,436 IDs from July 6 and adds 29 conversations; its latest conversation creation time is July 21, 2026.

## Fidelity findings

Narrative-content findings among matched transcripts:

- `EXACT`: 57 (35.4%)
- `FORMATTING_ONLY`: 10 (6.2%)
- Content-defective: 94 (58.4%)
- `CONTENT_ADDITION`: 90 (55.9%)
- `CONTENT_OMISSION`: 6 (3.7%)
- `REORDERED_OR_DUPLICATED`: 2 (1.2%)
- `CITATION_DEGRADATION`: 107 (66.5%)

Multiple findings may coexist. Narrative `EXACT` excludes citation wrappers from the content dimension; citation degradation is reported separately.

### Verified failure mechanisms

Hidden-reasoning leakage is the dominant addition pattern: 88 of 90 addition cases contain `## Thoughts`, `## Analysis`, or `## Reasoning` material that the official visible active branch excludes. These passages were not normalized away because they are substantive added text in the evaluated Markdown.

The remaining two addition cases also contain omission and order findings. Their newest official `current_node` branch differs materially from the archived Markdown branch. They are valid discrepancies against the required current-branch reference, but they cannot safely be attributed to Superpower alone because the conversations may have been edited or branched after the archival export.

The direct omission set is:

| Transcript | Model generation | Type | Deleted tokens | Inserted tokens | Branch/order divergence |
| --- | --- | --- | --- | --- | --- |
| 2026-6-11 19-46-33-What_is_nothing.md | GC GPT-5.5 | experimental | 22231 | 22309 | Yes |
| 2026-6-26 13-20-43-Zeroth_Generation_Programming.md | GC GPT-5.5 | official_topic | 22358 | 22786 | Yes |
| 2026-7-11 15-15-47-Big_Bang_Explanation.md | GC GPT-5.6 | official_topic | 534 | 0 | No |
| 2026-7-16 14-53-4-Planck_Epoch_Explanation.md | GC GPT-5.6 | official_topic | 1195 | 0 | No |
| 2026-7-17 22-20-4-Musical_Protolanguage_Theory.md | GC GPT-5.6 | official_topic | 2238 | 0 | No |
| 2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md | GC GPT-5.6 | draft | 805 | 0 | No |

The four GPT-5.6 records without branch/order divergence show direct Markdown omissions. The two GPT-5.5 branch-divergent records are retained as omission/addition/order findings but are excluded from a narrow claim that Superpower truncated the same branch.

### Citation fidelity

All 107 citation-bearing matched transcripts are degraded. Only 9 contain any usable external URL, and only 2 retain at least one URL that overlaps the official cited-reference set. The principal pattern is unresolved internal references such as `turn…search…`, `turn…view…`, and `turn…academia…`, frequently accompanied by omitted cited URLs.

## Failure patterns

### By model generation

| Model generation | Examined | Matched | Exact | Formatting only | Defective | Citation degraded | Unmatched/ambiguous |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GC GPT-4 | 13 | 13 | 0 | 2 | 11 | 10 | 0 |
| GC GPT-4.1 | 49 | 48 | 46 | 0 | 2 | 8 | 1 |
| GC GPT-5.0 | 11 | 9 | 3 | 0 | 6 | 6 | 2 |
| GC GPT-5.2 | 34 | 34 | 0 | 0 | 34 | 34 | 0 |
| GC GPT-5.4 | 26 | 26 | 5 | 0 | 21 | 21 | 0 |
| GC GPT-5.5 | 27 | 27 | 3 | 8 | 16 | 24 | 0 |
| GC GPT-5.6 | 4 | 4 | 0 | 0 | 4 | 4 | 0 |
| GC GPT-OSS-20B | 7 | 0 | 0 | 0 | 0 | 0 | 0 |

GPT-4.1 has the strongest narrative-content performance in this corpus (46 exact of 48 matched), though eight GPT-4.1 transcripts still have citation degradation. GPT-5.2 is uniformly defective in narrative content and citations in the matched set, chiefly because hidden thoughts are exported. GPT-5.6 contains direct narrative omissions in all four archived matches. These are corpus observations, not universal product-version rates; model generation is confounded with export date and likely extension-version history.

### By official conversation year

| Official creation year | Matched | Exact | Formatting only | Defective | Citation degraded |
| --- | --- | --- | --- | --- | --- |
| 2024 | 2 | 0 | 2 | 0 | 0 |
| 2025 | 68 | 49 | 0 | 19 | 24 |
| 2026 | 91 | 8 | 8 | 75 | 83 |

Defect prevalence rises sharply in the 2026 subset. This date pattern substantially overlaps the transition to later model generations and exporter behavior, so date is descriptive rather than independently causal.

### By transcript type

| Transcript type | Examined | Matched | Exact | Formatting only | Defective | Citation degraded | Unmatched/ambiguous |
| --- | --- | --- | --- | --- | --- | --- | --- |
| draft | 17 | 12 | 11 | 0 | 1 | 2 | 0 |
| experimental | 14 | 14 | 2 | 6 | 6 | 12 | 0 |
| extra_chat | 15 | 13 | 4 | 2 | 7 | 9 | 0 |
| official_topic | 112 | 109 | 40 | 2 | 67 | 72 | 3 |
| protocol_error | 2 | 2 | 0 | 0 | 2 | 2 | 0 |
| test_chat | 11 | 11 | 0 | 0 | 11 | 10 | 0 |

Official-topic status does not guarantee export fidelity: 67 of 109 matched official-topic transcripts are content-defective and 72 are citation-degraded. Conversely, a draft may be export-exact even when it is protocol-incomplete.

### By response length

| Response length | Examined | Matched | Exact | Formatting only | Defective | Citation degraded | Unmatched/ambiguous |
| --- | --- | --- | --- | --- | --- | --- | --- |
| long | 102 | 102 | 14 | 7 | 81 | 90 | 0 |
| medium | 56 | 56 | 40 | 3 | 13 | 17 | 0 |
| short | 3 | 3 | 3 | 0 | 0 | 0 | 0 |

Long responses are disproportionately affected: 81 of 102 are content-defective and 90 are citation-degraded. This association is consistent with both hidden-thought accumulation and truncation risk, but it is not a controlled causal estimate.

## Protocol conformance and metadata quality

The supplementary audit records 54 protocol-conforming and 117 nonconforming Markdown files across the complete 171-file inventory.

| Dimension | Status | Count |
| --- | --- | --- |
| Metadata quality | ABSENT | 22 |
| Metadata quality | COMPLETE | 80 |
| Metadata quality | PARTIAL | 69 |
| Timestamp convention | CURRENT | 27 |
| Timestamp convention | HISTORICAL | 55 |
| Timestamp convention | INCOMPLETE_OR_ABSENT | 89 |

These results are separate from fidelity and are not Grand Chronology Verifier determinations. A current Verifier `PASS` would establish structural validity under its rules, not export fidelity or factual accuracy.

## Reliability judgments

### Superpower JSON

Superpower JSON is reliable for the two paired 8.3.0 controls in the limited sense tested: after excluding hidden system/tool nodes and following the active branch, visible user/assistant roles and text exactly match official OpenAI JSON. This is strong control evidence but not a statistically broad validation of every Superpower JSON export.

### Superpower Markdown

Superpower Markdown is not reliable as a preservation master. It fails both 8.3.0 controls through substantive omission and citation degradation, and the historical census identifies hidden-thought additions, direct omissions, unresolved references, and branch/order discrepancies. Narrative fidelity alone is inconsistent; citation fidelity is systematically inadequate in the citation-bearing set.

### Default-exporter recommendation

Superpower Markdown should not remain the default or sole Grand Chronology exporter unless a future version passes equivalent positive controls and a representative regression suite. Superpower JSON may remain a secondary evidence source, but the official OpenAI export should remain primary.

## Recommended preservation and future-export workflow

1. Retain each official OpenAI ZIP unchanged, verify its package checksum and ZIP integrity, and preserve the numbered conversation shards as the primary content reference.
2. Generate Markdown in a temporary staging area with a controlled, read-only converter that follows `current_node`, retains visible user/assistant preambles and multi-message responses, and writes a conversation ID plus source-package hash into a sidecar manifest.
3. Compare staged Markdown automatically against official JSON before archival. Require exact or reviewed formatting-only narrative content, zero unresolved internal references, and a documented source-URL preservation policy.
4. When Superpower is used, export JSON and Markdown together. Treat Superpower JSON as a cross-check and Superpower Markdown as untrusted until it passes the comparison gate.
5. Preserve the official export, generated Markdown, manifest, checksums, match method, confidence, comparison findings, and tool version as one reproducible export event.
6. Do not use a protocol `PASS` as a substitute for content or citation comparison.

## Preservation-safe treatment of existing defective transcripts

Do not modify, rename, move, unlock, reformat, or delete an archived transcript. Retain every existing Markdown file as evidence of what the exporter produced. Use this audit's external CSV/JSON findings as additive annotations; if a reliable human-readable replacement is needed, generate it as a new separately named derivative or conduct a replacement Grand Chronology session under the official workflow. Any future spreadsheet or SQLite annotations require separate authorization and must refer to, rather than rewrite, the immutable record.

## Limitations

- Three ChatGPT Markdown transcripts remain unmatched; no fidelity classification is asserted for them.
- Seven GPT-OSS files are outside official ChatGPT export coverage; their content fidelity was not audited.
- Only two paired Superpower JSON/Markdown controls have user-supplied 8.3.0 provenance. Historical archived Markdown files may have been produced by earlier extension versions that are not recorded in their manifests.
- The official export's current active branch can differ from the branch active when an older Markdown file was exported. Two branch-divergent cases are therefore discrepancies, not conclusive exporter defects.
- Citation URLs are drawn from official visible-message `content_references`; unrelated search-result candidates are excluded.
- The audit evaluates transcript preservation, not the factual or scholarly correctness of assistant answers.
- Legacy `.txt` transcripts were inventoried but not content-audited.

## Preservation confirmation

The final checksum gate must be read together with `results/source_preservation_check.json`. No spreadsheet, SQLite database, Grand Chronology application, methodology document, project skill, Git history, external service, source export, or archived transcript was intentionally modified by this audit.
