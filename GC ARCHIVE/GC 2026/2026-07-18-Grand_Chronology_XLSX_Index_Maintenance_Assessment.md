# Grand Chronology Microsoft Excel Index Maintenance Assessment

**Assessment date:** July 18, 2026  
**Archived copy created:** July 18, 2026  
**Scope:** Planning and read-only assessment of future `.xlsx` index maintenance

# 1. Executive conclusion

The safest operating model is:

1. Use a **Local Codex task** attached to the authoritative Grand Chronology checkout for actual workbook maintenance.
2. Require a **read-only preflight** that identifies candidate transcripts, verifies them, extracts metadata, identifies exact workbook rows, and reports proposed changes.
3. Require a **second, explicit authorization** before writing any workbook.
4. Initially use a detailed prompt plus the repository-owned Grand Chronology skill. If the workflow becomes frequent or batch-oriented, add a tested, repository-owned command with separate `plan` and `apply` modes.
5. Do not use a watcher, scheduler, or unattended automation for this archival workflow.

A Worktree is appropriate for developing and testing the future command against copied fixtures, but not for routine updates to the authoritative local workbooks. Cloud is unsuitable for normal operation because it checks out a repository branch or commit in a remote container and cannot be assumed to contain uncommitted local transcripts or the exact current workbook bytes.

No implementation was performed.

# 2. Current-state findings

## Established project requirements

The authoritative methodology requires active `.xlsx` indexes, immutable archived transcripts, the current GPT-5.6 model-generation tree, topic-only placeholders only in the current default ChatGPT generation, and completed records in earlier generations. See [GC_GUIDELINES.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md:27>), [AGENTS.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md:100>), and the [Grand Chronology skill](</Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/SKILL.md:90>).

The Verifier is the structural authority for determining whether a Markdown transcript satisfies the 35-prompt protocol. Its `PASS` status does not prove factual accuracy and must be supplemented by a current-timestamp check for newly created official sessions. See [Verifier README](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/README.md>) and [gc_verifier.py](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/gc_verifier.py:1415>).

The SQLite database is a reproducible catalog derived from transcripts, not the primary evidentiary source. See [GC INDEX AGENTS.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/AGENTS.md>) and [GC INDEX README](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/README.md>).

## Active environment

The active environment is a **local Codex desktop task operating directly in the primary checkout**:

- Working directory: `/Users/john-blattner/Documents/GRAND CHRONOLOGY`
- Branch: `main`
- Git directory and common directory: `.git`
- It is not a separate Git worktree.
- It has direct read/write-capable filesystem access to the authoritative local project, although this assessment used only read operations against project files.

The current worktree was already materially dirty when inspection began:

- All 44 `.xlsx` indexes are reported as modified.
- `AGENTS.md`, `GC_GUIDELINES.md`, and the repository-owned skill are modified.
- Two GPT-5.6 transcripts are untracked.

These changes were treated as user-owned and were not altered.

## Workbook inventory and structure

Read-only package inspection found:

- 44 `.xlsx` workbooks.
- All 44 passed ZIP/CRC integrity checking.
- All have one worksheet.
- Rows 1–2 are frozen in every workbook.
- No workbook has an AutoFilter.
- The workbooks are static indexes: no formulas, macros, external links, drawings, comments, conditional formatting, or data validation were detected.
- Each has a merged title row.
- Column widths and row heights are explicitly stored.
- Date cells are typed Excel dates formatted as `yyyy-mm-dd`.

Representative current workbook:

[GC COSMOLOGY.xlsx](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx>)

The house style consists of a white merged title band, a red header row, yellow Topic cells, white metadata cells, blue internal borders, green outer borders, Helvetica Neue typography, wrapping, and workbook-specific widths and heights. A Notes-bearing protocol-error schema was also confirmed:

[GC PROTOCOL ERRORS.xlsx](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.2/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx>)

Historical schema variations include:

- Four-column early GPT-4 indexes without filenames.
- Five-column Topic/Date/ISO/Title/Filename indexes.
- Six-column indexes with Notes.
- An early test index with an additional Model field.
- GPT-OSS indexes that omit AI-generated title fields under the Local Ollama exception.

These historical schemas must be preserved rather than normalized retroactively.

## Present transcript and index state

