# Phase 2 — Exporter Compatibility Assessment

**Grand Chronology · December 15, 2026 · America/New_York**  
**Decision owner** John Blattner  
**Disposition** Read-only inspection complete. Routine exports remain on hold.

## 1. Executive assessment

The dedicated Grand Chronology Chrome profile now contains the official **ChatGPT Exporter 6.19.0**. All **19 controls** examined on its live Export Settings page match the [canonical configuration](../GC_GUIDELINES.md#exact-exporter-settings). No configuration correction is indicated. John reported turning the exporter off after inspection. The last independent observation preceded his action and showed it enabled.

**Proceed to source selection for Phase 3.** The remaining question is whether one identifiable post-merger conversation can be preserved faithfully. No source conversation was opened and no Markdown was generated. The inspection found no demonstrated export defect and provides no basis for accepting an output or resuming routine exports.

Before any controlled export, identify the exact source and selected path, resolve material uncertainties that can be checked before download, confirm staging and obtain specific authority. If a new conversation is necessary, first resolve the [Phase 1 model-identification decision](<Phase 1 - ChatGPT Web and Runner Compatibility Assessment - 2026-12-15.md>) and establish a viable preservation path.

## 2. Evidence and chronology

All Phase 2 observations and public-source checks below date to December 15, 2026, Eastern time. Earlier versions and interface states are retained as dated evidence.

| Sequence | Evidence | Interpretation |
|---|---|---|
| Initial dedicated-profile inspection | Local installation records identified Grand Chronology, Profile 5, with 6.13.2 disabled. The official listing showed 6.19.0. | The dedicated installation initially lagged the store. The cause was not established. |
| Authorized personal-profile comparison | Chrome showed 6.19.0 disabled and the download prompt enabled. Other extensions were present. | Useful for comparison only. The personal profile does not replace the dedicated environment. |
| Dedicated-profile reinspection after John reported the update | Chrome showed 6.19.0 disabled. Its manifest and six inspected JavaScript files matched the personal installation byte for byte. | The earlier version discrepancy was resolved. File agreement alone cannot establish effective settings or output fidelity. |
| Live inspection after John enabled the extension | Chrome showed the extension enabled. The Export Settings page exposed the 19 controls in §4. The inspection ended on Chrome’s Extensions page with the extension still enabled. | Codex inspected the owner-enabled extension without changing values or running an export. |
| After inspection | John stated that he turned the exporter off and authorized this report and the plan update. | Final disablement is owner-confirmed. No subsequent independent browser check was performed for this report. |

The [December 12 store update](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll) predates [OpenAI’s December 14 rollout announcement](https://help.openai.com/en/articles/6825453-chatgpt-release-notes). Publication order cannot establish compatibility or the moment the interface changed for John. The GPT-6.2 GC AI Topic Selection Assessment sessions remain the final owner-designated pre-merger sessions. They are excluded from the trial.

## 3. Installation, permissions and disclosures

| Check | Finding | Assessment |
|---|---|---|
| Identity and source | ChatGPT Exporter - ChatGPT to PDF, MD, and more. Chrome identified the Web Store as the source. The installed public key yielded the approved ID `ilmdofdhpnhffldihboadndccenlnfll`. The listing identified ChatGPTExporter.com and a Mark Zhao contact. | Matches approved distribution. Recheck the rolling-current release at use. |
| Profile isolation | Local profile records showed no signed-in Chrome synchronization account and no other ordinary user-installed extension. Chrome’s built-in components were distinguished from user installations. | Consistent with the dedicated-profile rule. No conclusion about ChatGPT authentication follows from Chrome sync state. |
| Permissions | `activeTab` and `storage`. Site access covered `https://*.chatgptexporter.com/*`, `https://chat.openai.com/*` and `https://chatgpt.com/*`. Incognito and file URL access were off. | Host scope matches the [historical access baseline](<../GC ARCHIVE/GC 2026/GC MARK ZHAO CHATGPT EXPORTER ADOPTION DECISION - 2026-07-29.md>). The two inspected manifests differed only in version. This does not establish identical program behavior. |
| Download handling | Chrome’s prompt to choose a location for every download was On. | Matches policy. No download dialog or actual filename was tested. |
| Account and cost | The [store listing](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll) describes free Markdown without exporter login and separately offers purchases and PDF services. | No new Markdown account or payment requirement identified. Stop if the actual workflow requires one. |
| Data handling | The store discloses personally identifiable information. The [vendor privacy policy](https://www.chatgptexporter.com/en/privacy), §§1.4.3 and 3.6, describes local Markdown processing and separate usage analytics. PDF uses server processing. | These are vendor statements. Network traffic was not measured. No cloud service, PDF conversion, trial, payment, OAuth or synchronization was authorized. |

The [rolling-current rule](../GC_GUIDELINES.md#exporter-identity-and-rolling-current-version-boundary) supersedes the July version pin. A routine update alone does not require requalification. A material change in permissions, disclosures, data handling, access requirements or output remains a stop condition.

## 4. Live export settings

Each row compares the dedicated profile’s rendered Export Settings page with the canonical requirement. The Chrome download prompt and export-event choices are separate checks.

| # | Live control | Observed value | Result |
|---|---|---|---|
| 1 | Show / Hide Export Buttons | On | Match |
| 2 | Auto-close Selector After Export | On | Match |
| 3 | Filename Format | `{Timestamp}-{Custom Part}-{Conversation Title}` | Match |
| 4 | Custom Part | `ChatGPT` | Match |
| 5 | Conversation Link | On | Match |
| 6 | Message Timestamps | On | Match |
| 7 | Thought Process | Off | Match |
| 8 | Web Search Sources | On | Match |
| 9 | Deep Research References | On | Match |
| 10 | Model name | On | Match |
| 11 | Content Title | On | Match |
| 12 | User Info — Name | On, John Blattner | Match |
| 13 | User Info — Email | Off | Match |
| 14 | Date & Time | All | Match |
| 15 | Date order | Year/Month/Day | Match |
| 16 | Time format | 24h | Match |
| 17 | Role labels — User | `Prompt` | Match |
| 18 | Role labels — Assistant | `Response` | Match |
| 19 | Copy to Clipboard | Off | Match |

**Display discrepancy.** Chrome’s accessibility labels for two closed menus suggested a timestamp-last filename and Month/Day/Year. The displayed selections, corresponding text elements and stored values (`time-custom-title` and `YMD`) agreed on rows 3 and 15. The observed discrepancy concerns the labels. Actual filename and date rendering remain untested. The “new” badges beside Model name and Role labels are cosmetic. Both functions were already required by October 13.

**Event-specific controls.** Stored preferences indicated Markdown and all messages. No conversation selector was opened. At a later authorized event, verify one current private conversation, all visible user and assistant messages on its selected path, and Markdown alone. Exclude subset, assistant-only, bulk, project, folder, date-range and export-all operations. Do not open external links or use parallel formats, upload, sharing or remote conversion. “All messages” applies within the chosen conversation.

## 5. Compatibility with merged ChatGPT

The [OpenAI merger guide](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt) describes automatic increases in reasoning and the availability of file and browser actions. These capabilities materially affect what a researcher may need to compare. Their presence in a particular answer remains unverified.

| Issue | Evidence and classification | Required check |
|---|---|---|
| Current path and response versions | **Unresolved.** Static inspection found logic using a displayed turn identifier and a current conversation node. No selected branch was observed. | Match the exact title, full private UUID, visible version indicators and final exchange. Check for omitted, substituted or duplicated responses. A UUID cannot distinguish branches. |
| Attribution | **Material limitation.** The inspected code reads model identifiers. Model name is enabled. Neither establishes exact picker mode or reasoning history. | Compare displayed attribution and any escalation notices with the session record and Markdown. Preserve the Phase 1 distinction between Default and explicit Sol. A suffix cannot supply missing Prompt #35 evidence. |
| Worked content | **Unresolved.** Thought Process is Off. The relationship between the exporter’s process controls and the merged interface’s visible Worked sections was not observed. | Apply the [visible-content distinction](../GC_GUIDELINES.md#visible-worked-content-and-hidden-content-boundary). Compare visible material even if rendered as ordinary prose. Reject hidden material and stop on uncertain visibility. Keep Thought Process Off. |
| Citations and research references | **Functionally equivalent controls.** Both switches are present and On. | Compare groups, source labels and actual targets without following external links. Reject unresolved internal reference tokens. |
| Files, tools and complex answers | **Unresolved.** No live source showed how these elements appear or what Markdown retains. | Identify visible file references, tool results, tables, mathematics, Unicode, quotations, lists and code. Check interiors for omissions. If a material element cannot be represented faithfully, stop for disposition. |
| Filename and dates | **Configuration matches.** Display discrepancies are documented in §4. | Preserve the exact emitted filename and bytes. Do not infer the timestamp’s meaning from Prompt #35 or reconstruct the name. Stop on exact or case-only collisions. |

The [October 16 closeout](<../GC ARCHIVE/GC 2026/GC CHATGPT EXPORTER ISSUES - 2026-10-10/ChatGPT Exporter Official Closeout Report - 2026-10-16.md>) remains historical evidence. Its findings cannot certify 6.19.0 against the merged interface.

## 6. Conditions for a controlled test and resumption

1. **Phase 3 source review.** Prefer one owner-designated, previously unexported post-merger private conversation under read-only authority. Confirm intended classification, completeness, path and contemporaneous settings. A partial source can answer limited questions only. If no suitable source exists, obtain separate authority for a new representative trial after resolving model recording and preservation prerequisites. A complete dedicated test is eligible for Extra Chats only after acceptance.
2. **Before Phase 4 export.** Resolve material source and interface uncertainties that can be assessed in advance. Confirm the current official installation and settings, an approved ordinary local nonsynchronized staging directory outside the repository, and collision checks. The [current staging folder](../USER_GUIDE.md#current-export-staging-folder) is a candidate under separate authority. No staging or download was tested in Phase 2.
3. **One authorized event.** Activation and export require express authority. Export one raw Markdown file, wait for completion, then disable and confirm immediately. Verify one new regular file, exact name and bytes, embedded identity, expected exchanges and all applicable elements in §5. For a full trial, require the 35 ordered user prompts and 35 complete responses, accounting for legitimate fragments.
4. **Direct review.** With the extension disabled, John performs the [mandatory comparison](../GC_GUIDELINES.md#mandatory-direct-human-review). Compare the entire first prompt and last answer, every response’s opening, middle and ending, the five longest or densest answers paragraph by paragraph, and Prompt #35 and the summary literally. Expand review wherever uncertain. The Verifier is optional.
5. **Disposition.** Recommend limited routine use only after attribution, protocol, scholarship, preservation and personal review are satisfactory. Identify features the sample did not exercise. Preserve questionable output unchanged outside the transcript tree. No manual repair, automatic repeat or fallback. Placement, workbook validation, indexing and Git remain distinct operations.

## 7. Validation and handoff

The [workspace plan](PLANS.md) records Phase 2 as complete for inspection. The next owner decision concerns a Phase 3 source and the exact model-recording convention. GPT-6.2 closeout, successor designation, subscription and sustainable pace remain open.

Documentation checks covered the 19 settings, local links and anchors, the cited public sources, the plan’s status and decision register, and SHA-256 comparisons of the four earlier assessments, Phase 1 report, README and workspace instructions. No operational testing, staging or archival acceptance is claimed.
