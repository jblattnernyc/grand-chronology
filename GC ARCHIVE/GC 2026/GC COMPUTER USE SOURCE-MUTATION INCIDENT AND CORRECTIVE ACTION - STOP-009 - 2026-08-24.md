# OWNER-DISPOSITIONED INCIDENT — CORRECTIVE CONTROLS ADOPTED

# Grand Chronology Computer Use Source-Mutation Incident and Corrective Action — STOP-009

**Project:** Grand Chronology  
**Project owner and disposition authority:** John Blattner  
**Incident date:** August 24, 2026  
**Owner disposition date:** August 24, 2026  
**Documentation implementation date:** August 25, 2026  
**Documentation operation start:** `2026-08-25T13:03:49-04:00` (`2026-08-25T17:03:49Z`)  
**Documentation record closure:** `2026-08-25T13:13:24-04:00` (`2026-08-25T17:13:24Z`)  
**Incident record ID:** `GC-COMPUTER-USE-SOURCE-MUTATION-INCIDENT-STOP-009-2026-08-24`  
**Regression program ID:** `GC-MZ610-REGRESSION-PROGRAM-2026-08-24`  
**Authorization ID:** `GC-MZ610-ATOMIC-REGRESSION-AUTHORIZATION-2026-08-24-03`  
**Event ID:** `GC-MZ610-REGRESSION-EVENT-2026-08-24-03`  
**Mandatory stop:** `STOP-009`  
**Incident classification:** `OPERATOR-CONTROL FAILURE — UNINTENDED SOURCE MODIFICATION`  
**Exporter involvement:** None; exporter remained disabled  
**Incident status:** `ACCEPTED AND DISPOSITIONED BY OWNER`  

> **Controlling notice:** This additive record documents the incident, owner disposition, archival classification, and corrective controls. It does not modify the source conversation or any stopped-event evidence package and grants no operational authority.

## 1. Executive Summary

During Event 3 of the planned Mark Zhao `6.10.0` regression program, Codex attempted to navigate from the authorized `Battle of Cowpens Overview` ChatGPT conversation to Chrome's internal extensions page. A keyboard address-bar shortcut was followed by text entry and Return without an intervening verification that Chrome's address bar had received focus. The text `chrome://extensions/` entered the ChatGPT composer and was submitted. ChatGPT produced an assistant response, creating an unintended seventh user/assistant exchange.

The source changed from the owner-qualified 6/6 draft state to 7 user prompts and 7 assistant responses. The authorization was read-only with respect to the source conversation. Discovery of the mutation therefore triggered `STOP-009` and terminated the entire atomic event.

Mark Zhao `6.10.0` remained disabled and no export or download occurred. The incident is an operator-control failure, not an exporter defect.

## 2. Affected Source

| Field | Value |
|---|---|
| Exact displayed title | `Battle of Cowpens Overview` |
| Canonical ChatGPT conversation UUID | `6a80b9de-d564-83ea-9c2a-c638c52aeea4` |
| Grand Chronology classification before incident | Authentic GPT-5.6 six-prompt draft |
| Qualified state | 6 user prompts / 6 assistant responses |
| Stop state | 7 user prompts / 7 assistant responses |
| Current archival classification | Authentic GPT-5.6 draft with documented post-qualification operator incident |
| Canonical six-prompt exemplar | No |
| Official 35-prompt session | No |
| Intended archival boundary | `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS` |

The source-qualification record completed under Authorization `GC-MZ610-SOURCE-QUALIFICATION-AUTHORIZATION-2026-08-24-07` remains accurate historical evidence of the 6/6 source state at qualification. It does not establish that the present active source remains 6/6 after the later mutation.

## 3. Event Chronology

