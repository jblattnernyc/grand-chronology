# Grand Chronology Controlled ChatGPT Conversation Exporter Fidelity Test

**Test date:** July 28, 2026  
**Owner and authorizing party:** John Blattner  
**Repository:** Grand Chronology  
**Status:** Completed controlled test; no exporter adopted

## 1. Executive Summary

The controlled test completed all nine required primary Markdown exports and all nine permitted repeats. Every repeat was justified by a primary fidelity failure. The test therefore reached the authorized maximum of 18 candidate exports without exceeding it.

Under the outcome definitions and the strict requirement that the candidate external-URL set match the official OpenAI reference, all nine candidate-conversation pairs are classified `FAIL_REPRODUCIBLE`. No pair was nondeterministic or inconclusive.

| Candidate | Musical Protolanguage Theory | Lexington and Concord draft | Bunker Hill draft | Candidate disposition |
|---|---|---|---|---|
| Mark Zhao 6.8.1 | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | Not eligible |
| Pionxzh 2.32.3 | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | Not eligible |
| Superpower 8.3.0 | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | `FAIL_REPRODUCIBLE` | Not eligible |

The failures are not equivalent:

- Mark Zhao and Pionxzh preserved the exact narrative content, all role turns, all paragraphs, Prompt #35 where applicable, final summaries, and every visibly grouped citation URL in all three controls. Their failures arise from the report's strict interpretation of “external citation URLs” as the complete normalized external-URL set in official message metadata, including supplemental URLs not represented as visibly grouped webpage citations.
- Superpower reproduced material narrative omissions, omitted all external citation URLs, and left unresolved internal turn-reference tokens. The Musical Protolanguage output contained the correct 35/35 normalized turn structure but only 26 of 35 assistant responses were complete after nonsemantic Markdown normalization.

The two American Revolution conversations are intentional six-prompt `GC DRAFTS` sessions using the new abbreviated draft template. They were not treated as defective 35-prompt sessions. Prompt #35 is therefore not applicable to those controls.

**Principal recommendation:** no candidate is eligible for a later adoption decision under the authorized strict gate, and no candidate may be identified as the leading prospective option. Do not adopt Superpower as a Grand Chronology preservation master. Mark Zhao and Pionxzh merit no production designation from this test; they would require an owner-directed decision about the scope of the external-URL gate followed by a separately documented workflow review or retest.

## 2. Authorization and Scope

The test was performed under John Blattner's express authorization and was limited to:

- three named exporter candidates;
- Tampermonkey solely as the Pionxzh runtime;
- three identified ChatGPT conversations;
- individual-conversation Markdown export;
- one primary and, when the stated gate was triggered, one repeat per candidate-conversation pair;
- the owner-supplied official OpenAI account-data package as a structured reference; and
- evidence written only inside the authorized test directory.

The authorization did not extend to production adoption, transcript correction, workflow modification, unrelated conversations, bulk export, public sharing, third-party conversion, spreadsheet or index work, or Git publication.

## 3. Preparation and Repository State

The repository-owned Grand Chronology skill, root `AGENTS.md`, applicable `GC_GUIDELINES.md` portions, the complete comparison package, and all four required prior reports were read before installation, ChatGPT access, or package extraction.

The comparison package checksum manifest verified:

- `CANDIDATE_COMPARISON.csv`: OK
- `CHATGPT_EXPORT_TOOL_COMPARISON_REPORT.md`: OK
- `SOURCE_INVENTORY.csv`: OK

Initial Git state:

- branch: `main`
- HEAD: `c010ce58ac3837db1c018edf4c95ddcfc6763592`
- tracked changes: none
- staged changes: none
- preexisting untracked changes:
  - `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CANDIDATE_COMPARISON.csv`
  - `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CHATGPT_EXPORT_TOOL_COMPARISON_REPORT.md`
  - `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CHECKSUMS.sha256`
  - `GC ARCHIVE/GC 2026/GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/SOURCE_INVENTORY.csv`

Those preexisting files were left untouched. The authorized test-directory path was inspected without following an unresolved symbolic link and did not exist before creation.

The official OpenAI reference package was confirmed to be a regular, nonsymbolic-link file:

