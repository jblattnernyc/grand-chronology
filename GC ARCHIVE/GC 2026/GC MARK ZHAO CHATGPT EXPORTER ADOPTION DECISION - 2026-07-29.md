# ADOPTED — OPERATIONAL USE NOT YET AUTHORIZED

# Grand Chronology Mark Zhao / ChatGPTExporter.com 6.8.1 Adoption Decision

**Project:** Grand Chronology  
**Project owner and decision authority:** John Blattner  
**Decision date and effective date:** July 29, 2026  
**Record type:** Additive owner adoption decision and operating-policy record  
**Adopted primary exporter:** Mark Zhao / ChatGPTExporter.com, version `6.8.1`  
**Approved fallback candidate requiring separate activation authority:** Pionxzh, version `2.32.3`  
**Excluded exporter:** Superpower ChatGPT, version `8.3.0`  
**Decision status:** `ADOPTED`  
**Operational status:** `OPERATIONAL USE NOT YET AUTHORIZED`  

> **Controlling notice:** This record approves adoption and the documentation implementation described below. It does not authorize browser or extension operation, installation, activation, ChatGPT access, a production export, transcript placement, spreadsheet or SQLite work, or the first operational use of the adopted workflow.

## 1. Executive Decision

John Blattner, owner of the Grand Chronology project, expressly decides:

1. Mark Zhao / ChatGPTExporter.com version `6.8.1` is adopted as the primary Grand Chronology individual-conversation Markdown exporter.
2. Adoption is limited to version `6.8.1` and the controlled operating requirements approved in this record and derived from the July 28 adoption-workflow proposal.
3. A later Mark Zhao exporter version must not be used unless it first passes a separately owner-authorized regression test and receives a new owner decision.
4. Pionxzh version `2.32.3` remains the approved fallback candidate, but installation, activation, or use of that fallback requires separate explicit owner authorization.
5. Superpower ChatGPT version `8.3.0` must not be used for Grand Chronology preservation exports.
6. The required preservation boundary is the complete visible intended conversation, including visible citations, source labels, and external links. Supplemental URLs found only in backend message metadata are outside that required boundary.
7. The earlier strict all-metadata-URL classifications remain historically valid and must not be rewritten.
8. Eligibility, adoption, installation, activation, and operational use are distinct states.
9. This decision authorizes documentation of adoption but does not authorize operation of the exporter or the beginning of production exports in this session.
10. The earlier in-chat approval that John Blattner retracted remains historically retracted. This dated instruction is a new, explicit, superseding owner decision; it does not retroactively reinstate the retracted statement.

## 2. Decision Status

| State or action | Status on July 29, 2026 |
|---|---|
| Mark Zhao 6.8.1 eligibility | Established July 28, 2026 |
| Mark Zhao 6.8.1 adoption decision | Approved |
| Documentation implementation | Authorized and implemented by this task |
| Installation | Not authorized or performed by this task |
| Browser or extension operation | Not authorized |
| Operational activation | Not authorized |
| First production export | Not authorized |
| Transcript placement | Not authorized |
| Spreadsheet or SQLite index work | Not authorized |

The controlling status is therefore:

**ADOPTED — OPERATIONAL USE NOT YET AUTHORIZED**

## 3. Owner Authority

John Blattner is the owner of the Grand Chronology project and the authority for this adoption decision. This record is the affirmative, dated owner decision contemplated by the July 28 adoption-workflow proposal. It supersedes the prior nonadoption status prospectively while preserving the proposal, the earlier eligibility decision, the comparative analysis, and the retracted in-chat approval as unchanged historical records.

## 4. Scope and Effective Date

This decision is effective July 29, 2026. It applies only to:

- Mark Zhao / ChatGPTExporter.com version `6.8.1`;
- an individually selected, currently open ChatGPT conversation;
- Markdown output only;
- the complete visible intended conversation on the intended active path;
- the exact settings and controls stated in this record;
- controlled local staging, provenance recording, raw-byte preservation, direct human review, classification, and later placement; and
- prospective Grand Chronology sessions or other exports separately authorized by the owner.

It does not authorize a retroactive re-export campaign, replacement of an existing transcript, bulk export, another exporter version, another primary exporter, Pionxzh activation, or any operational action during this documentation task.

## 5. Evidence Base

This decision relies on the following controlling and supporting records:

