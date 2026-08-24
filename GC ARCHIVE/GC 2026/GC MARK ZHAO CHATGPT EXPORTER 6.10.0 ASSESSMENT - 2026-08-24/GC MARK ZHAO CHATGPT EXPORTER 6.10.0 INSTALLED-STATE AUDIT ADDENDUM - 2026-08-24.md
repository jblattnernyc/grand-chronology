# Grand Chronology Mark Zhao ChatGPT Exporter 6.10.0 Installed-State Audit Addendum

**Audit date:** August 24, 2026  
**Owner:** John Blattner  
**Addendum status:** INSTALLED-STATE AUDIT COMPLETE WITH OPERATIONAL QUALIFICATION OUTSTANDING  
**Exporter status:** PRODUCTION USE SUSPENDED PENDING REGRESSION TEST AND NEW OWNER DECISION  
**Assessed product:** Mark Zhao / ChatGPTExporter.com, version `6.10.0`  
**Chrome Web Store extension ID:** `ilmdofdhpnhffldihboadndccenlnfll`

## 1. Purpose, Authority, and Relationship to the Base Assessment

This addendum records the read-only installed-state qualification performed after completion of the base assessment:

`GC MARK ZHAO CHATGPT EXPORTER 6.10.0 ASSESSMENT AND FILENAME POLICY RECOMMENDATION - 2026-08-24.md`

The base assessment was not revised. This document is an additive record that resolves its principal browser-control limitation through owner-supplied screenshots and contemporaneous read-only inspection of the exporter interface on an existing ChatGPT conversation.

The owner authorized creation of this additive installed-state audit addendum and a screenshot checksum register. The authorization expressly prohibited modification of existing files, browser-setting changes, and conversation exports. This addendum does not authorize a regression export, production use, transcript placement, spreadsheet work, SQLite indexing, methodology amendment, commit, push, public sharing, or external transmission.

## 2. Evidence Inventory

Seven owner-supplied PNG screenshots were reviewed at original resolution. Their SHA-256 values are preserved separately in `SCREENSHOT_CHECKSUMS.sha256`.

| Screenshot | Evidentiary content |
|---|---|
| `Screenshot 2026-08-24 at 1.23.06 PM.png` | Export Settings overview and current values |
| `Screenshot 2026-08-24 at 1.23.22 PM.png` | Date-and-time event menu: Hidden, Created, Updated, Exported, and All; All selected |
| `Screenshot 2026-08-24 at 1.23.29 PM.png` | Date-format menu: Month/Day/Year, Day/Month/Year, and Year/Month/Day; Month/Day/Year selected |
| `Screenshot 2026-08-24 at 1.23.38 PM.png` | Time-format menu: Hidden, 12h, and 24h; 24h selected |
| `Screenshot 2026-08-24 at 1.24.06 PM.png` | Complete eleven-option Filename Format menu and selected filename format |
| `Screenshot 2026-08-24 at 1.26.23 PM.png` | Chrome extension identity, enabled state, version, installed size, site-access surface, toolbar state, and incognito state |
| `Screenshot 2026-08-24 at 1.26.31 PM.png` | Lower Chrome extension-details surface, including Chrome Web Store source |

The screenshots display local times from approximately 1:23:06 p.m. through 1:26:31 p.m. on August 24, 2026. The browser audit also established that Google Chrome version `151.0.7922.174` was running in the selected dedicated Grand Chronology profile (`Profile 4`). The exact macOS version was not established.

## 3. Installed Extension Identity and Chrome State

| Item | Directly observed value |
|---|---|
| Extension name | ChatGPT Exporter - ChatGPT to PDF, MD, and more |
| Version | `6.10.0` |
| Extension ID | `ilmdofdhpnhffldihboadndccenlnfll` |
| Distribution source | Chrome Web Store |
| Enabled during audit | Yes |
| Installed size shown by Chrome | 2.6 MB |
| Developer mode | Off |
| Pinned to toolbar | On |
| Allow in Incognito | Off |
| Extension options page | `chrome-extension://ilmdofdhpnhffldihboadndccenlnfll/options.html` |

Chrome showed the global `Automatically allow access on the following sites` control as enabled and displayed these three declared origins:

1. `https://*.chatgptexporter.com/*`
2. `https://chat.openai.com/*`
3. `https://chatgpt.com/*`

The individual origin controls appeared gray in the screenshots. This addendum records their visual state without inferring a separate per-origin authorization state. The Chrome details page displayed no additional user-facing permission entry under the `Permissions` heading. The base assessment's static manifest analysis separately identified the Manifest V3 `storage` permission and the same three-origin surface.

Chrome's displayed installed size of 2.6 MB is not treated as inconsistent with the smaller compressed distribution size recorded in the base assessment; installed or unpacked size and downloaded package size are different measurements.

## 4. Directly Observed Export Settings

| Setting | Installed value | Grand Chronology assessment |
|---|---|---|
| Show / Hide Export Buttons | On | Appropriate only while the exporter is enabled for an authorized event |
| Auto-close Selector After Export | Off | Matches the preserved 6.8.1 profile |
| Filename Format | `{Custom Part}-{Conversation Title}-{Timestamp}` | Confirmed factory default; acceptable but not chronology-first |
| Custom Part | `ChatGPT` | Correct |
| Download Location | `Open Settings` link displayed | Actual download directory and ask-each-time state not established |
| Conversation Link | On | Correct |
| Message Timestamps | On | Correct |
| Thought Process | Off | Required |
| Web Search Sources | On | Correct |
| Deep Research References | On | Correct |
| Content Title | On | Correct |
| User Info — Name | On; visible field portion `John Blat…` | Consistent with the intended name, but the full stored value is not legible in the screenshot |
| User Info — Email | Off; field blank | Correct |
| Date & Time event selection | All | Correct |
| Date format | Month/Day/Year | Matches the preserved 6.8.1 profile |
| Time format | 24h | Correct |
| Copy to Clipboard | Off | Correct |