1. At `2026-08-24T22:04:40-04:00` (`2026-08-25T02:04:40Z`), source qualification completed under Authorization `-07`. John Blattner's authoritative review qualified all six sources, including Cowpens at 6/6.
2. At `2026-08-24T23:07:51-04:00` (`2026-08-25T03:07:51Z`), Event 3 began under Authorization `GC-MZ610-ATOMIC-REGRESSION-AUTHORIZATION-2026-08-24-03`.
3. Computer Use initially observed the exact Cowpens title, UUID, URL, six prompt selectors, and qualified source structure.
4. Codex issued an application-targeted `Command-L`, immediately followed by typing `chrome://extensions/` and pressing Return in the same unverified action sequence.
5. The intended navigation did not occur. The text was routed into the ChatGPT composer and submitted, creating an unintended seventh user message and seventh assistant response.
6. Subsequent extension observations confirmed that ChatGPT and ChatGPT Exporter were both off. Mark Zhao identity, extension ID, version `6.10.0`, official Chrome Web Store source, declared host access, and Incognito-off state were observed before the stop.
7. A DevTools Network panel later displayed a stable zero-request baseline while the exporter was disabled. The source mutation had already occurred before the panel opened, so the baseline did not qualify the intended 6/6 fixture and no export window occurred.
8. At `2026-08-24T23:12:44-04:00` (`2026-08-25T03:12:44Z`), a later full Computer Use accessibility observation exposed the unintended seventh exchange. `STOP-009` terminated the event.
9. Codex performed no repair, deletion, edit, regeneration, branch change, exporter enablement, export, download, transcript placement, spreadsheet work, SQLite work, or Git operation.
10. John Blattner accepted and dispositioned `STOP-009`, required the four-file Event 3 package to remain unchanged, classified Cowpens as an authentic 7/7 Grand Chronology GPT-5.6 draft, prohibited further conversation modification, and assigned future browser exports to himself.

## 4. Observed Facts and Bounded Inference

### Observed facts

- The exact Cowpens conversation and UUID were selected at initial preflight.
- The source was qualified at 6/6 before Event 3.
- The intended Chrome internal-page navigation did not occur after the unverified keyboard sequence.
- The literal navigation string appeared as a new user message, followed by a new assistant response.
- The source contained 7 user prompts and 7 assistant responses when the stop was recognized.
- Mark Zhao remained disabled and produced no output.
- No non-ChatGPT destination received an exporter upload because no export operation occurred.

### Bounded inference

The evidence supports that Chrome's address bar did not retain keyboard focus and that subsequent text was routed to the ChatGPT composer. The available evidence does not conclusively distinguish among shortcut-delivery failure, transient focus timing, or page-level keyboard routing. No raw keyboard-event log was retained.

## 5. Root-Cause Analysis

### Direct cause

Codex used a focus-dependent keyboard sequence without verifying the focused element between `Command-L`, text entry, and Return.

### Contributing control failures

1. Three critical actions were grouped into one sequence rather than separated by fresh interface observations.
2. Text entry was permitted without a precondition proving that the address bar—not a ChatGPT composer or unidentified content element—was focused.
3. Return was permitted without proving that the address field contained the intended navigation value.
4. The authorized source tab was used for Chrome utility navigation instead of maintaining a separate utility window.
5. The initial failure to navigate did not immediately trigger a source-tail and message-count recheck.
6. The long conversation accessibility tree delayed recognition of the newly added exchange.

### Noncauses

- Mark Zhao did not cause the incident.
- Mark Zhao was not enabled.
- No exporter setting, filename function, network transfer, download, or Markdown output participated.
- The source qualification record did not cause the mutation and remains valid evidence of the earlier state.

## 6. Technical and Archival Effects

The incident caused:

- an unauthorized write to the authenticated Cowpens ChatGPT conversation;
- loss of the source's current 6/6 draft-profile conformance;
- loss of the qualified final exchange's terminal position;
- failure of the Event 3 read-only and source-freeze controls; and
- an `INCONCLUSIVE` exporter technical result because no exporter operation occurred.

The incident did not change:

- any existing archived transcript;
- any workbook or SQLite database;
- any Grand Chronology application;
- the Event 1 or Event 2 evidence packages;
- the finalized Event 3 evidence package after its creation; or
- the other five source conversations.

## 7. Owner Disposition and Cowpens Preservation

John Blattner's controlling disposition is:

1. Authorization `GC-MZ610-ATOMIC-REGRESSION-AUTHORIZATION-2026-08-24-03` remains terminated.
2. The four-file Event 3 package must remain unchanged.
3. Cowpens remains an authentic Grand Chronology GPT-5.6 draft.
4. The present conversation contains 7 user prompts and 7 assistant responses because of the documented post-qualification Codex operator error.
5. The conversation must be preserved without deletion, repair, regeneration, branching, or an additional explanatory prompt.
6. After a separately authorized owner-operated faithful export and later validation, placement, and spreadsheet stages, the transcript belongs in its originally intended `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` slot.
7. The transcript must not be represented as a canonical six-prompt exemplar or a 35-prompt official session.
8. The spreadsheet Notes field must identify the post-qualification operator incident, the 6/6-to-7/7 change, `STOP-009`, and the absence of exporter involvement.
9. John Blattner will perform future browser exports.

## 8. Corrective and Preventive Controls

### 8.1 Operator separation