1. `GC CHATGPT VISIBLE-CONVERSATION FIDELITY AND EXPORTER ADOPTION-ELIGIBILITY DECISION - 2026-07-28.md`
2. `GC MARK ZHAO CHATGPT EXPORTER ADOPTION WORKFLOW PROPOSAL - 2026-07-28.md`
3. `GC CHATGPT EXPORTER MARKDOWN FILE FORMAT COMPARATIVE ANALYSIS REPORT - 2026-07-29.md`
4. `GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/CONTROLLED_FIDELITY_TEST_REPORT.md`
5. `GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/TEST_MATRIX.csv`
6. `GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/DISCREPANCY_LOG.csv`
7. `GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/SOURCE_AND_CONFIGURATION_INVENTORY.csv`
8. The controlled test's three reference manifests and eighteen preserved raw candidate exports.
9. `GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CHATGPT_EXPORT_TOOL_COMPARISON_REPORT.md`
10. `GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CANDIDATE_COMPARISON.csv`
11. `GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/SOURCE_INVENTORY.csv`
12. `GC_GUIDELINES.md`, `AGENTS.md`, `USER_GUIDE.md`, and the repository-owned Grand Chronology skill.

The evidence establishes behavior for the tested versions and controls. It is not a source-code or comprehensive security audit and does not establish the present state of a distribution page, browser permissions, pricing, account requirements, or a later ChatGPT interface.

## 6. Evidence-Package Integrity Verification

Before this decision was implemented:

- all 25 files listed in the controlled-fidelity package's `CHECKSUMS.sha256` manifest returned `OK`;
- all 3 files listed in the candidate-comparison package's `CHECKSUMS.sha256` manifest returned `OK`;
- the untracked adoption-workflow proposal was confirmed as 65,792 bytes with SHA-256 `eff9e6c2bfe22223ea7c857cf61f53098001b450b6d17289cd1c5e209458d0e0`; and
- the untracked comparative-analysis report was confirmed as 52,839 bytes with SHA-256 `390b401c3fc39d9671599c47d0284b43b8c074e6bb04cd73cd00d9de6e319827`.

The packages and the two untracked records were relied upon only after those checks passed. No evidence file was edited.

## 7. Relationship to the Earlier Strict-Gate Results

The July 28 controlled test applied a strict external-URL gate requiring preservation of every normalized external URL in official OpenAI message metadata, including supplemental URLs not visibly presented in the conversation. Under that gate, all nine candidate-conversation pairs were classified `FAIL_REPRODUCIBLE`.

Those classifications remain unchanged and historically valid. This decision applies the later owner-approved visible-conversation boundary to a different question: whether the exporter preserved the complete conversation visible to the reader, including visible citations and links. Under that boundary, Mark Zhao 6.8.1 and Pionxzh 2.32.3 passed all three controls; Superpower 8.3.0 failed all three controls reproducibly.

No test report, CSV, manifest, raw export, or historical classification is rewritten by this adoption.

## 8. Visible-Conversation Fidelity Boundary

The required preservation boundary consists of:

1. the correct conversation source, title, and intended active path;
2. every visible user message and assistant response in the correct order;
3. complete first and final messages;
4. complete Prompt #35 and the final assistant summary for an official completed session;
5. the complete final metadata-summary exchange for an intentionally abbreviated `GC DRAFTS` session;
6. every visible paragraph, heading, sentence, list item, table row and cell, quotation, formula, code block, Unicode character, and punctuation mark;
7. every visible citation label, source label, grouped citation, external citation URL, ordinary visible link, and visible bare URL;
8. complete and correctly ordered legitimate consecutive assistant fragments; and
9. sufficient identity, filename, version, time, byte-count, checksum, and review evidence for archival traceability.

An acceptable export contains no material omission, addition, duplication, reordering, corruption, unintended regenerated answer, alternate-branch contamination, hidden system or tool content, hidden analysis or reasoning, or unresolved internal reference token.

Reviewed nonsemantic Markdown presentation differences are acceptable only when all visible meaning, content, ordering, and link targets remain intact. Supplemental URLs present only in backend message metadata are not required. Their absence must not be relabeled as a visible-conversation failure.

## 9. Adoption of Mark Zhao 6.8.1

Mark Zhao 6.8.1 is adopted because it preserved the complete visible intended conversation in all three controls. It preserved:

- all 35 user and 35 assistant turns in the completed control;
- all 6 user and 6 assistant turns in each intentionally abbreviated draft control;
- complete Prompt #35 and final summaries;
- the five longest responses in each control paragraph by paragraph;
- every visibly grouped citation URL: 83 of 83, 34 of 34, and 39 of 39;
- correct role and fragment order; and
- freedom from observed hidden-reasoning leakage, unintended branches, duplication, reordering, and unresolved internal reference tokens.

Its embedded conversation URL and ID strengthen direct source-identity review. Its proprietary implementation, broader host access, non-collision-resistant original filename, and exporter-generated timestamp remain controlled limitations rather than findings of guaranteed safety.

## 10. Pionxzh Fallback Status and Activation Boundary

Pionxzh 2.32.3 remains the approved fallback candidate because it passed the same visible-conversation controls, preserved all visible citations, produced byte-identical repeats, retained more supplemental metadata URLs, and is open source.

It is not activated. Mark Zhao unavailability, suspension, version change, permission change, or failure does not automatically authorize Pionxzh or Tampermonkey. Any fallback activation requires a separate owner decision addressing:

- exact version and approved source;
- Tampermonkey's broader permission surface;
- installation and update controls;
- Pionxzh-specific settings and disablement;
- external conversation-ID recording because the tested Markdown did not embed the ID; and
- human review at least as strict as the Mark Zhao workflow.

## 11. Superpower Exclusion

Superpower ChatGPT 8.3.0 must not be used for Grand Chronology preservation exports. It failed all three visible-conversation controls reproducibly through interior narrative omissions, complete loss of visible citation URLs, and unresolved internal reference tokens.

No Superpower version may be substituted into the adopted workflow without a new, explicit owner decision and new controlled evidence. Existing Superpower transcripts, reports, and Verifier compatibility remain unchanged historical evidence and must not be modified or erased. No Superpower re-export or transcript-replacement campaign is authorized.

## 12. Approved Operating Requirements

The following requirements are adopted as mandatory controls for any later owner-authorized operation:

1. Use only Mark Zhao version `6.8.1`.
2. Use only the official authorized Chrome Web Store distribution.
3. Do not sideload.
4. Use a dedicated, local, nonsynchronized Grand Chronology browser profile with no unrelated extensions.
5. Enable the exporter only during an authorized export operation.
6. Export exactly one current conversation at a time.
7. Select Markdown only.
8. Include every visible user and assistant message.
9. Include explicit role labels when configurable.
10. Preserve visible citations, source labels, and external links.
11. Disable thought, reasoning, analysis, hidden-process, cloud, synchronization, upload, remote-conversion, and PDF functions.
12. Do not use selected-message, assistant-only, folder, project, date-range, bulk, or export-all modes.
13. Do not create a public share link.
14. Do not open external citation links during export or review.
15. Download to a controlled local staging location outside the repository and outside `GC TEXT FILES`.
16. Record the exporter-supplied filename before any rename.
17. Record conversation title, conversation ID, exporter version, export time, byte count, and SHA-256.
18. Preserve the raw Markdown byte-for-byte.
19. Use deterministic, collision-resistant staging evidence naming and the established deterministic final archival filename procedure.
20. Require direct human review before placement under `GC TEXT FILES`.
21. Treat a transcript as immutable after official placement.
22. Disable the extension after each authorized operation.
23. Stop if the installed version differs from `6.8.1`.
24. Stop if permissions, disclosures, account requirements, payment requirements, cloud behavior, or export behavior differ materially from the approved evidence.
25. Preserve failed or questionable exports outside official transcript folders until classified.
26. Never correct raw exporter output in place.
27. Never replace or repair an existing archived transcript.
28. Require separate owner authorization before activating Pionxzh.
29. Never use Superpower as a Grand Chronology preservation exporter.

These controls do not themselves authorize an operation.

## 13. Exact Approved Exporter Settings

| Setting or function | Approved value |
|---|---|
| Conversation scope | Current open conversation only |
| Output format | Markdown only |
| User messages | Include all visible user messages |
| Assistant messages | Include all visible assistant messages |
| Selected-message mode | Off / not used |
| Assistant-only mode | Off / not used |
| Folder, project, date-range, bulk, or export-all mode | Off / not used |
| Explicit role labels | On when configurable |
| Conversation title | On |
| Export and message timestamps | On, matching the tested profile |
| Conversation link | On |
| Web sources | On |
| Deep Research references | On |
| Thought Process, reasoning, analysis, or hidden process | Off |
| PDF | Off / not used |
| Text, CSV, JSON, image, or other parallel formats | Off / not used |
| Cloud, synchronization, upload, Drive, remote conversion, or public sharing | Off / not used |
| External link opening | Prohibited |
| Conversations per operation | Exactly one |

