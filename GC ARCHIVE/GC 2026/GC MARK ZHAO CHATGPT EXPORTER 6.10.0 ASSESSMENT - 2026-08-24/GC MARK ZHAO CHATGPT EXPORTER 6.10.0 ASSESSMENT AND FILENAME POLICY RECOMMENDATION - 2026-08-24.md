# Grand Chronology Mark Zhao ChatGPT Exporter 6.10.0 Assessment and Filename Policy Recommendation

**Assessment date:** August 24, 2026  
**Owner:** John Blattner  
**Assessment status:** COMPLETE WITH OPERATIONAL QUALIFICATION OUTSTANDING  
**Exporter status:** PRODUCTION USE SUSPENDED PENDING REGRESSION TEST AND NEW OWNER DECISION  
**Assessed product:** Mark Zhao / ChatGPTExporter.com, version `6.10.0`  
**Chrome Web Store extension ID:** `ilmdofdhpnhffldihboadndccenlnfll`

## 1. Executive Decision Recommendation

Grand Chronology should provisionally select the following filename profile for a later owner-authorized Mark Zhao 6.10.0 regression test:

| Control | Recommended value |
|---|---|
| Filename Format | `{Timestamp}-{Custom Part}-{Conversation Title}` |
| Custom Part | `ChatGPT` |
| Illustrative result | `20260824-1430-ChatGPT-Big Bang Explanation.md` |

This is the best available 6.10.0 choice because it:

1. restores timestamp-leading filesystem sorting;
2. retains an explicit ChatGPT source marker;
3. preserves the human-readable ChatGPT conversation title;
4. reduces the collision risk of the current title-only Mark Zhao names; and
5. remains an exact exporter-emitted filename, consistent with the current Grand Chronology custody rule.

The recommendation is conditional. Mark Zhao 6.10.0 must not yet be used for a production Grand Chronology preservation export. The controlling project documents approve only version 6.8.1 and expressly require suspension after a version or material settings change. Version 6.10.0 must first pass a separately documented regression test and receive a new owner adoption decision.

The new timestamp is not equivalent to the historical Superpower timestamp. Mark Zhao 6.10.0 generates an export-time value in local browser time at minute precision, formatted `YYYYMMDD-HHmm`. It does not use the conversation-created time, Prompt #35 session time, seconds, a UTC offset, or the conversation UUID. The filename is therefore a convenient sort key and collision reducer, not the authoritative session identifier. Prompt #35, the embedded conversation link and UUID, the event record, byte count, SHA-256, and workbook metadata remain controlling.

No existing Grand Chronology transcript should be renamed. The 14 current GPT-5.6 Mark Zhao files, all of which use the `ChatGPT-<Conversation Title>.md` pattern, are immutable preservation records.

## 2. Scope and Authority

The owner authorized:

- read-only review of the relevant 2026 exporter and Superpower evidence;
- use of the dedicated Grand Chronology Chrome profile and extensions if available;
- assessment of Mark Zhao 6.10.0 and its filename controls; and
- creation of this new additive historical-assessment directory under `GC ARCHIVE/GC 2026`.

This assessment does not authorize:

- a production preservation export;
- placement under `GC TEXT FILES`;
- modification, relocation, renaming, replacement, or deletion of an existing transcript;
- workbook or SQLite-index changes;
- amendment of the canonical methodology;
- activation of Pionxzh or Superpower as a fallback; or
- a commit, push, tag, public share link, cloud conversion, or external transmission of a private conversation.

## 3. Controlling Grand Chronology Baseline

The current controlling baseline is:

1. Mark Zhao / ChatGPTExporter.com version 6.8.1 is the adopted primary individual-conversation Markdown exporter beginning with GPT-5.6.
2. Every exporter operation requires separate owner authorization.
3. A later version requires a separately owner-authorized regression test and new owner decision.
4. The exporter must be disabled except during one authorized event.
5. The exact workflow-emitted filename must be retained without reconstruction, normalization, retimestamping, slugification, or renaming.
6. Existing GPT-5.6 Mark files remain immutable.
7. Earlier generations retain their historical filename conventions.
8. Superpower ChatGPT must not be used for current preservation exports.
9. Pionxzh 2.32.3 remains only a separately authorized fallback candidate and is not activated automatically.

