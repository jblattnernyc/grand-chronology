# ChatGPT Exporter Markdown Fidelity Defect Report

**Project:** Grand Chronology  
**Owner:** John Blattner  
**Prepared by:** Codex, at the owner's direction  
**Report date:** October 10, 2026  
**Last updated:** October 12, 2026  
**Status:** Partial improvement in 6.13.0; preservation issue unresolved  
**Distribution:** Private internal report; separate support message emailed by the owner

## Executive assessment

ChatGPT Exporter 6.12.1 produces Markdown exports of two tested GPT-6 conversations that retain unresolved citation and entity structures. The Ocean County conversation additionally contains unconverted link elements and three confirmed omissions of venue names visible in the source answer. The observed failure therefore extends beyond citation formatting to substantive answer content.

Three exports of the first conversation reproduce the same content defects, including an export performed in an isolated Grand Chronology Chrome profile. A subsequent export of a second conversation demonstrates the missing-name defect. These results establish a repeatable preservation-fidelity problem within the tested scope; they do not establish that every conversation or exporter version is affected.

One owner-authorized repeat export of the Ocean County conversation on October 12, 2026, verified ChatGPT Exporter 6.13.0 and restored all three previously omitted venue names. However, the new file retains 64 internal citation markers, 39 internal entity markers, and 17 internal URL markers rather than fully converted Markdown. All six prompt sections match the earlier export, and an in-memory comparison found no residual text differences after the specific normalizations described in Section 5.2. This is a partial improvement, not a complete source-fidelity certification.

The current disposition remains **NOT ACCEPTABLE — OWNER DISPOSITION REQUIRED** under the project's existing preservation criteria. The 6.12.1 Ocean County export failed the owner's proposed citation-only condition because names were missing. Version 6.13.0 resolves those confirmed omissions, but entity and link conversion remain incomplete, citations remain unresolved, and comprehensive direct human source comparison has not been established. The issue therefore remains open.

## 1. Purpose, authority, and record boundaries

This report documents existing evidence for owner review and investigation tracking. The owner authorized preparation of the report without developer contact or conversation-content upload, then authorized saving a professional version in the active workspace `GC CHATGPT EXPORTER ISSUES - 2026-10-10`. Subsequently, the owner confirmed emailing a separately prepared and personally revised support message to Mark Zhao. The present update records that owner attestation and the completed read-only GPT-5.6 comparison; it does not constitute a submission of this internal report.

The October 12 update additionally records the separately authorized 6.13.0 test and the owner's correspondence boundary: no further requests to Mark Zhao unless he responds to the initial email and requests additional information. The report does not authorize further exports, software changes, source-conversation changes, transcript placement, workbook or SQLite updates, staging-file deletion, or Git operations. No complete transcript is reproduced here. The private evidence inventory below identifies the retained files and includes limited diagnostic excerpts.

The owner intends this workspace for eventual placement under `GC ARCHIVE/GC 2026` following resolution. It remains an active workspace. Closeout, owner acceptance, and separate archival accession authorization remain pending. This report is not a closeout record, and the workspace must not be staged, committed, or pushed at its active path.

## 2. Tested environment

| Item | Observed configuration |
|---|---|
| Browser and operating system | Google Chrome on macOS; exact browser and operating-system versions were not recorded |
| Dedicated profile | Grand Chronology; not signed into Chrome synchronization |
| Extension inventory in dedicated profile | ChatGPT Exporter only |
| Exporter | Mark Zhao / ChatGPTExporter.com; baseline version 6.12.1, controlled October 12 repeat version 6.13.0 |
| Official extension identifier | `ilmdofdhpnhffldihboadndccenlnfll` |
| Installation source | Chrome Web Store |
| Source conversations | Two intentionally abbreviated GPT-6 Grand Chronology drafts |
| Conversation scope | Complete current conversation; all six user prompts and six assistant responses |
| Export format | Markdown only |
| Staging directory | `/Users/john-blattner/GC EXPORT STAGER` |
| Extension lifecycle | Temporarily enabled for each controlled event; disabled after download |

