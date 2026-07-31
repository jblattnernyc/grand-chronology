# Grand Chronology ChatGPT Exporter Archive Migration — Phase 0 Report

## 1. Phase 0 status and executive conclusion

The proposed migration is technically feasible and could be preservation-safe, but it is not presently policy-compatible or implementation-ready.

The historical evidence supports three principal conclusions:

1. Historical Superpower Markdown must be preserved as evidence, not silently discarded. The July 22 fidelity audit found substantive content defects in 94 of 161 confidently matched ChatGPT Markdown files and citation degradation in all 107 citation-bearing matched files. At the same time, those files document exactly what the historical exporter produced.
2. Mark Zhao / ChatGPTExporter.com version 6.8.1 has demonstrated materially better visible-content, citation, and structural fidelity in controlled testing and the first production-quality additive pilot. The evidence is strong enough to support a future migration program, but not to authorize corpus-wide replacement without per-conversation review.
3. The probable migration model—archive the Superpower rendition and make the accepted Mark Zhao rendition active—is viable only after the methodology, identity model, applications, spreadsheets, SQLite schema, Git safeguards, backup procedures, and authorization structure are amended.

The central design principle should be:

> One logical Grand Chronology session may have several immutable renditions, but only one rendition may be designated as the application-visible preferred transcript.

The source conversation, logical session, historical Superpower rendition, accepted Mark Zhao rendition, export event, spreadsheet row, and SQLite record must not be treated as interchangeable identities.

The safest sequence is governance and manifest construction first, parser and schema compatibility second, and bounded cutover only afterward. Migration must never begin with filesystem movement.

## 2. Authorization and actions not performed

The July 30, 2026 authorization was treated strictly as Phase 0 read-only authority.

The assessment used only non-writing filesystem inspection, read-only Git commands, direct ZIP/XML inspection of `.xlsx` files without opening Excel, and SQLite opened with `mode=ro`, `immutable=1`, and `PRAGMA query_only=ON`.

The following were not performed:

- No migration directory or planning artifact was created.
- No transcript, archive record, spreadsheet, database, application source, test, schema, or documentation file was modified.
- No Runner, Verifier, NLP application, MCP Server, Stager, index builder, application builder, test suite, or recovery test was executed.
- No browser, ChatGPT conversation, extension, or exporter was opened or operated.
- No network, GitHub, OpenAI, vendor, cloud, or external-service access occurred.
- No Git stage, commit, fetch, pull, push, branch, tag, stash, reset, rebase, merge, or configuration change occurred.
- Migration did not begin.

## 3. Governing authority and current policy conflicts

The governing documents were read completely in the required order:

1. [GC_GUIDELINES.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md>)
2. [AGENTS.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md>)
3. Applicable nested `AGENTS.md` files
4. Component documentation
5. Historical records

The repository-owned [Grand Chronology skill](</Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/SKILL.md>) and [USER_GUIDE.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/USER_GUIDE.md>) were also read completely.

Current policy conflicts are decisive:

| Proposed action | Current controlling rule |
|---|---|
| Move Superpower transcripts out of `GC TEXT FILES` | Existing `.md` and `.txt` transcripts are immutable and may not be moved, renamed, or deleted. |
| Replace a Superpower file at its existing pathname | Existing transcripts may not be modified or overwritten. |
| Reuse its timestamp-leading filename for a new rendition | New transcript placement requires an unused timestamp and nonexistent destination. |
| Relocate records into `GC ARCHIVE` | New archive additions are permitted, but deleting the original active transcript remains prohibited. |
| Modify an existing archive record | `GC ARCHIVE` is append-only; existing tracked records may not be modified, renamed, moved, or deleted. |
| Commit the proposed cutover | The Git guard, pre-push hook, and CI workflow reject transcript modifications, deletions, and renames. |
| Treat Mark Zhao adoption as migration authority | Adoption authorized the exporter policy, not corpus replacement, placement, spreadsheet work, or SQLite work. |
| Revive the archived Stager | Its controlling statuses are `CEASED` and `INACTIVE`; revival is expressly prohibited. |

A later migration must therefore be preceded by explicit amendments to the canonical methodology and safeguards. A one-time migration exception cannot be inferred from Mark Zhao’s adoption or from the first additive pilot.

Historical adoption and pilot records should remain unchanged. New migration decisions must be documented additively.

## 4. Historical predecessor timeline

| Date | Evidence and outcome |
|---|---|
| May 25–26, 2026 | A GPT-4 TXT-to-Superpower-Markdown migration was planned, inventoried, and piloted. It was canceled because some source conversations could not be recovered and the archive already supported legacy TXT. No transcript was migrated. |
| July 21–22 | Official OpenAI account-export research established a structured source reference covering 2,465 conversations and demonstrated exact cross-export stability for 4,901 paired records across two account exports. |
| July 22 | The Superpower fidelity audit examined 171 Markdown files: 164 hosted-ChatGPT candidates, 161 confident matches, three unmatched, and seven non-ChatGPT GPT-OSS records. It concluded that Superpower Markdown was unsuitable as the sole preservation master. |
| July 22–27 | The official JSON-to-Markdown Converter and Stager projects developed structured conversion, package, manifest, refusal, review, and integrity controls. Their design explicitly prohibited replacing existing transcripts. |
| July 25–27 | Big Bang and Musical Protolanguage pilots showed identical role sequences but material Superpower omissions, citation losses, and unresolved internal tokens. No active transcript placement occurred. |
| July 28 | The Stager was ceased and moved byte-identically into `GC ARCHIVE`; it became historical evidence only. |
| July 28 | The text-only export report established that binary assets could be optional, while visible text, links, citations, and complex structures remained mandatory. |
| July 28 | Controlled fidelity testing found Mark Zhao and Pionxzh complete for visible narrative and citations in the authorized controls. Superpower remained defective. |
| July 29 | Mark Zhao version 6.8.1 was adopted as the primary individual-conversation Markdown exporter, with narrow operational controls. |
| July 30 | A Mark Zhao Musical Protolanguage test export was preserved as evidence. |
| July 30 | The first production-quality Mark Zhao Big Bang export passed direct human review and was preserved additively in `GC ARCHIVE`; it was not placed under `GC TEXT FILES`. |

