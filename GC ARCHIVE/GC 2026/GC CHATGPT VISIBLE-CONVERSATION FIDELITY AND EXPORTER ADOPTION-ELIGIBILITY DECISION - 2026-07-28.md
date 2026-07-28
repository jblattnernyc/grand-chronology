# Grand Chronology Visible-Conversation Fidelity and Exporter Adoption-Eligibility Decision

**Record date:** July 28, 2026  
**Project:** Grand Chronology  
**Project owner and decision authority:** John Blattner  
**Record type:** Additive methodological decision record  
**Decision status:** Owner criterion documented; prospective exporter eligibility determined  
**Operational status:** No exporter adopted; no Grand Chronology workflow change authorized

## 1. Executive Decision

For the purpose of evaluating a ChatGPT Markdown exporter as a prospective Grand Chronology preservation tool, the required fidelity boundary is the **visible intended conversation**, not every supplemental URL or other datum present only in OpenAI's underlying message metadata.

Under this owner-approved visible-conversation criterion:

1. **ChatGPT Exporter - ChatGPT to PDF, MD, and more, version 6.8.1, by Mark Zhao / ChatGPTExporter.com, passes all three controls and is eligible for a later owner-controlled adoption decision. It is the leading prospective option.**
2. **ChatGPT Exporter, userscript version 2.32.3, by Pionxzh, passes all three controls and is eligible for a later owner-controlled adoption decision. It is the eligible alternative.**
3. **Superpower ChatGPT, version 8.3.0, fails all three controls reproducibly and is not eligible for adoption.**

Eligibility is not adoption. This record does not authorize production use, reactivation of a tested extension, replacement of any transcript, or modification of the Grand Chronology methodology or archival workflow.

## 2. Authority and Scope

John Blattner, owner of the Grand Chronology project, stated that preservation of the visible conversation is an acceptable fidelity boundary. This record documents that owner decision and applies it to evidence already produced by the bounded controlled fidelity test of July 28, 2026.

This record is limited to:

- the three exporter versions tested;
- the three identified control conversations;
- individual-conversation Markdown export;
- the verified official OpenAI account-data package used by the controlled test; and
- prospective eligibility for a later adoption decision.

This record does not:

- revise or replace the controlled-test report, its CSV files, or its strict-gate classifications;
- establish that any exporter is production-ready;
- adopt an exporter;
- modify the canonical 35-prompt protocol or the intentionally abbreviated six-prompt `GC DRAFTS` template;
- alter the official transcript-preservation workflow;
- authorize retroactive replacement, repair, or normalization of any archived transcript;
- authorize spreadsheet, index, application, guideline, skill, or methodology changes; or
- extend the decision to later exporter versions or other conversations.

## 3. Controlling Evidence

The decision relies on the following additive evidence:

1. `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/CONTROLLED_FIDELITY_TEST_REPORT.md`
2. `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/TEST_MATRIX.csv`
3. `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/DISCREPANCY_LOG.csv`
4. `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/SOURCE_AND_CONFIGURATION_INVENTORY.csv`
5. The bounded reference manifests and preserved raw Markdown exports in that test directory.
6. `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CHATGPT_EXPORT_TOOL_COMPARISON_REPORT.md`
7. `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CANDIDATE_COMPARISON.csv`
8. `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/SOURCE_INVENTORY.csv`

Before this decision record was created, the controlled-test evidence was verified successfully against its existing `CHECKSUMS.sha256` manifest. This verification did not alter the evidence.

## 4. Preservation of the Original Strict-Gate Results

The controlled fidelity test intentionally used a stricter external-URL gate than the visible-conversation boundary adopted here. Its `PASS` definition required each export to preserve the complete normalized set of external URLs found in official OpenAI message metadata, including supplemental URLs that were not visibly presented as grouped citations in the conversation.

Under that strict gate, all nine candidate-conversation pairs were classified `FAIL_REPRODUCIBLE`, and no candidate was eligible. Those results remain unchanged and historically valid as answers to the stricter question asked by that test.

This record answers a different, later owner-directed question: **Does the exporter preserve the complete visible intended conversation with sufficient fidelity to remain under consideration for a later adoption decision?**