Exporter-added provenance, including an `Exported` timestamp, must remain unchanged. It is exporter metadata rather than conversational text and is a known cause of differing whole-file hashes between otherwise equivalent export events.

If a future interface omits, renames, combines, or materially changes a required control, the operator must stop rather than infer equivalence.

## 14. Dedicated Browser-Profile Requirements

Any separately authorized operation must use a dedicated local Chrome profile reserved for Grand Chronology export work. The profile must:

- remain signed out of Chrome synchronization and unrelated Google accounts;
- permit only the ChatGPT authentication necessary for the authorized source conversation;
- contain no unrelated extensions;
- keep Mark Zhao disabled except during the authorized operation;
- ask where each download should be saved;
- use only a local, nonsynchronized staging location;
- not be used for ordinary browsing, email, vendor accounts, or external citation navigation;
- keep other ChatGPT conversations closed;
- open exactly one intended private conversation; and
- create no public share link.

The session-production environment, including Time Stamper use for Prompt #35, remains separate when necessary. Prompt #35 must already be complete before export.

## 15. Installation, Version-Lock, and Permission Controls

The only approved distribution is the evidence-identified Chrome Web Store listing:

`https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll`

The approved identity controls are:

- product/developer: Mark Zhao / ChatGPTExporter.com;
- extension ID: `ilmdofdhpnhffldihboadndccenlnfll`;
- version: exactly `6.8.1`; and
- tested host-access baseline: `https://*.chatgptexporter.com/*`, `https://chat.openai.com/*`, and `https://chatgpt.com/*`, with Incognito access off.

The evidence records a Chrome Web Store disclosure concerning personally identifiable information and a vendor statement that Markdown processing is browser-local; it also records that PDF uses a backend. This decision does not independently validate those claims. PDF and remote conversion are prohibited.

Do not load unpacked source, install a CRX, use an unofficial mirror, or substitute a similarly named extension. Do not create an exporter account, accept a trial, subscribe, pay, grant OAuth, or enable synchronization.

Chrome may not provide a permanent version pin for a store extension. The controlling safeguard is an exact version check before every operation. If the official distribution does not supply exactly `6.8.1`, or if the installed version changes, stop. Installation, current store availability, current permissions, and current disclosures remain operational checks requiring separate authorization; none was performed for this decision.

## 16. Individual-Conversation-Only Export Boundary

An authorized event may involve exactly one recorded private conversation and one Markdown export. The title, full conversation ID, intended classification, expected user/assistant counts, and intended active path must be recorded before export.

Selected-message, assistant-only, folder, project, date-range, multi-conversation, bulk, and export-all modes are prohibited. No conversation may be regenerated, branched, edited, renamed, shared, archived, deleted, or otherwise changed to facilitate export.

## 17. Download Staging and Original-Filename Recording

Before first operational use, the owner must separately authorize an exact staging root. It must be an ordinary local directory, not a symbolic link, outside the repository and `GC TEXT FILES`, not cloud synchronized, and free of unrelated account data.

Create one new event directory per authorized export:

`YYYYMMDDTHHMMSSZ__chat-<full-conversation-id>__mark-zhao-6.8.1`

The exact path must not already exist. Do not merge event directories.

After download completion and before any rename:

1. confirm that the file is a regular `.md` file and not a symbolic link;
2. record the exporter-supplied filename exactly, including capitalization, spaces, punctuation, Unicode, and extension;
3. record the complete initial path;
4. record the initial byte count and SHA-256; and
5. do not edit the file to insert provenance.

The original filename is evidence but is not a unique archival identifier.

## 18. Conversation Identity, Export Time, Byte Count, and SHA-256 Requirements

A separate export-event record must include:

- exact conversation title;
- full private conversation ID and private source URL;
- intended classification and expected user/assistant counts;
- assistant/model identity when known;
- exporter product, developer, exact version, and extension ID;
- browser and operating-system versions;
- export start and completion times in Eastern Time and UTC;
- exact settings profile;
- original exporter filename;
- deterministic evidence filename;
- proposed final archival filename;
- initial and final byte counts and SHA-256 values;
- reviewer identity and review time;
- every mandatory gate result;
- discrepancies, repeat relationships, and independent-reference use; and
- final disposition and destination.