The July 29 adoption record initially described a historical final-name pattern derived from Prompt #35, but the additive July 31 owner decision and completed August 2 transition established the current workflow-default rule: preserve the exact filename emitted by the authorized exporter. The active methodology now reflects that later rule.

## 4. Historical Filename Audit

### 4.1 Active-corpus pattern census

A read-only filesystem census on August 24, 2026 produced the following results for active `.md` and `.txt` transcripts:

| Model-generation tree | Total | Year-leading timestamp | Legacy time-only | `ChatGPT-` prefix | Other |
|---|---:|---:|---:|---:|---:|
| GC GPT-4 | 274 | 2 | 272 | 0 | 0 |
| GC GPT-4.1 | 49 | 0 | 49 | 0 | 0 |
| GC GPT-5.0 | 11 | 4 | 7 | 0 | 0 |
| GC GPT-5.2 | 34 | 34 | 0 | 0 | 0 |
| GC GPT-5.4 | 26 | 26 | 0 | 0 | 0 |
| GC GPT-5.5 | 27 | 27 | 0 | 0 | 0 |
| GC GPT-5.6 | 14 | 0 | 0 | 14 | 0 |

These populations reflect historical evolution, not a defect requiring normalization.

### 4.2 Legacy and Superpower conventions

The earliest active trees contain time-only prefixes. Later Superpower records generally use:

`YYYY-M-D H-M-S-Topic_With_Underscores.md`

For the four closed GPT-5.6 transition records, the Superpower prefix matched the conversation-created time to second precision. Examples include:

- `2026-7-11 15-15-47-Big_Bang_Explanation.md`
- `2026-7-16 14-53-4-Planck_Epoch_Explanation.md`
- `2026-7-17 22-20-4-Musical_Protolanguage_Theory.md`
- `2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md`

Advantages included chronological sorting, second-level precision, and a readable topic. Limitations included unpadded date and time components, spaces, mixed separator semantics, underscore-normalized titles, no provider or conversation ID, and dependence on Superpower's own filename behavior. More importantly, Superpower had demonstrated conversation-dependent omissions and citation degradation, so filename quality did not outweigh content-fidelity risk.

### 4.3 Adopted Mark Zhao 6.8.1 convention

The verified 6.8.1 settings used `File Name Prefix: ChatGPT-`. The resulting active GPT-5.6 names use:

`ChatGPT-<Conversation Title>.md`

Examples include:

- `ChatGPT-Big Bang Explanation.md`
- `ChatGPT-Musical Protolanguage Theory.md`
- `ChatGPT-Planck Epoch Explanation.md`
- `ChatGPT-Battles of Lexington and Concord.md`

Advantages include direct preservation of the human-readable ChatGPT title, explicit provider context, simplicity, and exact workflow-emitted custody. Limitations include the absence of a sortable timestamp, increased collision exposure for repeated titles, and weak filename-level chronology.

The 14 current GPT-5.6 files must remain unchanged. Any new 6.10.0 convention should be prospective and version-bounded.

## 5. Previously Used Mark Zhao 6.8.1 Settings

The July 30 and July 31 archived options evidence, the initial-test event, and the first-production event consistently establish this operational profile:

| Setting or function | Verified 6.8.1 value |
|---|---|
| Conversation scope | One current open conversation; all visible messages |
| Output | Markdown only |
| Show / Hide Export Buttons | On while the authorized exporter was enabled |
| Auto-close Selector After Export | Off |
| File Name Prefix | `ChatGPT-` |
| Browser download behavior | Ask where each file is saved; use separately approved local staging |
| Message Timestamps | On |
| Thought Process | Off |
| Web Search Sources | On |
| Deep Research References | On |
| Content Title | On |
| Conversation Link | On |
| User Info | Name on (`John Blattner`); email off |
| Date & Time | All; Month/Day/Year; 24-hour |
| Copy to Clipboard | Off |
| Selected-message mode | Off / not used |
| Assistant-only mode | Off / not used |
| Bulk, folder, project, date-range, or export-all | Off / not used |
| PDF and parallel formats | Off / not used |
| Cloud, Drive, synchronization, upload, remote conversion, sharing | Off / not used |
| External citation navigation | Prohibited |

The active 6.8.1 Markdown headers corroborate the profile: title, user name, created/updated/exported values, private conversation link, role headings, and message timestamps are present.

