# Grand Chronology Verifier: Assessment and Proposed Version 3.0.0 Direction

**Prepared for:** John Blattner  
**Prepared by:** Codex  
**Date:** October 21, 2026 (America/New_York)  
**Disposition:** Assessment complete; recommendations submitted for owner review. Implementation, release, and project closeout have not been authorized or performed.  
**Authorized workspace:** `GC RUNNER V3 UPDATE - 2026-10-21`

## 1. Assessment and recommendation

The Grand Chronology Verifier should evolve to support the adopted rolling-current ChatGPT Exporter by Mark Zhao as its primary contemporary input format. Version **3.0.0** is an appropriate owner-designated release for that alignment. However, it should retain read-only support for historical Superpower exports and their necessary internal normalization. Removing that support would reduce the ability to audit preserved records without correcting the current failure.

The application should stop presenting Superpower as the current exporter or using “Superpower export normalization” as a universal report label. It should retain accurate Superpower references in a clearly identified historical-compatibility section, legacy parser identifiers where compatibility requires them, and historical release notes. Existing archived evidence must remain unchanged. This distinction follows the canonical policy, which expressly preserves existing Superpower records and Verifier compatibility.

The immediate failure is confirmed: the active Verifier rejects exporter message timestamps with the suffix ` · gpt-6-thinking`. This is a parser compatibility defect, not evidence that GPT-6 sessions violate the 35-prompt protocol. GPT-6 settings metadata is already captured by the existing generic metadata parser. The application does not need to reproduce ChatGPT’s Intelligent UI; it needs to interpret the resulting export structure accurately and describe its findings clearly.

## 2. Scope, authority, and evidence

This assessment reviewed the canonical guidelines and applicable agent instructions; root application and exporter guidance; active Verifier parsing, metadata validation, status calculation, reporting, export safeguards, tests, release metadata, and packaging configuration; relevant Runner activation records; the MCP Verifier adapter; the index’s accepted timestamp repair; and historical exporter adoption, format-comparison, fidelity, and maintenance records.

The assessment also performed read-only analysis of all **22 Markdown files currently present in the GPT-6 tree**, three GPT-5.6 music transcripts, and controlled synthetic inputs. It ran the existing Verifier test and release-metadata targets. No GUI, installed application, exporter, ChatGPT conversation, historical executable, or database rebuild was operated. Public research was limited to the official Chrome Web Store listing.

The requested workspace already existed and was empty. Its exact owner-specified name has been retained, although this assessment concerns the **Verifier**, not the Runner. The sole persistent project deliverable is this report. No application source, canonical document, workbook, transcript, or existing historical record was edited. The workspace remains untracked and must not be staged at its active path; it is not protected by the private Git remote. Independent backup may be arranged separately if needed.

This was a targeted compatibility and design assessment, not an exhaustive audit of every historical file, every analytical heuristic, every screenshot, or every bundled binary. Preserved reports were read as dated evidence; their old pending statuses do not override subsequent decisions or current canonical guidance.

## 3. Established baseline and chronology

| Date or baseline | Established significance |
|---|---|
| July 29, 2026 | Comparative evidence documented Mark Zhao 6.8.1’s timestamped `Prompt`/`Response` envelope and Superpower’s fragmented assistant structure. |
| July 31, 2026 | Verifier 2.5.0 introduced Mark Zhao parsing while retaining legacy behavior. |
| August 3, 2026 | Verifier 2.6.0 introduced Conversation ID validation and header comparison. Active source remains 2.6.0, parser revision `2026-08-03.1`. |
| August 24–25, 2026 | Rolling-current official-release policy superseded the fixed 6.8.1 operating restriction. |
| October 8, 2026 | Owner-accepted GPT-6 activation used Runner **3.3.0** and private Draft Runner **0.10.0-personal**. Runner 3.0.0 had earlier introduced copy-time timestamps; it was not the October GPT-6 activation release. |
| October 13, 2026 | Preferred exporter settings explicitly included Model name On and `Prompt`/`Response` labels. |
| October 15–16, 2026 | Preserved assessment documented improved 6.13.1 output and owner acceptance of visible Worked content. This did not certify every later export. |
| October 18–20, 2026 | Separate index maintenance accepted the observed model suffix and repaired rebuild safety. The final record reports successful publication and production validation; the original failure report is historical, not the current index disposition. |
| October 21, 2026 | This assessment independently reproduces the Verifier’s remaining suffix incompatibility. |

