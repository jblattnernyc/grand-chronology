# GPT-6 Export Maintenance Issues: Assessment Report

**Project:** Grand Chronology  
**Owner and decision authority:** John Blattner  
**Prepared by:** Codex  
**Report date:** October 18, 2026 (America/New_York)  
**Workspace:** GC GPT-6 EXPORT MAINTENANCE ISSUES - 2026-10-18  
**Status:** ASSESSMENT DOCUMENTED — INDEX REBUILD AND PUSH BLOCKED — IMPLEMENTATION NOT AUTHORIZED BY THIS REPORT REQUEST

## 1. Executive findings

The attempted push of four approved local commits was blocked by the existing pre-push hook when the SQLite index rebuild rejected the first newly placed GPT-6 draft. The immediate cause is a confirmed mismatch between the index parser's supported message-timestamp format and the exporter-generated model suffix in all fourteen new drafts.

All fourteen drafts contain six response timestamps ending in ` · gpt-6-thinking`. The parser accepts the bare timestamp portion but rejects the complete line. A read-only, in-memory record-parsing investigation processed 485 eligible transcript files: 471 succeeded and exactly these fourteen failed. Eighty-four model-suffixed response timestamp lines exhibit the identified incompatibility.

A separate rebuild-design issue compounds the failure. The builder removes an existing database before parsing all sources. Parsing failed before replacement creation. The generated database and its usual sidecars are now absent. The prior catalog's exact contents and hash were not independently established before the failed operation.

The fourteen transcripts and their workbook remain byte-identical to their accepted baselines. This failure does not establish exporter damage or an error in the final archival timestamps. The immediate remedy belongs in explicitly authorized index maintenance, not in alteration of preserved transcripts.

## 2. Scope and authority

John authorized read-only investigation of the failed rebuild, followed by creation of this professional report in the newly designated workspace. This report records the investigation and recommendations. It does not authorize implementation, application deployment, an index rebuild, changes to transcripts or workbooks, changes to existing historical records, additional commits, or a resumed push.

The workspace existed and was empty when inspected. This report is the sole file created by the reporting task. No PLANS.md or other supporting document was created. The workspace is a separate active undertaking; the closed first-drafts workspace and earlier exporter-assessment workspace remain immutable historical evidence.

This report distinguishes confirmed observations, implementation-derived explanations, and recommendations. Earlier approvals and operational results are taken from the project conversation and preserved project records; they do not expand the present report-only authority.

## 3. Relevant sequence and Git state

John approved preservation and Git recording of the exporter assessment, fourteen accepted drafts and workbook, and two intentional template relocations. A formatting check initially rejected trailing whitespace in preserved Markdown. John expressly accepted a limited exception for existing trailing whitespace while retaining the other safeguards.

A subsequent credential scan flagged a descriptive NIST URL-path fragment in the AI Documentary Films transcript. Read-only investigation established a false positive: the scanner began matching at the final letters of the word “risk.” John authorized a single exact-digest allowlist addition and focused tests. That maintenance was completed without changing the matching rule or preserved transcript bytes. Seven focused tests passed. The credential scan subsequently passed during the push attempt.

Four commits now exist locally:

| Order | Commit | Scope |
|---|---|---|
| 1 | `4c67fcee1e4c42fd6048bc785a54ea0483102cbb` | Two exporter-policy root-document updates and nineteen archived exporter-assessment files |
| 2 | `99f6617ac707fda2057c050ef3f64272355eab71` | Exact NIST false-positive exception and focused credential-guard tests |
| 3 | `44c93d5a6ce2f82b6b1794611c1ddcc1d9c5c171` | Fourteen accepted drafts, validated workbook, and three archived first-drafts records |
| 4 | `763d5fa5b568a07ab50eab64dce0ce228451e754` | Owner-confirmed relocation of two unused RTF templates from GPT-5.6 to GPT-6 |

Their exact paths and committed contents were verified after the interrupted operation resumed. The working tree was clean before this report was created. This newly created active-workspace report is expected to be untracked and must not be staged at its development path.