## 6. Mark Zhao 6.10.0 Distribution and Permission Assessment

The official [Chrome Web Store listing](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll) identified:

- version `6.10.0`;
- update date of August 11-12, 2026, depending on localized listing;
- package size of 801 KiB;
- 34 interface languages;
- the same extension ID; and
- continued disclosure of personally identifiable information handling.

The official Web Store update endpoint supplied a Chrome Extension version 3 package with SHA-256:

`137a76b8a7947e22172f8f759411ab17acd2dd2b7ed2d19d214a88f6a9166611`

Static manifest inspection established:

- manifest version 3;
- extension version 6.10.0;
- `storage` permission;
- content-script access on `https://chat.openai.com/*` and `https://chatgpt.com/*`;
- content-script and host access on `https://*.chatgptexporter.com/*`;
- vendor-domain external-connectability; and
- a ChatGPT-scoped web-accessible injection resource.

The effective headline origin set remains the same three origins recorded for 6.8.1, and no additional general browsing origin was found. Exact manifest-level equivalence with 6.8.1 was not established because the archived 6.8.1 evidence records the permission surface rather than preserving an extracted old manifest. The later direct Chrome qualification must therefore compare the installed permission and disclosure screens rather than infer equivalence from this static assessment.

The vendor's current [privacy policy](https://www.chatgptexporter.com/en/privacy) states that Markdown and other non-PDF formats are processed in the browser, while PDF content is transmitted temporarily to a backend. This remains compatible with Grand Chronology only if Markdown is used exclusively and PDF, account, payment, cloud, synchronization, and remote-conversion functions remain unused.

The current privacy policy also describes collection of service-usage, engagement, device-performance, and system-level information and identifies Google Analytics, Mixpanel, and PostHog as analytics providers, while stating that session replay, screen recording, and automatic capture are disabled. The 6.10.0 package contains PostHog analytics instrumentation. This does not establish that Markdown conversation content is transmitted, and the vendor expressly states that it is not; however, the exact telemetry behavior and whether it differs from 6.8.1 were not established from the historical baseline. The later installed-state qualification should therefore record observable network destinations and confirm that no Markdown body, private conversation URL, conversation UUID, or message text is transmitted to a non-ChatGPT destination during the controlled test.

## 7. New 6.10.0 Filename Controls

Static inspection of the official 6.10.0 package established that the old `File Name Prefix` interface has been replaced by:

- `Filename Format`; and
- `Custom Part`.

The interface exposes 11 fixed formats:

1. `{Conversation Title}`
2. `{Custom Part}-{Conversation Title}`
3. `{Conversation Title}-{Custom Part}`
4. `{Conversation Title}-{Timestamp}`
5. `{Timestamp}-{Conversation Title}`
6. `{Custom Part}-{Conversation Title}-{Timestamp}`
7. `{Custom Part}-{Timestamp}-{Conversation Title}`
8. `{Conversation Title}-{Custom Part}-{Timestamp}`
9. `{Conversation Title}-{Timestamp}-{Custom Part}`
10. `{Timestamp}-{Custom Part}-{Conversation Title}`
11. `{Timestamp}-{Conversation Title}-{Custom Part}`

This is an enumerated ordering system, not an arbitrary template language. It does not offer a filename slot for:

- conversation-created time;
- conversation-updated time;
- Prompt #35 time;
- seconds;
- UTC or a UTC offset;
- conversation UUID;
- model name;
- topic-folder name; or
- SHA-256.

The 6.10.0 implementation defaults to:

- format: `{Custom Part}-{Conversation Title}-{Timestamp}`; and
- custom part: `ChatGPT`.

An illustrative factory-default name is therefore:

`ChatGPT-Big Bang Explanation-20260824-1430.md`

The update handler shows a recent-updates notice for 6.10.0 but does not contain an explicit migration that preserves the old title-only filename behavior. If the stored profile lacks the new `fileNameFormat` value, the exporter code falls back to the new timestamp-bearing default. This is a static-code finding; the actual installed profile state must still be confirmed directly.

## 8. Timestamp Semantics

The 6.10.0 filename timestamp is constructed at export time from the browser's local `Date` value as:

`YYYYMMDD-HHmm`

For example:

`20260824-1430`

