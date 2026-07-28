# Grand Chronology ChatGPT Conversation Export Tool Comparison

## Record Metadata

- **Project:** Grand Chronology
- **Owner:** John Blattner
- **Research date:** July 28, 2026
- **Report status:** `FINAL_RESEARCH_AND_RECOMMENDATION`
- **Phase:** Research and recommendation only
- **Repository branch at preparation:** `main`
- **Repository HEAD at preparation:** `c010ce58ac3837db1c018edf4c95ddcfc6763592`
- **Preexisting repository changes:** None
- **Candidate exporters installed, downloaded, configured, or operated:** None
- **ChatGPT conversations accessed or modified:** None
- **Active workflow change:** None
- **Production-readiness determination:** None; no untested candidate is declared production-ready
- **Public-source access date:** July 28, 2026, unless otherwise stated

## Executive Summary

The present market does not provide sufficient evidence to designate any untested ChatGPT exporter as production-ready for Grand Chronology. Popularity, favorable marketplace reviews, active maintenance, and vendor claims establish that several tools are plausible, but none of those indicators proves complete preservation of a long 35-prompt conversation.

The strongest candidates for a later controlled fidelity test are:

1. **ChatGPT Exporter - ChatGPT to PDF, MD, and more**, version 6.8.1, by Mark Zhao / ChatGPTExporter.com;
2. **ChatGPT Exporter**, userscript version 2.32.3, by Pionxzh; and
3. **Superpower ChatGPT**, version 8.3.0, by Saeed Ezzati, retained as the incumbent comparator.

This ranking is for testing priority, not adoption.

The first candidate combines the strongest current Chrome Web Store reputation, current maintenance, a free local Markdown path, documented source-link and citation handling, and a one-conversation workflow. The second offers the strongest combination of source transparency, established open-source adoption, direct conversation-API access, active releases, and Markdown/JSON output. Superpower remains necessary in the shortlist because Grand Chronology possesses unusually strong, discriminating evidence for it: one long conversation passed exactly, while other long conversations produced reproducible Markdown omissions. It is therefore both a candidate and a known positive/negative control.

Official OpenAI account data export should remain the **comparison baseline**, not the routine Markdown exporter. It is first-party and preserves structured conversation evidence, but it is account-wide, can take up to seven days, uses a download link that expires after 24 hours, and does not provide a convenient single-conversation Markdown export. It should be used selectively for fidelity adjudication and periodic validation.

Routine JSON export is **optional, not necessary**. Grand Chronology's operational archival format should remain readable Markdown. JSON is useful as source evidence, branch evidence, or a validation aid, but the available evidence does not justify a retroactive campaign to produce a JSON companion for every historical conversation.

The recommended prospective direction is Markdown-centered:

1. export exactly one completed conversation to a temporary location;
2. validate 35 normalized user turns and 35 normalized assistant turns;
3. verify Prompt #35 and the complete final summary;
4. compare the beginning and ending of every long response;
5. check citations, visible links, message order, fragments, duplicates, branches, and hidden-reasoning leakage;
6. archive only a candidate Markdown file that passes the review; and
7. retain official JSON only when needed as comparison evidence.

No workflow change is implemented by this report.

## Principal Recommendation

Authorize, in a separate session, a bounded three-candidate fidelity test using the three established controls:

- Musical Protolanguage Theory;
- Battles of Lexington and Concord; and
- Battle of Bunker Hill.

Test the Mark Zhao exporter, the Pionxzh userscript, and Superpower ChatGPT against an official OpenAI structured-data baseline. Use Markdown only for the candidate outputs, disable optional reasoning/thought export, select all intended visible user and assistant messages, and allow at most one repeat when an export fails or differs. Do not adopt any candidate unless all three conversations pass the defined textual-fidelity gates.

## Research Date and Scope

This report evaluates publicly available methods capable, or plausibly capable, of preserving one selected ChatGPT conversation. The longlist includes:

- official OpenAI account data export;
- native ChatGPT sharing and ordinary browser copy/print functions as comparison baselines;
- Chrome and Firefox browser extensions;
- open-source userscripts;
- an open-source Chrome backup extension;
- a representative web service that converts public ChatGPT share links; and
- the incumbent Superpower ChatGPT extension.

The principal requirement is dependable, readable Markdown. PDF, HTML, text, JSON, CSV, images, and other formats are recorded where relevant, but they do not displace Markdown as the normal Grand Chronology preservation format.

Images, uploads, generated files, thumbnails, previews, and other binary assets are outside the principal assessment. A candidate is not downgraded merely because it omits such assets. It is downgraded when an asset, interface component, or parsing rule causes surrounding text to be omitted, reordered, duplicated, or corrupted.

This report does not assess the factual correctness of the underlying conversations, perform a deep security audit, or inspect executable packages. It compares public evidence about fidelity, privacy, maintenance, usability, and cost.

## Grand Chronology Requirements

An acceptable routine exporter must preserve:

1. all 35 intended user prompts;
2. all 35 corresponding assistant responses after legitimate consecutive fragments are normalized;
3. correct role attribution and chronological order;
4. the complete Prompt #35 metadata block and timestamp;
5. the complete final assistant summary;
6. all long-response text without silent truncation;
7. readable headings, ordered and unordered lists, tables, quotations, formulas, and code blocks;
8. textual citations and visible links;
9. only the intended active conversational path;
10. no duplicated messages;
11. no unintended regenerated or alternate response;
12. no hidden system, tool, analysis, reasoning, or thought material that was not part of the intended visible transcript; and
13. a readable, stable Markdown file suitable for direct human review before archival placement.

Conversation identity should be recoverable through a meaningful title, source URL or conversation ID, and preferably a documented exporter version and export date. Source-message timestamps are useful but not mandatory when Prompt #35 already preserves the Grand Chronology session timestamp. An undocumented feature is treated as unknown, not present.

## Historical Superpower Evidence

Grand Chronology's local evidence is more probative than marketplace ratings because it compares exported content against independent records.

The July 22, 2026 fidelity audit examined 161 confidently matched ChatGPT Markdown transcripts. It found:

- 57 narrative-content exact transcripts;
- 10 formatting-only differences;
- 94 transcripts with substantive content defects;
- 107 citation-bearing transcripts, all with citation degradation;
- 88 of 90 addition cases containing hidden `Thoughts`, `Analysis`, or `Reasoning` material; and
- direct Markdown omissions in later-model conversations, including the Battles of Lexington and Concord control.

The July 28 Musical Protolanguage test then established an important counterexample. Superpower ChatGPT 8.3.0 produced a 279,608-byte Markdown file that was byte-for-byte identical to the immutable reference, including all 35 normalized assistant responses, 1,679 paragraph blocks, Prompt #35, and the final summary. Sixteen responses were represented by consecutive assistant fragments, and the export preserved them correctly.

The owner-supplied project context adds later reproducible Markdown omissions in the Battles of Lexington and Concord and Battle of Bunker Hill drafts. Taken together, the evidence demonstrates conversation-dependent behavior:

> Superpower 8.3.0 can export at least one very long Grand Chronology conversation completely, but it cannot be presumed reliable for every long conversation.

This mixed evidence is why Superpower remains a controlled-test candidate but cannot presently be treated as a sole preservation master.

The local evidence is documented in:

- `GC SUPERPOWER CHATGPT EXPORT FIDELITY AUDIT 2026-07-22/FINAL_REPORT.md`;
- `GC TEXT-ONLY MARKDOWN EXPORT SCOPE AND WORKFLOW REPORT - 2026-07-28.md`;
- `GC SUPERPOWER CHATGPT TEXT COMPLETENESS TEST - MUSICAL PROTOLANGUAGE - 2026-07-28/SUPERPOWER_TEXT_COMPLETENESS_TEST_REPORT.md`; and
- `GC OPENAI EXPORT STAGER CESSATION AND ARCHIVAL RELOCATION REPORT - 2026-07-28.md`.

These sources are inventoried as `L01` through `L04` in `SOURCE_INVENTORY.csv`.

## Research Methodology

### Source hierarchy

Evidence was prioritized in this order:

1. OpenAI product documentation;
2. official Chrome Web Store and Firefox Add-ons listings;
3. official public GitHub repositories and Greasy Fork listings;
4. project changelogs, release histories, and issue trackers;
5. published privacy and pricing pages;
6. aggregated marketplace-review evidence;
7. independent technical and user reports interpreted cautiously; and
8. Grand Chronology's direct comparison evidence.

All web citations point to direct source pages rather than search-result pages. The complete source ledger, access dates, evidence uses, and limitations appear in `SOURCE_INVENTORY.csv`.

### Evidence categories

- **STRONG:** direct controlled evidence, first-party documentation corroborated by independent structured evidence, or multiple high-quality sources that address the relevant question.
- **MODERATE:** clear primary-source feature, maintenance, privacy, and adoption evidence, but no controlled long-conversation fidelity comparison.
- **LIMITED:** credible public documentation but low adoption, short maintenance history, incomplete feature documentation, or no substantial issue/review record.
- **INSUFFICIENT:** essential identity, maintenance, privacy, or fidelity evidence is missing.

### Maintenance categories

- **ACTIVE:** current release or update activity and current ChatGPT compatibility evidence.
- **UNCERTAIN:** recent claims or source changes exist, but distributed-version identity, release continuity, or compatibility is unclear.
- **INACTIVE:** public evidence indicates abandonment, archival status, or no plausible current compatibility.

### Privacy categories

- **FAVORABLE:** first-party or auditable local processing with no material content-transmission concern identified.
- **ACCEPTABLE_WITH_LIMITATIONS:** local Markdown is documented, but broad permissions, closed source, optional remote services, token access, or policy ambiguity remains.
- **CONCERNING:** the ordinary method exposes the conversation publicly or transmits it to another party in a manner unsuitable for Grand Chronology.
- **INCONCLUSIVE:** the public record is inadequate for a responsible judgment.

### Grand Chronology disposition categories

- **RECOMMENDED_FOR_CONTROLLED_TEST**
- **PROMISING_WITH_LIMITATIONS**
- **NOT_RECOMMENDED**
- **INCONCLUSIVE**

These are qualitative classifications. No composite numerical score was manufactured.

## Longlist and Exclusion Criteria

Ten methods or baselines were retained because each represents a materially distinct route:

1. OpenAI account data export;
2. native ChatGPT share plus browser copy/print;
3. Superpower ChatGPT;
4. ChatGPT Exporter by Mark Zhao;
5. Pionxzh ChatGPT Exporter userscript;
6. sAIve;
7. ChatGPT Backup;
8. RevivalStack AI Chat Exporter userscript;
9. ChatArchive; and
10. ChatGPT Share Exporter web service.

Candidates were excluded when they were abandoned, duplicated a better-documented route, required an export-all workflow with no meaningful individual-conversation advantage, demanded manual bearer-token handling without sufficient offsetting evidence, or lacked verifiable identity and maintenance information.

### Notable exclusions

