# Grand Chronology Text Files SQLite Index

## Purpose

This directory contains the official local SQLite catalog for archived Grand Chronology session text files stored under `GC TEXT FILES`.

The index is designed to make the session-file archive searchable, auditable, and easier to study across folders. It records file location, source format, extracted session metadata, nullable Conversation ID, timestamp fields, timestamp convention classifications, checksums, word and line counts, turn counts, and full-text searchable transcript content.

## Source Transcript Immutability

Archived `.md` and legacy `.txt` transcript files under `GC TEXT FILES` are immutable preservation records. The index package may read, parse, checksum, catalog, and search those files, but it must not modify, overwrite, rename, move, or delete them.

`gc_text_files.sqlite`, SQLite sidecar files, Python caches, and other files inside `GC TEXT FILES/GC INDEX` are generated or package-local artifacts. They may be rebuilt or cleaned according to this package's documented workflow. The reproducible SQLite catalog is excluded from Git and must be generated locally after a clean clone. That workflow does not authorize changes to archived source transcript files elsewhere under `GC TEXT FILES`.

`gc_text_files.sqlite` is the sole authoritative generated catalog filename. The index package does not use a `gc_text_index.db` alias or placeholder.

## Directory Contents

| File | Purpose |
|---|---|
| `.gitignore` | Directory-specific rules excluding the reproducible database, transient SQLite sidecars, Python caches, backups, and local scratch exports. |
| `AGENTS.md` | Operating standards for agents and contributors working in the index package. |
| `Makefile` | Local maintenance commands for rebuilding, validating, querying, and cleaning the index package. |
| `gc_text_files.sqlite` | Generated SQLite database containing the indexed session-file corpus. |
| `gc_schema.sql` | SQL schema used to create the database. |
| `gc_queries.sql` | Saved companion queries for inventory, audit, search, and export-style review. |
| `build_gc_text_index.py` | Rebuild script that scans `GC TEXT FILES` and recreates the database. |
| `test_build_gc_text_index.py` | Focused regression tests for parser and metadata extraction behavior. |
| `check_git_repository.py` | Enforces the canonical repository boundary, excludes active root-level GC project workspaces from tracking, validates archive-accession scope, and preserves append-only transcripts and `GC ARCHIVE`, with the narrow exact owner-authorized Draft Runner relocation safeguard. |
| `validate_gpt56_transition.py` | Fail-closed validator for the single later-authorized, central-manifest-bound four-record GPT-5.6 transition. It is not an operational manifest or migration tool. |
| `check_committed_credentials.py` | Scans committed or staged content for high-confidence credential patterns with exact reviewed false-positive digests. |
| `test_git_repository.py` | Focused regression tests for Git scope and preservation safeguards. |
| `test_validate_gpt56_transition.py` | Synthetic passing and refusal tests for the closed exceptional validator. |
| `test_committed_credentials.py` | Focused regression tests for credential detection and allowlist precision. |
| `run_git_recovery_test.py` | Runs the explicit temporary recovery-clone validation for the public repository. |
| `test_git_recovery.py` | Network-independent regression tests for recovery safety and validation logic. |
| `USER_GUIDE.md` | Practical guide for rebuilding, validating, searching, and maintaining the index. |
| `CHANGELOG.md` | Chronological record of notable index, parser, database, query, and documentation changes. |

## Database Structure

The database contains three principal objects:

| Object | Type | Description |
|---|---|---|
| `index_metadata` | Table | Records build metadata such as indexed file count, schema version, build time, and text root. |
| `sessions` | Table | Main catalog table, with one row per indexed `.md` or `.txt` session file. |
| `sessions_fts` | FTS5 virtual table | Full-text search index over topic, title, filename, and transcript body text. |

The central table is `sessions`. Important columns include:

| Column | Description |
|---|---|
| `generation_folder` | Top-level generation folder, such as `GC GPT-5.5` or `GC GPT-5.2`. |
| `topic_folder` | Topic or collection folder containing the session file. |
| `archive_status` | Path-derived classification such as `topic_folder`, `draft`, `extra_chat`, `protocol_error`, or `test`; not an independent protocol verdict or owner disposition. |
| `topic` | Extracted bracketed topic value when present, with legacy fallbacks from `TITLE OF CONVERSATION`, compact timestamp metadata, or the first canonical user prompt. |
| `conversation_title` | First Markdown H1 title, legacy `TITLE OF CONVERSATION`, or another extractable title field when present. |
| `ai_generated_title` | Extracted `AI-GENERATED TITLE`, legacy `AUTO-GENERATED CONVERSATION TITLE`, or inline legacy title value when present. |
| `conversation_id` | Nullable canonical ChatGPT conversation UUID. The Prompt #35 field is authoritative when present; a directly parsed Mark Zhao header UUID is used only when the Prompt #35 field is absent. |
| `assistant`, `developer`, `user_name` | Extracted metadata fields, including legacy `AI:` and selected compact legacy metadata forms when present. |
| `file_extension` | Source file extension, such as `md` or `txt`. |
| `source_format` | Source format classification, such as `markdown` or `text`. |
| `relative_path` | Path to the session file relative to `GC TEXT FILES`. |
| `timestamp_iso8601` | Extracted ISO 8601 timestamp when present. |
| `timestamp_timezone_abbrev` | Extracted local time-zone abbreviation from the terminal timestamp line, when present. |
| `timestamp_utc_offset` | Extracted UTC offset from the human-readable local timestamp field, when present. |
| `timestamp_iso_precision` | ISO timestamp precision classification, such as `seconds` or `fractional_seconds`. |
| `timestamp_closing_request_present` | Integer flag indicating whether the closing summary request appears in the timestamp line. |
| `timestamp_convention` | Broad timestamp convention classification: `current`, `legacy_or_partial`, or `missing`. |
| `timestamp_convention_status` | Detailed index timestamp classification using vocabulary shared with the Verifier, such as `current`, `transitional_pre_unix_timestamp`, or `legacy_mixed_offset_iso8601`; the checks are not identical. |
| `timestamp_consistency_status` | Classification of whether structured timestamp fields identify the same instant, such as `offset_consistent`, `mixed_offset_iso8601`, or `inconsistent`. |
| `current_convention_status` | Whether extracted timestamp values satisfy the index's implemented current-convention criteria: `current` or `not_current`; not a complete Prompt #35 validation. |
| `user_turns`, `assistant_turns` | Deterministic active-path turn counts. Markdown exports normalize split assistant/thought fragments so `## Thoughts` sections and consecutive assistant fragments do not inflate official assistant-turn counts. Inactive Superpower alternative-branch details blocks are excluded from primary turn counts. |
| `sha256` | SHA-256 checksum of the source file contents. |
| `body_text` | Full source text used for full-text search. |
| `metadata_quality` | Extraction completeness label: `complete`, `partial`, or `minimal`, based on the implemented field-presence checklist rather than full protocol compliance. Conversation ID is excluded from that checklist. Local GPT-OSS/Ollama Markdown records may be complete without `AI-GENERATED TITLE` when the local runtime metadata is present. Legacy text records are evaluated without requiring a developer field because many early official `.txt` exports did not contain one. |

## Metadata Extraction Scope

The builder parses both current Markdown metadata and older text-file conventions used by early Grand Chronology sessions. Supported legacy patterns include:

- Current Markdown role markers from `##` through `######`, including `USER`, `YOU`, `ASSISTANT`, `CHATGPT`, and `THOUGHTS`.
- `THOUGHTS` sections and consecutive assistant fragments are normalized for turn-count purposes.
- Inactive Superpower `<details>` blocks whose summary begins `Alternative branch:` are excluded from primary active-path turn counts; active `<details open>` current-branch material remains countable.
- Verified Mark Zhao / ChatGPTExporter.com `6.8.1` metadata headers and timestamped `## Prompt:` / `## Response:` exchanges. One unambiguous source conversation URL and UUID are required; consecutive response fragments retain prompt adjacency; thoughts and closed inactive alternatives are excluded; open active branches remain included.
- Canonical `CONVERSATION ID` values in recognized user Prompt #35 blocks. A blank, placeholder, malformed, or duplicated present field remains null and suppresses Mark-header fallback; identifiers are never inferred, reconstructed, normalized, or obtained from spreadsheets.
- `>> USER:` / `>> ASSISTANT:` turn markers.
- `TITLE OF CONVERSATION`, `AI-GENERATED TITLE`, and `AUTO-GENERATED CONVERSATION TITLE`.
- `ASSISTANT:`, `AI:`, `USER:`, and selected assistant-generated bullet summaries of those fields.
- Local GPT-OSS/Ollama metadata fields, including `RUNTIME`, `MODEL`, and `LOCAL API ENDPOINT`, used to classify local runs without requiring hosted ChatGPT title metadata.
- Compact one-line timestamp metadata containing ChatGPT model, RFC 2822 time, ISO 8601 time, Unix time, quoted topic, or quoted generated title.
- Split legacy timestamp blocks where the final assistant echo places RFC 2822, ISO 8601, and Unix values on separate lines.

The index does not rewrite source transcripts. If a legacy file does not contain a user name or AI-generated title in any parseable form, the database leaves that field blank and records the omission in `notes`. Because `conversation_id` is nullable and was not part of earlier conventions, its absence does not alter existing archive classification, `metadata_quality`, or `notes` behavior.

A null `conversation_id` alone does not distinguish an absent field from a rejected field. A non-null value does not identify whether Prompt #35 or the Mark header supplied it, and extraction does not check the field's required position after `AI-GENERATED TITLE`. Catalog metadata therefore does not establish complete current-session identity metadata. Current and future ChatGPT sessions still require the canonical Prompt #35 Conversation ID; historical absence does not itself invalidate a preserved record.

Mixed legacy/Mark role structures, orphan responses, missing Mark message timestamps, final prompts without responses, and ambiguous Mark conversation identities fail explicitly. Visible citations, links, Markdown, Unicode, and exact source bytes remain in `body_text`. Parser acceptance does not establish official status, factual correctness, or fidelity to the visible source conversation.

Mark message timestamps retain the historical month/day/year and 12-hour clock syntax, with optional seconds and case-insensitive AM/PM. They also accept the exact suffixes ` · gpt-6-thinking`, ` · gpt-6-2-thinking`, ` · gpt-6-2-thinking-wm` and ` · gpt-6-2`. Each uses one ASCII space on either side of the U+00B7 middle dot and a case-sensitive model label. Existing surrounding whitespace remains accepted. Other labels, separators, and trailing text are rejected. This is a bounded exporter-envelope rule, not model authentication or additional calendar validation. The complete line remains in `body_text`; neither the message timestamp nor its label supplies missing archival timestamp or assistant metadata. Existing final-metadata extraction and Conversation ID precedence remain unchanged. Parsing errors include the source path; invalid message timestamps identify both the heading and timestamp line, including after inactive alternatives and intervening blank lines.

## Timestamp Classification Scope

The index uses detailed timestamp vocabulary shared with the Grand Chronology Verifier while preserving the older broad `timestamp_convention` field for simple grouping. These are saved extraction classifications, not Verifier results, and shared labels do not imply identical checks.

Broad `timestamp_convention` values:

| Value | Meaning |
|---|---|
| `current` | Extracted timestamp values satisfy the index's implemented current-convention criteria. |
| `legacy_or_partial` | Timestamp metadata exists but reflects a former, transitional, partial, or inconsistent convention. |
| `missing` | No timestamp metadata was found. |

Detailed `timestamp_convention_status` values:

| Value | Meaning |
|---|---|
| `current` | Extracted timestamp values satisfy the index's implemented current-convention criteria. |
| `transitional_pre_unix_timestamp` | Timestamp metadata has modern local/RFC/ISO fields but lacks `UNIX TIMESTAMP`. |
| `transitional_fractional_iso8601` | Timestamp metadata is otherwise structured but uses fractional seconds in the ISO 8601 field. |
| `legacy_mixed_offset_iso8601` | RFC 2822 uses a local offset while ISO 8601 uses `Z` with the same wall-clock time. |
| `legacy_partial_timestamp` | Timestamp metadata is present but does not match a more specific current or transitional category. |
| `legacy_text_only_timestamp` | A human-readable timestamp is present without structured RFC 2822, ISO 8601, or Unix timestamp fields. |
| `missing_timestamp` | No recognizable timestamp metadata was found. |
| `unrecognized_timestamp` | Timestamp material exists but cannot be reliably parsed or classified. |

The `timestamp_consistency_status` field compares parsed RFC, ISO, and Unix values. The index's `current_convention_status` criteria also check the presence of human-readable text, Eastern abbreviation and offset indicators, a numeric RFC offset, second-level UTC ISO format, and the closing request. They do not validate the human-readable calendar value or compare it with the structured values. The Verifier additionally checks that value's calendar date, weekday, ordinal suffix, and time-zone details and includes it in the consistency comparison. Index and Verifier classifications can therefore differ even for unchanged source bytes.

An index `current` result is not a complete Prompt #35 or session verdict. A historical `not_current` result is not automatically a protocol defect or authority to alter a preserved transcript. Newly prepared official sessions must still use the current canonical timestamp convention, independently of catalog classifications or an optional advisory Verifier result. MCP catalog tools expose the saved index fields; separately requested Verifier diagnostics do not update them. Schema version `5` is unchanged; current extraction rules are `2026-12-20.1`.

## Rebuilding the Index

After a clean clone, run `make -C "GC TEXT FILES/GC INDEX" source-check` to validate reproducible source without requiring a database. Then run `make -C "GC TEXT FILES/GC INDEX" rebuild-check` to create and validate the ignored local catalog.

Run the builder from the repository root:

```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY"
python3 "GC TEXT FILES/GC INDEX/build_gc_text_index.py"
```

The builder scans `.md` and `.txt` session files under `GC TEXT FILES`, extracts metadata conservatively, computes checksums, populates the `sessions` table, and refreshes the full-text search table.

The builder prepares a uniquely named temporary sibling catalog, commits it, checks SQLite integrity and foreign keys, compares its complete path/checksum inventory with the parsed records, and validates FTS against the external content table. Only after validation, connection closure, and file synchronization does it atomically replace the destination. Build metadata records the final catalog name. A failure before replacement preserves the previous catalog; a failed first build leaves the destination absent. Ordinary exception cleanup removes only this attempt's temporary catalog, sidecars, and rebuild lock.

Close other catalog users before rebuilding. An exclusive sibling directory named `.gc_text_files.sqlite.rebuild-lock` refuses overlapping builders. Existing destination `-wal`, `-shm`, or `-journal` files cause refusal and are never deleted by the builder. Symbolic links affecting the build, case-only catalog/source collisions, and a destination changed during preparation also cause refusal. The lock coordinates this builder only; it does not lock independent SQLite clients. Do not rebuild while another process is using or changing the catalog. Abrupt termination can leave a lock or temporary files requiring inspection and separately authorized cleanup; the builder never automatically clears a pre-existing lock. Atomic replacement does not promise recovery from every filesystem or power failure.

The same rebuild can be run with the local Makefile:

```bash
make -C "GC TEXT FILES/GC INDEX" rebuild
```