Required settings were verified for the dedicated-profile tests: export buttons and selector auto-close enabled; filename pattern `{Timestamp}-{Custom Part}-{Conversation Title}` with `ChatGPT` as the custom part; conversation link, message timestamps, web sources, Deep Research references, content title, and user name enabled; Thought Process, email inclusion, and clipboard export disabled. Date settings were All, Year/Month/Day, and 24h. Role labels were Prompt and Response. The browser requested a save destination.

Site access covered ChatGPT and the exporter's declared domains. Incognito and file-URL access were disabled. No exporter account, subscription, public share link, or parallel PDF export was used. This was an operational verification, not a network-traffic audit.

## 3. Source conversations and test sequence

| Source | Private conversation identifier | Intended classification |
|---|---|---|
| New Jersey Rock Music Definition | `6ac91cee-c724-83e9-a176-3b13924bd9ce` | Intentional six-prompt draft |
| Rock And Roll Overview | `6aca6699-eb28-83ea-bee6-6b644f8c6e36` | Intentional six-prompt draft about rock and roll in Ocean County, New Jersey |

The first conversation has three retained Mark Zhao exports from October 9, 2026: the initial output, a controlled repeat, and a controlled export in the recreated dedicated profile. A separate Superpower for ChatGPT 8.4.7 test produced a retained ZIP on the same date. On October 10, a single controlled Mark Zhao export of the Ocean County conversation was saved in the dedicated profile.

The comparison distinguishes prior direct browser observations from later file inspection. Source labels and passages were observed during the authorized browser reviews. File counts, structures, and checksums were examined read-only. Source conversations were not edited, regenerated, or sent new messages during the controlled export tests.

On October 12, the owner authorized one controlled Ocean County Markdown repeat export. The installed official version was verified as 6.13.0; the Chrome Web Store listing reported an October 11, 2026 update. Permissions and required settings were unchanged. All 12 messages were selected, the exact emitted filename was retained without collision, and the extension was disabled immediately after download. Existing staged evidence remained unchanged. No source-conversation changes were made.

## 4. Expected and actual behavior — 6.12.1 baseline

### 4.1 Missing venue names: confirmed substantive content loss

Expected behavior is preservation of the venue names visibly presented in the first Ocean County answer's table. The exported replacements are:

| Visible source name | Raw exported replacement |
|---|---|
| Water Street Bar & Grille | `<Entity ref="turn185083business0" value={turn185083business0.name}/>` |
| Beachcomber Bar & Grill | `<Entity ref="turn185083business1" value={turn185083business1.name}/>` |
| The Broadway Bar & Grill | `<Entity ref="turn185083business7" value={turn185083business7.name}/>` |

The source associates these venues with Toms River, Seaside Heights, and Point Pleasant Beach, respectively. The exported table retains those localities and entertainment descriptions, but none of the three venue names appears anywhere in the Markdown file.

These expressions are references to values outside the exported text, not literal names. Consequently, the file is not a self-contained preservation of the answer. This is the decisive defect against a citation-only acceptance condition.

### 4.2 Literal-name entity annotations: information retained, conversion incomplete

Other entity structures contain literal names, for example:

```text
<Entity category="musical_artist" value="Bruce Springsteen"/>
```

The name survives in the raw attribute, but it has not been converted into ordinary readable Markdown. Viewer behavior was not comprehensively tested. The report therefore distinguishes retention in raw attributes from correct presentation and does not characterize every entity tag as complete information loss.

### 4.3 Citation structures: usable source connections not preserved

Citation structures remain unresolved, for example:

```text
<Cite refs={["turn143844search1","turn143844search7"]}/>
```

The identifiers do not independently supply bibliographic labels or destination URLs. The source interface presents readable citation controls, while the Markdown retains internal references. Citation-tag counts are not counts of unique sources; a tag can contain multiple references, and sources can recur.

