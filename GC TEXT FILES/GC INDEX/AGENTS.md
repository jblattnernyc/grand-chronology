# AGENTS.md

## Scope

This document defines operating standards for AI agents and contributors working in:

```text
GC TEXT FILES/GC INDEX
```

This directory contains the local SQLite index package for Grand Chronology session files archived under `GC TEXT FILES`. It includes the generated database, schema, index builder, saved SQL queries, local Makefile, and index-specific documentation.

## Authority

Use the following authority order:

1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
3. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/AGENTS.md`
4. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/README.md`
5. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/USER_GUIDE.md`
6. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/CHANGELOG.md`

If this document conflicts with the canonical project guidelines or repository-level agent instructions, the higher-level document takes precedence.

## Purpose of This Directory

The index package exists to make archived Grand Chronology session files searchable, auditable, and easier to inspect across folders.

The primary indexed sources are `.md` and `.txt` session files under `GC TEXT FILES`. The SQLite database is a generated catalog derived from those source files.

## Read-Only Source Transcript Policy

Archived `.md` and legacy `.txt` transcript files under `GC TEXT FILES` are immutable preservation records. Index package work may read, parse, checksum, catalog, and search those files, but it must not modify, overwrite, rename, move, or delete them. Generated index artifacts may be rebuilt inside `GC TEXT FILES/GC INDEX`; that generated-file workflow does not authorize changes to source transcript files elsewhere under `GC TEXT FILES`.

## Core Principles

1. Preserve archival integrity. Do not modify, overwrite, rename, move, or delete archived session transcripts while working on this index.
2. Treat source session files as the authoritative records.
3. Treat `gc_text_files.sqlite` as a reproducible generated catalog.
4. Prefer deterministic parsing over manual correction.
5. Do not fabricate missing metadata. If metadata is absent or unparseable, leave the field blank and record the gap through existing quality fields.
6. Keep legacy `.txt` sessions accounted for alongside Markdown sessions.
7. Keep documentation synchronized with user-facing behavior.
8. Use formal, professional American English in documentation and changelog entries.
9. Treat tracked `GC ARCHIVE` files as append-only historical evidence. Git-safeguard work may checksum and validate them but must not modify, rename, move, or delete them. The safeguard recognizes the exact owner-authorized relocation of the three former Draft Runner paths to `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER`; it also recognizes only the two fixed, owner-authorized GPT-6 unused RTF template accessions documented in README.md, constrained by exact source/destination paths, both blob SHA-256 values, unchanged regular-file modes, and verified relocation state. It must reject every other archive modification, deletion, renaming, or movement, including later changes to those accessioned templates.
10. Keep the ordinary immutability guard controlling by default. Never broaden the GPT-5.6 exceptional validator beyond its exact four-entry population, required central manifest, protected branch, identity, review, checksum, workbook, path, and commit proofs.
11. Reject tracked content in noncanonical top-level `GC ` project workspaces. Such workspaces remain mutable and untracked at their active paths; a completed workspace becomes eligible only as a new addition under its approved `GC ARCHIVE/GC YYYY` accession destination.
12. Reject archive content outside a `GC YYYY` year directory, archive symbolic links, case-only tracked-path collisions, and ineligible dependencies, caches, bytecode, application bundles, disk images, or other application build products. Do not weaken ordinary archive immutability while enforcing accession eligibility.

## File Responsibilities

| File | Responsibility |
|---|---|
| `build_gc_text_index.py` | Rebuilds the SQLite database from session files and applies metadata extraction rules. |
| `gc_schema.sql` | Defines the database schema. |
| `gc_queries.sql` | Provides saved recurring queries for inventory, audit, search, and review. |
| `gc_text_files.sqlite` | Generated database catalog. |
| `Makefile` | Provides local maintenance, validation, and cleanup commands. |
| `.gitignore` | Excludes the reproducible generated catalog and transient local artifacts while keeping canonical source visible. |
| `check_git_repository.py` | Enforces private-repository scope, active-workspace exclusion, archive-accession eligibility, and append-only preservation for archived transcripts and `GC ARCHIVE`, including the narrow exact Draft Runner relocation safeguard. |
| `validate_gpt56_transition.py` | Enforces the closed, later-authorized central-manifest exception for exactly four GPT-5.6 records; it does not perform migration. |
| `check_committed_credentials.py` | Scans committed or staged content for high-confidence credential patterns with a narrow digest allowlist for reviewed false positives. |
| `test_git_repository.py` | Tests Git scope and transcript safeguards. |
| `test_validate_gpt56_transition.py` | Uses synthetic records to prove the exact transition pass and every refusal class. |
| `test_committed_credentials.py` | Tests credential detection and exact false-positive handling. |
| `run_git_recovery_test.py` | Creates, validates, and removes an isolated recovery clone of the private repository. |
| `test_git_recovery.py` | Tests recovery safety and validation logic without using the network. |
| `README.md` | Technical reference for the index package. |
| `USER_GUIDE.md` | Practical user-facing guide for common index operations. |
| `CHANGELOG.md` | Chronological record of notable index changes. |
| `AGENTS.md` | Operating standard for agents and contributors in this directory. |