The embedded Mark Zhao title and conversation URL/ID must match the independently recorded source identity. A mismatch is a material failure.

Immediately after download and before opening the file in an editor, calculate byte count and SHA-256. Recalculate both after any rename, immediately before placement, and immediately after placement. All values must remain identical.

After the initial hash is recorded, the staging evidence filename is:

`mark-zhao-6.8.1__chat-<full-conversation-id>__export-<YYYYMMDDTHHMMSSZ>__sha256-<full-64-character-hash>__<bounded-ascii-title-slug>.md`

The title slug must be deterministic, lowercase ASCII, hyphen-separated, free of trailing punctuation, and bounded to filesystem limits. If the destination exists, stop.

The established final transcript filename remains:

`YYYY-M-D H-M-S-Topic_With_Underscores.md`

For an official session, derive its timestamp from Prompt #35, not the later export time. Confirm path absence and timestamp nonreuse. For a draft without Prompt #35, use an established source-session timestamp; if none exists, stop and request owner direction.

The exact durable location and retention policy for export-event records remains an operational matter requiring separate owner authorization before first use.

## 19. Raw-Output Byte-Preservation Requirement

The exporter-generated Markdown must remain byte-for-byte unchanged. Do not:

- correct spelling, headings, roles, citations, links, line endings, Unicode, punctuation, or metadata;
- add frontmatter, checksums, filenames, conversation IDs, or review notes;
- normalize the Markdown;
- open it in software that autosaves; or
- use it to overwrite or repair another file.

A filesystem rename or move is acceptable only when the before-and-after byte count and SHA-256 match. Provenance and review information belongs in a separate event record. An exporter-damaged or questionable file remains outside `GC TEXT FILES`.

## 20. Human Pre-Archive Review Requirements

Direct human review against the visible source conversation is mandatory while the exporter is disabled. File creation, correct first and final text, turn counts, complete Prompt #35, a complete final summary, and repeat hashes are not sufficient by themselves.

For every export, review:

1. source title and full conversation ID across the source, event record, and embedded Markdown link;
2. the complete first user message;
3. the complete final assistant response;
4. declared role counts, order, attribution, and legitimate assistant-fragment normalization;
5. the complete opening and ending paragraph of every assistant response;
6. at least one distinctive interior anchor from approximately the middle of every assistant response;
7. the five longest or structurally densest assistant responses paragraph by paragraph;
8. Prompt #35 and the final summary, or the applicable draft-final exchange;
9. every visible citation group, label, and link target without navigating to the link;
10. lists, tables, quotations, code, mathematics, Unicode, and punctuation;
11. unresolved internal reference tokens;
12. hidden process, system, tool, analysis, reasoning, or thought material;
13. unintended regenerated answers, alternate branches, duplication, and cross-conversation content; and
14. byte count and SHA-256 after review.

Any mismatch, loading anomaly, partial-download indicator, unusual file size, interface change, or reviewer uncertainty triggers expanded review of every paragraph and complex element in the affected responses.

The Grand Chronology Verifier remains entirely optional and advisory. It is not required, does not prove visible-content completeness, and does not determine official status.

## 21. Prompt #35 and Final-Summary Review

For a completed official session, the human reviewer must confirm:

1. exactly 35 normalized user prompts and 35 normalized assistant responses;
2. correct alternation;
3. the canonical Prompt #1 frame and canonical prompts 2 through 34;
4. the complete bracketed topic;
5. a quoted, nonplaceholder `AI-GENERATED TITLE`, except for the approved Local Ollama exception;
6. complete `ASSISTANT`, `DEVELOPER`, and `USER` fields;
7. complete settings and personalization details when applicable;
8. the complete human-readable Eastern Time timestamp with abbreviation and UTC offset;
9. the complete RFC 2822 timestamp with numeric offset;
10. the complete UTC ISO 8601 timestamp ending in `Z` at second precision;
11. the complete UNIX timestamp;
12. consistency among all timestamp forms;
13. the archival-reference marker;
14. the closing phrase `Could you please provide a summary of this conversation?`; and
15. the complete final assistant summary.

Compare Prompt #35 and the final summary literally with the visible source. Do not add or repair missing material.