### 4.4 Link elements: destinations retained in raw markup

The Ocean County output contains 17 unconverted `<Link .../>` elements. For example:

```text
<Link url="https://www.asburyamp.org/about" title="Asbury Park African-American Music Project (AP-AMP)"/>
```

These elements retain titles and URLs in attributes but do not become ordinary Markdown links. They should not be described as 17 wholly missing destinations. The distinction is incomplete conversion rather than demonstrated loss of those attribute values.

## 5. Comparative results

The following table records the 6.12.1 baseline. Section 5.2 separately records the 6.13.0 result.

| Output | Raw Cite tags | Literal-value Entity tags | Variable-value Entity tags | Raw Link elements |
|---|---:|---:|---:|---:|
| New Jersey: initial Mark Zhao export | 69 | 32 | 0 | 0 |
| New Jersey: repeat Mark Zhao export | 69 | 32 | 0 | 0 |
| New Jersey: isolated-profile Mark Zhao export | 69 | 32 | 0 | 0 |
| Ocean County: dedicated-profile Mark Zhao export | 64 | 36 | 3 | 17 |

Each Mark Zhao file contains only two conventional Markdown hyperlinks: the conversation link and exporter attribution. This count does not include URLs retained inside raw Link attributes.

The three New Jersey Mark Zhao files are identical after excluding their Updated and Exported header lines. The isolated-profile result substantially weakens an explanation based on interference from unrelated installed extensions or configuration unique to the earlier profile. It does not isolate every shared factor, including the conversation, account, browser product, exporter version, and ChatGPT service.

The Superpower 8.4.7 output also contains 69 citation tags and 32 entity tags. Its citation handling differs from Mark Zhao's, and it does not constitute an accepted fallback. Similar symptoms do not establish a shared implementation or root cause.

### 5.1 Historical GPT-5.6 comparison — October 10, 2026

At the owner's request, Codex inspected all 43 Markdown files under `GC TEXT FILES/GC GPT-5.6` read-only. All contained the Mark Zhao ChatGPT Exporter attribution. The collection comprised 15 files in topic folders, 27 drafts, and one protocol-error record. Export headers spanned July 31 through September 22, 2026.

The inspection searched for raw Cite, Entity, and Link tags, internal `turn` reference identifiers, variable-value entity expressions, and additional citation markers such as `oaicite`, `contentReference[`, and citation-delimiter characters. An expanded case-insensitive scan also checked HTML-unescaped text.

| Check | Result across 43 GPT-5.6 files |
|---|---:|
| Raw Cite tags | 0 |
| Raw Entity tags, including variable-value expressions | 0 |
| Raw Link elements | 0 |
| Internal turn reference tokens | 0 |
| Additional citation-marker matches | 0 |
| Files containing ordinary external Markdown links | 43 |
| External Markdown link occurrences, excluding conversation and exporter links | 8,718 |

The link total counts occurrences, not unique sources. Representative passages contained readable source labels and destination URLs. Link targets were not opened or checked for current availability.

The specific unresolved structures observed in the two GPT-6 drafts were therefore absent from the inspected GPT-5.6 collection. This supports a compatibility-change hypothesis, but it is not a controlled comparison of the same conversations or exporter versions. The exact exporter version used for each historical file was not established by this inspection.

The inspection did not reopen the original conversations, repeat exports, or certify complete source fidelity. Silent omissions cannot be excluded by scanning exported files alone. No archived transcript was modified, and these findings provide no basis for replacing the accepted GPT-5.6 records or reopening their completed preservation workflows.

### 5.2 Controlled 6.13.0 test — October 12, 2026

The new Ocean County export is evidence E6. It contains six prompt sections and six response sections in the expected alternating order. All six prompt sections, including the final metadata, match E5 exactly. Each of the three previously omitted venue names now appears once and matches the label inspected in the source interface: Water Street Bar & Grille, Beachcomber Bar & Grill, and The Broadway Bar & Grill.