The answer to that question does not require revising the test report, `TEST_MATRIX.csv`, `DISCREPANCY_LOG.csv`, any raw export, or any reference manifest. The original classifications and the present eligibility determinations must be read together with their respective fidelity boundaries.

## 5. Visible-Conversation Fidelity Boundary

### 5.1 Required content

For this decision, the visible intended conversation consists of:

1. the correct conversation source and title, with source identity otherwise documented when the exported file does not embed the conversation ID;
2. every visible user prompt on the intended active path;
3. every visible assistant response on that path;
4. the correct role order;
5. complete first and final messages;
6. complete Prompt #35 and final summary in a full Grand Chronology session, when applicable;
7. the complete final metadata-summary exchange in an intentionally abbreviated six-prompt `GC DRAFTS` session, when applicable;
8. every visible paragraph, sentence, list item, table row, quotation, formula, code block, and other visible textual element;
9. every visibly presented textual citation, grouped source citation, and external citation URL;
10. complete and correctly ordered legitimate consecutive assistant fragments;
11. readable tables, lists, quotations, code, and mathematics;
12. intact Unicode characters and punctuation; and
13. sufficient title, filename, source, run, and checksum evidence to support human pre-archive review and archival traceability.

The export must contain no material omission, addition, duplication, reordering, corruption, unintended regenerated answer, alternate-branch contamination, hidden system or tool content, hidden analysis or reasoning, or unresolved internal turn-reference token.

### 5.2 Acceptable differences

Reviewed nonsemantic Markdown presentation differences are acceptable when they do not change, omit, duplicate, corrupt, or reorder the visible content. Examples may include equivalent heading syntax, list indentation that preserves every label and item, or exporter-added provenance metadata.

An exporter-generated export timestamp may cause otherwise equivalent files to differ byte for byte. That difference is not a visible-conversation fidelity failure when the narrative and citation content remain identical after the timestamp field is isolated.

### 5.3 Content outside the required boundary

The following official-package content is not required for this visible-conversation decision:

- supplemental external URLs present only in backend message metadata and not visibly presented in the intended conversation;
- hidden system, tool, analysis, or reasoning nodes;
- content from unintended alternate branches;
- internal implementation metadata not needed to identify or review the visible conversation; and
- binary assets whose absence does not omit or corrupt surrounding visible text.

This exclusion does not permit an exporter to omit any citation, link, label, or other information that a reader can see in the intended conversation.

## 6. Control Conversations

| Control | Conversation ID | Intended structure | Evidentiary purpose |
|---|---|---:|---|
| Musical Protolanguage Theory | `6a5ae2cb-6884-83ea-963a-30f9786df86b` | 35 user turns and 35 assistant turns | Long completed Grand Chronology control, including Prompt #35 and the final summary |
| Battles of Lexington and Concord | `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908` | 6 user turns and 6 assistant turns | Intentionally abbreviated `GC DRAFTS` control with a known Superpower formatting and omission concern |
| Battle of Bunker Hill | `6a5fb132-a034-83ea-ba7e-5dd245f14940` | 6 user turns and 6 assistant turns | Intentionally abbreviated `GC DRAFTS` control with a known Superpower formatting and omission concern |

The latter two controls are drafts by design. Their six-prompt structure is not a protocol defect and must not be evaluated as though they were completed official 35-prompt sessions.

## 7. Decision-Record Reclassification

The table below applies the visible-conversation criterion defined in this record. It does not overwrite the strict classifications recorded in the controlled-test evidence.

| Candidate and version | Musical Protolanguage | Lexington and Concord draft | Bunker Hill draft | Adoption eligibility |
|---|---|---|---|---|
| Mark Zhao / ChatGPTExporter.com 6.8.1 | `PASS` | `PASS` | `PASS` | `ELIGIBLE — LEADING PROSPECTIVE OPTION` |
| Pionxzh 2.32.3 | `PASS` | `PASS` | `PASS` | `ELIGIBLE — ALTERNATIVE` |
| Superpower ChatGPT 8.3.0 | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | `NOT ELIGIBLE` |

## 8. Candidate Findings

### 8.1 Mark Zhao / ChatGPTExporter.com 6.8.1

**Evidence.** Mark Zhao preserved the exact visible narrative content of all three controls after reviewed nonsemantic Markdown normalization. It preserved:

- all 35 user prompts and all 35 assistant responses in Musical Protolanguage;
- all 6 user prompts and all 6 assistant responses in each draft;
- all paragraphs and the five longest responses in each control;
- Prompt #35 and the final Musical Protolanguage summary;
- each draft's final metadata-summary response;
- every visibly grouped citation URL: 83 of 83, 34 of 34, and 39 of 39;
- correct role and fragment order; and
- freedom from omissions, additions, duplications, alternate branches, hidden-reasoning leakage, and unresolved internal turn-reference tokens.

Primary and repeat files differed only in the exporter-generated `Exported` timestamp. After that field was normalized, the paired content was identical. The exporter omitted 75, 28, and 41 URLs, respectively, from the broader official metadata URL sets; those URLs were not required under the visible-conversation boundary adopted in this record.

**Interpretation.** Mark Zhao satisfies the visible-conversation fidelity gate in all three controls. Its readable Markdown includes the title and an embedded conversation URL and ID, which strengthens source traceability during direct human review. Its direct-extension configuration also avoids the additional broad runtime permissions required by Tampermonkey.

**Limitation.** The extension is proprietary, its host access is not limited to a local output file, its original filename is not collision-resistant, and its generated export timestamp prevents byte-identical repeated files. These concerns require procedural controls but do not negate the demonstrated visible-conversation fidelity.

**Disposition.** `ELIGIBLE — LEADING PROSPECTIVE OPTION`.

### 8.2 Pionxzh 2.32.3

**Evidence.** Pionxzh preserved the exact visible narrative content of all three controls after reviewed nonsemantic Markdown normalization. It preserved:

- all required user and assistant turns;
- all paragraphs and the five longest responses in each control;
- Prompt #35 and all final summaries;
- every visibly grouped citation URL: 83 of 83, 34 of 34, and 39 of 39;
- correct role and fragment order; and
- freedom from omissions, additions, duplications, alternate branches, hidden-reasoning leakage, and unresolved internal turn-reference tokens.

Every primary-and-repeat pair was byte-for-byte identical. Pionxzh omitted 5, 1, and 21 URLs, respectively, from the broader official metadata URL sets. Those URLs were not required under the visible-conversation boundary. Of the passing candidates, Pionxzh retained the larger share of the supplemental metadata URL layer.

**Interpretation.** Pionxzh satisfies the visible-conversation fidelity gate in all three controls. Its open-source implementation and byte-identical repeated outputs are favorable transparency and determinism characteristics.

**Limitation.** The exported Markdown did not embed the conversation ID, so source identity depends on controlled navigation and external evidence naming. The userscript also depends on Tampermonkey, whose effective browser permission surface is materially broader than the userscript's narrow export purpose. Its original filename is not collision-resistant.

**Disposition.** `ELIGIBLE — ALTERNATIVE`.

### 8.3 Superpower ChatGPT 8.3.0

**Evidence.** Superpower failed the visible-conversation fidelity gate reproducibly:

- Musical Protolanguage contained only 26 complete assistant responses out of 35; responses 2, 6, 8, 12, 18, 21, 28, 29, and 32 contained material interior omissions totaling 14,790 normalized characters.
- Only 42 of 51 Musical Protolanguage assistant fragments were complete.
- The Lexington and Concord draft contained only 4 complete assistant responses out of 6; responses 4 and 5 contained material omissions.
- The Bunker Hill draft contained only 2 complete assistant responses out of 6; responses 1, 3, 4, and 5 contained material omissions.
- Superpower preserved none of the visible citation URLs: 0 of 83, 0 of 34, and 0 of 39.
- The three outputs contained 24, 25, and 30 unresolved internal turn-reference tokens, respectively.
- Primary and repeat files were byte-for-byte identical, demonstrating that the failures were reproducible rather than transient.

The Superpower Musical Protolanguage output was byte-identical to the existing archived transcript and to the file previously treated as the immutable reference in the July 28 Superpower completeness test. The independent official OpenAI structured baseline established that this reproducible exporter output nevertheless omitted visible narrative content. This finding does not authorize any alteration of that archived transcript.

**Interpretation.** Superpower fails the owner's visible-conversation requirement independently of the stricter supplemental metadata URL question. Forced ZIP packaging and a broader operational surface further reduce its suitability for this narrow preservation purpose.

