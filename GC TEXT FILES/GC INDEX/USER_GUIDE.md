# Grand Chronology Text Files SQLite Index User Guide

## Purpose

This guide explains how to use the local SQLite index for Grand Chronology session files stored under `GC TEXT FILES`.

The index provides a searchable and auditable catalog of archived Grand Chronology transcripts. It records file locations, source formats, extracted metadata, nullable Conversation IDs, timestamps, timestamp convention classifications, checksums, transcript statistics, turn counts, and full-text searchable content.

Use this guide for routine index maintenance, metadata review, archive search, and post-rebuild validation.

## Source Transcript Immutability

Archived `.md` and legacy `.txt` transcript files under `GC TEXT FILES` are immutable preservation records. The index package may read, parse, checksum, catalog, and search those files, but it must not modify, overwrite, rename, move, or delete them.

Generated index artifacts inside `GC TEXT FILES/GC INDEX`, including the SQLite database and transient SQLite sidecar files, are separate from the archived source transcripts. They may be rebuilt or cleaned according to this package's documented workflow. The reproducible database is excluded from Git and generated locally after a clean clone.

The authoritative generated database is `gc_text_files.sqlite`. Do not create or use a parallel `gc_text_index.db` file; all documented commands, applications, and MCP access resolve the authoritative filename.

## Files

The SQLite index package is located in:

```text
GC TEXT FILES/GC INDEX
```

It contains:

| File | Use |
|---|---|
| `.gitignore` | Directory-specific rules for the generated database, transient SQLite sidecars, Python caches, backups, and local scratch exports. |
| `AGENTS.md` | Operating standards for agents and contributors working in the index package. |
| `Makefile` | Local maintenance commands for rebuilding, validating, querying, and cleaning the index package. |
| `gc_text_files.sqlite` | Generated SQLite database for the indexed transcript archive. |
| `gc_schema.sql` | SQL schema used when rebuilding the database. |
| `gc_queries.sql` | Saved query companion for recurring inventory, audit, search, and review tasks. |
| `build_gc_text_index.py` | Rebuild script that scans session files and recreates the database. |
| `test_build_gc_text_index.py` | Focused regression tests for parser and metadata extraction behavior. |
| `validate_gpt56_transition.py` | Closed, fail-closed validator for the separately authorized future four-record GPT-5.6 transition; not a migration tool or operational manifest. |
| `test_validate_gpt56_transition.py` | Synthetic passing and refusal coverage for the exceptional validator. |
| `check_git_repository.py` | Repository scope, active-workspace exclusion, archive-accession eligibility, and append-only preservation safeguard. |
| `check_committed_credentials.py` | High-confidence committed and staged credential scanner. |
| `test_git_repository.py` | Regression tests for Git scope and preservation safeguards. |
| `test_committed_credentials.py` | Regression tests for credential scanning and exact false-positive handling. |
| `run_git_recovery_test.py` | Validates recovery from a temporary clone of the public repository. |
| `test_git_recovery.py` | Network-independent recovery-safety regression tests. |
| `README.md` | Technical reference for the database structure and common commands. |
| `USER_GUIDE.md` | Practical usage guide for maintaining and querying the index. |
| `CHANGELOG.md` | Chronological record of notable index, parser, database, query, and documentation changes. |

## Basic Workflow

Use the following workflow after adding new session files through the official archival workflow or after an approved external archival reorganization changes the source-file inventory under `GC TEXT FILES`.

1. Place the session file in the appropriate folder under `GC TEXT FILES`.
2. Rebuild the SQLite index.
3. Confirm that the expected file count is present.
4. Review metadata quality.
5. Review timestamp convention classifications.
6. Run any relevant search, audit, or duplicate-check queries.

From the repository root:

```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY"
python3 "GC TEXT FILES/GC INDEX/build_gc_text_index.py"
```

Alternatively, use the local Makefile from the repository root:

```bash
make -C "GC TEXT FILES/GC INDEX" rebuild
```

The rebuild prepares and validates a temporary sibling catalog before atomically replacing `gc_text_files.sqlite`. It checks SQLite integrity, foreign keys, all parsed paths and checksums, and full-text index consistency. A failed build preserves the previous catalog, or leaves the catalog absent if none existed. Source session files remain the immutable archival record.