The official Chrome Web Store listing displayed **6.13.2**, updated October 21, 2026, when consulted for this assessment. This identifies the publicly listed release only. The installed extension version was not inspected, and the existing October 20 files must not be retrospectively attributed to 6.13.2. No 6.13.2 export was created or independently qualified here. [Official listing](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll)

## 4. Confirmed findings

### 4.1 Message-header timestamps cause false failures

`MARK_MESSAGE_TIMESTAMP_RE` accepts a month/day/year date and a 12-hour clock time ending in AM or PM. `_strip_mark_message_timestamp` requires a full-line match. A current observed response starts with:

```text
## Response:
10/19/2026, 1:28:11 PM · gpt-6-thinking
```

The added model label makes that match fail. The parser nevertheless counts the response and retains the rejected timestamp line in its content. `analyze_messages` then adds a malformed-structure failure. Consequently, counts can be correct while the document fails, and response metrics can include the unremoved header.

This message timestamp is distinct from the canonical Prompt #35 timestamp. It must not replace or be compared as if it were the same archival instant. The exporter model label is supplementary and does not authenticate the generating model.

| Inspected GPT-6 group | Files | Counts per file | Current parser errors | Diagnostic result after removing only the suffix in memory |
|---|---:|---|---:|---|
| Music sessions | 3 | 35 user / 35 assistant | 35 per file | Zero parser errors; all three PASS |
| Intentional drafts | 19 | 6 user / 6 assistant | 6 per file | Zero parser errors; all remain FAIL under the official 35-prompt rules |
| Total | 22 | 219 user / 219 assistant exchanges | 219 | The observed suffix explains all parser errors in this cohort |

The diagnostic transformed temporary strings only. It did not repair, replace, or export any transcript, and it is not an implemented application fix. Original file bytes were checked unchanged. The results establish the cause for this cohort; they do not establish universal compatibility or source fidelity.

### 4.2 Existing tests do not cover the observed format

The existing **33 tests pass**, and release metadata is synchronized at **2.6.0**. Mark fixtures use bare message timestamps. A synthetic baseline passes; adding the model suffix causes failure. Successful existing tests therefore do not establish current exporter compatibility.

Three GPT-5.6 music controls parse without errors and pass unchanged. The failure is not a complete absence of Mark Zhao support; it is a limitation in an older supported envelope.

### 4.3 Exporter identity and reporting are misleading

The Mark parser reports `source_format: mark_zhao_6.8.1` whenever it recognizes its structure, including later files. It does not determine the installed exporter version. A structure identifier must not be presented as verified release provenance.

The text report, Protocol report, HTML report, and PDF report use a Superpower normalization label with the generic `normalization_applied` flag. Mark inputs can therefore receive inappropriate Superpower attribution. The README foregrounds “Modern Superpower ChatGPT exports” and describes Mark support as an additional 6.8.1 feature, which no longer matches the adopted workflow.

Recommended presentation: **Detected export format**, **Parser revision**, **Internal normalization**, and a precise list of actions such as ignored auxiliary blocks or joined response fragments. State exporter version as unknown unless supplied by trustworthy provenance; do not infer it from a filename, model label, or recognized grammar.

### 4.4 GPT-6 metadata is captured, but capture is not full validation

The inspected musilanguage session yields `MODEL: GPT-6`, `THINKING EFFORT: HIGH`, `LAYOUT AND VISUALS: SIMPLE`, `ENABLE MEMORY: OFF`, and `REFERENCE MY WRITING STYLE: OFF` in `meta_35_extras`. Its final timestamp is classified as current and internally consistent. The new settings are not the immediate compatibility blocker.

The current application does not enforce every modern settings field, value, ordering requirement, or duplicate-setting condition. Extras are stored in a dictionary, so repeated keys can replace earlier values without a dedicated duplicate diagnostic. Absence of Conversation ID is deliberately nonfatal for historical compatibility; the analyzer does not distinguish every current-session obligation through a separate contemporary validation mode.

Version 3.0.0 should make these limitations explicit. A stronger prospective metadata profile is reasonable, but it is a material rules decision requiring owner direction. It must not silently impose October 2026 settings on historical sessions. Preserve current advisory header-ID mismatch behavior unless a separately approved methodology change replaces it. Never fill missing Prompt #35 fields from the export header.

### 4.5 Markdown boundary detection needs targeted hardening

Role detection scans the complete text using regular expressions without tracking fenced code. A synthetic otherwise-valid session containing literal `## Prompt:` inside an assistant code fence is counted as **36 user / 35 assistant** and fails. This is a demonstrated parser weakness, not a defect found in the 22 real files.

