# Grand Chronology Superpower–OpenAI Accounting Audit

## Purpose

This package is the additive, preservation-safe accounting audit authorized by John Blattner on August 3, 2026. It reconciles historical Superpower ChatGPT Markdown renditions with the July 21, 2026 official OpenAI export, the current 432-session corpus, the July 22 fidelity audit, and the completed four-record GPT-5.6 Mark Zhao transition.

## Source hierarchy

1. Official OpenAI conversation JSON from the verified ZIP.
2. Immutable Grand Chronology transcript renditions.
3. The completed transition manifest.
4. Current read-only SQLite and workbook state.
5. July 22 and migration-package records as corroborating historical evidence.

## Privacy and write boundary

The official ZIP is sensitive. The audit reads only `export_manifest.json` and `conversations-000.json` through `conversations-024.json`, streams them without extraction, and preserves no unrelated source content. Every generated artifact remains under this audit root. Sources are read-only.

## Reproduction

From the repository root, with the bundled workspace spreadsheet runtime available:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover   -s "GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT - 2026-08-03/tests" -v
PYTHONDONTWRITEBYTECODE=1 python3   "GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT - 2026-08-03/scripts/run_audit.py"
```

The audit program refuses writes outside this directory, validates repository and source gates before processing, reads workbooks without exporting or saving them, opens SQLite immutably, and recomputes source and artifact checksums.

## Artifacts

See `AUDIT_REPORT.md` for the conclusion and `results/` for the current-corpus, Superpower-reconciliation, unresolved-item, input-checksum, and artifact-checksum records. `logs/AUDIT_RUN_LOG.md` records the procedures and validation outcomes.