Important historical sources include the [Superpower fidelity audit](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT EXPORT FIDELITY AUDIT 2026-07-22/FINAL_REPORT.md>), [Mark Zhao adoption decision](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC MARK ZHAO CHATGPT EXPORTER ADOPTION DECISION - 2026-07-29.md>), and [first production export report](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC FIRST MARK ZHAO PRODUCTION EXPORT 2026-07-30/GC FIRST MARK ZHAO PRODUCTION EXPORT REPORT - 2026-07-30.md>).

These projects provide design evidence, not present implementation authority.

## 5. Current corpus inventory

### Git state

The initial and final read-only Git inspections were identical:

- Branch: `main`
- HEAD: `860b1d8530d0cff99f1b1992e36c2ebd28d696a7`
- Locally recorded upstream: `origin/main`
- Divergence against that local upstream reference: ahead 0, behind 0
- Tracked, staged, and complete untracked status: clean

No fetch was performed, so this describes the local upstream reference rather than a network-verified remote state.

### Transcript population

| Model generation | Markdown | TXT | Total |
|---|---:|---:|---:|
| GC GPT-4 | 13 | 261 | 274 |
| GC GPT-4.1 | 49 | 0 | 49 |
| GC GPT-5.0 | 11 | 0 | 11 |
| GC GPT-5.2 | 34 | 0 | 34 |
| GC GPT-5.4 | 26 | 0 | 26 |
| GC GPT-5.5 | 27 | 0 | 27 |
| GC GPT-5.6 | 4 | 0 | 4 |
| GC GPT-OSS-20B | 7 | 0 | 7 |
| **Total** | **171** | **261** | **432** |

The historical TXT-migration census recorded 263 TXT and 11 Markdown files under GPT-4. The current total remains 274, but the current composition is 261 TXT and 13 Markdown. No current evidence establishes the reason for the two-for-two shift; it must remain unresolved rather than inferred.

### Path-derived classifications

These are filesystem classifications, not protocol or official-status determinations.

| Classification | Markdown | TXT | Total | Files with 35 indexed USER turns |
|---|---:|---:|---:|---:|
| Official-topic path | 126 | 140 | 266 | 185 |
| Extra chat | 15 | 77 | 92 | 52 |
| Draft | 17 | 0 | 17 | 0 |
| Protocol error | 2 | 0 | 2 | 1 |
| Early test | 11 | 19 | 30 | 30 |
| Addendum | 0 | 25 | 25 | 25 |
| **Total** | **171** | **261** | **432** | **293** |

Seven GPT-OSS/Ollama files overlap the classification totals: two extra chats and five drafts. They are not hosted-ChatGPT migration candidates.

### Recognizable hosted-ChatGPT IDs

A conservative UUID-pattern check found:

| Generation | Recognizable private conversation ID | No recognizable ID |
|---|---:|---:|
| GC GPT-4 | 2 | 272 |
| GC GPT-4.1 | 0 | 49 |
| GC GPT-5.0 | 4 | 7 |
| GC GPT-5.2 | 34 | 0 |
| GC GPT-5.4 | 26 | 0 |
| GC GPT-5.5 | 27 | 0 |
| GC GPT-5.6 | 4 | 0 |
| GC GPT-OSS-20B | 0 | 7 |
| **Total** | **97** | **335** |

Absence of an embedded ID does not establish that the source conversation is unavailable. It means only that the file itself does not supply a recognizable UUID.

The July 22 official-export audit confidently reconciled another 64 files through conservative content, title, and time evidence, producing 161 confident matches in total.

Three hosted-ChatGPT Markdown files remained unmatched:

- `GC GPT-4.1/GC AI/23-26-5-Dartmouth_AI_Workshop_Summary.md`
- `GC GPT-5.0/GC AI/22-43-12-AI_Boom_Overview.md`
- `GC GPT-5.0/GC COSMOLOGY/23-49-46-Planck_Epoch_explanation.md`

### Known branch and fidelity concerns

Two files had current-branch divergence in the July 22 official-export comparison:

- `2026-6-11 19-46-33-What_is_nothing.md`
- `2026-6-26 13-20-43-Zeroth_Generation_Programming.md`

Four GPT-5.6 files showed direct Superpower Markdown omissions without observed branch divergence:

- Big Bang Explanation
- Planck Epoch Explanation
- Musical Protolanguage Theory
- Battles of Lexington and Concord

The canceled GPT-4 migration established that some original conversations were unrecoverable from the then-available local archive, but it did not provide a current, authoritative file-by-file unavailability list. Because browser access was prohibited, no conversation is newly classified here as deleted or inaccessible.

### Filenames and timestamps

- Year-leading filenames: 104
- Legacy time-only filenames: 328
- Current timestamp convention: 35
- Not current under the index parser: 397
  - 74 transitional pre-Unix cases
  - 323 other legacy, partial, missing, or unresolved cases
- Timestamp consistency:
  - 35 offset-consistent
  - 63 UTC-consistent
  - 11 legacy mixed-offset ISO cases
  - 1 insufficient structured-field case
  - 322 inconsistent under the current parser

Two legacy time-only timestamp values are duplicated across different paths:

- `02:15:33`: Recombination in Cosmology and Planets Form in Cosmos
- `21:16:48`: Future Epoch Speculative Analysis and Life Era Overview

No duplicate parsed full ISO 8601 timestamp groups were found.

### Spreadsheets and SQLite

- Workbook count: 45 `.xlsx`
- Workbook session rows: 432
- Rows with a filename field: 312
- Exact same-directory filename matches: 312
- Early GPT-4 rows without a filename column: 120
- Legacy `.numbers` files found: 0

The two early workbooks without filename columns contain 81 and 39 rows, accounting for all 120 filename-less records.

The existing SQLite catalog contains:

- Schema version: 4
- Extraction rules: `2026-07-07.1`
- Indexed session files: 432
- Indexed at: `2026-07-30T22:34:35Z`
- One `sessions` row per physical transcript path
- Full-text search through `sessions_fts`

## 6. Migration-eligibility classes

Eligibility should be based on source recoverability and rendition identity, not current official status.

| Class | Population | Proposed treatment |
|---|---:|---|
| A — Direct-ID hosted ChatGPT Markdown | 97 | Highest migration priority, subject to live source accessibility, branch confirmation, and review. |
| B — Previously reconciled hosted ChatGPT Markdown without embedded ID | 64 | Eligible only after the exact conversation ID is re-established from authorized evidence. |
| C — Unmatched hosted ChatGPT Markdown | 3 | Legacy-only and unresolved until independently matched; no forced title/time match. |
| D — Legacy TXT | 261 | Remain legacy-only. A TXT migration would require a separate project and authorization. |
| E — GPT-OSS/Ollama | 7 | Permanently outside Mark Zhao migration; retain native local-session format. |
| F — Existing Mark Zhao evidence | Big Bang and Musical Protolanguage | May support parser fixtures and future owner decisions; does not automatically authorize active placement or a repeat export. |

Drafts, extra chats, tests, and protocol errors may be re-exported as better renditions if their exact source conversation is recoverable. Migration must preserve their existing classification; it must not promote them to official-topic status.

The initial hosted-ChatGPT Markdown ceiling is therefore 164 files. Only 161 presently have confident historical source matches, and present-day accessibility remains unverified.

## 7. Superpower-to-Mark Zhao format comparison

| Dimension | Historical Superpower Markdown | Mark Zhao 6.8.1 Markdown |
|---|---|---|
| Title and provenance | H1 title followed by a bare `chat.openai.com/c/<id>` URL | H1 title plus labeled User, Created, Updated, Exported, and Markdown-linked `chatgpt.com/c/<id>` fields |
| Role headings | Repeated `## USER`, `## ASSISTANT`, and sometimes `## Thoughts` | Repeated `## Prompt:` and `## Response:` |
| Numbering | No explicit ordinal numbers; order is inferred | No explicit ordinal numbers; order is inferred |
| Assistant fragments | One visible response may appear as several consecutive ASSISTANT blocks | Visible response is normally coalesced into one Response block |
| Message timestamps | Not normally recorded per message | A source message timestamp appears beneath every Prompt and Response heading |
| Source timestamps | Usually absent outside Prompt #35 | Created and Updated are source-conversation fields; Exported is an exporter-event field |
| Prompt #35 | Inside the final USER block | Inside the final Prompt block, preceded by its message timestamp |
| Citations | Frequently omitted or converted into unresolved `turn…` references | Visible citations appear as Markdown links with labels and URLs |
| Internal tokens | Common in citation-bearing samples | None found in the accepted Big Bang and Musical samples |
| Mathematics | Often `\(...\)` and `\[...\]` conventions | Often `$...$` and `$$...$$` conventions |
| Lists and tables | Present, but indentation and content may differ because of omissions | Preserved with exporter-specific indentation and more complete citation content |
| Quotations and Unicode | Present | Preserved in the evaluated controls |
| Footer | No Mark Zhao footer | Terminal “Powered by ChatGPT Exporter” footer |
| Raw filename | Historically title or canonical timestamp based | Exporter download name is title based and collision-prone |
| Encoding | Representative evidence is UTF-8, LF-only, no BOM | Representative evidence is UTF-8, LF-only, no BOM |

Representative measurements:

| File | Bytes | Raw role structure | Markdown links | Unresolved tokens |
|---|---:|---|---:|---:|
| Superpower Big Bang | 216,846 | 35 USER / 41 ASSISTANT | 0 | 24 reported |
| Mark Zhao Big Bang | 236,470 | 35 Prompt / 35 Response | 120 | 0 |
| Superpower Musical Protolanguage | 279,608 | 35 USER / 51 ASSISTANT | 0 | 24 reported in the controlled comparison |
| Mark Zhao Musical Protolanguage | 349,266 | 35 Prompt / 35 Response | 371 | 0 |

The Mark Big Bang sample contains 223 table rows, 1,238 list items, 11 blockquote lines, 98 display-mathematics delimiter lines, and extensive Unicode. The Musical sample is still more structurally complex. Neither representative pair contains a fenced-code example, so no corpus-wide code-fence conclusion should be inferred from these two files alone.

Three different time concepts must remain separate:

- `Created`: source conversation creation; normally the authoritative basis for the canonical timestamp-leading filename.
- Prompt #35 timestamp: terminal Grand Chronology session metadata and the workbook’s session timestamp.
- `Exported`: rendition event time; used in evidence filenames and event records, never as the canonical session filename time.

Raw Mark Zhao bytes must not be normalized. All provenance, review, comparison, and migration information belongs in external records.

## 8. Proposed target archival architecture

The recommended architecture has four layers:

1. **Logical session layer** — one Grand Chronology session identity.
2. **Rendition layer** — immutable Superpower, Mark Zhao, official JSON-derived, TXT, or local-Ollama representations.
3. **Operational preference layer** — exactly one accepted rendition designated for active application use.
4. **Evidence layer** — events, decisions, checksums, mappings, reviews, and recovery receipts.

Under the contemplated migration:

- `GC TEXT FILES` would expose one preferred transcript per logical session.
- Historical Superpower files would be preserved byte-for-byte under an approved migration evidence root in `GC ARCHIVE`.
- Failed, questionable, and rejected Mark Zhao outputs would remain outside `GC TEXT FILES`.
- The official OpenAI JSON and historical Superpower JSON would remain corroborating evidence, not replacements for raw archived renditions.
- Migration manifests—not filenames alone—would connect all objects.

The architecture must remain compatible with legacy TXT and GPT-OSS/Ollama files. Supporting Mark Zhao must not remove support for those formats.

## 9. Proposed session-and-rendition identity model