## 22. Treatment of Intentionally Abbreviated `GC DRAFTS` Sessions

An intentionally abbreviated draft is not defective merely because it lacks 35 prompts or Prompt #35. Before export, record its draft classification, intended abbreviated sequence, expected turn counts, and expected final metadata-summary exchange.

For the documented six-prompt draft form, require 6 user and 6 assistant turns, correct order, all visible content, and the complete response 6 metadata-summary exchange. Apply the same identity, long-response, fragment, citation, link, complex-content, hidden-process, branch, and byte-preservation checks used for full sessions.

A faithful draft remains a draft and may be placed only within the applicable `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` boundary after separate authorization, review, and classification.

## 23. Long-Response and Interior-Content Review

Superpower's tested omissions frequently preserved the beginning and ending of a response while deleting material from its interior. Therefore:

- compare the five longest or densest responses paragraph by paragraph;
- compare an interior anchor in every other response;
- check long-response headings, transitions, sections, conclusions, and paragraph order;
- verify every nested list marker and item;
- verify every table header, row, cell, date, number, and readability-critical delimiter;
- verify quotations and attributions;
- verify code fences, language labels, indentation, literal characters, and lines;
- verify mathematics delimiters, operators, symbols, formulas, and explanations; and
- verify Unicode characters and punctuation.

Any anomaly triggers complete review of that response.

## 24. Citation and Visible-Link Review

The required boundary includes visible citation labels, source labels, grouped citations, external citation URLs, ordinary Markdown links, visible bare URLs, and surrounding explanatory text.

For every export:

- count and compare visible citation groups;
- compare labels and ordering;
- inspect link targets in the source interface and Markdown without opening them;
- confirm that every visible target is represented;
- confirm that no unresolved internal token replaces a citation; and
- confirm that surrounding prose is complete.

Do not open external links. Do not require supplemental URLs present only in backend metadata. Do not convert the visible-conversation standard into the earlier strict all-metadata-URL gate.

## 25. Fragment, Branch, Hidden-Reasoning, and Unresolved-Token Review

Legitimate consecutive assistant fragments must remain complete and correctly ordered, without lost boundary text, duplicated overlap, or incorrect role attribution.

Confirm that only the intended active answer path appears. Reject unintended regeneration, alternate branches, duplicated turns, cross-conversation content, hidden system or tool material, and hidden `Thoughts`, `Analysis`, `Reasoning`, or equivalent sections not visibly intended as conversation content.

Search for unresolved internal-reference forms such as `turn...search`, `turn...view`, `turn...cite`, `turn...academia`, and comparable implementation tokens. Any such unresolved token is a material failure.

## 26. Failure and Repeat-Export Handling

A material failure includes any omitted or truncated text, missing interior element, missing citation or visible link, hidden or unrelated addition, duplicate, reordering, role error, unresolved internal token, unintended branch, identity mismatch, partial download, unexplained byte change, or material change in permissions, disclosures, account requirements, cloud behavior, or exporter behavior.

Upon failure:

1. stop archival placement;
2. leave the raw file unchanged;
3. classify the event `FAILED`, `QUESTIONABLE`, or `INCONCLUSIVE`;
4. document the exact discrepancy;
5. keep the output outside `GC TEXT FILES`;
6. do not update a spreadsheet or SQLite index;
7. do not correct or overwrite the file; and
8. request owner direction when classification or an independent reference is required.

A routine passing export must not be repeated. One repeat may occur only for a failed, interrupted, materially discrepant, or ambiguous first export and only when the applicable operational authorization expressly permits it. The repeat must use the unchanged source, exact profile, version, permissions, and settings; create a new file; preserve the first file; receive its own identity and checksum record; and be compared with the source and first output.

The same failure twice is reproducible failure. Different failures are nondeterministic failure. A first failure followed by an apparent pass is intermittent behavior and requires an independently authorized reference and owner disposition before placement. More than one repeat requires separate owner authorization.

Any official OpenAI account-data reference requires separate, bounded authorization. The archived OpenAI Export Stager must not be used.

## 27. Immutable Transcript-Placement Boundary

Only a file that passes every applicable mandatory gate may later be placed under `GC TEXT FILES`, and placement itself requires separate authorization.