A future parser should distinguish transcript envelope headings from quoted examples and fenced code. Simply accepting any heading followed by arbitrary text would weaken the existing ambiguity protections. Test code fences, ordinary response headings, quoted examples, mixed profiles, genuine missing timestamps, and unsupported envelopes together.

### 4.6 Worked content and drafts require clear interpretation

The October exporter assessment records owner acceptance of visible Worked content. The Verifier should not remove prose merely because it resembles a preliminary statement or reasoning summary. When attribution is flattened in the export, the parser cannot reliably reconstruct the original UI boundary. It must preserve the available content and state the limitation. Recognized auxiliary `Thoughts` blocks may remain excluded from protocol turn counting under documented rules, while the source remains unchanged.

Six-prompt drafts should remain nonconforming to the official 35-prompt test. Reports should distinguish **unsupported/malformed export structure** from **parsed successfully but does not satisfy the official protocol**. Retain binary document PASS/FAIL; add explanatory diagnostics rather than a new official status. A dedicated draft-validation mode is a separate possible enhancement, not necessary for this repair.

## 5. Recommended 3.0.0 scope

| Area | Recommended change | Compatibility boundary |
|---|---|---|
| Current exporter | Support the observed bare timestamp and exact ` · gpt-6-thinking` suffix, with clear malformed-input diagnostics. | Start from demonstrated forms; do not accept arbitrary trailing text or require a specific exporter release number. |
| Format identification | Separate exporter family, parser-profile revision, and known/unknown exporter version. | Preserve existing machine fields where practical; document deprecations and obtain approval for schema-breaking changes. |
| Superpower | Retain legacy reader and internal fragment/branch normalization; remove its branding from generic reporting. | Historical support does not authorize use of the extension for new exports. |
| Markdown parsing | Recognize envelope boundaries with code-fence awareness and precise source locations. | Continue rejecting orphan, incomplete, mixed, and genuinely ambiguous structures. |
| GPT-6 metadata | Preserve current extras and add explicit coverage for the accepted Runner schema. | Decide prospective completeness diagnostics separately from historical PASS/FAIL compatibility. |
| Content and reports | Preserve citations, links, Unicode, tables, mathematics, and accepted visible Worked prose; explain processing and failure causes. | No normalization of source bytes, source filenames, or archival metadata. |
| Release | Set the authorized implementation release to 3.0.0 and advance the parser revision; synchronize source, docs, builder identity, and regression fixtures. | A release-number change does not require a JSON/CSV schema break or a GUI redesign. |

Future updates should be driven by observed structural changes and representative fixtures. A new extension release that produces an already-supported envelope need not trigger a Verifier release. Conversely, a material new envelope should produce an actionable unsupported-format diagnostic until understood. The application should not silently guess, automatically install exporter updates, or convert files into Superpower format.

The adopted exporter’s rolling-current policy remains controlling. This recommendation does not add mandatory per-export test packages or routine version requalification. Preserve exact source filenames and bytes, and retain direct human comparison as the independent acceptance step.

## 6. Component and release boundaries

The active index already has a narrowly approved implementation accepting the exact suffix. It is useful evidence for the Verifier repair, but the implementations are separate. Do not assume repairing one repairs all consumers.

The MCP adapter dynamically calls the Verifier’s `analyze_file` and consumes selected report fields. Preserve that callable and report attributes, and validate adapter compatibility if authorized implementation changes them. MCP also has independent parsing responsibilities; a Verifier update alone does not establish complete MCP compatibility. NLP development remains paused. This assessment recommends no cross-component refactor, new shared parser package, Autorunner work, or database schema change.

Retain the established report-output protections, including rejection of destinations inside `GC TEXT FILES`, symlink resolution, and collision-safe filenames. As an additional bounded safeguard, consider explicit refusal of protected `GC ARCHIVE` destinations: the inspected destination validator currently concentrates on transcript roots. Any such change should preserve the distinction between generating a report and separately authorized archival accession.

Maintain `APP_VERSION` as the release authority. Run the existing release-metadata consistency check after any authorized version update. Owner visual acceptance is required for material GUI changes before packaging. Build, installation, publication, and archival actions remain separate from assessment and source completion. The installed Verifier bundle was not inspected, so this report does not claim its code is identical to the active 2.6.0 source.

## 7. Proposed acceptance criteria for an authorized implementation