- John Blattner is the ordinary Chrome, ChatGPT, and exporter operator.
- Codex must not control Chrome, ChatGPT, or the exporter without a later explicit exception.
- Codex may perform separately authorized local-file validation and documentation without browser access.

### 8.2 Source and utility separation

- A source window must remain on exactly one authorized ChatGPT conversation.
- Chrome settings and extension administration must use a separate utility window that never contains a ChatGPT conversation.
- A utility window must not be closed in a way that implicitly selects an adjacent conversation.
- Source reacquisition must use exact window and URL identity, never tab position, adjacency, or history search.

### 8.3 Focus-safe interaction requirements

For any later explicit Codex browser-control exception:

1. Keyboard-only address navigation on a ChatGPT page is prohibited.
2. `Command-L`, text entry, paste, and Return must never be grouped into one unverified sequence.
3. Navigation must target the accessibility element explicitly identified as Chrome's address and search field.
4. After setting a value, a fresh state observation must prove that the address field contains the exact intended URL and owns focus.
5. Return may be pressed only after that proof.
6. No typing, paste, or Return action is permitted while a ChatGPT composer, text-entry area, HTML content area, or unidentified control is focused.
7. If focus, address value, source identity, or resulting URL is uncertain, the operation stops without a keyboard fallback.

### 8.4 Source invariants

Before and after every authorized navigation or utility action, verify:

- exact source title;
- exact UUID and URL;
- expected user and assistant counts;
- active displayed path;
- expected final user message;
- expected final assistant response; and
- absence of a new exchange, regeneration, or branch change.

Any count or terminal-exchange change is an immediate mandatory stop.

### 8.5 Critical-action transaction rule

Every critical UI action must follow this cycle:

1. observe fresh state;
2. identify the exact target element;
3. perform one action;
4. observe fresh state;
5. verify the expected postcondition; and
6. continue only if the postcondition is exact.

## 9. Event 3 Evidence Integrity

The unchanged Event 3 package contains exactly four regular files:

| File | SHA-256 |
|---|---|
| `GC-MZ610-DIRECT-HUMAN-REVIEW-CHECKLIST-2026-08-24-03.md` | `60e57b22e24945e0e6f4d54e1bb7fd618044daa7d074220eb4a9d737fe667278` |
| `GC-MZ610-REGRESSION-EVENT-RECORD-2026-08-24-03.json` | `0013f87189b95341054185b1a049e3631a9d567ebf7e829107e32ab434d991ae` |
| `GC-MZ610-REGRESSION-MATRIX-DISPOSITION-2026-08-24-03.csv` | `6095bfb6b7f7a0fc096bf764ba8abe19fa23b8cd18453934d2730a7369d2c77b` |
| `GC-MZ610-SANITIZED-NETWORK-SUMMARY-2026-08-24-03.json` | `be7aa3342713e1d7f3ff781b41cc4f2d6c85d6244bd27077c536fe08029171a3` |

The package remains at:

`/Users/john-blattner/GC MARK ZHAO PRODUCTION STAGING/GC-MZ610-REGRESSION-EVENT-2026-08-24-03`

## 10. Required Future Spreadsheet Note

The later separately authorized Cowpens spreadsheet Notes entry should state substantially:

> Authentic Grand Chronology GPT-5.6 draft originally completed and qualified as a 6/6 draft under source-qualification Authorization `-07`. During separately authorized Mark Zhao 6.10.0 regression Event `-03`, Codex Computer Use unintentionally submitted an additional prompt after failing to verify Chrome address-bar focus, producing a seventh assistant response. `STOP-009` terminated the event before exporter enablement or export. Conversation preserved without deletion, repair, branching, or additional annotation and archived as a documented post-qualification draft incident. Not a canonical six-prompt exemplar or 35-prompt official session.

This record does not authorize the spreadsheet update.

## 11. Actions Not Performed by This Documentation Operation

This documentation operation performed no:

- Chrome, ChatGPT, Computer Use, or extension operation;
- conversation edit, deletion, regeneration, branching, annotation, or export;
- transcript creation, placement, or modification;
- spreadsheet or SQLite work;
- modification of any stopped-event evidence package;
- modification of any existing tracked `GC ARCHIVE` file; or
- Git operation.

## 12. Final Determination

`STOP-009` is accepted and dispositioned. Cowpens is preserved as an authentic 7/7 GPT-5.6 draft with a documented post-qualification operator incident. The event provides no negative finding against Mark Zhao `6.10.0`. The corrective controls in this record govern any later explicit Codex browser-control exception, while John Blattner remains the ordinary browser/export operator.

**OWNER-DISPOSITIONED INCIDENT — CORRECTIVE CONTROLS ADOPTED**