## Change Control

When changing metadata parsing behavior:

1. Update `EXTRACTION_RULES_VERSION` in `build_gc_text_index.py`.
2. Rebuild `gc_text_files.sqlite`.
3. Run `make check`.
4. Review metadata-quality and metadata-gap summaries.
5. Update `README.md` or `USER_GUIDE.md` if user-facing behavior changed.
6. Add a `CHANGELOG.md` entry.

When changing the database structure:

1. Update `gc_schema.sql`.
2. Update `SCHEMA_VERSION` in `build_gc_text_index.py`.
3. Rebuild `gc_text_files.sqlite`.
4. Run `make check`.
5. Update schema documentation in `README.md`.
6. Update affected saved queries in `gc_queries.sql`.
7. Add a `CHANGELOG.md` entry.

When changing saved queries:

1. Keep queries readable and explicitly ordered where practical.
2. Prefer explicit column lists over `SELECT *`.
3. Run `make queries` or the specific query being edited.
4. Update `README.md` or `USER_GUIDE.md` if the query is user-facing.
5. Add a `CHANGELOG.md` entry for substantive changes.

When changing documentation only:

1. Keep terminology consistent across `README.md`, `USER_GUIDE.md`, and `CHANGELOG.md`.
2. Do not rebuild the database unless documentation changes accompany a code, schema, or source-file change.
3. Add a `CHANGELOG.md` entry for new documentation files or substantive documentation changes.

## Metadata Parsing Standards

Metadata extraction must be conservative and reproducible.

Use parser rules only when the source text contains a clear signal, such as:

- Current Markdown metadata labels.
- Legacy text metadata labels.
- Compact legacy timestamp metadata.
- First canonical user prompt for topic fallback.
- Existing filename, path, and checksum information.

Do not infer personal, model, title, or timestamp metadata from project context alone. A missing field should remain missing unless the file itself contains a parseable value or a documented deterministic fallback applies.

## Timestamp Standards

The index records both a broad timestamp convention field and detailed Verifier-aligned timestamp status fields.

The broad `timestamp_convention` field may contain:

- `current`
- `legacy_or_partial`
- `missing`

The detailed `timestamp_convention_status` field may contain:

- `current`
- `transitional_pre_unix_timestamp`
- `transitional_fractional_iso8601`
- `legacy_mixed_offset_iso8601`
- `legacy_partial_timestamp`
- `legacy_text_only_timestamp`
- `missing_timestamp`
- `unrecognized_timestamp`

Do not reclassify legacy timestamps as current unless they satisfy the current timestamp convention implemented by the parser. Preserve the distinction between historical timestamp formats, detailed convention classifications, and current timestamp metadata conventions for newly created official sessions.

## Database Standards

1. Rebuild the database through `build_gc_text_index.py` or the Makefile target that invokes it.
2. Do not manually edit `gc_text_files.sqlite` as a substitute for changing the schema, parser, or source files.
3. Preserve full-text search support through `sessions_fts`.
4. Preserve checksum generation for source-file change detection.
5. Preserve both Markdown and legacy text indexing unless a documented project-methodology change requires otherwise.

## Validation Commands

Run from the repository root:

```bash
make -C "GC TEXT FILES/GC INDEX" check
```

Run from this directory:

```bash
make check
```

Useful targeted commands:

```bash
make validate
make metadata
make quality
make gaps
make timestamps
make duplicate-paths
```

Use `make rebuild-check` after code, parser, or schema changes, after new session files are added through the official archival workflow, or after an approved external archival reorganization requires a fresh database build.

## Generated and Disposable Files

The local `.gitignore` excludes the reproducible `gc_text_files.sqlite` catalog, Python caches, SQLite sidecar files, backup files, and scratch export folders. Rebuild the database locally through the documented workflow; do not force-add it to Git.

Do not ignore or remove the following canonical package files without explicit instruction:

- `gc_schema.sql`
- `gc_queries.sql`
- `build_gc_text_index.py`
- `check_git_repository.py`
- `check_committed_credentials.py`
- `test_build_gc_text_index.py`
- `test_git_repository.py`
- `test_committed_credentials.py`
- `run_git_recovery_test.py`
- `test_git_recovery.py`
- `README.md`
- `USER_GUIDE.md`
- `CHANGELOG.md`
- `AGENTS.md`
- `Makefile`

## Definition of Done

A change in this directory is complete when:

1. The intended file edits are complete and narrowly scoped.
2. Required version fields have been updated when applicable.
3. The database has been rebuilt when applicable.
4. `make check` passes, or any inability to run it is documented.
5. `README.md`, `USER_GUIDE.md`, and `CHANGELOG.md` are updated when user-facing behavior changes.
6. No archived session transcript has been modified, overwritten, renamed, moved, or deleted.
7. `make source-check` passes in a clean source checkout, and `make rebuild-check` passes when database-dependent validation is required.
8. Recovery-utility changes pass their network-independent regression tests; when explicitly authorized, `make recovery-test` also completes and removes its temporary clone.