1. All 22 inspected GPT-6 files parse without the demonstrated timestamp errors; the three complete sessions pass under the existing protocol rules, while the nineteen drafts remain clearly nonconforming to those rules.
2. Historical Mark and Superpower fixtures, inactive/open alternative branches, legitimate response fragments, and Local Ollama exceptions retain their documented behavior.
3. Bare timestamps and the observed suffix are accepted; missing timestamps, malformed suffixes, unrelated trailing prose, orphan responses, and mixed profiles are rejected or explicitly diagnosed.
4. Literal role headings inside fenced code do not create turns. Unsupported or ambiguous envelope forms are not silently discarded.
5. Current Runner metadata is captured accurately; missing or duplicate settings receive only the owner-approved treatment. Historical omissions do not acquire accidental retrospective failures.
6. All report formats use appropriate exporter-neutral wording and retain source hashes, provenance, counts, processing diagnostics, and established data contracts or an explicitly approved migration.
7. Source preservation checks cover the tested inputs. Report writing remains outside protected source trees and does not overwrite existing records.
8. Run the applicable local checks, focused export-format checks, and relevant adapter checks. Assess GUI changes separately, and validate the packaged application only under packaging authority.

No universal “compatible with all future ChatGPT Exporter releases” claim would be supportable. Document actual tested forms, known limitations, and the application/parser revisions.

## 8. Completed validation and limitations

Executed on Python **3.14.5**:

```sh
PYTHONDONTWRITEBYTECODE=1 make -C 'GC APPS/GC VERIFIER' test release-metadata-check
```

Result: **33 tests passed; release-metadata check passed**. Separate Python `-B` probes called the current parsing and analysis functions in memory. They exercised all 22 GPT-6 Markdown files, three historical Mark music controls, a synthetic baseline, a model-suffix variant, and a fenced-role-heading variant. No GUI was launched. The complete Make `check` target, production database checks, and packaged-app validation were not run; they are not claimed complete.

Each GPT-6 input was checked byte-identical immediately after its diagnostic analysis and rechecked against its recorded SHA-256 before this report was saved. The report appendix identifies the precise cohort. Git status was reviewed to distinguish existing owner work: two modified workbooks and three untracked October 20 transcripts were already present. Their presence was not treated as permission to edit, stage, or classify them anew.

No live source comparison, installed-extension inspection, factual review of research content, exhaustive citation check, new export, or 6.13.2 compatibility test was performed. Public release information and local sample behavior are explicitly separate evidence. No archive-wide before-and-after checksum audit is claimed.

The assessment is complete. The next decision is whether to authorize the proposed Verifier 3.0.0 implementation and settle its material choices, particularly current-session metadata diagnostics and machine-output compatibility. This report does not declare the workspace closed or authorize its accession.

## 9. Source register

The following sources support the findings; code references identify the relevant inspected functions or sections rather than implying that every unrelated subsystem was exhaustively audited.

- [Canonical methodology, exporter policy, current metadata, and preservation rules](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md>).
- [Repository operating instructions](</Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md>).
- [Root application guidance](</Users/john-blattner/Documents/GRAND CHRONOLOGY/USER_GUIDE.md>).
- [Root project overview](</Users/john-blattner/Documents/GRAND CHRONOLOGY/README.md>).
- [Verifier component instructions](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/AGENTS.md>).
- [Verifier source: timestamp regex; Markdown parsers; metadata parser; analyze_messages; reports; destination validation](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/gc_verifier.py>).
- [Verifier regression fixtures and tests](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/test_gc_verifier.py>).
- [Verifier current README](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/README.md>).
- [Verifier current user guide](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/USER_GUIDE.md>).
- [Verifier release history](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/CHANGELOG.md>).
- [Verifier check targets](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/Makefile>).
- [Release identity authority](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/GC VERIFIER BUILDER/release_metadata.sh>).
- [Release consistency checker](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/GC VERIFIER BUILDER/verify_release_metadata.sh>).
- [PyInstaller configuration](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/GC VERIFIER BUILDER/Grand Chronology Verifier.spec>).
- [MCP Verifier integration](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/src/gc_mcp_server/verifier_adapter.py>).
- [Accepted index timestamp grammar](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/build_gc_text_index.py>).
- [July exporter-format comparison](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC CHATGPT EXPORTER MARKDOWN FILE FORMAT COMPARATIVE ANALYSIS REPORT - 2026-07-29.md>).
- [Rolling-current owner decision](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC MARK ZHAO CHATGPT EXPORTER ROLLING-CURRENT-VERSION OWNER DECISION - 2026-08-24.md>).
- [GPT-6 activation and accepted Runner versions](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC GPT-6 ACTIVATION - 2026-10-08/CLOSEOUT.md>).
- [October exporter assessment](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC CHATGPT EXPORTER ISSUES - 2026-10-10/ChatGPT Exporter Official Assessment Report - 2026-10-16.md>).
- [October exporter closeout evidence and Worked-content acceptance](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC CHATGPT EXPORTER ISSUES - 2026-10-10/ChatGPT Exporter Official Closeout Report - 2026-10-16.md>).
- [Original index failure analysis](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC GPT-6 EXPORT MAINTENANCE ISSUES - 2026-10-18/GPT-6 Export Maintenance Issues Assessment Report - 2026-10-18.md>).
- [Subsequent index implementation and final October 20 disposition](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC GPT-6 EXPORT MAINTENANCE ISSUES - 2026-10-18/PLANS.md>).