- path: `/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-2026-07-21-19-34-12-fd8235ccc41d44dd98932118f80c0d52.zip`
- independently calculated SHA-256: `4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92`
- byte count: `494138962`
- modification time: `2026-07-22T18:54:44-04:00`

The checksum was calculated from the file and was not inferred from its filename. A bounded read-only package check confirmed all three authorized conversation IDs in `conversations-018.json` before any candidate was installed.

## 4. Test Environment

- browser: Google Chrome `150.0.7871.187`
- operating system: macOS `26.6`, build `25G72`, arm64
- dedicated profile: `Grand Chronology Exporter Fidelity Test 2026-07-28`
- Chrome account state: signed out
- Chrome synchronization: off
- unrelated extensions: none
- Chrome download behavior: ask where to save each file
- ChatGPT sign-in: completed personally by John Blattner

Candidates were tested in the required order: Mark Zhao, Pionxzh, and Superpower. Only one exporter was enabled at a time. Tampermonkey was enabled only during the Pionxzh phase. At conclusion, Mark Zhao, the Pionxzh userscript, Tampermonkey, and Superpower were all confirmed disabled.

## 5. Candidate Identities, Versions, Sources, and Permissions

| Component | Expected | Observed | Official source | Principal observed permissions |
|---|---:|---:|---|---|
| Mark Zhao / ChatGPTExporter.com | 6.8.1 | 6.8.1 | Chrome Web Store | Read/change `*.chatgptexporter.com`, `chat.openai.com`, and `chatgpt.com` |
| Tampermonkey | Not specified | 5.5.0 | Tampermonkey official site | Browsing history, notifications, clipboard, and all-sites host access |
| Pionxzh ChatGPT Exporter | 2.32.3 | 2.32.3 | Greasy Fork authorized listing | ChatGPT access through Tampermonkey; individual userscript grants not separately displayed |
| Superpower ChatGPT | 8.3.0 | 8.3.0 | Chrome Web Store | Read/change nine listed hosts, including ChatGPT/OpenAI, Superpower, Claude, and Sora domains |

Installation times and complete permission/configuration records appear in `SOURCE_AND_CONFIGURATION_INVENTORY.csv`. No unexpected account, OAuth, payment, trial, or mandatory synchronization request appeared. The Superpower host list was broad but materially consistent with the comparison report.

## 6. Configuration Settings

### Mark Zhao

Markdown only was selected. All intended user and assistant messages, titles, timestamps, web sources, Deep Research references, and the conversation link were enabled. Thought Process/reasoning export was disabled. PDF and cloud operations were not used.

### Pionxzh

Markdown only, one current conversation, all visible user and assistant messages, and Sources were selected. Thinking Process was disabled. Export metadata and generated export timestamps were disabled. Tampermonkey synchronization, automatic userscript updates, and cloud features were disabled.

### Superpower

The individual current conversation and “Export all messages” were selected. Markdown was checked; JSON, text, and PDF were unchecked. Assistant-only and selected-message modes were not selected. Archived-conversation inclusion was enabled because all three controls were archived. No Drive, synchronization, upload, sharing, or remote conversion was used.

Superpower generated a ZIP even for a one-conversation Markdown export. Each ZIP was directed only to the program-created temporary directory. Only the single authorized Markdown member was copied byte-for-byte into `RAW_EXPORTS/SUPERPOWER`; no ZIP was placed in the authorized test directory.

## 7. Official Reference Methodology

The program-created temporary directory was:

`/private/tmp/gc_exporter_fidelity_test.AhAJE2u9`

It was validated as newly created, nonsymbolic, outside the repository, and specific to this test. Only `conversations-018.json`, which contained the three authorized IDs, was extracted from the account-wide package.

For each authorized conversation, the comparison:

1. located the exact conversation ID;
2. followed the intended `current_node` path;
3. retained visible user and assistant text in order;
4. retained legitimate consecutive assistant fragments;
5. excluded system, tool, hidden analysis/reasoning, and alternate branches;
6. extracted title, ID, role order, source metadata, and external URLs; and
7. created one bounded reference manifest.

Reference evidence:

| Conversation | Expected turns | Visible fragments | Manifest bytes | Manifest SHA-256 |
|---|---:|---:|---:|---|
| Musical Protolanguage Theory | 35 user / 35 assistant | 86: 35 user + 51 assistant | 1,780,730 | `5a97f4a88c966e1bab9860bb978fee1c08bbc2905d67e33d999a04489addb662` |
| Battles of Lexington and Concord | 6 user / 6 assistant | 15: 6 user + 9 assistant | 550,682 | `57a5fce4e7d4aec40c656a7869ba0cfad342a4d8c1a57f2518d4a4464fca5452` |
| Battle of Bunker Hill | 6 user / 6 assistant | 15: 6 user + 9 assistant | 398,027 | `4ce9360c3621446f8e268f4c8a9edd0d8c9a6d0d12e54d19024db20c1f66a2df` |

Two URL layers were kept distinct:

- **visibly grouped citation URLs:** URLs associated with citation groups visible in assistant responses; and
- **broader message-metadata URLs:** the complete normalized external-URL set recorded in official message metadata, including supplemental source/image metadata.

This distinction is evidence. Treating the broader layer as mandatory for `PASS` is an interpretation of the prompt's strict requirements and is labeled as such in the limitations.

## 8. Control-Conversation Descriptions

### Musical Protolanguage Theory

Conversation ID `6a5ae2cb-6884-83ea-963a-30f9786df86b` is a completed 35-prompt Grand Chronology conversation. The active path contains 35 user turns and 35 normalized assistant turns; 16 assistant turns contain consecutive assistant fragments.

### Battles of Lexington and Concord

Conversation ID `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908` is an intentional six-prompt `GC DRAFTS` conversation using the new abbreviated template. Its active path contains six user turns and six normalized assistant turns.

### Battle of Bunker Hill

Conversation ID `6a5fb132-a034-83ea-ba7e-5dd245f14940` is also an intentional six-prompt `GC DRAFTS` conversation using the new abbreviated template. Its active path contains six user turns and six normalized assistant turns.

## 9. Test Matrix

| Candidate and control | Narrative | Visible citation URLs | Missing broader URLs | Primary/repeat relation | Outcome |
|---|---|---:|---:|---|---|
| Mark Zhao — Musical | Exact, 35/35 | 83/83 | 75 | Same after export-time normalization | `FAIL_REPRODUCIBLE` |
| Mark Zhao — Lexington | Exact, 6/6 | 34/34 | 28 | Same after export-time normalization | `FAIL_REPRODUCIBLE` |
| Mark Zhao — Bunker Hill | Exact, 6/6 | 39/39 | 41 | Same after export-time normalization | `FAIL_REPRODUCIBLE` |
| Pionxzh — Musical | Exact, 35/35 | 83/83 | 5 | Byte-identical | `FAIL_REPRODUCIBLE` |
| Pionxzh — Lexington | Exact, 6/6 | 34/34 | 1 | Byte-identical | `FAIL_REPRODUCIBLE` |
| Pionxzh — Bunker Hill | Exact, 6/6 | 39/39 | 21 | Byte-identical | `FAIL_REPRODUCIBLE` |
| Superpower — Musical | 26/35 complete | 0/83 | 158 | Byte-identical | `FAIL_REPRODUCIBLE` |
| Superpower — Lexington | 4/6 complete | 0/34 | 62 | Byte-identical | `FAIL_REPRODUCIBLE` |
| Superpower — Bunker Hill | 2/6 complete | 0/39 | 86 | Byte-identical | `FAIL_REPRODUCIBLE` |

The complete 18-run matrix, original and preserved filenames, sizes, checksums, settings, and gate results appear in `TEST_MATRIX.csv`.

## 10. Candidate-by-Candidate Results

### Mark Zhao 6.8.1

All prompts and assistant responses matched the official active-path narrative after reviewed nonsemantic presentation normalization. Role order, paragraph order, tables, lists, quotations, mathematics, Unicode, and punctuation were complete. No internal turn tokens, hidden reasoning, duplication, reordering, or branch contamination appeared.

All visibly grouped citation URLs were preserved. The candidate omitted 75, 28, and 41 URLs respectively from the broader official metadata sets. Because the authorized `PASS` definition requires citations and external URLs to be complete, each failure is reproducible.