Build details can be inspected from the database:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT key, value FROM index_metadata ORDER BY key;"
```

The `schema_version` records the database structure. The `extraction_rules_version` records the parser rules used to populate extracted metadata fields. This distinction allows metadata parsing to improve without implying that the table schema changed.

Current build metadata:

| Field | Current value |
|---|---|
| `schema_version` | `5` |
| `extraction_rules_version` | `2026-12-20.1` |

## Makefile Shortcuts

The index package includes a local Makefile for routine maintenance.

```bash
make -C "GC TEXT FILES/GC INDEX" help
```

Common targets:

| Target | Purpose |
|---|---|
| `rebuild` | Rebuild `gc_text_files.sqlite` from the source session files. |
| `test` | Run focused parser, Git-safeguard, and recovery-safety regression tests. |
| `source-check` | Validate reproducible source, tests, and documentation without requiring the generated database. |
| `git-scope-check` | Reject active project workspaces, invalid archive-accession paths or artifacts, case-only collisions, symbolic links, forbidden or generated paths, embedded repositories, and unexpectedly large tracked files. |
| `git-archive-check` | Reject staged changes to existing archived transcripts and `GC ARCHIVE` records while allowing additions and the exact owner-authorized Draft Runner relocation. |
| `credential-check` | Scan the committed tree for high-confidence credential patterns. |
| `validate` | Run standard read-only database validation queries against an existing catalog. |
| `check` | Run package path checks, Python compile check, regression tests, and database validation. |
| `rebuild-check` | Rebuild the database and then run the full check sequence. |
| `metadata` | Show index build metadata. |
| `quality` | Summarize extracted metadata quality. |
| `gaps` | Summarize remaining incomplete metadata patterns. |
| `timestamps` | Summarize timestamp convention classifications. |
| `duplicates` | Show duplicate file checksums. |
| `duplicate-paths` | Show file paths for duplicate checksums. |
| `queries` | Run `gc_queries.sql`. |
| `clean-preview` | List disposable local cache and SQLite sidecar files. |
| `clean` | Remove disposable local cache and SQLite sidecar files. |

The twelve inspection targets—`integrity`, `metadata`, `count`, `formats`, `quality`, `gaps`, `timestamps`, `recent`, `duplicates`, `duplicate-paths`, `duplicate-timestamps`, and `queries`—require the configured catalog to exist and open it with SQLite's `-readonly` option. A missing catalog produces an error without creating an empty database or initiating a rebuild. The existence check is quiet when it succeeds, so ordinary query output remains unchanged. Use `rebuild` or `rebuild-check` only when a database rebuild is separately intended.

Read-only database access prohibits these commands from changing the opened database. It does not promise that every SQLite configuration produces no filesystem activity: a catalog using write-ahead logging may depend on associated WAL or shared-memory files. The inspection targets do not change journal mode or remove sidecar files.

The root `make recovery-test` target invokes `run_git_recovery_test.py` as an explicit network operation. It is intentionally excluded from ordinary `make check`: routine checks run the recovery utility's network-independent regression suite, while the full recovery target requires GitHub authentication, network access, temporary disk space, and removal of its program-created clone. The recovery utility compares separate SHA-256 manifests for immutable session transcripts and append-only `GC ARCHIVE` files. The recovery test expects public visibility by default. See the root `GIT_RECOVERY.md` for the complete procedure.

The recovery validator and its test fixture use `contextlib.closing` around the SQLite transaction context. This order preserves commit and rollback handling and closes the connection on both success and failure. The tests retain a reference to the connection and verify that it rejects a new cursor after use. This check detects missing cleanup independently of when Python collects the connection.

## Active Workspace and Archive-Accession Safeguards

An owner-authorized Active GC Project Workspace is a noncanonical top-level `GC ` directory that remains mutable and untracked at its development path. The scope guard reserves tracked top-level `GC ` trees for `GC APPS`, `GC ARCHIVE`, and `GC TEXT FILES`. If an active workspace is staged or committed at its root path, `scope` fails.

After separately authorized closeout and archival movement, the completed folder is eligible as new content under `GC ARCHIVE/GC YYYY`. The scope guard requires archive content to remain within a four-digit `GC YYYY` year directory and rejects archive symbolic links, dependency and cache directories, bytecode, application bundles, disk images, packages, and case-only tracked-path collisions. The immutability guard independently permits new archive additions while continuing to reject modification, deletion, renaming, or movement of existing tracked archive records.

These checks validate repository structure; they do not determine whether closeout was substantively complete, apply filesystem immutable flags, authorize movement, stage content, commit, or push. Those remain separate owner-authorized operations governed by `GC_GUIDELINES.md`.

## Fixed P-03 Historical File Size Exception

The owner-approved `HISTORICAL_SIZE_EXCEPTIONS` table in `check_git_repository.py` identifies exactly seven accessioned P-03 `test_results.json` records by repository-relative path, byte count, and SHA-256. These fixed historical records total 508,694,371 bytes. This exception is separate from the P-04 wording-only repairs.

For each listed path present in the Git index, the scope safeguard requires a regular working-tree file without symbolic links in its relative path and one regular stage-0 Git blob. Both copies must independently match the approved byte count and SHA-256. Missing files, changed working inputs, unavailable blobs, conflicted entries, and mismatches fail validation, including alterations that reduce a listed file below the ordinary limit. Untracked exception paths are not required to be present. No other file receives an exemption; the ordinary default limit remains 25 MiB and the existing explicit size-limit option is unchanged.

The exception does not authorize changes to historical records, relax path eligibility, collision, credential, or preservation safeguards, or bypass publication hooks. It does not validate or reactivate P-03 software. Focused tests use temporary synthetic files and mocked Git responses without staging repository content or executing archived code. Actual staged evidence and the full publication checks require a separately authorized publication phase.

## Closed GPT-5.6 Transition Safeguard

The ordinary `immutability` command remains the default. It permits new archive additions and recognizes the exact owner-authorized rename of `gc_draft_runner.py`, `README.md`, and `CHANGELOG.md` from `GC ARCHIVE/GC 2026/GC DRAFT RUNNER` to `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER`. The ordinary safeguard also recognizes the [GPT-6 RTF template accessions](#fixed-gpt-6-rtf-template-accession-exception) and the [GPT-6.2 Modernist Music relocation](#fixed-gpt-62-modernist-music-relocation) under their documented path and content checks. The pre-push hook and CI use `immutability-or-gpt56-transition`: nontransition changes pass under these ordinary rules, while a prohibited transcript change, reserved transition-manifest path, or transition trailer is considered exceptional only when the head commit contains exactly one manifest trailer and one later-authorization trailer. The referenced central JSON manifest must use the closed schema and exact four-entry population implemented in `validate_gpt56_transition.py`.

Manifest schema version `2` requires the exact approved base and `main` target, a checksum-bound owner-authorization record present at the base, exact source/archive/active-successor relationships, byte counts and SHA-256 values, byte-identical archived originals, exact Mark Zhao `6.8.1` workflow filenames, source conversation and branch evidence, completed direct fidelity review, the owner-authored changes to the four fixed pre-existing filename cells, and exactly one consolidated four-entry transition commit. John Blattner performs the four edits in one later-authorized Excel session and may use ordinary Excel saves; the validator never authors a workbook change. Workbook acceptance is semantic rather than a comparison of ZIP packaging, XML serialization, shared-string indexes, relationship identifiers, or numeric style identifiers. Only the four approved filename values may change logically. Effective styles, formulas, Notes headers, Notes cells, Notes values, schemas, sheet identities and structure, relationships, and unrelated logical content must remain unchanged; no Notes field may be added. Whole-file before and after workbook SHA-256 values remain required manifest evidence but need not match. The validator also requires SQLite `PRAGMA integrity_check` success, exactly 432 active sessions, and full path/checksum agreement between `sessions` and the source transcripts. The SQLite file's whole-file SHA-256 is deliberately not an acceptance criterion. Additional or net-zero intermediate commits, collisions, unlisted or escaping paths, symlinks, case-only ambiguity, mode-only changes, checksum mismatches, semantic workbook discrepancies, SQLite disagreements, unrelated changes, incomplete events, malformed manifests, and missing or duplicate evidence fail. There is no environment bypass or fallback. Preparatory code creates no operational manifest and authorizes no exporter operation, workbook change, transcript replacement, index cutover, or migration.

## Basic Validation

The direct SQLite inspection examples below also use `-readonly` and therefore require the catalog to exist.

Check database integrity:

```bash
sqlite3 -readonly "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" "PRAGMA integrity_check;"
```

Count indexed session files:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT COUNT(*) AS indexed_session_files FROM sessions;"
```