It is:

- export-time, not conversation-created time;
- local browser time, not UTC;
- minute-level, not second-level;
- free of an explicit time-zone indicator; and
- independent of the `Date & Time` controls used inside the exported Markdown.

This distinction must be stated explicitly in the methodology and event record if 6.10.0 is adopted. A filename such as `20260824-1430-ChatGPT-Example.md` must not be interpreted as the time the conversation began, the time Prompt #35 was recorded, or the canonical session timestamp.

## 9. Filename Option Evaluation

| Format | Assessment |
|---|---|
| `{Conversation Title}` | Rejected; removes even the current provider marker and retains maximum collision risk. |
| `{Custom Part}-{Conversation Title}` | Equivalent in substance to the 6.8.1 `ChatGPT-<title>` regime; no chronology improvement. |
| `{Conversation Title}-{Custom Part}` | Rejected; no chronology improvement and weaker leading context. |
| `{Conversation Title}-{Timestamp}` | Acceptable but sorts primarily by title rather than time. |
| `{Timestamp}-{Conversation Title}` | Strong minimalist option; timestamp-leading but omits provider context. |
| `{Custom Part}-{Conversation Title}-{Timestamp}` | Factory default; improves collision resistance but not timestamp-leading appearance. |
| `{Custom Part}-{Timestamp}-{Conversation Title}` | Good continuity with the current `ChatGPT-` prefix, but the timestamp is not first. |
| `{Conversation Title}-{Custom Part}-{Timestamp}` | Acceptable but title-first and unnecessarily less sortable. |
| `{Conversation Title}-{Timestamp}-{Custom Part}` | Acceptable but title-first and provider marker last. |
| `{Timestamp}-{Custom Part}-{Conversation Title}` | Recommended; best balance of sorting, source context, and readability. |
| `{Timestamp}-{Conversation Title}-{Custom Part}` | Strong alternative, but the trailing provider marker is less natural. |

The recommended custom part is exactly `ChatGPT`, without an entered trailing hyphen. The exporter inserts hyphen separators itself.

## 10. Complete Recommended 6.10.0 Profile

Subject to a passing regression test and later owner adoption decision:

| Setting or function | Recommended 6.10.0 value |
|---|---|
| Conversation scope | Current open conversation only; all visible user and assistant messages |
| Output format | Markdown only |
| Show / Hide Export Buttons | On only while the authorized exporter itself is enabled for the event |
| Auto-close Selector After Export | Off |
| Filename Format | `{Timestamp}-{Custom Part}-{Conversation Title}` |
| Custom Part | `ChatGPT` |
| Download Location | Chrome asks each time; approved ordinary local nonsymbolic staging outside repository and `GC TEXT FILES` |
| Message Timestamps | On |
| Thought Process | Off |
| Auto Show Thinking Process | Off, if separately exposed |
| Web Search Sources | On |
| Deep Research References | On |
| Content Title | On |
| Conversation Link | On |
| User Info | Name on (`John Blattner`); email off |
| Date & Time | All; Month/Day/Year; 24-hour |
| Copy to Clipboard | Off |
| Selected-message mode | Off / not used |
| Assistant-only mode | Off / not used |
| Bulk or multi-conversation modes | Off / not used |
| PDF and parallel formats | Off / not used |
| Cloud, upload, Drive, synchronization, remote conversion, sharing | Off / not used |
| External link opening | Prohibited |
| Conversations per event | Exactly one |

## 11. Required 6.10.0 Regression Qualification

Before adoption, a new controlled regression record should require:

1. Official Web Store identity, installed version 6.10.0, extension ID, dedicated profile, disabled baseline, browser version, operating-system version, permissions, disclosures, account status, and settings screenshots.
2. Confirmation of the actual installed values for `Filename Format` and `Custom Part`; do not infer them from factory defaults.
3. Exactly one regression export per authorized source conversation, staged outside the repository and `GC TEXT FILES`.
4. At least one complete 35-prompt test session and, when the six-prompt workflow remains relevant, one intentionally abbreviated draft.
5. Coverage of long responses, consecutive assistant fragments, tables, lists, quotations, code, mathematics, Unicode, citations, Web Search links, Deep Research references, and Prompt #35.
6. Confirmation that Thought Process, hidden analysis, system/tool content, alternate branches, duplication, reordering, cross-conversation content, and unresolved internal tokens are absent.
7. Direct human comparison with the visible source under the existing Grand Chronology review standard.
8. Byte count and SHA-256 at initial, post-review, and final checkpoints.
9. Comparison with relevant 6.8.1 historical fixtures without modifying those fixtures.
10. Validation that the emitted name exactly follows the proposed `time-custom-title` profile and that the timestamp matches local export time to the documented minute.
11. A collision test, including same-title and same-minute scenarios, without improvising a suffix.
12. Immediate post-download disablement and confirmation that injected controls are no longer active.
13. A bounded network-behavior observation confirming that Markdown content and private conversation identity are not transmitted to a vendor, analytics, cloud, or conversion endpoint.