| Entity | Purpose | Recommended identifier |
|---|---|---|
| Logical session | The scholarly conversation represented by one or more files | Stable `gc_session_id` |
| Hosted source conversation | Private ChatGPT conversation | `chatgpt:<full UUID>` when known |
| Source branch snapshot | Intended visible answer path at review time | Conversation ID plus branch/current-node evidence and review time |
| Rendition | Exact bytes produced by one exporter or workflow | Exporter, version, export event, and SHA-256 |
| Export event | One authorized exporter operation | UTC event ID |
| Migration decision | ACCEPT, REJECT, LEGACY_ONLY, UNRESOLVED, or SUPERSEDED_PREFERENCE | Dated decision ID |
| Active preference | Application-visible rendition | One preferred rendition per logical session |
| Spreadsheet row | Human catalog entry | `gc_session_id`, not rendition filename alone |
| SQLite session record | Logical session/search identity | `gc_session_id` |
| SQLite rendition record | File- and integrity-level identity | Rendition ID and SHA-256 |

Conversation ID should be the primary cross-rendition identity for hosted ChatGPT when known, but it cannot be the universal primary key:

- 335 current files lack an embedded recognizable ID.
- Seven sessions are non-ChatGPT.
- A single ChatGPT conversation ID may have alternative or regenerated branches.
- Title, time, filename, and content similarity alone are insufficient to prove identity.

For unknown IDs, a migration manifest may later assign a project-local stable session ID, but the ChatGPT ID field must remain `MISSING` or `UNRESOLVED`. It must not be invented.

Applications should count logical sessions, not renditions. Historical-rendition searches may be exposed separately but must not inflate corpus totals.

## 10. Proposed historical Superpower relocation model

If the owner later selects relocation, the safe method is not an ordinary move. It is a controlled copy-verification-cutover transaction:

1. Capture the original relative path, filename, byte count, SHA-256, timestamps, permissions, ACLs, extended attributes, flags, and classification.
2. Confirm a metadata-preserving filesystem backup.
3. Copy the exact bytes to the authorized archive destination without normalization.
4. Verify byte count and SHA-256 at the destination.
5. Record the source conversation ID or `MISSING`, migration session ID, destination, and decision.
6. Treat the archive copy as immutable.
7. Only under a separately authorized cutover exception, retire the active Superpower path and place the accepted Mark Zhao rendition.
8. Verify both archive preservation and active placement.
9. Reconcile workbook and SQLite stages separately.

Recommended archive-relative structure:

```text
EVIDENCE/
  SUPERPOWER_RENDITIONS/
    BY_ORIGINAL_PATH/
      GC GPT-5.6/
        GC COSMOLOGY/
          2026-7-11 15-15-47-Big_Bang_Explanation.md
```

This preserves the exact final filename, model-generation hierarchy, topic relationship, and classification. The manifest separately records the full original path and every checksum.

If the destination exists, the operation must stop. A suffix must not be invented to conceal a collision.

The preservation-safe alternative is to leave Superpower files in place and designate Mark Zhao renditions through an external preferred-rendition catalog. This avoids a deletion exception but requires applications to understand preferred renditions outside the current pathname model.

## 11. Proposed Mark Zhao export, review, and placement workflow

Every operation must concern exactly one source conversation.

1. Receive event-specific owner authorization naming the exact conversation, permitted stage, and approved staging root.
2. Resolve the full conversation ID and expected title before opening the source.
3. Verify Mark Zhao version `6.8.1`, Chrome Web Store ID `ilmdofdhpnhffldihboadndccenlnfll`, permissions, disclosures, browser version, operating system, and dedicated nonsynchronized profile.
4. Enable the extension only for the event.
5. Open exactly one authorized private conversation.
6. Confirm title, ID, intended visible branch, Prompt #1, Prompt #35, and final response.
7. Export Markdown only with all visible user and assistant content; disable thought, bulk, cloud, PDF, public-sharing, and unrelated functions.
8. Save in an approved ordinary local staging directory outside the repository and `GC TEXT FILES`.
9. Record original filename, source ID, versions, times, settings, bytes, and SHA-256.
10. Create the deterministic evidence filename without changing raw bytes.
11. Recalculate bytes and SHA-256 after rename.
12. Conduct direct human review:
    - first and final messages;
    - every response boundary;
    - one interior anchor in every response;
    - five longest responses paragraph by paragraph;
    - Prompt #35 and final summary;
    - all citations and visible links;
    - tables, lists, quotations, mathematics, Unicode, and complex formatting;
    - fragments, regenerated answers, branch controls, hidden process, unresolved tokens, and contamination.
13. Compare the historical Superpower rendition supplementally. It is evidence of prior export behavior, not the content authority.
14. Record explicit `ACCEPT` or `REJECT`. Technical completeness must not imply acceptance.
15. Do not repeat a passing export.
16. Preserve a failed or questionable output outside `GC TEXT FILES`; do not repair it.
17. Require a new owner authorization for any failure-related repeat.
18. Obtain separate archive-copy/cutover authorization.
19. Verify the historical rendition’s archive copy before active-path retirement.
20. Recalculate Mark Zhao bytes and SHA-256 immediately before and after placement.
21. Treat the placed rendition as immutable.
22. Perform spreadsheet and SQLite work only under later separate authorizations.
23. Disable the exporter immediately after the event.
24. Close the wave only after reconciliation and owner review.

## 12. Application compatibility matrix