Close all other catalog users before rebuilding. Overlapping builders are refused through an exclusive rebuild lock. Existing WAL, shared-memory, or journal sidecars cause refusal without deletion. Independent SQLite clients do not participate in the builder lock. The builder also refuses affected symbolic links, case-only catalog/source collisions, and a destination changed during preparation. Normal failures clean this attempt's temporary files and lock; abrupt termination may leave artifacts that require investigation before separately authorized cleanup.

## Makefile Workflow

The local Makefile provides shortcuts for routine index maintenance.

Show available targets:

```bash
make -C "GC TEXT FILES/GC INDEX" help
```

After a clean clone, validate source before creating the local database:

```bash
make -C "GC TEXT FILES/GC INDEX" source-check
make -C "GC TEXT FILES/GC INDEX" rebuild-check
```

Run standard validation without rebuilding:

```bash
make -C "GC TEXT FILES/GC INDEX" validate
```

The twelve database-inspection targets require `gc_text_files.sqlite` to exist and open it with SQLite's `-readonly` option. They include `integrity`, `metadata`, `count`, `formats`, `quality`, `gaps`, `timestamps`, `recent`, `duplicates`, `duplicate-paths`, `duplicate-timestamps`, and `queries`. If the configured catalog is missing, the target fails without creating an empty database or rebuilding it. Successful inspection output is unchanged. A read-only connection protects the opened database, although SQLite configurations that use write-ahead logging may still depend on WAL or shared-memory sidecar files.

Run package checks, compile-check the builder, and validate the database:

```bash
make -C "GC TEXT FILES/GC INDEX" check
```

Run only the focused regression tests:

```bash
make -C "GC TEXT FILES/GC INDEX" test
```

These regression tests verify recovery safety and database validation without contacting GitHub. They check that the recovery utility closes its SQLite connections on success and on validation errors. A warning about an unclosed connection warrants investigation even when the test summary reports success.

Run the full network recovery test separately from the repository root:

```bash
make recovery-test
```

Run this check under separate authorization. It expects public visibility by default. The full target requires authenticated GitHub access, creates and removes a program-owned temporary clone, compares both transcript and `GC ARCHIVE` SHA-256 manifests, and is not part of ordinary `make check`. Consult the root `GIT_RECOVERY.md` before using the authorized implementation mode for a source checkout with non-preservation source changes.

### Active project workspaces and archive accessions

The Git scope safeguard reserves tracked top-level `GC ` directories for the canonical repository roots `GC APPS`, `GC ARCHIVE`, and `GC TEXT FILES`. An owner-authorized Active GC Project Workspace remains untracked at its root-level development path; staging or committing it there causes the scope check to fail.

After separate closeout and archival-movement authorization, a completed project folder may be added under `GC ARCHIVE/GC YYYY`, using the accession year. The scope check rejects archive paths outside a four-digit `GC YYYY` directory, case-only tracked-path collisions, archive symbolic links, dependency or cache directories, bytecode, application bundles, disk images, and packages. The separate archive immutability check permits new additions but rejects changes to every existing tracked archive record.

Run the complete safeguard set before an authorized commit:

```bash
make git-check
```

This command does not authorize movement, immutable-flag changes, staging, a commit, or a push. Use the canonical project-workspace and accession procedure in the root `GC_GUIDELINES.md` and `USER_GUIDE.md`.

Rebuild and then validate:

```bash
make -C "GC TEXT FILES/GC INDEX" rebuild-check
```

Review metadata quality and remaining gaps:

```bash
make -C "GC TEXT FILES/GC INDEX" quality
make -C "GC TEXT FILES/GC INDEX" gaps
```

Review timestamp classifications:

```bash
make -C "GC TEXT FILES/GC INDEX" timestamps
```

Run the saved query companion:

```bash
make -C "GC TEXT FILES/GC INDEX" queries
```

List disposable local cache and SQLite sidecar files:

```bash
make -C "GC TEXT FILES/GC INDEX" clean-preview
```

## Build Metadata

The `index_metadata` table records the database build state.