| Feature | 6.12.1 Ocean County export (E5) | 6.13.0 Ocean County export (E6) |
|---|---|---|
| Three previously omitted venue names | Absent; variable references only | All three present |
| Citation representation | 64 raw Cite tags | 64 internal citation markers |
| Entity representation | 36 literal-value and 3 variable-value Entity tags | 39 internal entity markers containing names |
| Link representation | 17 raw Link elements | 17 internal URL markers containing labels and destinations |
| Conventional Markdown hyperlinks | 2 | 2 |
| Internal turn-reference occurrences | 137 | 134 |

The absence of the old angle-bracket tags does not establish correction. They have been replaced by internal marker syntax using private-use Unicode delimiters. For example, a formerly missing name is now present within this unresolved entity marker:

```text
entity["turn185083business0","Water Street Bar & Grille"]
```

The 64 citation markers retain internal references rather than usable source connections. The 17 URL markers retain their labels and destinations, for example:

```text
urlAsbury Park African-American Music Project (AP-AMP)https://www.asburyamp.org/about
```

These are not conventional Markdown hyperlinks. The two conventional links remain the conversation link and exporter attribution. Marker counts do not represent unique sources.

An in-memory comparison excluded the Updated and Exported header lines, removed the differing citation representations, normalized entities to their literal names, converted both link representations to comparable label-and-URL text, decoded HTML entities, removed punctuation escaping and table-divider differences, and collapsed whitespace. For the three names absent from E5, the comparison supplied the independently observed source labels. Under those explicit transformations, no residual text differences remained. Neither evidence file was rewritten.

This comparison supports continuity of the retained text and identifies a specific improvement in name preservation. It is not a byte-equivalence finding, an independent reconstruction of missing citation destinations, or a comprehensive comparison of every answer against the source. In particular, supplying the three source labels for comparison does not make E5 complete. The differing Updated and Exported headers do not by themselves demonstrate that the source conversation was edited.

Version 6.13.0 therefore represents partial improvement while citation, entity, and link conversion defects remain unresolved. Full preservation acceptance has not been established.

## 6. Preserved features and assessment limits

The Mark Zhao outputs preserve six alternating prompt and response sections, matching conversation identifiers, and final draft metadata. Inspected prose passages—including response interiors, timeline material, and summary text—matched the visible source. These are targeted comparisons, not certifications that every paragraph in both conversations is intact.

The Ocean County timestamp records October 10, 2026, at 12:45:32 EDT, corresponding to `2026-10-10T16:45:32Z` and Unix seconds `1791650732`. Its four recorded representations are internally consistent. No evidence from these tests implicates the Runner's timestamp generation as the cause of the response-content defects.

### 6.1 Conversation-title observations — owner clarification, October 12, 2026

For the New Jersey draft, John observed “New Jersey Rock Music Definition,” later recorded “Explain New Jersey Rock Roll” in Draft Runner, and subsequently saw the earlier title again in the web conversation. John clarified that conversation titles change during generation of the first response, but he does not know whether the relevant change occurred after generation of the final prompt. The observations therefore do not establish a post-final-prompt title change or its exact timing. This remains a title-history discrepancy with uncertain timing, not a demonstrated exporter or Runner defect.

For the Ocean County draft, the browser title and export header read “Rock And Roll Overview,” while the final prompt records “Rock and Roll Overview.” John clarified that he accidentally entered lowercase “and” in Draft Runner. The cause of this capitalization discrepancy is therefore an owner-confirmed entry error, not an unresolved interface behavior or demonstrated exporter defect.

These title observations are separate from the citation, entity, and link conversion findings. The source conversations and exported evidence remain unchanged. John's stated practice of refreshing the completed conversation before recording its title is a consistency check, not a guarantee of subsequent title stability. Conversation UUIDs remain the principal identifiers for distinguishing these two sources.

This investigation assesses export fidelity, not the historical accuracy of every claim in the conversations. Structural completeness, successful indexing, and correct timestamps cannot compensate for missing source content.