Count indexed files by source format:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, file_extension, COUNT(*) AS n FROM sessions GROUP BY source_format, file_extension ORDER BY source_format, file_extension;"
```

Check extracted metadata quality:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, metadata_quality, COUNT(*) AS n FROM sessions GROUP BY source_format, metadata_quality ORDER BY source_format, metadata_quality;"
```

Summarize remaining metadata gaps:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, notes, COUNT(*) AS n FROM sessions WHERE metadata_quality <> 'complete' GROUP BY source_format, notes ORDER BY source_format, n DESC, notes;"
```

Check for duplicate ISO timestamps:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT timestamp_iso8601, COUNT(*) AS n FROM sessions WHERE timestamp_iso8601 IS NOT NULL GROUP BY timestamp_iso8601 HAVING n > 1;"
```

Check for duplicate file checksums:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT sha256, COUNT(*) AS n FROM sessions GROUP BY sha256 HAVING n > 1;"
```

Review timestamp convention classifications:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, COUNT(*) AS n FROM sessions GROUP BY timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset ORDER BY timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset;"
```

List files not classified under the current timestamp convention:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT relative_path, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_iso8601 FROM sessions WHERE current_convention_status <> 'current' ORDER BY relative_path;"
```

## Common Catalog Queries

Count files by generation folder:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT generation_folder, COUNT(*) AS n FROM sessions GROUP BY generation_folder ORDER BY generation_folder;"
```