Inspect it with:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT key, value FROM index_metadata ORDER BY key;"
```

Important fields:

| Field | Meaning |
|---|---|
| `database_name` | Database filename. |
| `schema_file` | Schema file used to build the database. |
| `schema_version` | Version of the database structure. |
| `extraction_rules_version` | Version of the metadata parsing rules used during indexing. |
| `text_root` | Root folder scanned for session files. |
| `indexed_at` | UTC time when the database was rebuilt. |
| `session_file_count` | Number of indexed session files. |

Use `schema_version` to track structural changes to the database tables. Use `extraction_rules_version` to track changes in how metadata is parsed from source files.

Schema version `5` adds nullable `sessions.conversation_id`. Extraction rules version `2026-12-20.1` retains the Conversation ID behavior introduced in `2026-08-03.1`. The index reads one canonical value from a recognized user Prompt #35 block and falls back to the directly parsed Mark Zhao header UUID only when the Prompt #35 field is absent. A present blank, placeholder, malformed, or duplicated field remains null and suppresses fallback. The index does not infer, reconstruct, normalize, or source identifiers from spreadsheets.

## Validation After Rebuild

Run an integrity check:

```bash
sqlite3 -readonly "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" "PRAGMA integrity_check;"
```

Expected result:

```text
ok
```

Confirm the indexed file count:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT COUNT(*) AS indexed_session_files FROM sessions;"
```

Review file counts by source format:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, file_extension, COUNT(*) AS n FROM sessions GROUP BY source_format, file_extension ORDER BY source_format, file_extension;"
```

Review metadata quality:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, metadata_quality, COUNT(*) AS n FROM sessions GROUP BY source_format, metadata_quality ORDER BY source_format, metadata_quality;"
```

Summarize remaining metadata gaps:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, notes, COUNT(*) AS n FROM sessions WHERE metadata_quality <> 'complete' GROUP BY source_format, notes ORDER BY source_format, n DESC, notes;"
```

## Interpreting Metadata Quality

The `metadata_quality` field describes how completely the indexer extracted central metadata from each source file.

| Value | Meaning |
|---|---|
| `complete` | Core metadata fields were extracted successfully for that source format. |
| `partial` | One or two core fields were missing or could not be parsed. |
| `minimal` | More than two core fields were missing or could not be parsed. |

For ChatGPT-profile Markdown session files, the current core fields include topic, AI-generated title, assistant, developer, user name, and ISO 8601 timestamp.

For local GPT-OSS/Ollama Markdown session files, `AI-GENERATED TITLE` is not required for a `complete` classification when `ASSISTANT`, `DEVELOPER`, `USER`, `RUNTIME`, `MODEL`, `LOCAL API ENDPOINT`, topic, and ISO 8601 timestamp metadata are present.

For legacy text session files, the developer field is not required for a `complete` quality classification, because many early text exports did not contain that field.

`conversation_id` is nullable and is not a `metadata_quality` requirement. Its absence therefore does not change historical quality labels or notes.

The `notes` field records which central metadata fields are missing when `metadata_quality` is `partial` or `minimal`.

## Interpreting Markdown Turn Counts

The `user_turns` and `assistant_turns` fields record deterministic active-path counts.

For Markdown exports, the indexer recognizes role headings from `##` through `######`, including `USER`, `YOU`, `ASSISTANT`, `CHATGPT`, and `THOUGHTS`.

It also recognizes the verified Mark Zhao / ChatGPTExporter.com `6.8.1` metadata header and timestamped `## Prompt:` / `## Response:` exchanges. A Mark file must contain one unambiguous header conversation URL and UUID. Legitimate consecutive response fragments stay associated with one prompt; thoughts and closed inactive alternatives are excluded; open active branches remain included. Mixed, malformed, orphaned, incomplete, or identity-ambiguous structures fail explicitly instead of shifting exchanges.

Historical bare message timestamps remain supported. The indexer also accepts the exact suffixes ` · gpt-6-thinking`, ` · gpt-6-2-thinking`, ` · gpt-6-2-thinking-wm` and ` · gpt-6-2`, including the displayed capitalization, spaces, and middle dot. The exporter label remains supplementary content in `body_text`. It does not replace assistant metadata or supply a missing final archival timestamp. Invalid timestamp diagnostics identify the source filename and both heading and timestamp lines.

Turn-count normalization rules:

- `THOUGHTS` sections are ignored for protocol turn counts.
- Consecutive assistant fragments are counted as one assistant turn.
- Inactive Superpower `<details>` blocks whose summary begins `Alternative branch:` are excluded from primary active-path counts.
- Active `<details open>` current-branch material remains part of the countable transcript sequence.

The source transcript text is not rewritten. The normalized counts are derived catalog fields used for audit and search.

Visible citations, links, Markdown, Unicode, and exact source bytes remain in the physical-file-centered catalog. Parser acceptance does not prove official status, factual correctness, source fidelity, or archival authorization. Schema version `5` remains physical-file-centered; no logical-session, rendition, preferred-rendition, migration-event, or historical-retrieval tables are used.

## Draft Runner Relocation Git Safeguard