| Component | Current Mark Zhao compatibility | Required future changes |
|---|---|---|
| Runner v2.7.0 | Not a transcript parser; materially unaffected | No core parser change. Update documentation only if migration responsibilities are cross-referenced. Do not add exporter operation to the Runner. |
| Verifier v2.4.3 | **Not accepted.** Parser recognizes USER/YOU/ASSISTANT/CHATGPT/THOUGHTS headings, not `Prompt:`/`Response:` | Add explicit format detection and a Mark Zhao state-machine parser; exclude per-message timestamps and footer from content; retain Superpower fragment/branch normalization; add real-format fixtures and bump version/changelog. |
| SQLite builder | **Partial only.** It would index body text and some Prompt #35 fields but record zero turns and miss the Markdown-linked chat URL | Add Mark role parsing, linked-URL extraction, Created/Updated/Exported fields, exporter/version fields, conversation ID, rendition identity, preferred status, and normalized schema tests. |
| GC NLP | **Not accepted.** It recognizes exact `## USER` / `## ASSISTANT` and legacy `>>` roles | Add Mark Prompt/Response parsing, message timestamp exclusion, footer exclusion, format-aware source citations, and dual-format regression fixtures. |
| MCP Server | **Not accepted for prompt-pair retrieval.** Its parser has the same legacy/Superpower role assumptions | Update parser and tests; expose logical-session and rendition metadata; ensure searches and counts use only preferred renditions by default. |
| MCP Verifier adapter | Inherits Verifier incompatibility | Update only after the Verifier’s format-neutral API is stable. |
| Root Git guard | Correctly rejects the proposed deletion, move, rename, or replacement | Do not weaken the default. Add an explicit, manifest-bound migration mode only after policy amendment, validating preserved old hashes and authorized new hashes. |
| Pre-push hook and CI | Correctly reject transcript mutations over Git ranges | Add narrowly scoped migration-decision validation, or require owner-approved exceptional migration commits; retain default closed behavior. |
| Topic workbooks | Format-neutral but filename- and row-dependent | Add stable session/rendition references or rely on an external authoritative manifest. Avoid duplicate rows for two renditions of one session. |
| Repository skill and documentation | Preserve current immutability model | Amend routing, authority, and cutover rules before implementation. |
| GPT-OSS/Ollama workflows | Continue producing USER/ASSISTANT Markdown | Preserve unchanged; Mark support must be additive rather than replacing local-session parsing. |
| `GC PUBLIC EDITION` | Separate publication boundary | Exclude from private migration unless separately assessed and authorized. |

The current parser stack therefore cannot safely accept Mark Zhao files as drop-in replacements.

## 13. Spreadsheet and SQLite implications

### Workbooks

Current workbooks principally identify a session through topic, date, Prompt #35 ISO timestamp, generated title, filename, and optional notes.

That is insufficient for rendition migration because:

- Reusing an existing filename would conceal a change in file bytes.
- Adding a second filename row would double-count one logical session.
- Two early workbooks do not contain filenames at all.
- Conversation ID, exporter, rendition hash, event ID, and preference are absent.

Recommended workbook policy:

- Retain one row per logical session.
- Preserve the current topic, Prompt #35 timestamp, and classification.
- Add only stable session-level references needed by human users, such as `GC SESSION ID`, `CONVERSATION ID`, `PREFERRED RENDITION`, and `MIGRATION EVENT ID`.
- Keep complete hash and event provenance in the migration manifest rather than duplicating every field across 45 workbooks.

Alternative: leave all workbook schemas unchanged and treat the migration manifest as the sole rendition relationship authority. This minimizes workbook disruption but makes spreadsheet-only review unable to distinguish renditions.

### SQLite

The current schema is physical-file-centered: one `sessions` row per path. A normalized future schema is recommended:

- `logical_sessions`
- `renditions`
- `session_renditions`
- `migration_events`
- `rendition_relationships`
- `preferred_renditions`
- `session_fts` or a preferred-rendition search view

Historical rendition text should either:

- remain outside default FTS; or
- be indexed in a separate rendition-search table clearly excluded from session counts.

Duplicate timestamps and duplicate checksums should be audited at both the logical-session and rendition levels. Path and SHA-256 integrity must remain available through the MCP Server.

Any schema migration must be developed and validated on a temporary database outside the repository before an authorized rebuild. The existing database is reproducible and is not an archival authority.

## 14. Filename, timestamp, and collision policy alternatives

| Alternative | Advantages | Risks |
|---|---|---|
| A — Reuse the original active pathname | Preserves links, workbook filenames, and active organization | Requires explicit exceptions for transcript replacement and timestamp reuse; Git records a mutation at the path |
| B — Give Mark Zhao a rendition suffix | Avoids overwriting and makes exporter visible | Breaks canonical filename convention; requires workbook, index, and citation updates |
| C — Leave Superpower in place and store Mark elsewhere | Strongest literal compliance with current immutability | Requires preferred-rendition indirection; existing path no longer identifies preferred content |
| D — Convert legacy time-only names to authoritative year-leading names | Aligns successors with current filename convention | Changes historical path identity and requires authoritative source Created time |

Conditional recommendation:

- For already year-leading files, Alternative A best preserves the active namespace, but only under a formally adopted one-time “pathname succession” exception.
- For legacy time-only files, use the verified ChatGPT `Created` time to construct a current-convention filename rather than perpetuating ambiguous time-only values.
- Preserve the original Superpower filename unchanged in the archive.
- Never use Mark Zhao `Updated` or `Exported` time as the canonical transcript filename.
- Use full conversation ID as the primary cross-rendition identifier when known.
- Treat branch identity separately from conversation ID.
- Stop on any destination, timestamp, ID, or source-title collision.

If the owner declines a replacement exception, Alternative C is the only design fully compatible with existing immutability rules.

## 15. Unavailable, unmatched, failed, and questionable-source policy

| Condition | Permanent treatment |
|---|---|
| Deleted or inaccessible source | Historical rendition remains `LEGACY_ONLY`; record the observation date and evidence. Do not infer deletion from a missing local match. |
| Unknown conversation ID | Status `UNRESOLVED_ID`; no export or replacement until independently resolved. |
| Source-title mismatch | Stop and quarantine the mapping for owner decision. |
| Branch uncertainty | No active replacement; preserve any export as evidence only until the intended branch is established. |
| Regenerated answer | Treat as a distinct branch snapshot under the same conversation ID; owner selects the intended rendition. |
| Incomplete source conversation | Preserve the existing draft or error classification; do not manufacture missing turns. |
| Failed export | Retain outside `GC TEXT FILES` with event evidence; do not correct raw output. |
| Questionable export | Status `QUESTIONABLE`; no placement, workbook, or index action. |
| Human-review rejection | Status `REJECTED`; no automatic repeat. |
| Version or interface change | Suspend operation pending a new regression test and owner decision. |
| Later source recovery | Conduct a new authorized event; do not rewrite the earlier unresolved record. |
| Existing accepted evidence | Do not repeat merely to obtain a newer timestamp or filename. Decide whether the preserved rendition is eligible for migration use. |