The failed push did not update remote main. A subsequent remote-reference check returned `601e90a23eb778c9c18731404ae5f5d00dd98350`. No new network check was performed during report preparation; the local repository still reports four commits ahead of its cached origin/main. The four local commits are not yet protected by the remote.

## 4. Pre-push validation results

The hook completed preservation and credential checks, followed by the project's source and application checks. The reported test groups included 76 index-package tests, 36 Runner tests with three skips, 33 Verifier tests, 15 NLP tests, and 51 MCP tests. Their respective commands reported success. These results describe the checks that ran, not exhaustive application compatibility.

The hook then invoked `make index-rebuild-check`. The builder failed with:

> Build failed: line 13: Mark Zhao message heading is not followed by a recognized timestamp

The hook rejected the push. No safeguard was disabled or bypassed. The failure demonstrates that passing the existing test suite did not establish support for the actual model-suffixed response timestamps in this cohort.

## 5. Confirmed parser incompatibility

### 5.1 First affected file

The first failure in the builder's sorted traversal is:

`GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/20261016-1137-ChatGPT-New Jersey Rock Music Definition.md`

Its first response is represented as:

```text
## Response:
10/9/2026, 12:57:40 PM · gpt-6-thinking
```

The index builder's `MARK_MESSAGE_TIMESTAMP_RE` accepts a month/day/year date, a comma, a 12-hour clock time with optional seconds, and AM or PM, followed only by optional whitespace. `_strip_mark_timestamp` applies a full-line match to the first nonblank line after a recognized message heading. The appended separator and model identifier therefore cause rejection.

This is a message-header compatibility issue. The message timestamp and its exporter model label are distinct from the final Prompt #35 archival timestamp and the owner-approved workbook date. The model label remains supplementary metadata and should not silently override the generating-model information recorded in the final prompt.

### 5.2 Diagnostic location

In the first affected file, line 13 is blank, line 14 is the response heading, and line 15 is the timestamp. The heading expression can consume preceding whitespace, so the reported match-start line is 13. The diagnostic does not currently include the filename. Both behaviors make the error less precise than the underlying evidence permits.

### 5.3 Cohort coverage

The investigation invoked the existing `build_record` function in memory for all eligible files returned by the builder's enumeration routine. It did not call `build_database`, connect to SQLite, or write parser output. All 485 inspected source hashes were unchanged afterward, and Git status was unchanged.

The following fourteen files failed. Each contains six rejected model-suffixed response timestamp lines. Separately examining the bare timestamp portion showed that all 84 portions satisfy the original expression. No transcript was edited for that comparison.

| Draft | Exact preserved filename | First rejected response timestamp |
|---|---|---|
| 1 | `20261016-1137-ChatGPT-New Jersey Rock Music Definition.md` | `10/9/2026, 12:57:40 PM · gpt-6-thinking` |
| 2 | `20261016-1139-ChatGPT-Rock And Roll Overview.md` | `10/10/2026, 12:24:14 PM · gpt-6-thinking` |
| 3 | `20261016-1147-ChatGPT-AI Documentary Films.md` | `10/10/2026, 11:26:30 PM · gpt-6-thinking` |
| 4 | `20261016-1148-ChatGPT-AI Documentaries Explained.md` | `10/10/2026, 11:46:27 PM · gpt-6-thinking` |
| 5 | `20261016-1149-ChatGPT-VHS and AI Explained.md` | `10/11/2026, 12:06:27 PM · gpt-6-thinking` |
| 6 | `20261016-1151-ChatGPT-AI Educational VHS Tapes.md` | `10/11/2026, 12:25:09 PM · gpt-6-thinking` |
| 7 | `20261016-1155-ChatGPT-Educational AI Videos.md` | `10/11/2026, 2:11:55 PM · gpt-6-thinking` |
| 8 | `20261016-1157-ChatGPT-Educational AI Videos.md` | `10/11/2026, 3:41:29 PM · gpt-6-thinking` |
| 9 | `20261016-1158-ChatGPT-Mass Market AI Books.md` | `10/11/2026, 7:58:55 PM · gpt-6-thinking` |
| 10 | `20261016-1159-ChatGPT-AI Mass Market Paperbacks.md` | `10/11/2026, 8:21:49 PM · gpt-6-thinking` |
| 11 | `20261016-1201-ChatGPT-AI textbooks explained.md` | `10/11/2026, 9:00:33 PM · gpt-6-thinking` |
| 12 | `20261016-1202-ChatGPT-AI Textbooks Explained.md` | `10/12/2026, 1:42:11 AM · gpt-6-thinking` |
| 13 | `20261016-1203-ChatGPT-AI Bibliography Definition.md` | `10/12/2026, 11:35:12 PM · gpt-6-thinking` |
| 14 | `20261016-1204-ChatGPT-Books about AI.md` | `10/15/2026, 12:20:16 AM · gpt-6-thinking` |


