# Grand Chronology Non-35x35 Session Accounting - 2026-07-07

## Purpose

This folder contains analytical and accounting artifacts created during the July 7, 2026 Codex-assisted review of Grand Chronology sessions that appeared to deviate from the expected 35 USER / 35 ASSISTANT structure.

The folder exists to keep those investigative artifacts together under `GC ARCHIVE/GC 2026` rather than leaving derived audit sidecars in the active SQLite index package.

## Provenance

The files in this folder were produced during a focused audit of:

- non-35x35 session counts,
- Superpower ChatGPT inactive alternative branches,
- OpenAI export cross-references,
- older OpenAI export comparisons,
- GPT-OSS/Ollama local-run metadata behavior,
- intentional experimental placeholder-topic sessions,
- true protocol-error placement.

Several files were originally generated in:

```text
GC TEXT FILES/GC INDEX
```

They were later moved here because they are historical analytical/accounting artifacts, not active index-package source files.

## Current Tool Authority

Current authoritative tool behavior is governed by the updated Verifier and SQLite indexer, not by the earlier sidecar reports in this folder.

Relevant active tool files include:

```text
GC APPS/GC VERIFIER/gc_verifier.py
GC TEXT FILES/GC INDEX/build_gc_text_index.py
GC TEXT FILES/GC INDEX/gc_text_files.sqlite
```

As of the July 7, 2026 tool update:

- inactive Superpower `<details>` blocks whose summary begins `Alternative branch:` are excluded from active protocol counts;
- active `<details open>` current-branch material remains countable;
- Markdown role headings from `##` through `######` are recognized for role counting;
- local GPT-OSS/Ollama sessions may be metadata-complete without `AI-GENERATED TITLE` when required local runtime metadata is present;
- the SQLite index extraction rules version is `2026-07-07.1`.

## Archival Note

The files in this folder may contain references to their earlier working locations, including paths under `GC TEXT FILES/GC INDEX`. Those references are preserved as historical context and were not rewritten during the move.

Archived transcript files under `GC TEXT FILES` were not modified as part of this accounting cleanup.

## Contents

- `2026-7-7-Final_Non_35x35_Session_Accounting_Report.md`
- `2026-7-7-current_non_35x35_active_path_audit.csv`
- `2026-7-7-current_non_35x35_active_path_audit.md`
- `2026-7-7-Non_35x35_Context_Report.md`
- `2026-7-7-Grand_Chronology_Exception_Accounting_Addendum.md`
- `non_35x35_affected_sessions_chronological.csv`
- `non_35x35_affected_sessions_chronological.md`
- `non_35x35_openai_export_cross_reference.csv`
- `non_35x35_openai_export_cross_reference.md`
- `non_35x35_openai_export_comparison_2025_vs_2026.csv`
- `non_35x35_openai_export_comparison_2025_vs_2026.md`
- `non_35x35_openai_export_cross_reference_2025_older.csv`
- `non_35x35_openai_export_cross_reference_2025_older.md`