## 16. Backup, rollback, and recovery design

Before any future cutover:

1. Create and verify a metadata-preserving filesystem backup containing content, creation times, permissions, ACLs, extended attributes, flags, and directory structure.
2. Record a complete pre-migration byte/hash/path manifest.
3. Confirm a clean, synchronized Git content baseline.
4. Validate the application releases and schema against copies, not the active archive.
5. Use a transaction state machine such as `AUTHORIZED → EXPORTED → REVIEWED → ACCEPTED → LEGACY_COPIED → COPY_VERIFIED → CUTOVER_AUTHORIZED → PLACED → CATALOG_RECONCILED → CLOSED`.

Recovery principles:

- **Interrupted migration:** resume only from the last independently verified state; never infer that an interrupted copy or placement succeeded.
- **Incorrect mapping:** clear the preferred-rendition designation and issue an additive incident decision. Preserve all raw files.
- **Application incompatibility:** retain or restore the legacy preference until fixed; do not alter transcript bytes.
- **Index failure:** discard and rebuild the generated database after authorization. The database is not the content backup.
- **Spreadsheet mismatch:** stop wave closeout and correct the catalog under separate authorization.
- **Git problem:** use Git to recover tracked content and names, but not macOS metadata.
- **Post-placement fidelity defect:** do not edit the accepted file. Mark it nonpreferred through an additive decision and restore the prior preferred rendition only under the adopted rollback policy.

Git is necessary but insufficient. A metadata-preserving filesystem backup remains mandatory.

## 17. Pilot and batch strategy

### Pilot preparation

The existing Big Bang and Musical Protolanguage Mark Zhao files should be used as parser and schema fixtures. They should not be automatically re-exported.

A later operational pilot should select three to five different conversations:

- one direct-ID, citation-light official session;
- one direct-ID, citation-heavy and structurally complex session;
- one Superpower split-fragment case;
- one no-embedded-ID but confidently matched source;
- optionally, one draft or protocol-error case to test classification preservation.

### Batch size

- Export operation: exactly one conversation.
- Initial migration wave: no more than five accepted sessions.
- After two clean waves: no more than ten sessions per wave.
- Unmatched, branch-uncertain, and inaccessible sources remain outside batch processing.

### Migration order

1. Direct IDs with current year-leading filenames
2. Official-topic files with uncomplicated source branches
3. Citation-heavy and fragment-heavy direct-ID files
4. Extra chats and tests
5. Drafts and protocol errors
6. No-embedded-ID reconciled files
7. Unmatched or branch-questionable files only after individual owner decisions

### Stop conditions

Stop the event or wave upon:

- exporter version, permission, disclosure, or interface change;
- source ID, title, or branch mismatch;
- any fidelity discrepancy;
- unresolved internal token;
- checksum or byte mismatch;
- missing backup evidence;
- destination collision;
- application parser disagreement;
- duplicate logical-session count;
- workbook or SQLite reconciliation failure;
- Git safeguard failure;
- any unexpected write or network behavior.

Wave closeout requires an owner-reviewed report, checksum reconciliation, session/rendition count reconciliation, application compatibility results, backup confirmation, and explicit authority for the next wave.

## 18. Risk register

| Risk | Impact | Required control |
|---|---|---|
| Current policy prohibits migration | Critical | Amend methodology before implementation. |
| Wrong source-to-file mapping | Critical | Conversation ID, branch evidence, human review, and manifest gate. |
| Historical bytes or metadata lost | Critical | Copy-before-cutover plus metadata-preserving backup and hashes. |
| Mark Zhao fidelity defect | Critical | One-conversation review and immediate suspension. |
| Alternate or regenerated branch selected | High | Record branch snapshot; use official JSON when adjudication is needed. |
| One session counted twice | High | Logical-session/rendition data model and preferred-only default views. |
| Path or timestamp collision | High | Exact destination preflight and stop-on-collision policy. |
| Parser silently returns zero turns | High | Format detection and real Mark Zhao regression fixtures. |
| FTS searches exporter metadata as content | Medium | Parse and separate provenance/header/footer fields. |
| Spreadsheet row silently points to new bytes | High | Stable session/rendition identifiers and migration event reference. |
| SQLite record becomes stale after cutover | High | Separately authorized rebuild and disk-integrity reconciliation. |
| Git guard is broadly weakened | Critical | Manifest-bound exceptional mode; ordinary immutability remains default. |
| Source conversation later becomes unavailable | High | Complete accepted event evidence and exact raw-byte preservation. |
| Exporter version changes mid-program | High | Suspend; no automatic fallback. |
| Wave interrupted | Medium | Transaction states and independently verified checkpoints. |
| Public Edition diverges | Medium | Separate assessment and authorization. |
| Confidential URLs or metadata are exposed | High | Private repository, bounded reports, no public sharing, and credential checks. |
| Historical record is treated as current authority | High | Additive decision register with explicit supersession relationships. |

## 19. Required methodology and documentation changes

Before cutover authorization, the following would require amendment or additive decisions:

- `GC_GUIDELINES.md`
  - define logical session, source conversation, branch snapshot, rendition, preferred rendition, and migration event;
  - authorize or reject pathname succession;
  - authorize the historical Superpower disposition;
  - define timestamp reuse and legacy-name conversion;
  - establish migration acceptance and rollback rules.
- Root `AGENTS.md`
  - add the narrowly authorized migration exception;
  - retain ordinary transcript and archive immutability.
- `USER_GUIDE.md`
  - document the session/rendition model and owner workflow.
- Repository skill
  - route migration tasks and enforce phase-specific authority.
- Index nested `AGENTS.md`
  - define normalized schema and migration-safe rebuild rules.
- Application nested instructions
  - require dual-format support and backward compatibility.