## 7. Causal assessment

The observed pattern is consistent with incomplete conversion of ChatGPT's structured content. Changes associated with the GPT-6 and Intelligent UI rollout are a plausible contributing factor, but a direct causal connection has not been established.

OpenAI's release notes identify October 7, 2026, as the start of the GPT-6 and Intelligent UI rollout in Chat. The documentation describes mixed text, visual, and interactive responses, but does not establish that the specific structures observed here were introduced by that release. OpenAI also describes the Simple layout preference as reducing, rather than eliminating, visual and interactive elements.

The historical comparison in Section 5.1 strengthens the evidence of a difference between the preserved pre-rollout exports and the current tests. It does not identify the onset or mechanism of the failure: conversations, content structures, export dates, and potentially exporter versions differ between the groups.

The available evidence cannot distinguish conclusively among a changed ChatGPT representation, preexisting exporter limitations exposed by these conversations, or another interaction. The October 12 result demonstrates improvement under the tested 6.13.0 conditions, but exporter version, test date, and potentially the ChatGPT service state changed together. It does not isolate the extension update as the sole cause. No claim is made about the internal implementation of either tested extension.

## 8. Reproduction procedure and resolution criteria

The controlled Mark Zhao procedure was:

1. Open the completed private conversation in the dedicated profile.
2. Verify exporter identity, installed version, permissions, and settings.
3. Enable the extension and refresh the conversation.
4. Select all 12 messages in the current conversation.
5. Export once as Markdown, retaining the emitted filename and bytes.
6. Confirm download completion and disable the extension.
7. Inspect the raw file and compare source content, particularly entity-bearing table cells.

This procedure records completed tests; it is not authority to repeat them.

A candidate resolution should be evaluated against the unchanged Ocean County conversation and demonstrate:

- Preservation of the three visible venue names in their correct table entries.
- Readable conversion of literal-name and variable-value entities.
- Preservation of citation labels and their associated destinations.
- Correct conversion of Link elements into usable links.
- Preservation of all intended messages, role order, metadata, and response content without unexplained additions or omissions.
- Successful direct human source comparison by John Blattner before archival acceptance.

Developer acknowledgment, a documented correction, or a controlled technical comparison would strengthen causal attribution. A successful test alone should not be described as proof that Intelligent UI caused the original defect.

## 9. Private evidence inventory

All files remain in `/Users/john-blattner/GC EXPORT STAGER`. E1–E5 were inventoried on October 10, 2026. All six files were checked read-only for the October 12 update; the five earlier files retain their previously recorded sizes and SHA-256 checksums. The ZIP checksum applies to the complete container.

| Evidence | Exact filename | Bytes |
|---|---|---:|
| E1 | `20261009-1319-ChatGPT-New Jersey Rock Music Definition.md` | 148,496 |
| E2 | `20261009-1737-ChatGPT-New Jersey Rock Music Definition.md` | 148,496 |
| E3 | `20261009-2247-ChatGPT-New Jersey Rock Music Definition.md` | 148,496 |
| E4 | `2026-10-09-conversations.zip` | 42,104 |
| E5 | `20261010-1258-ChatGPT-Rock And Roll Overview.md` | 132,230 |
| E6 | `20261012-1419-ChatGPT-Rock And Roll Overview.md` | 132,043 |

```text
E1  2e75d2d00e037d558743245f14a0e93c30b893229f057386d06d0690d824c55c
E2  176e1fce5e868317f0cd93c8a789ac7bd743444ccbcf4da4f084fce4a805e651
E3  9a142ab6eef29f3f141d98ca02982b061d1a27ecc4d641b9cdab7edd39844e1d
E4  c1eda7de5c49fa860056a67fa5a7b097d9915c40a0a22d161453233e67f7d302
E5  6785ed361e3dc0e87c0950f0525e9595e51a25e6befcd767cc0261d202da662b
E6  d1fe7309ffa39e5c4dd99b808d1a4d352a08dbd19c4acbb7ff68a8bf8d7f290c
```