Count files by topic folder:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT topic_folder, COUNT(*) AS n FROM sessions GROUP BY topic_folder ORDER BY n DESC, topic_folder;"
```

List the most recent timestamped sessions:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT generation_folder, topic_folder, session_date, topic, ai_generated_title, filename FROM sessions WHERE timestamp_iso8601 IS NOT NULL ORDER BY timestamp_iso8601 DESC LIMIT 20;"
```

Run the saved query companion:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  < "GC TEXT FILES/GC INDEX/gc_queries.sql"
```

## Full-Text Search

The `sessions_fts` table supports SQLite FTS5 search over topic, conversation title, AI-generated title, filename, and source-file body text.

Example phrase search:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT s.relative_path, s.topic, s.ai_generated_title FROM sessions_fts AS f JOIN sessions AS s ON s.id = f.rowid WHERE sessions_fts MATCH '\"inflationary epoch\"' ORDER BY s.timestamp_iso8601;"
```

Example search restricted to one topic folder:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT s.relative_path, s.topic, s.ai_generated_title FROM sessions_fts AS f JOIN sessions AS s ON s.id = f.rowid WHERE sessions_fts MATCH 'artificial intelligence' AND s.topic_folder = 'GC AI' ORDER BY s.timestamp_iso8601;"
```

## Maintenance

Rebuild the index after adding new Grand Chronology session files through the official archival workflow or after an approved external archival reorganization changes the source-file inventory.

When the session-file archive structure changes, review `build_gc_text_index.py` and `gc_schema.sql` so path-derived fields and extracted metadata remain accurate.

Use `gc_queries.sql` for recurring searches and audits. Add new saved queries there when a question becomes useful enough to repeat.

The `sha256` column supports file-change detection across builds. A changed checksum indicates that the corresponding source file contents differ from the version indexed in the current database and should be reviewed as a preservation concern.


### Reviewed historical credential metadata

Owner-authorized October 29, 2026: the credential guard retains its detection pattern and adds six exact ordinary URL-path digests (Atlantic, Guardian, and four NIST fragments), bringing the reviewed false-positive set to thirteen. Changed fragments remain blocked.

A separate `HISTORICAL_EXCEPTIONS` entry describes one AWS identifier in an expired presigned URL retained in the accepted response-version audit. It is not classified as a textual false positive. The exception requires the exact repository-relative `GC ARCHIVE/GC 2026/GC GPT-6 RESPONSE VERSION AUDIT - 2026-10-24/ACCOUNT EXPORT BRANCH EXAMINATION - 2026-10-26/targets.json` path, file-content SHA-256 `b3b856b40d3ef9aec3f74a2eb4fb2105e3d286e764ee2fead57b15692491634b`, and matched-identifier digest `49c1dfd2687d4324487d996f59063cc7c4fc98f4d4a1bdccf47c9ba6a8f34b9b`. No raw identifier or signed URL is duplicated in code or documentation. The saved request's nominal expiration was June 10, 2026; this approval does not certify credential ownership, activity, or general safety of exported metadata.

On December 6, 2026, the owner accepted public disclosure of the historical identifier and object location in the Postmodern Music transcript. The recorded S3 request expired November 13, 2025 at 21:20:13 UTC. To preserve the accepted export, a second entry requires the exact path `GC TEXT FILES/GC GPT-6.2/GC MUSIC - GENRES/20261206-0016-ChatGPT-Postmodern Music Explained.md`, complete file SHA-256 `87f03ba76843ac96262d41c545e90629f3a7f92eb06e3c709d32717569e836cf`, and identifier SHA-256 `f9ffba75644722ce79123f83e594d09361955a6dae88c3fc47eb5c5e6b61cdfa`.

Each match is evaluated independently. The exception never exempts the whole file or another path. Staged scans capture indexed blob IDs and verify the index entries remain unchanged through evaluation; evidence reads use those blobs. Tree scans resolve the requested revision to an immutable tree ID and read from that tree. Missing or unreadable evidence, unresolved merges, and index changes fail closed. Error output omits credential values and raw Git stderr. Successful output counts ordinary false positives separately from historical-evidence matches.

Focused tests use synthetic identifiers and mocked Git reads; they cover exact acceptance, changed bytes, other paths and identifiers, additional unapproved credentials, index/tree source selection, inconsistent staging, read failures, and non-disclosing diagnostics. Run `python3 -B -m unittest discover -s "GC TEXT FILES/GC INDEX" -p test_committed_credentials.py -v` from the repository root, followed by `make git-check`. No database generation is required for these checks. This source change does not authorize staging, committing, pushing, or editing archived evidence.

### Fixed GPT-6.2 Modernist Music relocation

The GPT-6.2 music-folder exception covers only `20261202-0031-ChatGPT-Modernist Music Explained.md` from `GC MUSIC` to `GC MUSIC - GENRES` in the same generation. Both Git blobs must match SHA-256 `c0fccdf44c3ef4930a54116d418c036bc43a3fde80511db99331e8ab19bd25c4`, retain the same regular-file mode, and satisfy the exact rename or paired deletion/addition checks.

### Fixed GPT-6 RTF template accession exception

Owner-authorized October 29, 2026: the Git safeguard recognizes only the two unused GPT-6 RTF templates named in `AUTHORIZED_RTF_RELOCATIONS` in `check_git_repository.py`. Their exact category source paths may relocate only into `GC ARCHIVE/GC 2026/GC SUPPLEMENTARY RESPONSE RECORDS OVERHAUL - 2026-10-26/SUPERSEDED GPT-6 RTF TEMPLATES/`, retaining the filenames. The iterative-refinement SHA-256 is `d9b7b9109341bd68065036dcc397cebfc34699d6eacfc4703c35c87299e5939e`; the pairwise-comparison SHA-256 is `df3f37d52f4d9f344ac72c11c1623abbe51831ebce56445ecde4c5d94d588b67`.

Both endpoint blobs must match the approved digest, use the same regular-file Git mode, and prove that the destination was absent before and the source absent afterward. The check accepts either an exact rename or its deletion/addition representation; no generic RTF, template, directory, or rename exception exists. Staged checks validate HEAD and indexed blobs and reject changed Git inputs during evaluation. Range checks resolve immutable tree IDs and use the same validation, including through the pre-push/CI ordinary-preservation path. Missing or unreadable proof fails closed. Git modes do not establish macOS immutable protection; verify `uchg` separately under canonical policy.

The exception does not permit subsequent modification, deletion, or relocation of these archive records. Other preservation rules, the Draft Runner exception, and the closed GPT-5.6 transition remain unchanged. This source-maintenance change does not alter extraction or schema and requires no SQLite operation. Passing checks does not authorize staging, committing, or pushing.