The fourteen files are exactly the accepted first-draft cohort; the other 471 eligible files passed the record-parsing call. This establishes the immediate failure distribution. It does not prove that a later corrected rebuild will pass every subsequent extraction, schema, database, or quality check.

## 6. Generated database state and rebuild behavior

The expected catalog is:

`GC TEXT FILES/GC INDEX/gc_text_files.sqlite`

Read-only filesystem inspection found no database at that path and no associated `-wal`, `-shm`, or `-journal` file. Report preparation reconfirmed that absence. No SQLite connection was opened to inspect or create a missing database.

The current `build_database` sequence resolves paths and checks source availability, creates the database parent if needed, unlinks an existing database, unlinks WAL and shared-memory sidecars if present, and only then builds the complete in-memory record list. SQLite connection, schema creation, insertion, and commit occur afterward.

The observed parser exception occurs while building the record list. The implementation therefore explains why no replacement database was created and why an existing catalog would have been removed before the failure. The investigation does not independently establish the former database's exact contents, hash, or prior existence; it establishes the present absence and the destructive ordering in the rebuild implementation.

This is a failure-safety concern for a reproducible catalog, not evidence of transcript loss. The authoritative transcripts remain available and unchanged. Database-dependent functions cannot assume a catalog is presently available. This report does not claim that every Grand Chronology application or function requires that database.

## 7. Related parser exposure

Static inspection found comparable bare-timestamp restrictions in:

- `GC APPS/GC NLP/gc_nlp.py`
- `GC APPS/GC MCP SERVER/src/gc_mcp_server/transcript_parser.py`

These observations identify related compatibility exposure, not completed runtime failure demonstrations for those applications. Neither application was executed as part of the read-only investigation. Broader application behavior, installed-package behavior, and additional parser paths were not exhaustively assessed.

The immediate push blocker is the index builder. NLP source development remains paused by owner direction; this finding does not authorize resuming it. Any coordinated NLP or MCP implementation requires an explicitly defined scope and the applicable component instructions.

## 8. Recommended maintenance scope

Subject to separate owner authorization, a bounded index-maintenance task should address the following:

1. **Supported timestamp envelope.** Recognize the observed optional exporter model-label suffix while retaining historical bare-timestamp support. Define the accepted separator and label syntax precisely; reject malformed or unrelated trailing text. Do not remove content from preserved files.
2. **Metadata meaning.** Treat the exporter model label as supplementary. Preserve the final-prompt metadata as the applicable source record; do not introduce unsupported model authentication or silent substitution.
3. **Failure-safe rebuilding.** Prepare and validate a replacement catalog before replacing an existing valid catalog. Define temporary-file handling, replacement behavior, and failure cleanup so an unsuccessful attempt cannot destroy the prior usable database.
4. **Actionable diagnostics.** Include the source filename and accurate heading/timestamp location in parsing failures.
5. **Focused regression coverage.** Test the observed suffix, historical timestamp forms, malformed input, the existing role/branch rules, and preservation of a pre-existing catalog after an unsuccessful rebuild.
6. **Version and documentation.** Follow the index package's change-control rules for extraction-rule versioning, documentation, and changelog updates. Decide whether a schema change is actually necessary; do not assume one merely because parsing changes.
7. **Authorized production validation.** After synthetic tests pass, rebuild and validate the real catalog through the documented workflow. Verify source-file hashes and index path/checksum agreement, and assess any new discrepancies before retrying the push.