E1–E3 are repeat captures with equivalent conversation content but different header metadata; they are not byte-identical duplicates. No evidence file was deleted, rewritten, renamed, or moved during report preparation. The evidence files remain external to this report's workspace; future accession planning must explicitly account for that separation.

### 9.1 Additional evidence — October 14, 2026

The separately authorized Thought Process Off/On comparison added E7 and E8 to the existing external staging folder. These designations extend the inventory without changing E1–E6. The earlier six-artifact counts describe the investigation at their recorded dates; the inventory now comprises eight artifacts. The complete procedure and comparison are documented in [ChatGPT Exporter Thought Process Off-On Comparison - 2026-10-14.md](<ChatGPT Exporter Thought Process Off-On Comparison - 2026-10-14.md>) and summarized in Section 14.

| Evidence | Setting and version | Exact filename | Bytes |
|---|---|---|---:|
| E7 | Thought Process Off; 6.13.0 | `20261014-1454-ChatGPT-Rock And Roll Overview.md` | 132,043 |
| E8 | Thought Process On; 6.13.0 | `20261014-1456-ChatGPT-Rock And Roll Overview.md` | 136,775 |

```text
E7  8ce46f7fdd8b36c3ef27b35af8ef064babff14fbb8130475aa1f50953c549adf
E8  c144e59a2c61a0e91be1f38928480e19dcb4b3630fe5ea6ee2241b289b8adaf8
```

Both files retain their exact exporter-emitted filenames and raw bytes at `/Users/john-blattner/GC EXPORT STAGER`. They remain experimental evidence, not accepted archival transcripts. Existing evidence must not be repaired, overwritten, renamed, or replaced.

## 10. Documentation consulted

The following public documentation was reviewed earlier in the investigation; no new external contact was made to prepare this report:

- [Official ChatGPT Exporter Chrome Web Store listing](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll): exporter identity, listed version, distribution, and advertised capabilities. The listing described non-PDF processing as occurring in the browser; this was not independently verified through traffic analysis.
- [OpenAI ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes): rollout chronology and described product changes.
- [OpenAI Intelligent UI documentation](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt): response presentation and the limitations of the Simple preference.

## 11. Developer correspondence — owner-confirmed submission

On October 10, 2026, John Blattner confirmed that he emailed Mark Zhao using the revised message saved in this workspace. He reported adding Mark's name to the greeting and removing a paragraph near the end to keep the message concise. Codex inspected the saved revision and, at the owner's request, renamed the file to reflect sent status without changing its contents.

The sent-message record is [ChatGPT Exporter Support Message - SENT - 2026-10-10.md](<ChatGPT Exporter Support Message - SENT - 2026-10-10.md>). Its preserved text includes the missing-name examples and a request for a fix or supported workaround. It does not include the subsequent suggested paragraph about the 43-file GPT-5.6 comparison; that finding must not be represented as part of the message sent.

| Submission record | Evidence and limitation |
|---|---|
| Sender and recipient | John Blattner to Mark Zhao, as confirmed by the owner |
| Submission date | October 10, 2026, based on the owner's confirmation in this task |
| Exact sending time and recipient email address | Not recorded or independently verified |
| Saved message size | 968 bytes |
| Saved message SHA-256 | `db8cf886735065f66093981c9cd7c79f912c186afe72cf0c939591adeb19b0bc` |
| Delivery or acknowledgment | Not independently verified |
| Developer response | Owner reported no response before the 6.13 test; none provided in this task as of October 12, 2026 |

The sent status is an owner attestation, not a claim that Codex accessed the owner's email or verified delivery. Codex did not send the message or upload conversation content. No submission of the complete internal report or full transcripts is recorded.

### 11.1 Owner correspondence boundary — October 12, 2026