- Verifier, NLP, MCP, and index documentation, tests, changelogs, and version identifiers.
- Root Makefile, Git guard, pre-push hook, and CI workflow.
- Workbook schema and maintenance guidance.
- Backup and recovery documentation.
- A new migration adoption/implementation decision record.

The July 29 Mark Zhao adoption decision and other historical archive records should not be edited. New records should cite them and state the new authority additively.

## 20. Proposed future migration-project directory structure

No directory was created. A future authorized structure could be:

```text
GC ARCHIVE/
  GC <YEAR>/
    GC CHATGPT EXPORTER ARCHIVE MIGRATION <YYYY-MM-DD>/
      AGENTS.md
      PLANS.md
      README.md

      MANIFESTS/
        LOGICAL_SESSIONS.csv
        RENDITIONS.csv
        SESSION_RENDITION_RELATIONSHIPS.csv
        SOURCE_IDENTITY_MAP.csv
        ORIGINAL_PATHS.csv
        COLLISIONS.csv
        UNRESOLVED_SOURCES.csv
        WAVE_STATUS.csv

      REPORTS/
        PHASE_REPORTS/
        PILOT_REPORTS/
        WAVE_CLOSEOUTS/
        RECONCILIATION_REPORTS/
        INCIDENT_REPORTS/
        FINAL_CLOSEOUT/

      EVIDENCE/
        BASELINES/
        EXPORT_EVENTS/
        HUMAN_REVIEWS/
        FORMAT_COMPARISONS/
        SUPERPOWER_RENDITIONS/
          BY_ORIGINAL_PATH/
        MARK_ZHAO_RENDITIONS/
        PLACEMENT_RECEIPTS/
        BACKUP_RECEIPTS/
        RECOVERY_EVIDENCE/

      DECISIONS/
        OWNER_DECISIONS/
        POLICY_EXCEPTIONS/
        SOURCE_DISPOSITIONS/
        WAVE_AUTHORIZATIONS/
        REJECTION_DECISIONS/
        ROLLBACK_DECISIONS/

      CHECKSUMS/
        BASELINE_SHA256.txt
        SUPERPOWER_RENDITIONS_SHA256.txt
        MARK_ZHAO_RENDITIONS_SHA256.txt
        WAVE_CHECKSUMS/
        CLOSEOUT_SHA256.txt
```

Because `GC ARCHIVE` is append-only, core documents should become immutable when tracked. Later revisions should be new dated additive records rather than edits to existing tracked records.

## 21. Proposed contents and responsibilities

| Component | Responsibility |
|---|---|
| `AGENTS.md` | Phase boundaries, authority order, prohibited actions, evidence rules, immutability, and stop conditions. |
| `PLANS.md` | Approved phases, gates, dependencies, wave order, and completion criteria. Superseding plans should be additive once tracked. |
| `README.md` | Project purpose, status, architecture, terminology, evidence map, and current authority. |
| `MANIFESTS` | Machine-readable logical sessions, renditions, paths, IDs, relationships, classifications, statuses, and reconciliation state. |
| `REPORTS` | Human-readable phase findings, pilots, wave closeouts, incidents, reconciliation, and final conclusions. |
| `EVIDENCE` | Exact raw renditions, export events, review records, comparison evidence, backup receipts, and placement receipts. |
| `DECISIONS` | Explicit owner choices, policy exceptions, source dispositions, acceptance/rejection, rollback, and wave authorization. |
| `CHECKSUMS` | Independent SHA-256 lists for baselines, each rendition population, each wave, and closeout. |

Manifest fields should include at minimum:

- stable session ID;
- conversation ID or explicit missing status;
- source branch status;
- original and current paths;
- generation, topic, and classification;
- exporter and version;
- original filename;
- bytes and SHA-256;
- source Created, Updated, Prompt #35, and Exported times;
- event ID;
- acceptance state;
- preferred-rendition state;
- predecessor and successor rendition IDs;
- match method and confidence;
- reviewer and review date;
- backup and placement evidence;
- unresolved issues and owner decision.

## 22. Decision register

| ID | Unresolved owner choice | Recommended position |
|---|---|---|
| D-01 | Migration population | Limit this program to 164 hosted-ChatGPT Markdown candidates. |
| D-02 | Legacy TXT | Exclude all 261 TXT files. |
| D-03 | GPT-OSS/Ollama | Exclude all seven. |
| D-04 | Drafts, tests, and errors | Permit better renditions without changing classification. |
| D-05 | Content authority | Use the visible intended source at review time, corroborated by official JSON where necessary. |
| D-06 | Preservation authority | Treat each exact archived byte sequence as authoritative evidence of that rendition. |
| D-07 | Conversation ID | Make it the primary hosted cross-rendition identifier when known. |
| D-08 | Unknown IDs | Use project-local session IDs while leaving the ChatGPT ID unresolved. |
| D-09 | Branch identity | Record separately from conversation ID. |
| D-10 | Superpower disposition | Choose relocation, verified copy without retirement, or in-place retention. |
| D-11 | Archive root | Approve the exact future migration path. |
| D-12 | Path reuse | Decide whether to adopt a one-time pathname-succession exception. |
| D-13 | Timestamp reuse | Decide whether succession is exempt from the current prohibition. |
| D-14 | Legacy filename conversion | Decide whether successors receive authoritative year-leading names. |
| D-15 | Filename time authority | Use source `Created`, not Updated, Exported, or Prompt #35. |
| D-16 | Preferred rendition | Require exactly one preferred rendition per logical session. |
| D-17 | Existing Big Bang evidence | Decide whether the accepted July 30 file may be used without another export. |
| D-18 | Existing Musical evidence | Decide whether the initial-test file is migration-eligible or evidence-only. |
| D-19 | Failure retention | Approve the staging/evidence location and retention duration. |
| D-20 | Repeat authority | Require individual owner approval after a failed export. |
| D-21 | Workbook model | Add stable IDs or keep complete provenance external. |
| D-22 | SQLite model | Adopt normalized logical-session and rendition tables. |
| D-23 | Legacy parser horizon | Retain TXT, Superpower, and Ollama support indefinitely. |
| D-24 | Git exception | Adopt a manifest-bound migration validator rather than weaken ordinary safeguards. |
| D-25 | Backup method | Select and verify a metadata-preserving local backup system. |
| D-26 | Pilot composition | Approve three to five new pilot conversations. |
| D-27 | Wave size | Five initially; ten only after two clean waves. |
| D-28 | Application release order | Deploy compatible parsers and schemas before any active cutover. |
| D-29 | Public Edition | Exclude unless separately authorized. |
| D-30 | Archive-native project maintenance | Use additive dated revisions once files become tracked historical records. |
| D-31 | Official JSON role | Use for branch and fidelity adjudication, not as the active Markdown file. |
| D-32 | Three unmatched files | Retain legacy-only until independently resolved. |