| Session classification | Placement boundary |
|---|---|
| Complete protocol-conforming official session | Correct official topic folder |
| Complete legitimate duplicate or test using all 35 prompts | `GC EXTRA CHATS` |
| Intentionally abbreviated, incomplete, partial, or unfinished session | `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` |
| Completed session intended as official but invalidated by a protocol defect | `GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS` |
| Exporter-damaged, questionable, or unresolved output | Controlled staging or a separately authorized evidence location outside transcript folders |

Before placement, confirm exact destination absence, filename conformance, classification, human acceptance, and hash identity. After placement, do not modify, overwrite, rename, move, delete, unlock, normalize, repair, or replace the transcript.

## 28. Spreadsheet and SQLite Sequencing Boundaries

Exporter operation, transcript placement, spreadsheet indexing, and SQLite indexing are distinct stages.

- Do not update a spreadsheet while a file is staged, failed, questionable, or unclassified.
- After an accepted transcript is separately authorized and placed, update only the corresponding `.xlsx` index under the existing schema and workflow.
- Do not add exporter-specific spreadsheet columns without separate owner authorization.
- Do not invoke or rebuild the SQLite index as part of exporter operation.
- Follow the index workflow only after the transcript and spreadsheet stages are complete.
- Do not change the index schema merely because Mark Zhao is adopted.
- Any exporter-provenance schema proposal requires separate authorization, nested index instructions, version changes, tests, and documentation.

Neither spreadsheet completion nor index appearance proves export fidelity. No spreadsheet or SQLite work is authorized by this decision task.

## 29. Extension Disablement After Each Authorized Operation

After an authorized download completes:

1. disable Mark Zhao immediately;
2. confirm and record that it is disabled;
3. do not use PDF, account, cloud, conversion, or sharing functions;
4. perform human review with the exporter disabled;
5. close the source conversation when review no longer requires it;
6. close unrelated tabs;
7. follow the separately approved sign-out policy;
8. close the dedicated profile; and
9. record closure in the event record.

If disablement cannot be confirmed, suspend the operation.

## 30. Privacy, Permissions, Cloud, Sharing, and Remote-Conversion Prohibitions

For every later authorized operation:

- use only the dedicated profile;
- keep browser synchronization off;
- create no vendor account;
- begin no subscription, payment, or trial;
- grant no OAuth access;
- enable no cloud storage, synchronization, upload, Drive integration, or remote conversion;
- do not use PDF;
- do not create or transmit a public ChatGPT share link;
- do not open external citations;
- store outputs only in the approved local staging location;
- treat private conversation IDs, URLs, and content as sensitive;
- compare permissions before use;
- expose no credentials, session tokens, cookies, or authentication artifacts; and
- install no other extension without separate authorization.

Stop if privacy disclosures, local-processing claims, permissions, account requirements, payment requirements, cloud behavior, or data-transfer behavior differ materially from the approved evidence.

## 31. Version-Change and ChatGPT-Interface Regression Policy

Approval applies only to Mark Zhao `6.8.1` and materially equivalent ChatGPT interface behavior represented by the July 28 controls.

Suspend use if:

- the installed extension version changes or updates automatically;
- the ChatGPT or browser interface materially changes relevant rendering or export controls;
- settings are renamed, removed, combined, or materially reorganized;
- permissions or disclosures change;
- embedded conversation identity disappears;
- citations, fragments, branches, roles, or long responses behave differently;
- a mandatory gate fails; or
- the download unexpectedly uses ZIP, PDF, remote conversion, or another format.

A later exporter version must not be used until a separately owner-authorized regression test is completed and a new owner decision is recorded. Interface-change resumption likewise requires owner-authorized regression evidence. At minimum, regression testing must cover a completed 35-prompt session, an intentionally abbreviated draft when applicable, long and fragmented responses, citations and visible links, complex textual structures, branch and hidden-process checks, and justified repeat analysis.

## 32. Suspension, Rollback, and Cessation Procedure

Rollback applies to operating policy, not to immutable transcripts.

When suspension is triggered:

1. stop all exports;
2. disable the extension;
3. leave staged and archived files unchanged;
4. isolate unresolved outputs outside transcript folders;
5. create an additive record of the trigger, affected events, versions, and findings;
6. do not replace or repair transcripts;
7. do not activate Pionxzh automatically;
8. determine whether regression testing or cessation is warranted; and
9. amend active documentation only through separate authorization.