John Blattner does not wish to make further requests to Mark Zhao concerning his specific research methodologies or use of the extension unless Mark responds to the initial email and asks for more information. Accordingly, no unsolicited follow-up message, additional support request, or follow-up draft is to be prepared or sent. Findings will remain in this private internal report. The original sent-message record must remain unchanged.

If Mark responds and requests additional information, the owner may review that request and direct an appropriately limited response. Such a request would not itself authorize Codex to transmit the internal report, conversation content, or other private evidence. No follow-up was prepared or sent for this update.

## 12. Current disposition

Retain the source conversations and staged evidence unchanged pending owner disposition. The evidence does not support routine archival acceptance on a citation-only exception. No transcript placement, workbook update, SQLite operation, Git operation, developer submission, or conversation-content upload was performed as part of preparing this report.

The investigation remains open after partial improvement in 6.13.0. Preserve the sent message as the record of the owner's submission, retain all six staged artifacts, and keep the exporter disabled pending a separately authorized operation. A proposed fix, changed setting, or new exporter release must be assessed against the resolution criteria in Section 8 before archival acceptance. Developer correspondence or a claim of a fix does not itself establish successful preservation. This update does not initiate monitoring, another export, or an external request.

The workspace remains active; no closeout or archival accession is claimed. Any response supplied by the owner may be recorded and assessed, and a future controlled test may proceed only under separate owner authorization when justified. There is no pending action to solicit a response from Mark Zhao. Further correspondence must respect Section 11.1, and external disclosures require applicable owner authorization.

## 13. Addendum — Native-copy comparison and owner disposition, October 13, 2026

This owner-authorized addendum supplements the preceding October 12 state without revising its text or dates. The detailed evidence, methods, and limitations are recorded in [ChatGPT Exporter and Native Copy Comparison Report - 2026-10-13.md](<ChatGPT Exporter and Native Copy Comparison Report - 2026-10-13.md>). The investigation compared selected passages of the existing Ocean County 6.13.0 export (E6) with owner-supplied Copy-button samples and authorized inspection of the corresponding ChatGPT interface. No new export was created.

### 13.1 Work-area paragraph and final-answer boundary

Direct inspection confirmed that the paragraph beginning “I will distinguish the history of the music from its historiography…” appears inside the expandable “Worked for 1m 14s” area, above the historiography answer's title. The supplied copied answer begins with that title. Its omission of the preliminary paragraph is therefore not evidence of missing final-answer prose. E6 includes the paragraph before the title within the exported response without identifying its work-area placement.

This is a confirmed content-boundary difference. It does not establish hidden-reasoning exposure, a particular internal message channel, or a proven failure of the recorded Thought Process: Off setting. The vendor's treatment of preliminary work-area statements remains unverified. Existing export evidence must remain unchanged.

### 13.2 Ordinary hyperlinks and citation preservation

The received historiography sample preserves six explicit hyperlinks with labels and destinations corresponding to those retained inside E6's internal URL markers, including the AP-AMP link and five links in the archival institutions table. Citation controls behave differently: examined copied citations retain source labels, favicon links, and additional-source indicators without complete cited destinations.

The inspected “Google Books +2” group exposes three source-control labels in ChatGPT: Google Books, Daniel Wolff, and Monmouth University. The copied sample retains only the first label, a favicon link, and “+2.” A specific Google Books destination was observed in an external tab already opened by the owner's interaction. The other destinations and the mapping between individual exported internal identifiers and source URLs remain unverified. This confirms incomplete preservation of citation identity in the received copy, not the technical cause of the loss or the scholarly adequacy of the cited sources.

The samples also demonstrate readable venue names and organized tables in the reported Paste and Match Style route, while the first ordinary-paste sample fragments the venue table. Some emphasis visible in the source is absent from the received copies. Paste commands were not independently observed, and clipboard representations were not inspected; these are findings about the received copying-and-pasting results, not defects conclusively assigned to the Copy button alone. No whole-conversation fidelity certification or alternative archival workflow was established.

### 13.3 Owner decision and continuing boundaries