Any failure should leave 6.10.0 suspended. It must not activate Pionxzh or Superpower automatically.

## 12. Prospective Documentation Changes After a Passing Test

If the regression passes and the owner adopts 6.10.0, later separately authorized documentation work should update, in one synchronized change:

- `GC_GUIDELINES.md`;
- root `AGENTS.md`;
- `USER_GUIDE.md` where exporter instructions appear;
- the repository-owned Grand Chronology skill; and
- any active exporter checklist or workflow documentation.

The amendment should:

1. change the approved version from 6.8.1 to 6.10.0 prospectively;
2. identify the exact extension ID and official distribution;
3. record the complete 6.10.0 settings profile;
4. define the new filename pattern as an exporter-time sort key, not a session-time identifier;
5. retain the exact workflow-emitted filename rule;
6. retain collision and case-only ambiguity as mandatory stop conditions;
7. establish the effective version/date boundary without renaming any existing file;
8. retain earlier model-generation and existing GPT-5.6 names unchanged;
9. retain the raw-byte, direct-review, staging, privacy, disablement, workbook, and SQLite controls; and
10. cite a new additive 6.10.0 adoption decision and regression record rather than modifying the immutable 6.8.1 decision.

## 13. Operational Path Forward

### Phase A - Current status

- Preserve all existing transcripts and historical evidence unchanged.
- Treat 6.10.0 as unqualified for production.
- Keep the extension disabled.
- Do not activate a fallback automatically.

### Phase B - Installed-state and regression assessment

- Connect the dedicated `Grand Chronology Export` Chrome profile to the authorized browser-control surface.
- Capture the installed extension details and actual settings.
- Apply the provisional filename profile only within the regression authorization.
- Conduct the controlled nonproduction regression and direct source review.
- Preserve the test output and evidence outside `GC TEXT FILES`.

### Phase C - Owner decision

- If all gates pass, create a new additive owner adoption decision for 6.10.0.
- If any gate fails, retain suspension and record the failure additively.

### Phase D - Prospective implementation

- Synchronize active documentation under separate authorization.
- Use the new filename profile only for later separately authorized exports.
- Preserve the exact emitted name and record it in the applicable workbook.
- Continue to treat placement, workbook work, and SQLite indexing as separate stages.

## 14. Limitations

The dedicated Chrome profile was not connected to Codex through the Chrome browser-control extension during this assessment. Consequently:

- the actual installed 6.10.0 settings were not directly read;
- the installed Chrome permission page was not directly captured;
- no private ChatGPT conversation was opened;
- no exporter button was operated;
- no regression Markdown export was created; and
- no direct visual comparison with a private source was performed.

The 6.10.0 findings are based on the official Web Store listing, vendor documentation and privacy policy, the official Web Store package, static manifest and implementation inspection, and the preserved Grand Chronology evidence. These are sufficient for a filename-policy recommendation but not for production qualification.

The vendor's public export-settings guide still documents the older global `File Name Prefix` wording and does not fully describe the 11-format 6.10.0 interface. The official package is therefore the controlling evidence for the new option matrix in this assessment.

## 15. Preservation Conclusions

1. No existing archived transcript was modified, renamed, moved, overwritten, or deleted.
2. No existing `GC ARCHIVE` record was modified.
3. This directory is a new additive historical assessment record.
4. No workbook or SQLite index was changed.
5. No production export occurred.
6. No fallback exporter was activated.
7. The appropriate immediate status is continued suspension of Mark Zhao production use pending controlled 6.10.0 regression qualification and a new owner decision.