### Pionxzh 2.32.3

Pionxzh also preserved every prompt, response, paragraph, and visibly grouped citation URL. It retained substantially more of the broader metadata URL layer than Mark Zhao, omitting 5, 1, and 21 URLs respectively. Primary and repeat files were byte-for-byte identical.

The Markdown title was correct, but the conversation ID was not embedded. The source ID was independently verified through controlled navigation, so this is classified as a metadata difference rather than source ambiguity.

### Superpower 8.3.0

Superpower preserved the expected number and order of user and assistant fragments, all prompts, Prompt #35 for Musical Protolanguage, and every final summary. Nevertheless, it silently omitted material from 9 of 35 Musical responses, 2 of 6 Lexington responses, and 4 of 6 Bunker Hill responses.

Superpower preserved zero external citation URLs and left 24, 25, and 30 unresolved internal turn-reference tokens respectively. The primary and repeat file for each control were byte-for-byte identical, establishing reproducibility.

## 11. Conversation-by-Conversation Results

### Musical Protolanguage Theory

Mark Zhao and Pionxzh matched all 35 prompts and all 35 assistant responses. Superpower matched all 35 prompts but only 26 complete assistant responses after excluding citation markers and normalizing nonsemantic presentation. The affected responses were 2, 6, 8, 12, 18, 21, 28, 29, and 32. The total normalized character deficit across those responses was 14,790.

The present Superpower Musical output is 279,608 bytes with SHA-256 `d1f07d69501f408b12feb19990509c733376ebd4ad338fedb5fe8b3aebb27d8d`. It is byte-identical to the archived transcript and to the file used as the immutable reference in the July 28 Superpower completeness test.

**Evidence:** the earlier test correctly established byte identity between two files with that same hash.  
**Inference:** because that reference was itself the preserved Superpower-format transcript, the earlier result demonstrated reproducibility against that file rather than completeness against an independent OpenAI structured baseline. The present official-baseline comparison reveals the omissions without authorizing any alteration of the archived transcript.

### Battles of Lexington and Concord

The six-prompt draft structure was complete and exact for Mark Zhao and Pionxzh. Superpower responses 4 and 5 omitted 4,652 and 709 normalized characters respectively. Response 6, the draft's final metadata-summary response, was complete.

### Battle of Bunker Hill

The six-prompt draft structure was complete and exact for Mark Zhao and Pionxzh. Superpower responses 1, 3, 4, and 5 omitted 337, 628, 2,426, and 1,264 normalized characters respectively. Response 6 was complete.

## 12. Exact Discrepancy Descriptions

The exact normalized reference/candidate SHA-256 pairs, character counts, URL-set hashes, representative unresolved tokens, severity, and reproducibility status are recorded in `DISCREPANCY_LOG.csv`.

Superpower omissions included:

- complete or partial explanatory sections and paragraphs;
- chronology and historiography table rows;
- numbered and bulleted material; and
- a displayed transition formula with its accompanying explanation.

All affected assistant turns began and ended with the expected text after nonsemantic normalization; the missing material was interior. Superpower response 34 in Musical Protolanguage removed two leading spaces from 97 nested outline lines. Because every alphanumeric label and item remained complete and ordered, that difference was accepted as nonsemantic Markdown presentation and did not count as a narrative omission.

No narrative additions, duplications, or reorderings were found after citation artifacts were separated from narrative content.

## 13. Long-Response Analysis

Mark Zhao and Pionxzh passed paragraph-by-paragraph comparison for all five longest assistant responses in each control.

Superpower results:

| Control | Five longest response indices | Complete |
|---|---|---:|
| Musical Protolanguage | 2, 34, 5, 30, 28 | 3/5; responses 2 and 28 failed |
| Lexington and Concord | 4, 2, 5, 6, 3 | 3/5; responses 4 and 5 failed |
| Bunker Hill | 4, 5, 2, 3, 6 | 2/5; responses 3, 4, and 5 failed |

The failures were not simple end truncations. They were interior omissions inside otherwise beginning-to-end responses.

## 14. Prompt #35 Analysis