## Appendix A. Exact GPT-6 diagnostic cohort

All entries had a timestamp parser error for every assistant response. “Diagnostic PASS” refers only to the suffix-removal experiment in memory, not source acceptance or an implemented repair. Full paths are linked for unambiguous identification.

| File | User/assistant counts | Parser errors | Diagnostic PASS |
|---|---:|---:|---|
| [20261019-1156-ChatGPT-Musical Protolanguage Explained.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC MUSIC/20261019-1156-ChatGPT-Musical Protolanguage Explained.md>) | 35/35 | 35 | Yes |
| [20261020-2343-ChatGPT-Explain musilanguage.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC MUSIC/20261020-2343-ChatGPT-Explain musilanguage.md>) | 35/35 | 35 | Yes |
| [20261020-2344-ChatGPT-Define proto music.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC MUSIC/20261020-2344-ChatGPT-Define proto music.md>) | 35/35 | 35 | Yes |
| [20261016-1137-ChatGPT-New Jersey Rock Music Definition.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1137-ChatGPT-New Jersey Rock Music Definition.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1139-ChatGPT-Rock And Roll Overview.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1139-ChatGPT-Rock And Roll Overview.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1147-ChatGPT-AI Documentary Films.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1147-ChatGPT-AI Documentary Films.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1148-ChatGPT-AI Documentaries Explained.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1148-ChatGPT-AI Documentaries Explained.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1149-ChatGPT-VHS and AI Explained.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1149-ChatGPT-VHS and AI Explained.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1151-ChatGPT-AI Educational VHS Tapes.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1151-ChatGPT-AI Educational VHS Tapes.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1155-ChatGPT-Educational AI Videos.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1155-ChatGPT-Educational AI Videos.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1157-ChatGPT-Educational AI Videos.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1157-ChatGPT-Educational AI Videos.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1158-ChatGPT-Mass Market AI Books.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1158-ChatGPT-Mass Market AI Books.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1159-ChatGPT-AI Mass Market Paperbacks.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1159-ChatGPT-AI Mass Market Paperbacks.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1201-ChatGPT-AI textbooks explained.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1201-ChatGPT-AI textbooks explained.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1202-ChatGPT-AI Textbooks Explained.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1202-ChatGPT-AI Textbooks Explained.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1203-ChatGPT-AI Bibliography Definition.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1203-ChatGPT-AI Bibliography Definition.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261016-1204-ChatGPT-Books about AI.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1204-ChatGPT-Books about AI.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261019-0107-ChatGPT-Blues Music Overview.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261019-0107-ChatGPT-Blues Music Overview.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261019-1145-ChatGPT-Explain Mississippi blues.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261019-1145-ChatGPT-Explain Mississippi blues.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261019-1146-ChatGPT-New Jersey Rock Music.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261019-1146-ChatGPT-New Jersey Rock Music.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261019-1154-ChatGPT-Rock Music Venues!.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261019-1154-ChatGPT-Rock Music Venues!.md>) | 6/6 | 6 | No—six-prompt draft |
| [20261020-2344-ChatGPT-Blues music overview.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261020-2344-ChatGPT-Blues music overview.md>) | 6/6 | 6 | No—six-prompt draft |

## Appendix B. Diagnostic method

Read UTF-8 Markdown without writing it; call `parse_transcript_markdown_with_stats`, then `analyze_messages`. For the isolating comparison, remove only the exact model suffix from timestamp-shaped lines in a separate string and call the same unchanged functions again. Compare source bytes after analysis. This demonstrates a causal format incompatibility while leaving the source and implementation intact. The proposed production solution is explicit header parsing, not transcript editing or a preprocessing export workflow.