The active private Draft Runner is maintained at `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER`. The ordinary Git guard recognizes the exact owner-authorized relocation of `gc_draft_runner.py`, `README.md`, and `CHANGELOG.md` from the former archive path to that active path. The ordinary safeguard also recognizes the [GPT-6 RTF template accessions](#fixed-gpt-6-rtf-template-accession-exception) and the [GPT-6.2 Modernist Music relocation](#fixed-gpt-62-modernist-music-relocation) under their documented path and content checks.

## Exceptional GPT-5.6 Git Safeguard

The ordinary Git immutability guard remains the default. A future replacement of the exact four GPT-5.6 records named in `GC_GUIDELINES.md` can be considered only through the separate fail-closed validator, a later owner authorization, and one exact central four-entry manifest. That manifest does not exist as part of Phase 2.

Manifest schema version `2` requires the exact base revision and protected `main` branch, owner-authorization evidence, source and branch identity, exact source/archive/successor paths, byte counts and SHA-256 values, byte-identical archived originals, the exact workflow-emitted Mark filename, completed direct review, and exactly one consolidated four-entry transition commit. John Blattner manually updates the four fixed, pre-existing filename cells in one later-authorized Excel session, uses ordinary Excel saves, and closes Excel; Codex validates the result and does not author a workbook edit. Validation compares logical workbook meaning rather than raw package serialization. Only the four approved filename values may change logically. Effective styles, formulas, Notes headers, Notes cells, Notes values, workbook schemas, sheet identities and structure, relationships, and unrelated content must remain unchanged. Whole-file before and after workbook SHA-256 values remain evidence but need not match. SQLite validation requires integrity `ok`, exactly 432 active sessions, and complete source path/checksum agreement rather than a whole-file database SHA-256. A reserved transition-manifest path or trailer cannot pass as an ordinary addition. Any missing proof, additional or net-zero intermediate commit, collision, path escape, unlisted path, symlink, case-only ambiguity, mode-only change, checksum mismatch, semantic workbook discrepancy, SQLite disagreement, unrelated change, or incomplete event fails. The safeguard provides no generic bypass, permissive environment flag, or silent fallback and does not authorize an exporter, migration, workbook operation, or index cutover.

## Interpreting Timestamp Conventions

The index records both a broad timestamp convention field and detailed timestamp status fields aligned with the Grand Chronology Verifier.

The `timestamp_convention` field is the broad grouping:

| Value | Meaning |
|---|---|
| `current` | Timestamp metadata matches the current timestamp convention, including Eastern local time, RFC 2822, UTC ISO 8601 at second-level precision, Unix timestamp, and closing summary request. |
| `legacy_or_partial` | Timestamp metadata was found, but it reflects an earlier or incomplete convention. |
| `missing` | No parseable timestamp metadata was found. |

The `timestamp_convention_status` field is the detailed classification:

| Value | Meaning |
|---|---|
| `current` | Timestamp metadata matches the current convention. |
| `transitional_pre_unix_timestamp` | Modern local/RFC/ISO timestamp metadata is present, but `UNIX TIMESTAMP` is absent. |
| `transitional_fractional_iso8601` | Structured timestamp metadata is present, but the ISO 8601 field uses fractional seconds. |
| `legacy_mixed_offset_iso8601` | RFC 2822 uses a local offset while ISO 8601 uses `Z` with the same wall-clock time. |
| `legacy_partial_timestamp` | Timestamp metadata is present but does not fit a more specific category. |
| `legacy_text_only_timestamp` | A human-readable timestamp is present without structured machine-readable timestamp fields. |
| `missing_timestamp` | No recognizable timestamp metadata was found. |
| `unrecognized_timestamp` | Timestamp material exists but cannot be reliably parsed or classified. |

The `timestamp_consistency_status` field records whether structured timestamp fields identify the same instant. The `current_convention_status` field is `current` only when the timestamp satisfies the current convention; otherwise it is `not_current`.

Review timestamp classifications with:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_closing_request_present, COUNT(*) AS n FROM sessions GROUP BY source_format, timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_closing_request_present ORDER BY source_format, timestamp_convention, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_closing_request_present;"
```

List files outside the current timestamp convention:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, relative_path, timestamp_convention_status, timestamp_consistency_status, current_convention_status, timestamp_iso_precision, timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_iso8601 FROM sessions WHERE current_convention_status <> 'current' ORDER BY source_format, relative_path;"
```

## Routine Archive Queries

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
  "SELECT generation_folder, topic_folder, session_date, topic, ai_generated_title, conversation_id, filename FROM sessions WHERE timestamp_iso8601 IS NOT NULL ORDER BY timestamp_iso8601 DESC LIMIT 20;"
```

Look up an exact canonical Conversation ID:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT relative_path, topic, conversation_title, conversation_id FROM sessions WHERE conversation_id = 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee' ORDER BY relative_path;"
```

Replace the synthetic UUID with the exact identifier required for the lookup.

List files with incomplete extracted metadata:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, metadata_quality, relative_path, notes FROM sessions WHERE metadata_quality <> 'complete' ORDER BY source_format, metadata_quality, relative_path;"
```

## Full-Text Search

The `sessions_fts` table supports full-text search over topic, conversation title, AI-generated title, filename, and transcript body text.

Phrase search example:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT s.relative_path, s.topic, s.ai_generated_title FROM sessions_fts AS f JOIN sessions AS s ON s.id = f.rowid WHERE sessions_fts MATCH '\"inflationary epoch\"' ORDER BY s.timestamp_iso8601;"
```

Search within a specific topic folder:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT s.relative_path, s.topic, s.ai_generated_title FROM sessions_fts AS f JOIN sessions AS s ON s.id = f.rowid WHERE sessions_fts MATCH 'artificial intelligence' AND s.topic_folder = 'GC AI' ORDER BY s.timestamp_iso8601;"
```

Search for a term and show dates:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT s.session_date, s.topic, s.ai_generated_title, s.relative_path FROM sessions_fts AS f JOIN sessions AS s ON s.id = f.rowid WHERE sessions_fts MATCH 'historiography' ORDER BY s.timestamp_iso8601;"
```

## Duplicate and Change Review

Check for duplicate ISO timestamps:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT timestamp_iso8601, COUNT(*) AS n FROM sessions WHERE timestamp_iso8601 IS NOT NULL GROUP BY timestamp_iso8601 HAVING n > 1 ORDER BY n DESC, timestamp_iso8601;"
```

Check for duplicate file checksums:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT sha256, COUNT(*) AS n FROM sessions GROUP BY sha256 HAVING n > 1 ORDER BY n DESC, sha256;"
```

List duplicate-checksum file paths:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT sha256, relative_path FROM sessions WHERE sha256 IN (SELECT sha256 FROM sessions GROUP BY sha256 HAVING COUNT(*) > 1) ORDER BY sha256, relative_path;"
```

The `sha256` value is useful for determining whether two files have identical contents. It can also be used to detect source-content changes after a rebuild; such changes should be reviewed as preservation concerns because archived transcript files are not supposed to change in place.

## Saved Query Companion

Run the saved query companion from the repository root:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  < "GC TEXT FILES/GC INDEX/gc_queries.sql"
```

Use `gc_queries.sql` for recurring inventory and audit work. Add new saved queries when a query becomes useful enough to repeat.

## Recommended Review After Adding a New Markdown Session

After adding a new Markdown session file:

1. Rebuild the index.
2. Confirm the total session-file count increased by one.
3. Confirm the new file appears in the expected `generation_folder` and `topic_folder`.
4. Confirm the new file has `source_format = 'markdown'`.
5. Confirm `metadata_quality = 'complete'`.
6. Confirm `timestamp_convention_status = 'current'`.
7. Confirm `current_convention_status = 'current'`.
8. Confirm official-session turn counts are `user_turns = 35` and `assistant_turns = 35`.
9. Confirm the session appears correctly in full-text search results for its topic or title.

Useful query:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT source_format, generation_folder, topic_folder, metadata_quality, timestamp_convention_status, current_convention_status, user_turns, assistant_turns, topic, ai_generated_title, relative_path FROM sessions ORDER BY id DESC LIMIT 10;"
```

## Maintenance Standards

Preserve the distinction between source files and generated index files. The session transcripts under `GC TEXT FILES` are immutable archival source records, and tracked `GC ARCHIVE` files are append-only historical evidence. The SQLite database is a generated catalog that can be rebuilt from the transcript records.

When changing the indexer:

1. Update `SCHEMA_VERSION` only when the database structure changes.
2. Update `EXTRACTION_RULES_VERSION` when metadata parsing behavior changes.
3. Rebuild `gc_text_files.sqlite`.
4. Run the integrity and metadata-quality checks.
5. Update `README.md` or this guide when user-facing behavior changes.

When changing the schema:

1. Update `gc_schema.sql`.
2. Update the schema description in `README.md`.
3. Update relevant queries in `gc_queries.sql`.
4. Rebuild the database.
5. Verify the rebuilt database with `PRAGMA integrity_check`.

## Troubleshooting

If a rebuild fails, inspect the diagnostic before retrying. The previous catalog remains available when failure occurs before replacement, but it has not been refreshed. A parsing failure is not authority to edit a preserved transcript. For a sidecar or lock refusal, investigate whether another client or builder is active; do not delete files merely to bypass the refusal. After abrupt termination, temporary files and a stale lock may require separately authorized cleanup. Atomic replacement does not guarantee recovery from every filesystem or power failure.

If an inspection target reports that the SQLite catalog does not exist, confirm the configured `DB` path. The inspection target will not create or rebuild the catalog; use the documented rebuild workflow only when a rebuild is separately intended.

If the database opens but search fails, confirm that `sessions_fts` exists:

```bash
sqlite3 -readonly -header -column "GC TEXT FILES/GC INDEX/gc_text_files.sqlite" \
  "SELECT type, name FROM sqlite_master WHERE name = 'sessions_fts';"
```

If a file does not appear in the database, confirm that it is under `GC TEXT FILES`, has a `.md` or `.txt` extension, and is not inside `GC TEXT FILES/GC INDEX`.

If metadata appears incomplete, inspect the source file and compare its metadata block to the parser-supported forms documented in `README.md`.

If timestamp data appears incomplete, inspect the source file for ISO 8601, RFC 2822, and Unix timestamp fields. Legacy files may have parseable timestamps while still being classified under a non-current `timestamp_convention_status`.


### Credential checks for historical evidence

The credential scanner distinguishes thirteen exact reviewed URL-text false positives from two separately approved historical-evidence exceptions. Each covers an identifier in a saved expired signed URL only when its archived path, complete Git-blob SHA-256, and identifier digest all match the reviewed configuration. It does not approve other identifiers, files, or changed evidence. The scanner checks staged or selected-tree bytes rather than the working copy and reports the two approval categories separately.

Do not alter immutable source evidence or bypass the scanner to resolve a failure. A different finding needs its own review. The focused credential tests and `make git-check` do not operate SQLite; publishing through the existing pre-push hook remains a separate operation with its own validation requirements. See the README section “Reviewed historical credential metadata” for the exact scope.

### Fixed GPT-6.2 Modernist Music relocation

The GPT-6.2 music-folder exception covers only `20261202-0031-ChatGPT-Modernist Music Explained.md` from `GC MUSIC` to `GC MUSIC - GENRES` in the same generation. Both Git blobs must match SHA-256 `c0fccdf44c3ef4930a54116d418c036bc43a3fde80511db99331e8ab19bd25c4`, retain the same regular-file mode, and satisfy the exact rename or paired deletion/addition checks.

### Fixed GPT-6 RTF template accession exception

Owner-authorized October 29, 2026: the Git safeguard recognizes only the two unused GPT-6 RTF templates named in `AUTHORIZED_RTF_RELOCATIONS` in `check_git_repository.py`. Their exact category source paths may relocate only into `GC ARCHIVE/GC 2026/GC SUPPLEMENTARY RESPONSE RECORDS OVERHAUL - 2026-10-26/SUPERSEDED GPT-6 RTF TEMPLATES/`, retaining the filenames. The iterative-refinement SHA-256 is `d9b7b9109341bd68065036dcc397cebfc34699d6eacfc4703c35c87299e5939e`; the pairwise-comparison SHA-256 is `df3f37d52f4d9f344ac72c11c1623abbe51831ebce56445ecde4c5d94d588b67`.

Both endpoint blobs must match the approved digest, use the same regular-file Git mode, and prove that the destination was absent before and the source absent afterward. The check accepts either an exact rename or its deletion/addition representation; no generic RTF, template, directory, or rename exception exists. Staged checks validate HEAD and indexed blobs and reject changed Git inputs during evaluation. Range checks resolve immutable tree IDs and use the same validation, including through the pre-push/CI ordinary-preservation path. Missing or unreadable proof fails closed. Git modes do not establish macOS immutable protection; verify `uchg` separately under canonical policy.

The exception does not permit subsequent modification, deletion, or relocation of these archive records. Other preservation rules, the Draft Runner exception, and the closed GPT-5.6 transition remain unchanged. This source-maintenance change does not alter extraction or schema and requires no SQLite operation. Passing checks does not authorize staging, committing, or pushing.