The current GPT-5.6 tree contains three official-folder Markdown files. All three passed the current Verifier with 35 user turns, 35 assistant turns, correct alternation, complete Prompt #35 metadata, and current timestamp status:

- Big Bang
- Planck Epoch
- Musical Protolanguage

The currently untracked Planck Epoch and Musical Protolanguage sessions are already represented in their corresponding workbooks and in the current SQLite catalog. Therefore, processing either one now should return an idempotent **no change required** result.

The generated SQLite catalog:

- Passed `PRAGMA integrity_check`.
- Contains 431 sessions, matching the filesystem session-file count.
- Contains all three GPT-5.6 official sessions.
- Reports no duplicate ISO timestamp groups or duplicate transcript-checksum groups.

## Important Date-field discrepancy

The Musical Protolanguage session occurred locally on July 17 but crossed midnight in UTC:

- Local Prompt #35 date: `2026-07-17`
- ISO timestamp: `2026-07-18T03:29:58Z`
- Workbook Date: `2026-07-17`
- SQLite `session_date`: `2026-07-18`

See the [transcript timestamp](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.6/GC MUSIC/2026-7-17 22-20-4-Musical_Protolanguage_Theory.md:5402>) and workbook:

[GC MUSIC.xlsx](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx>)

This demonstrates that the workbook Date must not be derived by truncating the UTC ISO value. The existing workbook practice supports using the Prompt #35 **Eastern local calendar date**.

## Placeholder audit

- GPT-4.1 through GPT-5.5 indexes contained no topic-only placeholders.
- GPT-5.6 topic indexes contain the expected topic-only placeholders.
- No rows with an empty Topic but populated metadata were detected.
- The GPT-OSS-20B Cosmology workbook currently contains 29 topic-only placeholders. Because the repository skill permits placeholders only in the current default ChatGPT generation, this should be handled as a separate, explicitly authorized cleanup question—not silently during a future GPT-5.6 session update.
- Some early GPT-4 records lack AI-generated titles. These are completed historical records with unavailable metadata, not placeholders; no title should be invented.

# 3. Recommended Codex environment

## Operational updates: Local