Musical Protolanguage Prompt #35 was complete and literal in every candidate output, including all settings, metadata, timestamp forms, and closing summary request.

Prompt #35 is `NOT_APPLICABLE_INTENTIONAL_6_PROMPT_GC_DRAFT` for Lexington and Bunker Hill. Their six-prompt structure was intentional and was not scored as a 35-prompt protocol failure.

## 15. Final-Summary Analysis

The Musical Protolanguage final assistant summary, response 35, was complete in every candidate output.

The Lexington and Bunker Hill final draft summaries, response 6, were also complete in every candidate output. Superpower's material failures occurred in earlier responses rather than in the final summary.

## 16. Fragment Analysis

Mark Zhao and Pionxzh preserved the complete content and order of legitimate consecutive assistant fragments when normalized into role turns.

Superpower preserved the raw role/block structure and fragment order but not every fragment's content:

- Musical Protolanguage: 42 of 51 assistant fragments complete; 26 of 35 normalized responses complete.
- Lexington: 7 of 9 assistant fragments complete; 4 of 6 normalized responses complete.
- Bunker Hill: 5 of 9 assistant fragments complete; 2 of 6 normalized responses complete.

No fragment was assigned to the wrong role or reordered.

## 17. Citation and URL Analysis

| Control | Visible reference | Broader reference | Mark Zhao | Pionxzh | Superpower |
|---|---:|---:|---:|---:|---:|
| Musical Protolanguage | 83 | 158 | 83 | 153 | 0 |
| Lexington and Concord | 34 | 62 | 34 | 61 | 0 |
| Bunker Hill | 39 | 86 | 45 | 65 | 0 |

Mark Zhao's Bunker Hill set consists of all 39 visible citation URLs plus six additional image/source URLs, all of which are within the broader reference set.

Mark Zhao and Pionxzh therefore passed the visible-citation layer in all controls. Neither passed the broader official metadata-URL layer. Superpower failed both layers and substituted unresolved turn-reference tokens for citations.

## 18. Branch and Regenerated-Answer Analysis

All three candidates preserved the intended prompt order and normalized role order. No unintended regenerated answer, alternate branch, duplicate turn, or branch contamination appeared. The official reference manifests followed `current_node` and excluded alternate paths.

## 19. Hidden-Reasoning Analysis

No exporter leaked system, tool, hidden analysis, hidden reasoning, or thought material. Mark Zhao's Thought Process option and Pionxzh's Thinking Process option were explicitly off. Official-reference hidden nodes were excluded from the manifests.

## 20. Determinism Analysis

- Mark Zhao primary and repeat files differed only in the exporter-generated `Exported` timestamp; after normalizing that field, each pair was identical.
- Every Pionxzh primary/repeat pair was byte-for-byte identical.
- Every Superpower primary/repeat pair was byte-for-byte identical.

No `FAIL_NONDETERMINISTIC` result was assigned.

## 21. Privacy and Operational Observations

No credentials were requested, displayed, recorded, or stored by Codex. The owner completed ChatGPT sign-in personally.

No account, OAuth grant, paid plan, trial, cloud synchronization, Google Drive integration, upload, public link, or third-party conversion service was used. No conversation content was sent to a third-party converter.

Mark Zhao and Superpower are proprietary extensions with host access beyond a single output file. Pionxzh is publicly auditable but depends on Tampermonkey, whose effective permission surface is substantially broader than the userscript's narrow purpose.

## 22. Usability Observations

Mark Zhao produced readable Markdown with explicit title, roles, timestamps, and an embedded conversation URL/ID. Its original filename was meaningful but not collision-resistant, and the generated export timestamp prevents byte-identical repeats.

Pionxzh produced the most complete broader URL set and byte-identical repeats. Its title-based filename was readable but not collision-resistant, and its Markdown did not embed the conversation ID.

Superpower embedded the title and conversation URL/ID and reproduced its outputs exactly, but forced ZIP packaging, omitted narrative material and citations, exposed raw internal reference tokens, and presented more configuration and onboarding surface than a narrow exporter.

All preserved deterministic evidence filenames are collision-resistant and include candidate, conversation slug, primary/repeat status, and export timestamp. Raw content was not edited.