**Disposition.** `NOT ELIGIBLE`.

## 9. Principal Recommendation

**Mark Zhao / ChatGPTExporter.com 6.8.1 should be treated as the leading prospective option for a later, separately authorized Grand Chronology exporter adoption decision. Pionxzh 2.32.3 should be retained as the eligible alternative. Superpower ChatGPT 8.3.0 should not be adopted for Grand Chronology Markdown preservation.**

The recommendation favors Mark Zhao over Pionxzh for this prospective role because both passed the same visible-conversation fidelity controls, while Mark Zhao embeds the conversation URL and ID in the Markdown and operates without the additional Tampermonkey runtime and its broad effective permissions. Pionxzh remains a credible alternative because it is open source, produced byte-identical repeats, and retained more supplemental metadata URLs.

This ranking is an owner-review recommendation, not a production designation.

## 10. Conditions for Any Later Adoption

Before either eligible candidate is used in the official Grand Chronology workflow, a separate owner-controlled adoption decision and documented workflow review should address at least:

1. explicit authorization to adopt a named candidate and tested version;
2. a fixed, documented settings profile for one-conversation Markdown export;
3. inclusion of all visible user and assistant content and all visible citations;
4. disabling of thought, reasoning, analysis, hidden-process, cloud, synchronization, upload, remote-conversion, and PDF options;
5. individual-conversation operation only, with no bulk, folder, project, date-range, or export-all mode;
6. recording of candidate version, source conversation identity, original filename, export time, byte count, and SHA-256;
7. deterministic archival evidence filenames that prevent collisions while preserving the raw exporter bytes;
8. direct human pre-archive review of the first message, final message, Prompt #35 or draft-final metadata exchange, citations, long responses, and any visible tables, lists, code, mathematics, quotations, and Unicode;
9. a source-identity procedure sufficient to compensate if an exporter does not embed the conversation ID;
10. disabling the exporter when it is not actively needed;
11. regression testing before accepting a different exporter version or materially changed ChatGPT interface; and
12. explicit confirmation that no third-party account, payment, trial, cloud synchronization, remote conversion, or public sharing is required.

These conditions are recommendations for a later review. They do not modify the present Grand Chronology workflow.

## 11. Historical and Archival Treatment

No existing Grand Chronology record is reclassified, corrected, replaced, or modified by this decision. In particular:

- the controlled-test report and CSV classifications remain unchanged;
- the comparison package remains unchanged;
- the Musical Protolanguage transcript remains an immutable archived record;
- the two American Revolution `GC DRAFTS` transcripts remain unchanged;
- the prior Superpower reports remain unchanged as historical evidence of the methods and references used at the time; and
- no retroactive export campaign or transcript-replacement operation is authorized.

Where the earlier Superpower completeness test and the independent official-baseline test appear to reach different conclusions, the distinction is evidentiary: the earlier comparison established reproducibility against a preserved Superpower-format file, whereas the controlled test compared the exporter output with the independent official OpenAI structured baseline.

## 12. Actions Not Performed

In creating this record:

- no existing report, transcript, guideline, workflow, spreadsheet, index, application, skill, or methodology file was modified;
- no Grand Chronology application or Verifier was run;
- the archived OpenAI Export Stager was not run, revived, redesigned, or imitated;
- no browser extension, userscript, or supporting component was installed, enabled, updated, or operated;
- no ChatGPT conversation was opened, modified, shared, renamed, archived, deleted, or otherwise operated upon;
- no external citation link was opened;
- no account data or conversation content was sent to a third party;
- no public link, vendor account, subscription, payment, trial, cloud synchronization, or remote conversion was created or activated;
- no spreadsheet, database, or index was updated;
- no file was placed under `GC TEXT FILES`; and
- no file was staged, committed, pushed, tagged, or submitted in a pull request.

## 13. Final Determination

The July 28, 2026 controlled evidence supports a clear prospective decision under the owner's visible-conversation standard:

- **Mark Zhao 6.8.1: eligible and leading.**
- **Pionxzh 2.32.3: eligible alternative.**
- **Superpower ChatGPT 8.3.0: not eligible.**

No candidate has been adopted. Any production use remains contingent on a separate owner decision and documented workflow review.