Use **Local**. Official Codex documentation defines Local as working directly in the current project directory, while Worktree creates an isolated checkout and Cloud runs remotely. [Codex environments](https://learn.chatgpt.com/docs/environments/modes).

Local is appropriate because:

- It has direct access to the authoritative `.xlsx` files.
- It sees untracked and unstaged transcripts and workbook changes.
- It can inspect Microsoft Excel installed on this Mac if an optional desktop smoke test is authorized.
- It avoids the reconciliation step required to move a modified workbook from another checkout to the authoritative local tree.

## Implementation development: Worktree

Use a Worktree to develop and test a future spreadsheet-update command against copied fixture workbooks. Worktrees are intended to isolate changes from the local checkout, but they contain a separate copy of repository files. [Codex Worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees).

Do not use a Worktree for routine authoritative updates unless the user specifically wants a branch-based workflow and understands that the changed workbook will not be the authoritative local copy until it is handed off or merged.

## Cloud

Cloud is not recommended. Cloud creates a container and checks out a selected branch or commit. It cannot be assumed to contain local uncommitted files or the latest local workbook state. [Codex cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environment).

# 4. Recommended implementation approach

Use a staged combination:

1. **Immediate workflow:** manually initiated Local Codex task, repository-owned skill, detailed prompt, mandatory dry-run, explicit apply authorization.
2. **Mature workflow:** repository-owned deterministic command with `plan` as its default, read-only mode and a separately authorized `apply` mode.
3. **Documentation:** extend the Grand Chronology skill to route Codex through the command and preserve the authorization checkpoints.
4. **No scheduler:** retain explicit human initiation.

The existing historical assisted Autorunner demonstrates metadata extraction and manual spreadsheet-ready output, but it should not be reactivated as the writer. Its helper falls back to session state, uses an obsolete Date/Time schema, references the former `gc_verify_v2.py`, and was designed for manual Numbers entry. See [gc_autorunner_archive.py](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC AUTORUNNER/GC AUTORUNNER IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_archive.py:230>).

The MCP server should not be extended into a spreadsheet writer; its local instructions expressly prohibit workbook updates. See [GC MCP SERVER AGENTS.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/AGENTS.md:58>).

## Approach comparison

| Approach | Reliability | Transparency | Ease | Formatting fidelity | Validation | Recovery | Maintenance | Archival risk | Excel dependency | Suitability |
|---|---|---|---|---|---|---|---|---|---|---|
| Detailed Codex prompt | Moderate–high with checklist | High | Excellent | High for placeholder fills; variable for appended rows | High if explicitly required | Moderate | Low | Moderate | None; Excel optional | Best for one or a few sessions |
| Repository command | High after qualification | Very high through manifests and dry-run | Excellent after setup | Highest if style-preservation tests pass | Highest | High | Medium | Low | Prefer none; optional Excel smoke test | Best for batches and repeated use |
| Documented skill workflow | High as a policy layer | High | Excellent | Depends on underlying writer | High if it mandates checks | Moderate–high | Low–medium | Low | None | Appropriate for both, especially paired with command |
| Scheduled/watched automation | Potentially high technically | Lower | Easy after setup | Depends on writer | Can be high, but unattended exceptions are dangerous | Moderate | High | Highest | None required | Not appropriate for this archive |

# 5. Detailed proposed workflow

## A. Read-only discovery and planning

1. Accept explicit transcript paths from the user. If none are supplied, discover only:

   - Git-untracked Markdown additions.
   - Git-added Markdown files.
   - Official-folder files whose filenames are not represented in the adjacent workbook.

2. Never use modification time, creation time, or “newest file” as the sole discovery method.
3. Reject modified, renamed, moved, or deleted existing transcripts as preservation violations.
4. Resolve each candidate to its canonical path and reject symlink escapes.
5. Classify the folder before evaluating content.
6. Run the current Verifier headlessly with bytecode/cache output disabled.
7. Require `PASS`, 35/35 turns, correct alternation, complete metadata, and `timestamp_convention_status = current`.
8. Compute transcript SHA-256.
9. Locate the exact adjacent workbook and validate its title row, model generation, topic folder, schema, frozen panes, widths, heights, merge, and absence of filters.
10. Compare transcript metadata against the workbook and read-only SQLite catalog.
11. Produce a proposed-change manifest containing:

   - Transcript path and SHA-256.
   - Workbook path and current SHA-256.
   - Sheet name.
   - Row decision: no-op, fill placeholder, append, or stop.
   - Exact before/after values by cell.
   - Formatting operations, if any.
   - Backup destination.
   - Discrepancies and warnings.

12. Stop and wait for authorization.

## B. Authorized application

1. Recalculate transcript and workbook hashes. Stop if either differs from the approved manifest.
2. Create a byte-for-byte workbook backup outside `GC TEXT FILES`.
3. Copy the workbook to a staging directory outside the transcript tree.
4. Modify only the staged copy.
5. If filling a placeholder, write values only; do not replace or clear formatting.
6. If appending, extend the workbook’s own row style and boundary borders rather than applying a generic style.
7. Validate the staged workbook completely.
8. Replace only the authorized workbook using a same-filesystem atomic replacement procedure.
9. Reopen and revalidate the resulting authoritative workbook.
10. Confirm all transcript hashes remain unchanged.
11. Confirm Git status contains only the anticipated workbook change in addition to pre-existing user-owned changes.

## C. Report

Report:

- Every processed transcript.
- Verifier result and current timestamp status.
- Workbook and sheet.
- Row number and action.
- Exact cells changed.
- Before and after values.
- Workbook before/after SHA-256.
- Backup path and retention status.
- Duplicate checks.
- Formatting and compatibility validation results.
- SQLite status and whether it was intentionally left unchanged.
- Any stopped or deferred records.

# 6. Metadata extraction and field-mapping rules

| Workbook field | Authoritative source | Cross-checks | Rule |
|---|---|---|---|
| Topic | Prompt #35 bracketed custom title | Verifier topics from Prompt #1 and Prompts #2–34; workbook placeholder | Do not derive it from the filename slug or invent it |
| Date | Prompt #35 Eastern local calendar date | RFC 2822 local date; filename calendar prefix | Store as a typed Excel date with `yyyy-mm-dd`; do not truncate the UTC ISO value |
| ISO 8601 Timestamp | Prompt #35 labeled ISO field | Unix timestamp, RFC 2822, Verifier consistency diagnostics | Require UTC `Z` and second-level precision for new official sessions |
| AI-Generated Title | Quoted Prompt #35 `AI-GENERATED TITLE` | Verifier quoting and placeholder checks | Preserve capitalization and punctuation exactly |
| Filename | Actual filesystem basename | Filename convention and workbook duplicate scan | Never reconstruct the filename from metadata |
| Notes | Explicit user-supplied note, existing preserved note, or deterministic Verifier classification where appropriate | Folder classification | Leave blank when no evidence-based note exists |
| Model generation | Path component under `GC TEXT FILES` | Workbook title and assistant/model metadata | Path is operationally authoritative |
| Workbook | Exactly one applicable `.xlsx` in the authorized topic folder | Workbook title row and generation | Stop if absent or ambiguous |

The SQLite catalog is a cross-check, not the authority for workbook fields. Its conservative legacy fallbacks are appropriate for archival search but should not be used to fill missing metadata in a new official session.

# 7. Placeholder-handling rules

1. A placeholder exists only when:

   - The workbook belongs to the current default ChatGPT generation.
   - Topic is nonempty.
   - Every ordinary session field is empty.
   - Notes is empty unless project policy expressly allows placeholder notes.

2. Match a placeholder using Unicode normalization, trimmed whitespace, and case-insensitive equality against Prompt #35’s bracketed Topic.
3. Do not use fuzzy matching, article removal, filename-slug similarity, or semantic inference automatically.
4. If exactly one placeholder matches, preserve Topic and write only the missing session fields.
5. If no placeholder matches:

   - Append only when the workbook and destination are unambiguous.
   - Report where the row will be placed.
   - Stop if row ordering policy is unclear.

6. If multiple placeholders match, stop.
7. If the apparent placeholder already contains partial metadata, stop.
8. In previous ChatGPT generations, append only a complete record; do not introduce a placeholder.
9. Never reuse a row whose Topic is blank.
10. If an identical completed record already exists, report an idempotent no-op.
11. A repeated Topic alone is not necessarily a duplicate. Different sessions may legitimately examine the same topic; filename, ISO timestamp, checksum, and folder classification determine identity.

# 8. Workbook-formatting preservation strategy

## Placeholder fill

This is the lowest-risk operation:

- Write only Date, ISO timestamp, AI-generated title, Filename, and an authorized Notes value.
- Leave Topic, fonts, fills, borders, widths, heights, merge state, freeze state, and wrapping untouched.
- Preserve Date as a typed date and the existing `yyyy-mm-dd` format.

## Appended row

Before appending, snapshot:

- Sheet name and used range.
- Row 1 merge.
- Frozen pane definition.
- Column widths.
- Last two data-row heights.
- Computed styles for first, interior, and final rows.
- Green outer and blue internal border positions.
- Number formats and wrapping.
- Notes-column styling.
- Any workbook feature not present in the current simple baseline.

The appended row should inherit the workbook’s own row style. The formerly final row must become an interior row with a blue bottom border; the new final row must receive the green bottom boundary. No column widths, global autofit, filters, or sheet-wide formatting should be applied.

A no-op import/export test with the bundled spreadsheet runtime preserved the inspected values and computed styles for the representative current workbook, but this is only preliminary qualification—not proof for every future workbook. A future writer should include fixture-based round-trip regression tests.

# 9. Validation and quality-assurance plan

## Before saving

- Transcript exists at the approved immutable path.
- Transcript SHA-256 matches the approved plan.
- Verifier `PASS`.
- 35/35 turns and correct alternation.
- Prompt #35 complete.
- Timestamp current and internally consistent.
- Filename convention valid.
- Folder classification is official.
- Workbook path is unambiguous.
- Workbook pre-hash matches the approved plan.
- Sheet and schema are recognized.
- No filename, ISO, checksum, or conflicting session duplicate.
- Placeholder/appended-row decision is deterministic.
- No unsupported workbook feature would be lost.

## After staged save

- ZIP/CRC integrity passes.
- Workbook reimports successfully.
- Sheet name/order is unchanged.
- Row 1 merge is unchanged.
- Rows 1–2 remain frozen.
- No filter exists.
- Column widths and unaffected row heights are unchanged.
- Unaffected cells retain values and styles.
- Date displays as `YYYY-MM-DD`.
- ISO and filename remain text.
- Notes schema is unchanged.
- No formulas or formula errors were introduced.
- Targeted range renders legibly.
- Package feature inventory has not regressed.

## Excel for the web

The present workbooks are simple standard OOXML packages and therefore have a favorable compatibility profile. However, structural validation is not identical to a live Excel-for-the-web test.

A true compatibility test requires explicit authorization to upload a staged copy to OneDrive, open it in Excel for the web, inspect it, download it, compare it, and remove the test copy. This should be:

- Required when qualifying the writer or after changing its formatting logic.
- Optional for every ordinary value-only placeholder fill.
- Performed on a staged copy, never the authoritative workbook.

Microsoft Excel desktop is installed locally and can serve as an additional smoke-test surface, but the core workflow should not depend on it.

# 10. Backup and recovery strategy

1. Do not rely solely on Git. Git restores the committed version, not necessarily the current dirty workbook.
2. Before an authorized update, create a byte-for-byte copy of the current workbook in a user-approved backup directory outside `GC TEXT FILES`.
3. Record and verify that the backup hash equals the pre-edit workbook hash.
4. Retain the backup until post-save validation and user review are complete.
5. Use a staged output and atomic replacement; do not edit the authoritative workbook in place.
6. Recovery should replace the workbook from the verified backup only after explicit restoration authorization.
7. If the workbook was clean before editing, Git provides an additional recovery source. If it was already dirty, the external byte-for-byte backup is mandatory.
8. Do not use the full repository recovery test for routine workbook updates. That network operation is governed separately by [GIT_RECOVERY.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GIT_RECOVERY.md>).

# 11. Error and ambiguity handling

Stop without modifying a workbook when:

- Metadata is missing or contains placeholders.
- Prompt #35 is malformed.
- A new official session uses a noncurrent timestamp convention.
- The Verifier fails.
- The transcript is in a draft, extra-chat, supplementary, protocol-error, or ambiguous folder.
- Workbook selection is ambiguous.
- Topic matching requires fuzzy inference.
- Filename or ISO timestamp conflicts with another record.
- The same checksum appears under another filename.
- A placeholder is duplicated or partially filled.
- Workbook schema or formatting differs from the recognized baseline.
- The workbook hash changed after the dry-run.
- The SQLite index disagrees after a confirmed fresh rebuild.
- A required Notes value cannot be determined without speculation.

Resolution hierarchy:

1. Preserve the transcript unchanged.
2. Report the discrepancy.
3. Treat the transcript and actual filesystem path as primary evidence.
4. Treat the workbook as an index requiring correction, not as grounds to alter the transcript.
5. Treat SQLite as a reproducible secondary catalog; correct its parser or rebuild process rather than rewriting the transcript.
6. Use additive errata or a replacement session when the archival record itself is defective.

# 12. Proposed authorization checkpoints

## Checkpoint 1: read-only preflight

No special write authorization. The user supplies or approves the candidate transcript paths.

## Checkpoint 2: workbook application

Recommended exact authorization:

> I authorize you to apply the approved workbook-update plan for the listed transcript paths and only the listed `.xlsx` workbook paths. You may create a staged workbook and a byte-for-byte backup in the approved external backup directory, replace only those listed workbooks after all validation passes, and perform the specified post-save checks. Do not modify any transcript, any other workbook, the SQLite database, source code, documentation, configuration, or Git state. Stop if any file hash, metadata value, target row, or workbook feature differs from the approved plan.

SQLite rebuilding should require a separate sentence:

> I also authorize rebuilding and validating the generated `gc_text_files.sqlite` catalog.

Uploading a staged workbook to OneDrive for Excel-for-the-web testing should likewise require separate authorization.

# 13. Components likely to require later changes

If the reusable command is implemented, likely additions or changes are:

- A new component such as `GC APPS/GC XLSX INDEX/`.
- A dry-run/apply orchestrator and a workbook writer using the Codex-supported spreadsheet runtime.
- Fixture workbooks outside the immutable transcript tree.
- Tests for metadata mapping, placeholder selection, duplication, Date/UTC boundaries, formatting preservation, and idempotency.
- Component `README.md`, `USER_GUIDE.md`, `AGENTS.md`, and `CHANGELOG.md`.
- Root Makefile targets such as `xlsx-index-plan`, `xlsx-index-check`, and possibly `xlsx-index-apply`.
- [USER_GUIDE.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/USER_GUIDE.md>) and [README.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/README.md>) for the operational workflow.
- [GC_GUIDELINES.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md>) only if the Date source, backup contract, or methodology is formally clarified.
- The [Grand Chronology skill](</Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/SKILL.md>) to route spreadsheet tasks through the plan/apply checkpoints.
- Possibly a stable headless Verifier interface if the current `analyze_file` function is not considered a supported application API.

The Runner, NLP application, and MCP server should not absorb workbook-writing responsibility.

# 14. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Overwriting user-owned workbook changes | Preflight hashes, narrow target list, external backup, staged replacement |
| Altering an archived transcript | Read-only transcript access, before/after SHA-256 manifest |
| UTC/local Date error | Define Date as Prompt #35 Eastern local date; cross-check RFC and filename |
| Wrong placeholder | Exact normalized match only; stop on multiple or fuzzy candidates |
| Wrong workbook | Same-folder selection plus title/generation validation |
| Serialization damages formatting | Value-only writes where possible; feature snapshots, no-op round-trip fixtures, post-save render |
| Duplicate record | Check filename, ISO, checksum, topic, and full identity tuple |
| Stale SQLite data | Treat as advisory unless freshly rebuilt; never override transcript evidence |
| Scheduled job acts on incomplete files | No watcher or scheduler; explicit user initiation |
| Excel-for-the-web incompatibility | Qualify writer with staged upload/open/download comparison |
| Scope creep into historical cleanup | Separate remediation tasks for legacy gaps and GPT-OSS placeholders |

# 15. Acceptance criteria and definition of done

A future update is complete only when:

1. Every processed transcript passes current structural and timestamp requirements.
2. No transcript byte changes.
3. Only explicitly authorized workbook files change.
4. Every workbook pre-hash matches the approved plan.
5. Every field equals its authoritative source.
6. Date is a typed value displayed as `YYYY-MM-DD`.
7. The correct placeholder is filled or the approved row is appended.
8. No invalid placeholder or blank-Topic row is introduced.
9. Filename, ISO, and checksum duplicate checks pass.
10. Rows 1–2 remain frozen and no filter is added.
11. Title merge, sheet name, widths, heights, fonts, fills, borders, wrapping, and Notes schema are preserved.
12. Workbook ZIP integrity and reimport succeed.
13. Visual rendering is legible.
14. Excel compatibility testing is completed to the authorized level.
15. Backup validity and location are reported.
16. Git status shows no unexpected new change.
17. The final report identifies exact workbook, sheet, row, cells, before/after values, and hashes.
18. Any SQLite rebuild is separately authorized and validated.

# 16. Remaining planning decisions requiring input

1. Formally confirm that workbook Date means the Prompt #35 **Eastern local calendar date**, not the UTC ISO date. This assessment recommends the Eastern local date.
2. Select the durable external backup directory and retention period.
3. Decide whether new, unplanned Topics should be appended at the end or inserted according to a topic-specific chronological plan.
4. Decide whether a live Excel-for-the-web smoke test is required for every update or only writer qualification and significant formatting changes.
5. Decide when recurring volume justifies the repository-owned command. A practical threshold would be repeated batches or several updates per month.
6. Decide whether SQLite rebuilding belongs in the same user workflow but under a distinct authorization.
7. Decide how to address the 29 GPT-OSS-20B Cosmology placeholders in a separate cleanup task.
8. Choose the future command’s dependency model: Codex’s bundled spreadsheet runtime, a separately packaged runtime, or Microsoft Excel desktop automation. The bundled runtime is recommended for Codex operation, subject to qualification tests.

# 17. Reusable future prompt

> Use the repository-owned Grand Chronology skill to conduct a read-only preflight for these newly added official Markdown sessions: `[absolute paths]`. Verify each with the current Verifier, require current Prompt #35 timestamps, identify the exact adjacent `.xlsx` workbook, extract Topic from the bracketed Prompt #35 title, Date from the Eastern local timestamp, ISO 8601 from the labeled UTC field, AI-generated title from Prompt #35, and Filename from the filesystem. Compare the transcript, workbook, and read-only SQLite catalog; detect duplicates; determine whether to fill a unique placeholder, append a row, report an idempotent no-op, or stop. Report exact proposed cell changes, workbook hashes, formatting implications, and a backup destination. Do not modify any file or Git state. Wait for my explicit authorization before applying changes.

This assessment is complete. No project file, workbook, transcript, database, configuration, or Git state was modified; all temporary inspection files were removed.