## 23. Recommended Phase 1 scope

Phase 1 should be a governance and baseline-manifest phase, not an exporter or migration phase.

Recommended authorized work:

- Create the approved migration project directory.
- Create initial `AGENTS.md`, `PLANS.md`, and `README.md`.
- Produce a complete read-only baseline manifest of all 432 transcript files.
- Produce a candidate session/rendition map for the 171 Markdown files.
- Record all 261 TXT and seven GPT-OSS files as excluded.
- Record the 97 direct IDs, 64 historical reconciliations, three unmatched files, and known branch cases.
- Calculate baseline bytes and SHA-256 without copying or changing transcripts.
- Define proposed manifest and database schemas.
- Create initial decision records for the owner’s unresolved choices.
- Produce an application-change specification and migration-validator specification.
- Design, but do not perform, metadata-preserving backup verification.

Phase 1 should still prohibit:

- browser or exporter use;
- conversation access;
- raw rendition copying or movement;
- active transcript placement;
- application or schema implementation;
- spreadsheet edits;
- SQLite rebuilds;
- Stager use;
- Git staging, commit, push, pull, or network operations.

## 24. Draft Phase 1 authorization prompt for later owner consideration

The following is proposed language only. It is not present authorization.

> **GRAND CHRONOLOGY CHATGPT EXPORTER ARCHIVE MIGRATION**
>
> **PHASE 1 — GOVERNANCE, BASELINE MANIFEST, AND CONTROL-SPECIFICATION AUTHORIZATION**
>
> I am John Blattner, owner of the Grand Chronology project.
>
> Authorization date: [DATE]
>
> This authorization covers Phase 1 only. It authorizes additive creation of the migration planning and evidence-control project at:
>
> `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC [YEAR]/GC CHATGPT EXPORTER ARCHIVE MIGRATION [YYYY-MM-DD]`
>
> Before acting, read completely:
>
> 1. The repository-owned Grand Chronology skill
> 2. Root `AGENTS.md`
> 3. `GC_GUIDELINES.md`
> 4. `USER_GUIDE.md`
> 5. Every applicable nested `AGENTS.md`
> 6. The July 30, 2026 Phase 0 in-chat migration report
>
> Phase 1 authorizes:
>
> 1. Creation of the approved project directory.
> 2. Creation of initial `AGENTS.md`, `PLANS.md`, and `README.md`.
> 3. Creation of `MANIFESTS`, `REPORTS`, `EVIDENCE`, `DECISIONS`, and `CHECKSUMS` subdirectories.
> 4. Read-only inventory of all current `.md` and `.txt` transcripts.
> 5. Recording paths, filenames, classifications, byte counts, SHA-256 values, timestamps, conversation IDs where directly established, and explicit missing or unresolved values.
> 6. Creation of logical-session, rendition, relationship, collision, and unresolved-source manifest specifications.
> 7. Creation of proposed application, SQLite, workbook, Git-safeguard, backup, rollback, and pilot specifications.
> 8. Creation of additive owner-decision records identifying every unresolved policy choice.
>
> Phase 1 does not authorize:
>
> 1. Moving, copying, replacing, renaming, deleting, unlocking, normalizing, or editing any transcript.
> 2. Placing any rendition under `GC TEXT FILES`.
> 3. Opening Chrome, ChatGPT, an exporter, or a conversation URL.
> 4. Installing, enabling, disabling, removing, updating, or configuring an extension.
> 5. Exporting or downloading any conversation.
> 6. Executing, copying, reviving, adapting, or imitating the archived OpenAI Export Stager.
> 7. Modifying application source, tests, schemas, methodology, documentation, spreadsheets, or the SQLite database.
> 8. Running the Runner, Verifier, NLP application, MCP Server, index builder, application builder, test suite, or recovery test.
> 9. Staging, committing, pushing, pulling, branching, tagging, merging, rebasing, stashing, resetting, restoring, or creating a pull request.
> 10. Accessing the network or any external service.
> 11. Beginning exporter operation, pilot migration, or corpus migration.
>
> Existing transcripts under `GC TEXT FILES` and existing tracked records under `GC ARCHIVE` remain immutable. Newly created Phase 1 records must use additive versioning after they become tracked historical evidence.
>
> At completion, provide a professional Phase 1 report, a complete decision register, manifest reconciliation totals, and explicit confirmation that no transcript, application, spreadsheet, SQLite database, Git state, browser, exporter, or external service was modified or operated.
>
> Stop after Phase 1. Do not infer authority for Phase 2.

## 25. Final repository and preservation confirmation

# PHASE 0 COMPLETE — READ-ONLY MIGRATION DESIGN PREPARED; IMPLEMENTATION NOT AUTHORIZED

Final verification established:

1. No file was created or changed.
2. No transcript was moved or replaced.
3. No Grand Chronology application or archived Stager was executed.
4. No browser, ChatGPT conversation, or exporter was operated.
5. No spreadsheet or SQLite write occurred.
6. No Git write or network action occurred.
7. Migration did not begin.

The repository remained on `main` at `860b1d8530d0cff99f1b1992e36c2ebd28d696a7`, clean and at `+0/-0` against the locally recorded `origin/main`. No SQLite journal, WAL, or SHM artifact was created.