These are proposed outcomes, not implemented design decisions. An implementation proposal should settle material choices within the authorized scope before coding. Do not bypass the pre-push hook, relax unrelated safeguards, or treat these recommendations as authority to revise archived reports.

## 9. Preservation and review limitations

- All fourteen draft hashes still match the accepted plan's baselines. The workbook still matches its validated SHA-256, `a4536745f69683d0b94ffca2f9a1392d3dd33b90465e693cf41220425172539c`.
- The closed first-drafts and exporter-assessment records remain historical evidence. This new report supplements them without retroactive alteration.
- The read-only parsing investigation establishes parser behavior, not historical or scientific accuracy of transcript content.
- No repaired parser has been implemented or subjected to a complete collection rebuild. Additional issues after the immediate timestamp failure remain possible.
- The prior catalog's exact state was not captured before the failed rebuild. Recovery of the catalog through a future rebuild is recommended, not claimed complete.
- Related NLP and MCP findings are based on source inspection only. Their full operational behavior remains outside the completed investigation.
- Report preparation did not independently verify current remote state; the last successful remote-reference observation is stated in Section 3.

## 10. Reporting-task verification and next decision

Before exclusive creation, the report filename was checked for exact and case-only collisions. Read-only checks reconfirmed the fourteen transcript baselines, validated workbook hash, absence of the generated index and its listed sidecars, and the four local commit identities. Scoped before-and-after hashes cover the preserved draft cohort, workbook, first-drafts project records, relevant index source files, and root Markdown documents.

The report is the only project file created or changed by this reporting task. No implementation, staging, commit, push, exporter operation, workbook operation, database rebuild, transcript movement, or archival accession was performed.

The next decision is whether John authorizes a bounded index-parser and failure-safe rebuild maintenance task, with tests and required documentation, and whether any related NLP/MCP work should remain separate. Following successful authorized maintenance and validation, the pending commits can be pushed through the existing safeguards. The four existing commits do not require rewriting solely because this compatibility issue was discovered.

## 11. References

- [Index builder](../GC%20TEXT%20FILES/GC%20INDEX/build_gc_text_index.py): timestamp rule, `_strip_mark_timestamp`, `build_record`, `iter_session_files`, and `build_database`.
- [Index operating instructions](../GC%20TEXT%20FILES/GC%20INDEX/AGENTS.md) and [index Makefile](../GC%20TEXT%20FILES/GC%20INDEX/Makefile).
- [Pre-push hook](../.githooks/pre-push).
- [Accepted first-drafts plan](../GC%20ARCHIVE/GC%202026/GC%20GPT-6%20FIRST%20DRAFTS%20-%202026-10-16/PLANS.md).
- [Official first-drafts closeout report](../GC%20ARCHIVE/GC%202026/GC%20GPT-6%20FIRST%20DRAFTS%20-%202026-10-16/GPT-6%20First%20Drafts%20Official%20Closeout%20Report%20-%202026-10-17.md).
- [October 13 exporter-settings owner decision](../GC%20ARCHIVE/GC%202026/GC%20CHATGPT%20EXPORTER%20ISSUES%20-%202026-10-10/ChatGPT%20Exporter%20Preferred%20Settings%20Owner%20Decision%20-%202026-10-13.md).
- The owner's authorizations, failed pre-push output, read-only investigation results, and explanatory exchanges in this Codex conversation.

**Disposition:** Findings documented for owner review. Maintenance implementation, successful catalog reconstruction, and remote publication remain incomplete. This report neither closes nor archives the new maintenance undertaking.