- **Grand Chronology OpenAI Export Stager:** excluded because development has ceased and operational status is inactive. It was not run, revived, redesigned, or treated as a candidate.
- **lencx/ChatGPT desktop application:** historically popular, with 54,000-plus GitHub stars, but the repository directs users to a successor concept, identifies version 1.1.0 as the previous version, and describes version 2.0 as prospective. Current export compatibility is not established. [Direct repository](https://github.com/lencx/ChatGPT)
- **FdezRomero/chatgpt-exporter CLI:** a low-adoption CLI that requires the user to obtain and supply a ChatGPT bearer token and is oriented toward account backup. Its credential-handling and setup burden are disproportionate for routine one-chat Grand Chronology use. [Direct repository](https://github.com/FdezRomero/chatgpt-exporter)
- **Numerous near-duplicate new Chrome extensions:** excluded where store adoption was negligible, source identity was absent, or no independent maintenance evidence existed.
- **Neo Cortex “AI Chat Exporter” extension family:** excluded because a July 2026 technical report identified remote upload behavior inconsistent with local-only marketing in the analyzed family. That report concerns the specified extension family, not every similarly named exporter. [MalExt ExporTheft report](https://malext.io/reports/ExporTheft/)
- **Self-prompting ChatGPT to recreate its own transcript:** excluded because generated reconstruction is not an export mechanism and can summarize, omit, or reformulate content.
- **Bulk migration and account-conversion kits:** excluded when their primary purpose was platform migration or whole-account processing rather than reliable routine export of one selected conversation.

## Comparative Summary

| Candidate | Version / date | Public adoption signal | Markdown | Maintenance | Evidence | Privacy | Grand Chronology disposition |
|---|---|---:|---|---|---|---|---|
| OpenAI account data export | Ongoing service; help updated July 2026 | Usage not published; available to personal Free, Plus, and Pro accounts | No direct routine Markdown | ACTIVE | STRONG | FAVORABLE | PROMISING_WITH_LIMITATIONS as baseline |
| Native share + browser copy/print | Current platform/browser features | Universally available; usage not published | No dependable direct Markdown | ACTIVE | LIMITED | ACCEPTABLE_WITH_LIMITATIONS | NOT_RECOMMENDED |
| Superpower ChatGPT | 8.3.0; July 22, 2026 | 100,000 Chrome users; 3,600 ratings; developer claims 400,000 users | Yes | ACTIVE | STRONG | ACCEPTABLE_WITH_LIMITATIONS | RECOMMENDED_FOR_CONTROLLED_TEST |
| ChatGPT Exporter by Mark Zhao | 6.8.1; July 22, 2026 | 100,000 Chrome users; 2,100 ratings; 4.9/5 | Yes, free | ACTIVE | MODERATE | ACCEPTABLE_WITH_LIMITATIONS | RECOMMENDED_FOR_CONTROLLED_TEST |
| Pionxzh ChatGPT Exporter | 2.32.3; July 5, 2026 | 24,496 total Greasy Fork installs; 2,600 GitHub stars | Yes | ACTIVE | MODERATE | ACCEPTABLE_WITH_LIMITATIONS | RECOMMENDED_FOR_CONTROLLED_TEST |
| sAIve | 0.0.8; July 22, 2026 | 529 Chrome users; 9 ratings; 4.1/5 | Yes | ACTIVE | LIMITED | ACCEPTABLE_WITH_LIMITATIONS | PROMISING_WITH_LIMITATIONS |
| ChatGPT Backup | 0.1.2; June 15, 2026 | 828 Chrome users; 18 GitHub stars | Yes | ACTIVE | LIMITED | ACCEPTABLE_WITH_LIMITATIONS | PROMISING_WITH_LIMITATIONS |
| RevivalStack AI Chat Exporter | 3.1.0; March 23, 2026 | 947 Greasy Fork installs; 206 GitHub stars | Yes | ACTIVE | LIMITED | ACCEPTABLE_WITH_LIMITATIONS | PROMISING_WITH_LIMITATIONS |
| ChatArchive | Store 0.1.0; repository changelog 1.0.0 | 3 Chrome users; 8 GitHub stars; no GitHub release | Yes | UNCERTAIN | LIMITED | FAVORABLE | INCONCLUSIVE |
| ChatGPT Share Exporter web service | Version and release date unknown | Usage unknown | Yes | UNCERTAIN | INSUFFICIENT | CONCERNING | NOT_RECOMMENDED |

Adoption figures are marketplace or repository snapshots, not cumulative-equivalent measures. Chrome “users,” Greasy Fork “total installs,” and GitHub “stars” are different metrics and should not be added or directly converted.

## Documented Format and Structure Capabilities

`D` means publicly documented or directly observed in Grand Chronology evidence. `N` means not supplied by that method. `U` means unknown. A documented feature is not a fidelity guarantee.

| Candidate | Roles | Title / identity | Source timestamps / metadata | Tables | Lists | Quotes | Code | Math | Citations / links | Long-chat evidence | Fragments | Branch behavior |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OpenAI data export | D | D | D | D in source content | D | D | D | D | D in structured source | D | D | D in mapping/current-node data |
| Native copy/print/share | U | D for share title/URL | U | U | U | U | U | U | U | Negative public reports | U | Visible/shared path only |
| Superpower | D | D | U for Markdown; JSON metadata available | D in Musical control | D | D | U in that control | D | Known degradation history | Mixed direct evidence | D in Musical control | Mixed historical evidence |
| Mark Zhao exporter | D | D | D claimed | D | D | U | D | D | D, including source links | Vendor and user evidence; no exact comparison | U | U |
| Pionxzh userscript | D | D | U | U | U | U | U | U | D; prior citation defect fixed in 2026 | API-based, no controlled long test | U | Raw JSON graph; Markdown behavior U |
| sAIve | D, presentation configurable | U | U | D | U | U | D | D | D | Claims off-screen capture | U | U |
| ChatGPT Backup | D, configurable | D | U in Markdown; raw JSON available | U | U | U | U | U | File-citation support documented | Stop/partial controls; no completeness test | U | Raw JSON available; Markdown behavior U |
| RevivalStack userscript | D | D | Export metadata D; source timestamps U | D | D | D | D | Limited sample evidence | D | Long-chat navigation, not completeness proof | U | U |
| ChatArchive | D | D | Export metadata D; source timestamps U | Improvement remains on roadmap | D | D | D | U | Links D; citation fidelity U | State-first plus DOM fallback; no controlled test | U | U |
| Share Exporter service | D | U | U | Claims formatting | Claims formatting | U | Claims formatting | U | U | U | U | Public shared snapshot only |

The detailed machine-readable matrix is in `CANDIDATE_COMPARISON.csv`.

## Candidate-by-Candidate Analysis

### 1. Official OpenAI account data export

**Identity and maintenance.** This is OpenAI's first-party Data Controls / Privacy Portal export. It is an active service rather than a versioned standalone product. OpenAI states that exports are available for personal Free, Plus, and Pro plans and are not available for ChatGPT Business or Enterprise accounts through this flow. The request can take up to seven days; the emailed link expires after 24 hours. [OpenAI export instructions](https://help.openai.com/en/articles/7260999-how-do-i-export-my-chatgpt-history-and-data)

**Capabilities.** The service exports account data as a ZIP rather than exporting one selected conversation. Official Edu documentation confirms `conversations.json` or numbered conversation JSON files for larger exports, together with account and conversation metadata and potentially files/assets. [OpenAI Edu export documentation](https://help.openai.com/en/articles/20001279) Grand Chronology's July 22 audit directly observed 25 numbered shards, 2,465 unique conversation IDs, message mappings, current-node evidence, and structured citation references.

**Fidelity.** This is the strongest available source-evidence baseline because it originates from OpenAI's own stored conversation representation. It is not automatically a readable archival transcript: consumers must select the intended active path and exclude hidden system/tool nodes when converting structured data. A raw JSON graph can preserve more than the intended visible transcript, including alternate branches and internal nodes.

**Privacy and security.** No new exporter vendor receives the conversation. The resulting account-wide package is nevertheless highly sensitive because it contains much more than one selected chat. The broad package must be stored, handled, and deleted under a deliberate evidence protocol.

**Usability and cost.** The export is included for eligible account plans, but it is delayed, bulk-only, and unsuitable as a routine one-chat Markdown action.

**Grand Chronology disposition:** `PROMISING_WITH_LIMITATIONS`, specifically as a comparison baseline. It should not replace the normal Markdown workflow.

### 2. Native ChatGPT share plus browser copy/print

**Identity.** This category combines ordinary browser copy/print functions with ChatGPT's current shared-link feature. It is included as a baseline, not as a unified exporter product.

**Capabilities.** Chrome can print a page and save the print output as PDF. [Google Chrome print documentation](https://support.google.com/chrome/answer/1069693?co=GENIE.Platform%3DDesktop&hl=en-GB) ChatGPT shared links create a snapshot of a conversation up to the sharing point; response-level sharing can instead include only one response. [OpenAI Shared Links FAQ](https://help.openai.com/en/articles/7925741-how-openai-uses-your-data) Neither method supplies dependable routine Markdown.

**Fidelity.** Browser copying and printing depend on what the page has rendered. A detailed May–July 2026 public report described long Chrome conversations in which copy omitted portions and Print/Save as PDF preserved the beginning and a later section while omitting the middle. The report is anecdotal rather than a controlled study, but it is directly relevant to silent truncation risk. [Public long-chat report](https://www.reddit.com/r/ChatGPT/comments/1tb6dt6/warning_chatgpt_long_chats_may_not_copy_or_export/)

**Privacy.** Local copying and printing do not introduce another service. A shared link is different: OpenAI warns that anyone with the link can view it, access is not granular, and the link has no expiration setting. Shared-link creation is therefore unsuitable for private Grand Chronology export merely to enable another converter.

**Grand Chronology disposition:** `NOT_RECOMMENDED`. Native copy and print remain emergency/manual references only. Shared links should not be created solely for export.

### 3. Superpower ChatGPT

**Identity and maintenance.** Superpower ChatGPT 8.3.0 is developed by Saeed Ezzati. The Chrome and Firefox releases were updated July 22, 2026. The Chrome Web Store reports 100,000 users, a 4.5/5 rating, and approximately 3,600 ratings; the developer reports 400,000-plus users across its broader history or browser distribution. [Chrome Web Store](https://chromewebstore.google.com/detail/superpower-for-chatgpt/amhmeenmapldpjdedekalnfifgnpfnkc) The Firefox listing reports version 8.3.0, 132 reviews, and a lower 3.4/5 rating. [Firefox Add-ons](https://addons.mozilla.org/en-GB/firefox/addon/superpower-chatgpt/)

**Capabilities.** The current documentation supports one conversation, selected conversations, folders, date ranges, or a full history; formats include Markdown, text, JSON, and PDF. Single-chat exports may be copied immediately, and ZIP packaging is also supported. [Export tutorial](https://spchatgpt.com/tutorials/how-to-export-chatgpt-conversations/) This breadth creates configuration risk: Grand Chronology must select all intended messages, not assistant-only or selected-message modes.

**Fidelity.** Grand Chronology evidence is strong and mixed. One 8.3.0 long conversation was byte-identical to its reference; other long conversations exhibited omissions. The historical census also found hidden-reasoning additions, citation degradation, and branch/order discrepancies. No marketplace statistic overrides these direct findings.

**Privacy.** The July 17, 2026 privacy policy states that Markdown export reads ChatGPT's conversation API and processes the data locally. It documents storage, tabs, scripting, alarms, and ChatGPT host access; optional Pro licensing contacts LemonSqueezy, and optional Drive sync uses a limited app-data scope. [Privacy policy](https://superpowerforai.com/ChatGPT/Privacy/) The Firefox listing shows host permissions extending beyond ChatGPT to several OpenAI domains, the extension's own site, and Claude. This is broader than a narrowly scoped exporter.

**Cost and licensing.** The software is proprietary / All Rights Reserved. A free tier exists. The public pricing page lists Pro at $10 per month billed annually ($120 per year) and describes advanced and bulk export capabilities as Pro features; it does not make the complete limits of free single-chat Markdown entirely clear. [Pricing](https://spchatgpt.com/pricing)

**Grand Chronology disposition:** `RECOMMENDED_FOR_CONTROLLED_TEST`. It remains the incumbent comparator, not the presumed winner.

### 4. ChatGPT Exporter - ChatGPT to PDF, MD, and more

**Identity and maintenance.** The extension is distributed by ChatGPTExporter.com and identifies Mark Zhao / Mark as the developer. Chrome reports version 6.8.1, updated July 22, 2026, 100,000 users, approximately 2,100 ratings, and a 4.9/5 rating. It is a Featured extension and the listed publisher has a good record. [Chrome Web Store](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll)

**Capabilities.** It exports the open conversation to Markdown, PDF, text, CSV, JSON, or image; permits selected-message export; provides filename and title controls; and documents role identification, tables, code blocks, mathematical notation, Canvas, Deep Research citations, web-search source links, and optional reasoning/thought export. Markdown, text, JSON, CSV, and image processing are described as local. The extension's broad advanced-content claims make it a high-value fidelity candidate, but those claims remain unverified for Grand Chronology.

**Fidelity and long conversations.** The store changelog describes long-PDF stability work and citation/source support. Aggregated review evidence is strongly favorable: Chrome-Stats reported an all-time 4.85 rating across 2,018 ratings and summarized requests to improve very long conversations. [Review aggregation](https://chrome-stats.com/d/ilmdofdhpnhffldihboadndccenlnfll/reviews) A recent review reproduced by an extension-indexing site reported a 552-page PDF, while another noted slowness on heavier chats. Those observations concern usability and PDF, not exact Markdown fidelity. A public user report states that the extension appeared to work on a long conversation after native copy/print failed, but it did not publish an independent exact-text comparison.

**Privacy.** The developer states that Markdown, text, JSON, CSV, and image exports are processed entirely in the browser; PDF content is sent to a backend, processed in memory, and discarded. [Privacy policy](https://www.chatgptexporter.com/en/privacy) The policy also describes general website/service analytics and account information. The Chrome listing discloses handling of personally identifiable information. The extension is not publicly open source. A future test should use Markdown only, avoid PDF, and require no extension account.

**Hidden-reasoning concern.** The extension can include “Thought Process / reasoning steps.” Grand Chronology must explicitly disable that option. A successful test must verify that no analysis, reasoning, system, or tool material appears unless it was intentionally visible conversational text.

**Cost and licensing.** Markdown, text, CSV, and JSON are free. The free tier permits three PDFs per day. Paid plans are listed at $1.99 or $2.99 per month when billed yearly, principally increasing PDF limits and removing branding. [Pricing](https://www.chatgptexporter.com/en/pricing) The extension is proprietary.

**Grand Chronology disposition:** `RECOMMENDED_FOR_CONTROLLED_TEST`. It is the leading usability-and-reputation candidate, but not production-ready.

### 5. Pionxzh ChatGPT Exporter userscript

**Identity and maintenance.** `pionxzh/chatgpt-exporter` is an MIT-licensed userscript distributed through GitHub and Greasy Fork. Greasy Fork lists version 2.32.3 dated July 5, 2026; it records 24,496 total installs. [Greasy Fork listing](https://greasyfork.org/en/scripts/456055-chatgpt-exporter) GitHub reports approximately 2,600 stars, 251 forks, more than 500 commits, and active issue and pull-request activity. [GitHub repository](https://github.com/pionxzh/chatgpt-exporter)

**Capabilities.** The userscript exports text, HTML, Markdown, PNG, and JSON. Its README documents raw JSON from ChatGPT's conversation backend, current-conversation export, selectable multi-conversation export, and conversion from an official `conversations.json` file. The Markdown example provides YAML-like title and source information plus `You` and `ChatGPT` roles.

**Fidelity.** API-based access is a meaningful advantage over DOM-only copying, especially for long conversations. However, the public documentation does not guarantee exact handling of multiple assistant fragments, source citations, active branches, regenerated answers, or every newer content type. A 2024 issue documented lost source URLs in Markdown and HTML; comments continued through 2025, and the maintainer closed the issue after a January 2026 fix. [Citation issue #259](https://github.com/pionxzh/chatgpt-exporter/issues/259) The fix is encouraging but still requires controlled citation testing.

**Privacy and security.** Processing appears local and the code is publicly auditable. The userscript relies on a userscript manager such as Tampermonkey and runs with access to ChatGPT. That dependency introduces its own permission and update surface. No separate project privacy policy was identified.

**Cost and licensing.** Free and MIT licensed.

**Grand Chronology disposition:** `RECOMMENDED_FOR_CONTROLLED_TEST`. It is the strongest open-source candidate and the most important transparency counterpoint to proprietary extensions.

### 6. sAIve - ChatGPT to PDF & Markdown

**Identity and maintenance.** Chrome lists version 0.0.8, updated July 22, 2026, with 529 users, 9 ratings, and a 4.1/5 rating. [Chrome Web Store](https://chromewebstore.google.com/detail/saive-chatgpt-to-pdf-mark/iocmlflmghnjefpegfghjfepfceakbjc?hl=en)

**Capabilities.** sAIve claims one-click PDF and Markdown export, capture of content scrolled off-screen, citation/source-link support, code highlighting, tables, math, Canvas, images, Unicode, and reasoning-conversation lead-in text. User-message presentation is configurable. These claims address many Grand Chronology needs, but public evidence about role labels, source timestamps, multiple assistant fragments, regenerated answers, and alternate branches is incomplete.

**Privacy.** The privacy policy states that conversation processing occurs locally. Free use requires no account; Pro uses Google OAuth, Supabase for account identity, and Stripe for payment. [Privacy policy](https://getsaive.com/privacy/)

**Cost and licensing.** Thirty exports are free. The website advertises a one-time Pro price of $9, reduced from $20, for unlimited exports. [Product and pricing page](https://getsaive.com/) The software is proprietary.

**Grand Chronology disposition:** `PROMISING_WITH_LIMITATIONS`. It is a reserve candidate if a shortlisted tool becomes unavailable or fails installation-policy review in a separately authorized phase.

### 7. ChatGPT Backup

**Identity and maintenance.** ChatGPT Backup is an MIT-licensed Chrome extension by Fredy Sandoval. Chrome lists version 0.1.2, updated June 15, 2026, with 828 users and one 5-star rating. [Chrome Web Store](https://chromewebstore.google.com/detail/chatgpt-backup/majboohgjfdnegkhadaialohhlimolcc) GitHub reports approximately 18 stars, 10 forks, and active 2026 development. [GitHub repository](https://github.com/FredySandoval/ChatGPT-CHROME_EXTENSION)

**Capabilities.** It exports the current chat, all chats, or project conversations as Markdown/MDX, normalized JSON, or raw JSON. It supports customizable user/assistant labels, frontmatter, progress reporting, stopping a long-running export, and file-citation rendering.

**Fidelity.** The current-conversation and raw-JSON paths are attractive. Public evidence does not establish exact handling of long GPT-5.6 conversations, source URLs, formulas, assistant fragments, current-node branch selection, or hidden nodes. A “stop and download partial result” feature is operationally useful but dangerous if partial status is overlooked.

**Privacy.** The extension states that exports are local and that it may read the active ChatGPT session token to request conversation data. It states that token material remains only in service-worker memory. This is a sensitive but transparently documented access pattern. The small user base and short history limit independent confidence.

**Cost and licensing.** Free and MIT licensed.

**Grand Chronology disposition:** `PROMISING_WITH_LIMITATIONS`. It should remain a reserve API-based candidate rather than displacing a top-three test method.

### 8. RevivalStack AI Chat Exporter userscript

**Identity and maintenance.** This MIT-licensed userscript is maintained by Mic Mejia / RevivalStack. Greasy Fork lists version 3.1.0, updated March 23, 2026, with 947 total installs; GitHub reports approximately 206 stars and 37 forks. [Greasy Fork listing](https://greasyfork.org/en/scripts/541051-chatgpt-claude-copilot-gemini-grok-ai-chat-exporter-by-revivalstack) [GitHub repository](https://github.com/revivalstack/ai-chat-exporter)

**Capabilities.** It exports one open conversation to Markdown or JSON, provides a searchable conversation outline and selective export, and documents YAML metadata, title, URL, export date, message count, code, tables, lists, block quotations, links, and customized HTML-to-Markdown conversion.

**Fidelity.** Version 3.0.0 required a critical overhaul of ChatGPT DOM selectors after interface changes. This illustrates active maintenance and the fragility of DOM-dependent extraction. The long-chat outline improves navigation but is not proof that every message is loaded or captured. The project publishes sample exports rather than controlled long-chat comparisons.

**Privacy.** The code is public and the workflow is browser-local in design, but no distinct privacy policy was identified. It depends on a userscript manager and DOM access.

**Cost and licensing.** Free and MIT licensed.

**Grand Chronology disposition:** `PROMISING_WITH_LIMITATIONS`. Its DOM dependence and limited adoption keep it below the Pionxzh userscript.

### 9. ChatArchive

**Identity and maintenance.** ChatArchive is an MIT-licensed Chromium extension by Weiykong. The Chrome Web Store lists version 0.1.0, updated May 5, 2026, with 3 users and no ratings. [Chrome Web Store](https://chromewebstore.google.com/detail/chatarchive-chatgpt-expor/pmofpiclpglbdnjgkgijlolefiojjomn) The repository's current changelog describes version 1.0.0, but GitHub shows no published release. This mismatch makes the exact distributed/current version uncertain. [GitHub repository](https://github.com/weiykong/ChatArchive)

**Capabilities.** The repository describes state-first ChatGPT extraction with DOM fallback, confidence indicators, message counts, full-history auto-scroll, partial-export labeling, Markdown/Obsidian/PDF/HTML/text/JSON/CSV formats, local processing, custom filenames, and fixture or smoke-test infrastructure.

**Fidelity.** The architecture is unusually thoughtful for a new exporter: it exposes extraction strategy and confidence rather than silently treating every result as complete. However, tables and richer content remain on the improvement roadmap, the store version is far behind the repository description, and there is no meaningful adoption or issue history.

**Privacy.** The privacy policy states that the active page is read only after user action, no data leaves the browser, no analytics or account exists, and no remote code is loaded. [Privacy policy](https://github.com/weiykong/ChatArchive/blob/main/PRIVACY.md)

**Cost and licensing.** Free and MIT licensed.

**Grand Chronology disposition:** `INCONCLUSIVE`. The design merits future observation, but the current distribution evidence is too immature for the top-three test.

### 10. ChatGPT Share Exporter web service

**Identity and maintenance.** The service is hosted at `gptexport.vercel.app`. Public version, release date, developer identity, license, adoption, and a full privacy policy were not identified. [Service page](https://gptexport.vercel.app/)

**Capabilities.** The user creates a public ChatGPT shared link, pastes it into the service, and receives Word, PDF, Markdown, HTML, or JSON. The service claims that it fetches and converts the shared conversation on demand and stores nothing.

**Fidelity.** The service operates on the public share snapshot, not the private source conversation or an official account export. OpenAI documents that a share snapshot can exclude an in-progress final response and that response-level sharing can contain only one response. Branch, fragment, metadata, citation, and long-conversation behavior are undocumented.

**Privacy.** This route is unsuitable for Grand Chronology. It requires creating a public link accessible to anyone who possesses it and transmitting that URL to another service. A no-storage claim does not remove the public-link exposure or the service's transient access.

**Cost and licensing.** No charge is advertised; licensing and terms are unknown.

**Grand Chronology disposition:** `NOT_RECOMMENDED`.

## Popularity and Reputation Analysis

### Most widely used measurable third-party methods

The most substantial current adoption signals are:

1. **Superpower ChatGPT:** 100,000 Chrome users and approximately 3,600 Chrome ratings; the developer separately claims 400,000-plus users.
2. **ChatGPT Exporter by Mark Zhao:** 100,000 Chrome users and approximately 2,100 ratings.
3. **Pionxzh ChatGPT Exporter:** 24,496 Greasy Fork total installs, approximately 2,600 GitHub stars, 251 forks, and more than 500 commits.

Official and browser-native methods are available to much larger potential populations, but OpenAI, Google, and Apple do not publish use counts for these particular actions. They should not be assigned invented adoption figures.

### Best regarded

By Chrome rating evidence, the Mark Zhao exporter is the strongest: 4.9/5 across approximately 2,100 ratings. Superpower is also well established at 4.5/5 across approximately 3,600 Chrome ratings, though its Firefox score is materially lower at 3.4/5 across 132 reviews. Pionxzh is the most established open-source project by stars, forks, commits, install history, and public issue handling.

These signals address usability, feature satisfaction, and maintenance reputation. They do not establish exact transcript fidelity. Reviewers often evaluate whether a file was produced and looked correct, not whether every paragraph, citation URL, branch, fragment, and Prompt #35 field matched an independent source.

### Most actively maintained

The following had clearly current releases:

- Superpower 8.3.0 — July 22, 2026;
- Mark Zhao ChatGPT Exporter 6.8.1 — July 22, 2026;
- sAIve 0.0.8 — July 22, 2026;
- Pionxzh userscript 2.32.3 — July 5, 2026;
- ChatGPT Backup 0.1.2 — June 15, 2026; and
- RevivalStack 3.1.0 — March 23, 2026.

ChatArchive's repository appears active, but its store/repository version mismatch makes release status uncertain.

## Fidelity Evidence

### Strength of evidence

Only Superpower has direct Grand Chronology conversation-level evidence. Official OpenAI export has direct value as the source representation. Every other third-party candidate remains untested against the project's controls.

The most common public evidence limitations are:

- marketing statements such as “full conversation” or “save everything” without a reference comparison;
- reviews that confirm successful file creation but not exact content;
- format screenshots based on short conversations;
- no explicit rules for multiple assistant fragments;
- no explanation of `current_node`, regenerated answers, or alternate branches;
- no disclosure of whether hidden system/tool/reasoning nodes are filtered;
- insufficient long-conversation test cases; and
- citation claims without URL-set comparisons.

### API/state extraction versus DOM extraction

API- or state-based extraction is prospectively stronger for long conversations because it need not depend solely on currently rendered page elements. It is not automatically correct: a conversation graph must still be reduced to the intended visible path, and internal nodes must be filtered.

DOM extraction is simpler and often preserves visible formatting well, but it is exposed to:

- lazy loading or virtualized message rendering;
- selector changes;
- collapsed thought/citation elements;
- off-screen content;
- incomplete auto-scroll;
- background-tab throttling; and
- interface decorations entering the output.

The shortlist intentionally includes API-oriented and incumbent methods so that the controlled test can compare these failure surfaces.

### Citation fidelity

Citation preservation is a material Grand Chronology requirement because textual citations and visible links are part of the written response even when assets are out of scope.

- Superpower has strong evidence of historical citation degradation.
- Pionxzh had a public citation-URL defect that was closed after a January 2026 fix.
- The Mark Zhao exporter now claims Deep Research footnotes and web-search source links.
- sAIve claims citation/source-link preservation.
- RevivalStack documents links and sample citation output.
- ChatGPT Backup documents file citations, but web citation behavior is unknown.
- ChatArchive's general link handling is documented; source-citation fidelity is unknown.

All citation-capable shortlist candidates must be compared by actual external URL set, not merely by visible citation labels.

## Privacy and Permissions Analysis

### Preferred privacy profile

For Grand Chronology, the preferred profile is:

- one selected conversation;
- processing within the existing browser session;
- local Markdown generation;
- no public share link;
- no content upload;
- no new account;
- no cloud synchronization;
- narrowly scoped permissions;
- documented data handling; and
- preferably auditable source.

### Candidate comparison

- **Official OpenAI export:** no new third party, but the account-wide ZIP is highly sensitive.
- **Superpower:** local Markdown is documented, but the extension is closed source, feature-rich, and requests broader access than a narrow exporter.
- **Mark Zhao exporter:** local Markdown and no account are documented; PDF is server processed and should be excluded. General analytics/account collection remains a limitation.
- **Pionxzh:** source-auditable and local in design, but depends on a userscript manager and ChatGPT API access.
- **sAIve:** local export is documented; Pro introduces Google/Supabase/Stripe identity handling, although not conversation upload.
- **ChatGPT Backup:** local and open source, but temporarily reads the ChatGPT session token to call ChatGPT on the user's behalf.
- **RevivalStack:** open source and local in design, but lacks a distinct privacy policy and depends on a userscript manager.
- **ChatArchive:** the most favorable stated third-party privacy design, but distribution maturity is inadequate.
- **Share Exporter:** unacceptable public-link and third-party-fetch exposure for routine Grand Chronology use.

No extension-store badge, rating, or disclosure should be treated as a security audit. A separately authorized test should record the installed version and requested permissions before any conversation is opened.

## Maintenance and Compatibility Analysis

ChatGPT is a rapidly changing web application. Every third-party exporter is exposed to interface, API, authentication, and content-schema changes.

Maintenance evidence is strongest when a project shows:

- a current release;
- a changelog that identifies ChatGPT-specific fixes;
- public issue response;
- a stable distribution channel;
- release continuity;
- fixture or regression tests; and
- transparent version identity.

Superpower, the Mark Zhao exporter, and Pionxzh currently meet most of these practical indicators. RevivalStack demonstrates why maintenance matters: version 3.0.0 required critical selector updates after interface changes. ChatArchive proposes tests and confidence diagnostics but lacks a coherent public release state. Official data export has the lowest third-party breakage risk but the highest routine operational burden.

Because compatibility can change without warning, a production workflow should record the exporter version with every export event and require a regression test after material ChatGPT or exporter updates.

## Cost and Licensing Analysis

| Candidate | Cost | License / source status | Markdown paywall |
|---|---|---|---|
| OpenAI data export | Included for eligible personal plans | OpenAI service | Not applicable; no direct Markdown |
| Native copy/print/share | No additional cost | Platform/browser feature | No Markdown product |
| Superpower | Freemium; Pro $120/year | Proprietary / All Rights Reserved | Public free-limit boundary is not completely clear |
| Mark Zhao exporter | Markdown free; paid PDF tiers $1.99 or $2.99/month billed yearly | Proprietary | No |
| Pionxzh | Free | MIT open source | No |
| sAIve | 30 free exports; advertised $9 one-time Pro price | Proprietary | Free allowance, then paid |
| ChatGPT Backup | Free | MIT open source | No |
| RevivalStack | Free / donation supported | MIT open source | No |
| ChatArchive | Free | MIT open source | No |
| Share Exporter | No charge advertised | Unknown | No charge advertised |

Cost does not materially distinguish the two leading alternatives for Markdown: the Mark Zhao exporter and Pionxzh both offer free Markdown. Privacy, fidelity, maintenance, and usability are more important.

## Markdown-Format Analysis

### Desired output

The ideal Grand Chronology file is one readable `.md` file containing:

- a meaningful title or frontmatter;
- a conversation ID or source URL where safely available;
- explicit `USER` and `ASSISTANT` labels;
- the complete message sequence;
- ordinary Markdown structure;
- preserved literal Prompt #35 text;
- textual citations with resolvable URLs;
- no interface chrome;
- no hidden reasoning;
- no alternate branches; and
- no binary-asset requirement.

### Candidate prospects

- **Mark Zhao exporter:** strongest documented rich-format coverage and routine usability; optional thought export must be disabled.
- **Pionxzh:** strongest transparent structured-source route; its Markdown converter and citation fix require direct testing.
- **Superpower:** proven capable of excellent Markdown on one long control, but known omissions and citation defects prevent trust without validation.
- **sAIve:** strong formatting claims but limited independent evidence.
- **ChatGPT Backup:** attractive role/frontmatter controls and raw evidence, but insufficient format-specific testing.
- **RevivalStack:** produces readable, metadata-rich Markdown, but adds a table of contents and navigational material that may be unnecessary for Grand Chronology and is DOM dependent.
- **ChatArchive:** diagnostic metadata is attractive, but store maturity and rich-content completeness are unresolved.
- **Official export:** source evidence, not ready-to-read Markdown.
- **Native and share-service routes:** inferior preservation controls.

Exporter-added frontmatter, table-of-contents entries, timestamps, or navigation links are acceptable only if they are clearly separate from the conversational content and do not alter or obscure the transcript.

## Official OpenAI Baseline Analysis

Official OpenAI data export should serve as the comparison baseline for four reasons:

1. it is first-party;
2. it preserves conversation IDs, mappings, metadata, and structured content references;
3. it can distinguish a candidate omission from a missing source message; and
4. it provides branch/current-node evidence unavailable in most Markdown files.

It should not become the routine operational method because:

- it is account-wide;
- it is asynchronous;
- it can take up to seven days;
- the email link expires after 24 hours;
- the package is privacy-sensitive;
- it does not directly produce one selected Markdown file; and
- correct active-path conversion remains nontrivial.

The baseline should answer validation questions, not create a new application-development program.

## Ranked Shortlist for a Later Controlled Test

### Rank 1 — ChatGPT Exporter by Mark Zhao

**Why it deserves testing**

- 100,000 current Chrome users;
- 4.9/5 across approximately 2,100 ratings;
- updated July 22, 2026;
- one-conversation workflow;
- free Markdown;
- documented local Markdown processing;
- explicit roles, citations, source links, code, tables, math, and per-message timestamp options; and
- unusually strong current usability evidence.

**Material concerns**

- proprietary and not independently auditable;
- exact long Markdown fidelity is unproven;
- optional thought/reasoning export creates a contamination risk;
- PDF sends conversation content to a backend; and
- alternate-branch and multi-fragment behavior are undocumented.

### Rank 2 — Pionxzh ChatGPT Exporter

**Why it deserves testing**

- MIT-licensed and source-auditable;
- approximately 2,600 GitHub stars and 24,496 Greasy Fork installs;
- active July 2026 release history;
- direct conversation-API/raw-JSON capability;
- one-conversation and selectable-conversation workflows; and
- no Markdown fee.

**Material concerns**

- requires a userscript manager;
- Markdown branch-selection and fragment behavior are undocumented;
- a major citation defect persisted into 2025 and was only closed in January 2026; and
- public long-conversation fidelity evidence is absent.

### Rank 3 — Superpower ChatGPT

**Why it deserves testing**

- it is the incumbent Grand Chronology comparator;
- it is among the most widely used exporters;
- version 8.3.0 is current;
- one long control is byte-identical;
- two known omission controls can test whether failures reproduce; and
- the project already understands its output and risks.

**Material concerns**

- direct evidence of conversation-dependent omissions;
- severe historical citation degradation;
- historical hidden-reasoning leakage;
- mixed branch/order evidence;
- broad extension permissions; and
- proprietary licensing.

### Why the shortlist is limited to three

The three candidates maximize useful variance:

- a polished, highly rated proprietary exporter;
- a widely adopted open-source API userscript; and
- the incumbent with known positive and negative controls.

Adding immature tools would expand work without improving the first controlled comparison. sAIve and ChatGPT Backup are the leading reserves.

## Recommended Grand Chronology Direction

No immediate adoption or workflow change is recommended.

If a later test identifies a passing exporter, the prospective workflow should remain:

1. complete the 35-prompt conversation;
2. leave the source conversation unchanged;
3. export exactly one conversation as Markdown to a temporary location outside `GC TEXT FILES`;
4. record exporter name, version, browser, export date, source conversation ID, and settings;
5. confirm the first and last message;
6. normalize only legitimate consecutive same-role fragments for counting;
7. confirm 35 user and 35 assistant turns;
8. compare every response beginning and ending;
9. compare the longest responses paragraph by paragraph;
10. confirm Prompt #35 literally;
11. confirm the complete final summary;
12. check citations, visible URLs, code, formulas, tables, lists, and quotations;
13. reject hidden reasoning, unintended branches, duplicates, and partial exports;
14. archive only after the Markdown passes;
15. update the `.xlsx` index only after acceptance; and
16. treat the archived Markdown as immutable.

Official JSON should be retained only when it is already available as evidence or when a separately authorized validation requires it. No retroactive JSON-export campaign is recommended.

## Proposed Controlled Test Plan

This plan is prospective and requires separate authorization. No part of it was performed.

### Test subjects

1. **Musical Protolanguage Theory**
   - Conversation ID: `6a5ae2cb-6884-83ea-963a-30f9786df86b`
   - Long completed 35-prompt conversation
   - Known successful Superpower 8.3.0 Markdown control

2. **Battles of Lexington and Concord**
   - Conversation ID: `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908`
   - Known Superpower Markdown omission control

3. **Battle of Bunker Hill**
   - Conversation ID: `6a5fb132-a034-83ea-ba7e-5dd245f14940`
   - Known Superpower Markdown omission control

### Candidate matrix

Run one Markdown export for each of the three shortlisted candidates against each of the three conversations:

- 3 candidates × 3 conversations = 9 primary candidate exports.

Allow one repeat only when an output fails a gate or differs from the reference:

- maximum 9 repeats;
- maximum 18 candidate exports in the entire test.

Request or use one official OpenAI account export only under separate authorization and only as a common structured baseline for all three IDs. Do not count the account package as a contestant.

### Version and configuration controls

Before testing:

1. record exact extension/userscript version and distribution source;
2. record browser version and operating system;
3. record permissions;
4. use a dedicated test browser profile if authorized;
5. disable selected-message or assistant-only export;
6. disable optional thought/reasoning export;
7. disable cloud sync and remote PDF generation;
8. choose Markdown only;
9. preserve default Markdown conversion unless a setting is required to show explicit roles; and
10. do not rename, edit, regenerate, branch, share, archive, or otherwise modify a source conversation.

### Reference extraction

For each conversation ID:

1. locate the exact record in the official OpenAI export;
2. record the source-package SHA-256;
3. follow the intended `current_node` active path;
4. retain intended visible user and assistant messages;
5. coalesce legitimate consecutive same-role assistant fragments only for turn counting, while preserving character order;
6. exclude system, tool, hidden reasoning, and unintended alternate branches;
7. extract the official external citation URL set; and
8. produce a comparison manifest without altering any archived transcript.

This is a validation procedure, not renewed Stager development.

### Required checks

For every candidate file:

1. identity matches the exact conversation ID and title;
2. first and last messages are complete;
3. normalized turn counts are 35 user and 35 assistant;
4. role order alternates correctly;
5. prompts 1–34 match the source;
6. Prompt #35 is complete and literal;
7. final assistant summary is complete;
8. every assistant response begins and ends correctly;
9. the five longest responses match paragraph by paragraph;
10. no interior omission or truncation exists;
11. no duplication or reordering exists;
12. no hidden system/tool/reasoning content exists;
13. no unintended regenerated answer or alternate branch exists;
14. every textual citation label and external URL is preserved;
15. no unresolved internal `turn...` reference remains;
16. tables, lists, quotations, code, and formulas remain readable; and
17. filename and metadata are usable.

### Outcome rules

- **PASS:** all three conversations are exact in narrative content or differ only by reviewed, nonsemantic Markdown presentation; citation URLs are complete; no additions, omissions, reordering, branch contamination, or hidden-reasoning leakage exists.
- **FAIL_REPRODUCIBLE:** the primary export and permitted repeat fail in the same material way.
- **FAIL_NONDETERMINISTIC:** the primary and repeat differ materially.
- **INCONCLUSIVE:** the source state or official reference is insufficient to attribute a discrepancy.

A candidate that passes one or two controls is not production-ready. A candidate that passes all three becomes eligible only for a subsequent owner decision and documented workflow review.

### Test boundaries

- Work only in a newly authorized test directory outside `GC TEXT FILES`.
- Do not alter or replace existing archived transcripts.
- Do not install more than the three shortlisted candidates.
- Do not enable PDF, cloud, sharing, sync, or unrelated productivity features.
- Do not stage, commit, or publish test artifacts without separate authorization.
- Do not revive or execute the archived OpenAI Export Stager.

## Limitations and Unresolved Questions

1. No candidate was installed, operated, or inspected as executable code.
2. No live network behavior or browser permission prompt was observed.
3. Marketplace counts and ratings change over time.
4. Vendor statements about completeness and local processing were not independently verified.
5. Public reviews rarely compare output against an authoritative reference.
6. Some review aggregators summarize reviews algorithmically and may omit negative detail.
7. Exact treatment of GPT-5.6 assistant fragments is unknown for every untested candidate.
8. Exact treatment of regenerated answers and alternate branches is widely undocumented.
9. Source-message timestamp support in Markdown is often unclear.
10. Citation support may differ among ordinary web-search responses, Deep Research, uploaded-file citations, and internal references.
11. ChatArchive's store version and repository version are inconsistent.
12. Superpower's current free single-chat Markdown limit is not completely clear from the public pricing page.
13. Share Exporter's developer identity, version, policy, and maintenance history are insufficient.
14. The official export's availability and package layout can vary by account type and export size.
15. The study concerns textual archival fidelity, not binary assets, scholarly correctness, or a deep security assessment.

## Actions Not Performed

This research did not:

- install or update software;
- install a browser extension or userscript;
- download executable code or packages;
- authenticate a new service;
- grant browser permissions;
- create a vendor account;
- begin a trial or subscription;
- transmit a Grand Chronology conversation to a third party;
- create a ChatGPT shared link;
- access the owner's authenticated ChatGPT account;
- open, export, share, rename, archive, regenerate, branch, or modify any ChatGPT conversation;
- conduct a live fidelity test;
- run the Grand Chronology Verifier;
- run the archived OpenAI Export Stager;
- run a recovery test;
- rebuild SQLite;
- run any Grand Chronology application;
- modify methodology or workflow documents;
- modify a spreadsheet, database, index, application, skill, `AGENTS.md`, or existing report;
- modify any file under `GC TEXT FILES`;
- modify any preexisting file under `GC ARCHIVE`;
- stage, commit, push, publish, or begin adoption.

## Preservation Confirmation

At the preparation gate:

- the repository was on `main`;
- HEAD was `c010ce58ac3837db1c018edf4c95ddcfc6763592`;
- the working tree contained no preexisting changes; and
- the authorized report directory was absent and was not a symbolic link.

At the final validation gate:

- the repository branch and HEAD remained unchanged;
- the tracked working tree and index remained unchanged;
- no status entry or tracked difference existed under `GC TEXT FILES`;
- no preexisting file under `GC ARCHIVE` changed;
- no spreadsheet, database, index, application, methodology file, `AGENTS.md`, skill, or existing report changed;
- the authorized directory contained only the report, two CSV files, and `CHECKSUMS.sha256`;
- `CANDIDATE_COMPARISON.csv` parsed as 10 data rows with 49 consistent columns;
- `SOURCE_INVENTORY.csv` parsed as 40 data rows with 10 consistent columns;
- the sorted relative-path checksum manifest verified successfully; and
- Git status showed only the authorized report directory as new and untracked.

The completed directory remains untracked and uncommitted for owner review.

## Final Conclusion

The current public market contains credible alternatives to Superpower ChatGPT, but no untested exporter has earned production status. The strongest later test candidates are the Mark Zhao ChatGPT Exporter, the Pionxzh open-source userscript, and Superpower 8.3.0 as the incumbent control. Official OpenAI account data export should remain the structured comparison baseline.

Grand Chronology should continue to prioritize readable Markdown, direct pre-archive validation, exact Prompt #35 and final-summary preservation, and rejection of silent truncation, hidden reasoning, unresolved citations, duplicates, or unintended branches. JSON is optional validation evidence, not a routine archival requirement, and no retroactive JSON campaign is warranted.

The next authorized action, if the owner chooses to proceed, should be the bounded three-candidate, three-conversation test described above. Until that test is completed, the correct operational conclusion is caution: promising candidates exist, but none is yet proven for Grand Chronology.