Contemporaneous inspection of the exporter interface on an existing ChatGPT conversation showed:

- the exporter controls injected into the ordinary ChatGPT page;
- all 70 displayed messages selected (`70/70`), covering both user and assistant messages;
- Markdown selected as the output format;
- the export control available but never activated; and
- the 6.10.0 recent-updates notice identifying filename customization with an optional timestamp, improved temporary-chat export, PDF-language selection, and additional PDF table-of-contents customization.

No conclusion about PDF behavior is required for Grand Chronology because PDF remains out of scope and prohibited for preservation exports.

## 5. Confirmed Filename Options and Current Selection

The installed interface directly confirmed the same eleven fixed filename orders identified in the base assessment:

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

The installed profile selected option 6:

`{Custom Part}-{Conversation Title}-{Timestamp}`

With `Custom Part` set to `ChatGPT`, this confirms that the actual installed profile retained the 6.10.0 factory-default filename profile rather than the chronology-first profile provisionally recommended by the base assessment.

The prospective Grand Chronology recommendation remains option 10:

`{Timestamp}-{Custom Part}-{Conversation Title}`

This recommendation is not implemented or adopted by this addendum. It may be used only as the proposed configuration for a separately owner-authorized regression test. The exporter-generated timestamp remains local export time at minute precision (`YYYYMMDD-HHmm`), not conversation-created time, Prompt #35 time, UTC, or the authoritative session identifier.

## 6. Comparison with the Adopted 6.8.1 Profile

The directly observed 6.10.0 settings materially agree with the preserved 6.8.1 Grand Chronology operational profile for content inclusion and privacy-sensitive controls:

- conversation link on;
- message timestamps on;
- thought process off;
- Web Search sources on;
- Deep Research references on;
- content title on;
- user name on and email off;
- all date-and-time fields included;
- Month/Day/Year and 24-hour formatting; and
- clipboard copying off.

The material interface change is the replacement of the former `File Name Prefix: ChatGPT-` control with the new `Filename Format` and `Custom Part` controls. The installed selection adds an export-time timestamp at the end of the name, but it does not restore timestamp-leading chronological sorting.

## 7. Decision Effect

This installed-state audit does not change the controlling adoption status:

1. Mark Zhao version `6.8.1` remains the adopted Grand Chronology exporter under the current project documents.
2. Mark Zhao version `6.10.0` remains suspended from production use.
3. Version `6.10.0` requires a separately owner-authorized regression test and a new owner decision before adoption.
4. No official or draft Grand Chronology conversation may be exported under this addendum.
5. Existing Mark Zhao and Superpower transcript filenames remain immutable and must not be normalized or renamed.
6. Superpower remains prohibited for current preservation exports, and Pionxzh is not activated automatically.

## 8. Outstanding Qualification Items

The following matters remain unresolved and must not be inferred from the screenshots:

1. Chrome's actual download directory and whether `Ask where to save each file before downloading` is enabled.
2. The full stored user-name value beyond the visible `John Blat…` field portion.
3. Network behavior during a Markdown export, including whether message content, private conversation URLs, or conversation identifiers reach any non-ChatGPT destination.
4. End-to-end Markdown fidelity, response boundaries, citations, links, tables, mathematics, Unicode, fragments, branches, Prompt #35, and summary preservation under 6.10.0.
5. Exact emitted filename behavior, timestamp semantics, same-title collisions, and same-minute collisions in an actual controlled download.
6. Direct installed-state comparison with a preserved 6.8.1 manifest, which is not available as an extracted historical fixture.
7. Exact macOS version and a complete contemporaneous disclosure/account-requirement screenshot set.

## 9. Preservation and Safety Record

During this installed-state assessment and addendum operation:

- no conversation was exported;
- no file was downloaded through the exporter;
- no browser setting was changed by the audit;
- no exporter setting was changed by the audit;
- no existing Grand Chronology file was modified, renamed, moved, or deleted;
- no archived transcript, workbook, SQLite index, application source file, or canonical methodology document was changed;
- no external citation link, public share link, cloud conversion, upload, synchronization, or remote-conversion function was used; and
- the only repository additions authorized by this operation are this addendum and `SCREENSHOT_CHECKSUMS.sha256`.

## 10. Recommended Next Decision Sequence

1. Keep Mark Zhao 6.10.0 disabled outside an expressly authorized test event.
2. Remove or disable the temporary ChatGPT browser-control extension before treating the dedicated profile as production-ready.
3. Confirm Chrome's ask-each-time download behavior and ordinary local nonsynchronized staging destination through a later read-only record.
4. If the owner wishes to proceed, issue a separate, bounded authorization for a 6.10.0 regression-test plan and event. Do not infer that authorization from this addendum.
5. In the proposed regression test only, evaluate `{Timestamp}-{Custom Part}-{Conversation Title}` with `Custom Part` set to `ChatGPT`, Markdown only, all visible user and assistant messages, and the content settings recorded above.
6. Require a passing fidelity review, filename and collision tests, network-behavior observation, byte-count and SHA-256 controls, and a new owner adoption decision before production use.

This addendum is an evidence record, not an adoption decision or operational authorization.