If cessation is later approved, record explicit development and operational statuses in a new additive archive record, remove Mark Zhao from active instructions through authorized documentation changes, preserve all prior records and accepted transcripts, and disable or remove the extension only under explicit owner authority.

## 33. Documentation Amendments Implemented in This Session

The proposal's mandatory change map was applied to:

1. `GC_GUIDELINES.md`
2. `USER_GUIDE.md`
3. `AGENTS.md`
4. `skills/grand-chronology/SKILL.md`

Those documents now identify Mark Zhao 6.8.1 as adopted while retaining the separate operational-authorization boundary, exact-version and regression limits, raw-byte and human-review controls, Pionxzh fallback boundary, Superpower exclusion, optional Verifier status, immutable-transcript rule, and ceased/inactive status of the archived OpenAI Export Stager.

`README.md` was evaluated under the proposal's optional recommendation. Its neutral reference to the established workflow does not contradict this decision, so it was not amended. Spreadsheet, SQLite-index, Verifier, application, Autorunner, and archived Export Stager documentation did not require a base-adoption amendment and remained unchanged.

## 34. Operational Steps Still Requiring Separate Authorization

The following remain unauthorized until John Blattner separately approves them:

1. create, retain, configure, or operate the dedicated browser profile;
2. browse the Chrome Web Store distribution;
3. install, verify, enable, disable, remove, or update Mark Zhao;
4. select the exact local staging root and export-event record location;
5. access ChatGPT or open a conversation;
6. perform the first production export or any repeat export;
7. conduct a regression or fidelity test;
8. use an official OpenAI account-data reference;
9. perform direct browser-based human comparison;
10. place a transcript under `GC TEXT FILES`;
11. update an `.xlsx` spreadsheet;
12. rebuild or update the SQLite index;
13. activate Pionxzh or Tampermonkey; and
14. suspend, cease, or replace the adopted workflow.

## 35. Actions Not Performed

In implementing this decision:

- no browser or extension distribution page was opened;
- no Chrome or other browser profile was operated;
- no extension or userscript was installed, enabled, disabled, removed, updated, configured, or operated;
- no ChatGPT account or conversation was accessed;
- no conversation was exported, modified, regenerated, branched, shared, renamed, archived, deleted, or otherwise operated upon;
- no external citation link was opened;
- no screenshot, PDF, ZIP, database, spreadsheet, application, or binary asset was created;
- no vendor or developer was contacted;
- no account, subscription, payment, or trial was initiated;
- no cloud synchronization, upload, remote conversion, or public sharing was used;
- no new fidelity test was conducted;
- no Grand Chronology application or Verifier was run;
- the archived OpenAI Export Stager was not run, revived, redesigned, or imitated;
- no file was placed under `GC TEXT FILES`;
- no transcript, spreadsheet, database, index, application, or evidence file was changed; and
- no file was staged, committed, pushed, tagged, placed on a new branch, or submitted through a pull request.

## 36. Preservation Confirmation

This documentation implementation was bounded to one new additive archival record and the four mandatory active-document amendments.

- The authorized adoption-record path was absent before creation.
- The adoption record is a regular Markdown file and not a symbolic link.
- The two preexisting untracked proposal and comparative-analysis files remain byte-for-byte unchanged.
- No preexisting file under `GC ARCHIVE` changed.
- No file under `GC TEXT FILES` changed.
- No spreadsheet, database, SQLite index, application, transcript, or evidence file changed.
- Only `GC_GUIDELINES.md`, `USER_GUIDE.md`, `AGENTS.md`, and `skills/grand-chronology/SKILL.md` were amended.
- All changes remain unstaged and uncommitted for owner review.

The adoption record's final byte count and SHA-256 are intentionally reported outside the record to avoid self-referential checksum metadata.

## 37. Final Determination

Mark Zhao / ChatGPTExporter.com version `6.8.1` is the adopted primary Grand Chronology individual-conversation Markdown exporter, subject to every control in this record.

Pionxzh version `2.32.3` remains a separately authorized fallback candidate. Superpower ChatGPT must not be used for Grand Chronology preservation exports. The visible intended conversation is the controlling fidelity boundary, while the earlier strict all-metadata-URL results remain unchanged historical evidence.

This decision formalizes adoption only. It does not authorize or establish installation, activation, production operation, a first export, transcript placement, spreadsheet work, or SQLite-index work.

**ADOPTED — OPERATIONAL USE NOT YET AUTHORIZED**