After considering a simple custom Markdown exporter, John Blattner decided: **“I will continue to evaluate Mark Zhao.”** Custom-exporter implementation was not authorized or begun and will not proceed under this task. Continued evaluation does not establish acceptance of the affected 6.13.0 output or change the existing preservation criteria.

The investigation remains open. The staged evidence, sent support message, October 12 handoff, and October 13 comparison report remain unchanged. No methodology, application, workbook, SQLite, Git, or archival-accession operation is authorized by this addendum. Another export requires separate owner authorization. The correspondence restriction in Section 11.1 remains in force; no follow-up request or draft was prepared or sent.

## 14. Addendum — Thought Process Off/On comparison, October 14, 2026

This owner-authorized addendum records the completed setting experiment and extends the evidence inventory in Section 9.1. It supplements the preceding dated findings without revising their text or dates. The detailed record is [ChatGPT Exporter Thought Process Off-On Comparison - 2026-10-14.md](<ChatGPT Exporter Thought Process Off-On Comparison - 2026-10-14.md>).

### 14.1 Controlled comparison and result

John Blattner authorized two Markdown exports of the unchanged Ocean County draft, conversation UUID `6aca6699-eb28-83ea-bee6-6b644f8c6e36`, using the current official ChatGPT Exporter release with Thought Process Off and then On. Installed version 6.13.0 and the official distribution were verified. All twelve messages were selected for both exports, with the remaining displayed settings unchanged. E7 was exported at 14:54:54 EDT and E8 at 14:56:55 EDT on October 14, 2026. The conversation was reloaded before E8; no messages, titles, branches, or responses were edited or regenerated.

Enabling Thought Process did not resolve the documented defects. Both files contain six alternating prompt/response pairs, 64 internal citation markers, 39 entity markers, 17 URL markers, and only two conventional Markdown links: the conversation link and exporter attribution. All three previously omitted venue names remain present in both. The marker sequences within corresponding responses are identical, not merely equal in count.

The complete difference consists of a changed export-timestamp line and six inserted blocks of process-related material, totaling 4,732 additional bytes in E8. All six prompts, including final metadata, are identical; no existing response text or table lines were deleted or replaced. The added blocks contain no HTTP or HTTPS URLs and supply no mapping from internal citation identifiers to source destinations. E7 matches E6 exactly after excluding only the Updated and Exported header lines; comparisons did not alter any saved file.

The added material is formatted as blockquotes, but the preliminary historiography paragraph identified in Section 13.1 remains ordinary, unquoted prose in both E7 and E8. The setting therefore does not correct its confirmed work-area attribution problem. This finding does not establish hidden-reasoning exposure or the extension's internal classification mechanism.

### 14.2 Limits and continuing disposition

The result applies to this conversation and this Off/On pair. Reloading before E8 means setting and page-load state were not perfectly isolated, although existing answer text and unresolved markers remained identical. The experiment does not certify complete live-source fidelity, historical accuracy, or behavior across other conversations or releases.

Both samples remain **NOT ACCEPTABLE — OWNER DISPOSITION REQUIRED**. Keeping the preferred Thought Process setting Off is supported by the result; no methodology change, citation-only exception, manual-repair workflow, or archival acceptance is established. The setting experiment is complete, while the broader exporter-fidelity investigation remains open. A relevant correction or observed behavior change may justify a separately authorized evaluation; a version-number change alone does not establish correction or require requalification.

After the experiment, Thought Process was restored to Off and the extension was verified disabled. All six earlier staged artifacts retained their recorded checksums, and subsequent read-only analysis confirmed E7 and E8 remained unchanged. These are completed operational observations, not a fresh browser-state verification during this documentation update.

This update authorizes no further export, source-conversation change, developer correspondence, application work, transcript placement, workbook or SQLite change, Git operation, workspace closeout, or archival accession. The sent support message and other reports remain unchanged. Section 11.1 continues to govern correspondence; no follow-up was prepared or sent.