## 23. Limitations

1. The test covers three conversations and the exact observed versions only.
2. It is a fidelity and operational test, not a source-code or security audit.
3. The official package is a July 2026 snapshot. Current-browser exports from Mark Zhao and Pionxzh matched its complete narrative, supporting source-state consistency, but the test does not prove behavior for later ChatGPT or exporter versions.
4. The strict outcome treats every normalized external URL in official message metadata as mandatory. If the owner intended only URLs visibly presented as citations, Mark Zhao and Pionxzh would pass the narrative and visible-citation layers in all three controls. Changing that gate would be an owner-controlled methodological decision outside this test.
5. The dedicated Chrome profile and installed components remain available for owner review, but every test component is disabled.
6. No production workflow, routine exporter, or retroactive JSON-export process was created.

## 24. Actions Not Performed

The test did not:

- alter, rename, move, overwrite, or delete an archived transcript;
- write under `GC TEXT FILES`;
- modify `GC_GUIDELINES.md`, `AGENTS.md`, a skill, application, methodology file, spreadsheet, database, or index;
- run the Grand Chronology Verifier, any Grand Chronology application, the archived OpenAI Export Stager, or a recovery test;
- use PDF, remote conversion, bulk export, export-all, a shared link, or an unrelated conversation;
- install an unlisted exporter or userscript;
- create a vendor account, payment, subscription, trial, OAuth grant, or synchronization relationship;
- stage, commit, push, tag, publish, or create a pull request; or
- adopt or declare any candidate production-ready.

## 25. Preservation Confirmation

Final preservation checks confirmed:

- no existing file under `GC TEXT FILES` changed;
- no preexisting tracked file under `GC ARCHIVE` changed;
- no spreadsheet, database, index, application, methodology file, `AGENTS.md`, skill, or existing report changed;
- no source conversation was sent a message, edited, regenerated, branched, shared, renamed, archived, deleted, moved, or otherwise intentionally modified;
- no unrelated ChatGPT conversation was intentionally opened;
- no public shared link or third-party conversion transmission occurred;
- all raw candidate Markdown files remain byte-for-byte unedited;
- all repository files introduced by this session are inside the authorized test directory;
- the authorized test directory contains only the authorized structure, contains no symbolic links, and leaves the completed evidence untracked and uncommitted;
- all CSV files are parseable with consistent columns; and
- `CHECKSUMS.sha256` was generated last from recursively sorted relative file paths, excluding itself, and verified.

The final Git comparison records the same branch and HEAD, no tracked or staged changes, the four preexisting untracked comparison-package files unchanged, and one new untracked authorized test directory.

## 26. Candidate-Level Conclusions

### Mark Zhao

`NOT_ELIGIBLE`. It passed narrative and visible-citation fidelity in all three controls but failed the strict broader URL-set gate reproducibly.

### Pionxzh

`NOT_ELIGIBLE`. It passed narrative and visible-citation fidelity in all three controls and retained the largest broader URL set, but it still failed the strict URL gate reproducibly. Conversation-ID absence is an additional low-severity metadata limitation.

### Superpower

`NOT_ELIGIBLE`. It failed narrative, citation, internal-token, and usability gates reproducibly. Its Musical output confirms that byte identity with the existing archived transcript does not establish fidelity to the independent structured baseline.

## 27. Principal Recommendation

Do not adopt any tested exporter from this evidence. No candidate qualifies as the leading prospective option because none passed all three controls under the authorized definition.

Preserve this report as additive audit evidence. Do not alter the immutable Musical Protolanguage transcript or either draft transcript. If the owner later decides that the production requirement should cover visibly presented citation URLs rather than every supplemental message-metadata URL, that decision should be documented separately before any follow-up test. Under that narrower interpretation, Mark Zhao and Pionxzh—not Superpower—would be the appropriate candidates for later owner-controlled review.

## 28. Eligibility for a Later Adoption Decision

**No tested candidate is eligible for a later adoption decision under this controlled test's strict gates.**

Passing one narrative layer, producing a file, or reproducing the same output does not authorize production use. No exporter was adopted, and no Grand Chronology workflow was changed.
