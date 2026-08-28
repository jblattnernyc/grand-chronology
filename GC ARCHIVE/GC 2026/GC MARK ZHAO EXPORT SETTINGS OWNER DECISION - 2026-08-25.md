# Grand Chronology Mark Zhao Export Settings Owner Decision

**Owner and disposition authority:** John Blattner  
**Decision date:** August 25, 2026  
**Status:** `ADOPTED — OPERATIONAL USE REQUIRES SEPARATE OWNER AUTHORIZATION`  
**Scope:** Default Export Settings profile for the current official Chrome Web Store release of Mark Zhao / ChatGPTExporter.com under the Grand Chronology rolling-current-version policy  

## Decision

John Blattner adopts the Export Settings profile in this record as the Grand Chronology default for separately authorized individual-conversation Markdown exports beginning with GPT-5.6. The profile applies to version `6.10.0` on the decision date and continues under the rolling-current-version policy only while the same controls and materially equivalent behavior remain available.

This decision standardizes exporter configuration. It does not authorize installation, activation, browser or ChatGPT access, extension operation, an export, transcript placement, workbook work, SQLite work, staging activity, or Git activity. Each operational workflow continues to require separate owner authorization.

## Owner-provided screenshot evidence

The four owner-provided screenshots are preserved with their original filenames in:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC MARK ZHAO 6.10.0 EXPORT SETTINGS EVIDENCE - 2026-08-25`

The evidence set contains:

1. `Screenshot 2026-08-25 at 3.26.13 PM.png`
2. `Screenshot 2026-08-25 at 3.26.24 PM.png`
3. `Screenshot 2026-08-25 at 3.26.53 PM.png`
4. `Screenshot 2026-08-25 at 3.27.09 PM.png`

The screenshots show the Export Settings interface, the available filename arrangements, the available date orders, the selected settings state, and the extension ID in the internal Chrome extension URL. They support the owner decision but do not independently prove the installed version number, Chrome profile identity, synchronization state, absence of unrelated extensions, Chrome download handling, Markdown selection, current-conversation scope, role-label behavior, or actual emitted-file behavior. Those matters remain subject to the applicable per-operation confirmation and staged-output review.

No newly captured screenshot is part of this decision. The evidence consists only of the four screenshots supplied by John Blattner and archived before this record was created.

## Adopted default profile

| Setting or function | Adopted value |
|---|---|
| Show / Hide Export Buttons | On |
| Auto-close Selector After Export | On |
| Filename Format | `{Timestamp}-{Custom Part}-{Conversation Title}` |
| Custom Part | `ChatGPT` |
| Browser download handling | Chrome asks where each file should be saved |
| Conversation scope | Exactly one current conversation |
| Output format | Markdown only |
| Visible user messages | Include all |
| Visible assistant messages | Include all |
| Explicit role labels | On when configurable |
| Content Title | On |
| Conversation Link | On |
| Message Timestamps | On |
| User Info — Name | On; `John Blattner` |
| User Info — Email | Off |
| Date & Time | `All` |
| Date order | `Year/Month/Day` |
| Time format | `24h` |
| Web Search Sources | On |
| Deep Research References | On when applicable and available |
| Thought Process, reasoning, analysis, and hidden process | Off |
| Copy to Clipboard | Off |
| Selected-message mode | Off / not used |
| Assistant-only mode | Off / not used |
| Folder, project, date-range, bulk, and export-all modes | Off / not used |
| PDF, text, CSV, JSON, image, and other parallel formats | Off / not used |
| Cloud, synchronization, upload, Drive, remote conversion, and public sharing | Off / not used |
| External link opening during export and source comparison | Prohibited |
| Conversations per export | Exactly one |

## Filename and timestamp interpretation

The adopted filename order places the exporter-supplied timestamp first, the stable service identifier `ChatGPT` second, and the variable conversation title last. This supports chronological sorting, distinguishes the service in a predictable position, and retains a human-readable title.

The `Year/Month/Day` selection governs the exporter's Date & Time presentation. It does not alter or replace:

- the canonical Prompt #35 human-readable, RFC 2822, UTC ISO 8601, or UNIX timestamps;
- the workbook Date value in `YYYY-MM-DD` format;
- the workbook ISO 8601 value; or
- any separately recorded export-event time.

The label `Year/Month/Day` establishes component order but does not, by itself, prove that the rendered output is ISO 8601 or that a particular separator will appear in a filename. The `{Timestamp}` component is exporter-supplied metadata whose exact semantics and rendered form must be confirmed from the actual output. The complete workflow-emitted filename must be preserved exactly and must never be reconstructed, normalized, retimestamped, or renamed from Prompt #35, workbook metadata, or an assumed separator.

## Operational controls

John Blattner remains the ordinary Chrome, ChatGPT, and exporter operator. Chrome must ask where each file should be saved, and the selected destination must be a separately authorized ordinary local, nonsymbolic, nonsynchronized staging location outside the repository and `GC TEXT FILES`.

The extension remains disabled outside an authorized export event. `Show / Hide Export Buttons` remains on as the persistent interface preference, while extension enablement remains the event-level safety boundary. Auto-close remains on to close the selector after an export and reduce accidental repeated action. Copy to Clipboard remains off so that the preservation artifact is the downloaded file rather than transient clipboard content.

Content Title, Conversation Link, Message Timestamps, visible messages, Web Search Sources, and applicable Deep Research References remain included to support identity, structural review, chronology, and source preservation. Thought Process and all reasoning, analysis, hidden-process, cloud, bulk, and public-sharing functions remain excluded.

If a later official release removes, renames, combines, or materially changes a required control or produces unexpected output, filename, cloud, network, or remote behavior, the operation must stop rather than infer equivalence. A version-number change alone does not suspend the rolling-current policy.

## Documentation implementation

John Blattner expressly authorized synchronized amendments to `GC_GUIDELINES.md`, root `AGENTS.md`, `USER_GUIDE.md`, and `skills/grand-chronology/SKILL.md`, together with a pre-submission revision of the preparatory owner-operated workflow authorization prompt. That revision prevents competing prompt versions and makes this complete profile binding when the owner later submits the prompt in a new Codex task.

All other existing `GC ARCHIVE` records remain unchanged. This decision does not reopen, revise, or supersede the historical fixed-version adoption, the rolling-current owner decision, the stopped regression events, the source-qualification records, or `STOP-009`, except that it supplies the controlling default Export Settings profile for later separately authorized workflows.
