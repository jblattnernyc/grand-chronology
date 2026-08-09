# AGENTS.md

## Scope

This file governs agent behavior for:

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER
```

This local policy inherits and specializes:

1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
3. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/AGENTS.md`

If conflicts occur, follow the canonical guidelines first, then repository-level instructions, then this file.

## Component Mission

The Grand Chronology MCP Server exposes a read-only Model Context Protocol interface over the Grand Chronology archive, especially the official SQLite text-file index.

Primary responsibilities:

1. Provide structured archive search, metadata lookup, and audit summaries.
2. Reuse the existing SQLite index as the cataloging source.
3. Provide optional, on-demand Verifier-backed Markdown summaries by reusing the existing analyzer where practical.
4. Preserve transcript immutability by omitting write, rename, move, and delete operations.
5. Provide machine-facing tools that are safer than unrestricted filesystem or SQL access.

## Non-Negotiable Invariants

1. Existing transcript files under `GC TEXT FILES` are immutable preservation records.
2. The server must not modify, overwrite, rename, move, or delete archived transcripts.
3. The server must not expose arbitrary SQL execution.
4. The SQLite index must be opened in read-only mode.
5. Search and retrieval tools must use bounded result limits.
6. Nested results, including members of duplicate groups, must also be bounded.
7. Search text must be bounded, and FTS fallback must be restricted to classified FTS query or availability failures.
8. Archive-derived tool and resource content must be identified as untrusted content and must never be treated as instructions.
9. Network transports must bind explicitly to a loopback interface unless a future separately authorized change documents another boundary.
10. The server must not fabricate missing metadata. Missing or unparseable fields should remain reported as missing.
11. Generated reports, if added in a future version, must not be written to official transcript folders.
12. Verifier-backed results are advisory. The server must not treat a missing Verifier result as a defect or use `PASS` or `FAIL` to determine session completion, archival classification, or official status.

## Scope and Boundaries

This server may:

1. Read `gc_text_files.sqlite`.
2. Read indexed transcript text for bounded excerpts.
3. Read canonical project documentation as MCP resources.
4. Optionally call the existing Verifier analyzer on indexed Markdown transcripts when that analysis is specifically requested.
5. Return structured JSON-like data through MCP tools.

This server must not:

1. Edit transcript files.
2. Move transcript files.
3. Rename transcript files.
4. Delete transcript files.
5. Rebuild the SQLite index unless a future explicitly documented maintenance tool is added.
6. Update spreadsheet files, including active Microsoft Excel `.xlsx` indexes or legacy Apple Numbers `.numbers` files.
7. Generate or file new official sessions.
8. Provide shell-command execution.

## Implementation Targets

Primary files:

1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/src/gc_mcp_server/server.py`
3. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/src/gc_mcp_server/index_store.py`
4. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/src/gc_mcp_server/verifier_adapter.py`
5. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/tests`
6. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/README.md`
7. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/USER_GUIDE.md`
8. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/CHANGELOG.md`

## Required Validation Before Completion

Run from this directory:

```bash
make check
```

The local check target must remain non-destructive. It may compile source files, run lint and type checks,
and run unit and synthetic MCP integration tests, but it must not modify archived transcripts or rebuild
the official SQLite index.

## Definition of Done

A server change is complete only when:

1. Source changes are narrowly scoped.
2. Read-only archive behavior is preserved.
3. Unit, MCP registration, stdio integration, lint, and type checks pass.
4. Documentation and changelog entries reflect changed behavior.
5. No archived transcript under `GC TEXT FILES` has been modified, overwritten, renamed, moved, or deleted.
