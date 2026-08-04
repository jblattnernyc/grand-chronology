# Grand Chronology MCP Server

## Purpose

The Grand Chronology MCP Server provides a read-only Model Context Protocol interface for the Grand Chronology archive. It exposes structured tools and resources for archive search, metadata inspection, nullable Conversation ID retrieval and exact filtering, timestamp auditing, duplicate detection, bounded transcript retrieval, source-file integrity checks, and optional Verifier-backed Markdown transcript summaries.

The server is designed for AI-agent use. It gives agents a controlled project-specific interface instead of relying on unrestricted filesystem traversal, arbitrary SQL, or ad hoc parsing.

## Read-Only Archive Policy

Archived transcript files under `GC TEXT FILES` are immutable preservation records. This server may read, search, excerpt, verify, and report on indexed transcripts, but it must not modify, overwrite, rename, move, or delete them.

The server opens the SQLite index in read-only mode and does not expose arbitrary SQL execution.

## Transcript Format Compatibility

Prompt-level retrieval preserves legacy text, Superpower Markdown, and local GPT-OSS/Ollama behavior and also recognizes the verified Mark Zhao / ChatGPTExporter.com `6.8.1` metadata header and timestamped `## Prompt:` / `## Response:` exchanges. For Mark files, one unambiguous source conversation URL and UUID are required. Legitimate response fragments remain attached to the preceding prompt; thoughts and closed inactive alternatives are excluded; open active branches remain included.

Malformed, mixed, orphaned, incomplete, or identity-ambiguous Mark structures fail explicitly instead of shifting prompt-response associations. Parsing is read-only and preserves visible links, citations, Markdown, Unicode, and source bytes. Parser acceptance does not establish official status, factual correctness, source fidelity, or archival authorization.

## Optional Verifier-Backed Analysis

The `gc_verify_transcript` tool is an optional, on-demand advisory capability. Its `PASS` or `FAIL` result describes how a selected Markdown file compares with the Verifier's current rules. The result does not determine session completion, archival classification, indexing, retention, or official status, and the absence of a Verifier-backed result is not a defect.

## Location

```text
GC APPS/GC MCP SERVER
```

Primary entry point:

```text
run_gc_mcp_server.py
```

Package source:

```text
src/gc_mcp_server
```

## Data Sources

The server reads:

| Source | Purpose |
| --- | --- |
| `GC TEXT FILES/GC INDEX/gc_text_files.sqlite` | Primary session catalog, metadata, search text, checksums, and timestamp classifications. |
| `GC APPS/GC VERIFIER/gc_verifier.py` | Optional read-only Markdown transcript verification summaries. |
| `GC_GUIDELINES.md` | Canonical methodology resource. |
| `AGENTS.md` | Repository-level agent instructions resource. |
| `GC TEXT FILES/GC INDEX/gc_schema.sql` | SQLite schema resource. |

## Installation

Install the MCP dependency in the Python environment used to run the server:

```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER"
python3 -m pip install -r requirements.txt
```

The current pinned runtime dependency is:

```text
mcp==1.28.0
```

For editable package installation:

```bash
python3 -m pip install -e .
```

## Running

Run over stdio:

```bash
python3 "GC APPS/GC MCP SERVER/run_gc_mcp_server.py"
```

Run from this directory:

```bash
make run
```

Run with Streamable HTTP transport:

```bash
python3 "GC APPS/GC MCP SERVER/run_gc_mcp_server.py" --transport streamable-http
```

Optional overrides:

```bash
python3 "GC APPS/GC MCP SERVER/run_gc_mcp_server.py" \
  --project-root "/Users/john-blattner/Documents/GRAND CHRONOLOGY" \
  --index-db "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/gc_text_files.sqlite"
```

Environment variable overrides are also supported:

```text
GC_MCP_PROJECT_ROOT
GC_MCP_INDEX_DB
```

## Generic MCP Client Command

For a local stdio MCP client, configure the client to run:

```text
Command: python3
Arguments:
  /Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py
```

Use client-specific documentation for the exact configuration-file location and schema. The command above is the stable project-side entry point.

## Codex Configuration

Codex is the first configured production host for this server. The user-level Codex configuration lives at:

```text
~/.codex/config.toml
```

Configured server entry:

```toml
[mcp_servers.grand_chronology]
command = "python3"
args = ["/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py"]
startup_timeout_sec = 30
tool_timeout_sec = 120
default_tools_approval_mode = "approve"
```

Verify from the repository root:

```bash
codex mcp get grand_chronology
codex mcp list
```

Run a minimal Codex acceptance check:

```bash
codex exec --ephemeral --skip-git-repo-check \
  -C "/Users/john-blattner/Documents/GRAND CHRONOLOGY" \
  -c mcp_servers.linear.enabled=false \
  "Use the grand_chronology MCP server. Call gc_get_index_metadata and report only the session_file_count and access_mode. Do not inspect the filesystem."
```

Expected result as of July 31, 2026:

```text
session_file_count: 432
access_mode: read_only
```

The `linear` override in the acceptance command only suppresses unrelated OAuth noise from the separately configured Linear MCP server. It does not change the Grand Chronology MCP configuration.

## MCP Inspector Acceptance Test

The official Inspector can test the server before it is used through Codex. On this machine, `npx` was not available, so Inspector was run through the bundled Codex `pnpm` and Node runtime.

Temporary Inspector setup:

```bash
rm -rf /tmp/gc-mcp-inspector
mkdir -p /tmp/gc-mcp-inspector
cd /tmp/gc-mcp-inspector
PATH="/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin:$PATH" \
  /Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/pnpm \
  add @modelcontextprotocol/inspector commander
```

List tools:

```bash
cd /tmp/gc-mcp-inspector
PATH="/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin:$PATH" \
  /Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/pnpm \
  exec mcp-inspector \
  python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py" \
  --cli --transport stdio --method tools/list
```

Call representative tools:

```bash
PATH="/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin:$PATH" \
  /Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/pnpm \
  exec mcp-inspector \
  python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py" \
  --cli --transport stdio --method tools/call \
  --tool-name gc_get_index_metadata

PATH="/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin:$PATH" \
  /Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/pnpm \
  exec mcp-inspector \
  python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py" \
  --cli --transport stdio --method tools/call \
  --tool-name gc_search_sessions \
  --tool-arg query="inflationary epoch" limit=2
```

## Tools

The server exposes these read-only tools:

| Tool | Purpose |
| --- | --- |
| `gc_get_index_metadata` | Return SQLite index build metadata and read-only access status. |
| `gc_get_corpus_summary` | Return archive-status, source-format, and metadata-quality counts. |
| `gc_list_topic_folders` | List indexed topic folders and counts. |
| `gc_list_generation_folders` | List generation folders and counts. |
| `gc_list_sessions` | List sessions by safe filters, including an optional exact canonical `conversation_id`. |
| `gc_search_sessions` | Search indexed sessions with SQLite FTS5, bounded results, and an optional exact canonical `conversation_id` filter. |
| `gc_get_session_metadata` | Return metadata, including nullable `conversation_id`, and index-versus-disk integrity status by numeric session id or relative path. |
| `gc_get_session_excerpt` | Return bounded indexed transcript text or a chronologically adjacent prompt-response pair, with integrity status. |
| `gc_audit_timestamp_conventions` | Summarize timestamp convention classifications. |
| `gc_list_sessions_requiring_timestamp_review` | List sessions not classified under the current timestamp convention. |
| `gc_list_protocol_errors` | List indexed protocol-error sessions. |
| `gc_find_duplicate_timestamps` | Find duplicate ISO 8601 timestamps. |
| `gc_find_duplicate_checksums` | Find duplicate source-file checksums. |
| `gc_verify_transcript` | Optionally run the existing Verifier analyzer on an indexed Markdown transcript, return an advisory result, and compare its source checksum with the index. |

## Resources

The server exposes these resources:

| Resource | Purpose |
| --- | --- |
| `gc://guidelines` | Canonical Grand Chronology methodology. |
| `gc://agents` | Repository-level agent instructions. |
| `gc://index/schema` | SQLite index schema. |
| `gc://index/metadata` | Index metadata as JSON. |
| `gc://audit/timestamp-summary` | Timestamp convention summary as JSON. |
| `gc://session/{session}/metadata` | Metadata for an indexed session as JSON. |

## Direct Retrieval Integrity

Direct per-session retrieval through `gc_get_session_metadata`, `gc_get_session_excerpt`, and the session metadata resource includes a `source_integrity` object. Verification results include the same object, the Verifier's `source_sha256`, `verifier_vs_index_checksum_status`, and `verifier_vs_disk_checksum_status`.

The integrity object compares the indexed checksum, byte size, and modification time with the immutable source file currently on disk. Important fields are:

| Field | Meaning |
| --- | --- |
| `status` | `current`, `metadata_changed`, `content_changed`, `checksum_unavailable`, `missing`, `unreadable`, or `outside_text_root`. |
| `content_current` | Whether the indexed SHA-256 matches the source file on disk. |
| `index_record_current` | Whether checksum, byte size, and modification time all match. |
| `checksum_status` | Direct SHA-256 comparison status. |
| `size_status` | Indexed-versus-disk byte-size status. |
| `modified_time_status` | Indexed-versus-disk modification-time status. |

Excerpt text is returned from the SQLite index's `body_text`, while Verifier analysis reads the source file on disk. A `content_changed` result therefore means the indexed excerpt may be stale. The MCP server reports this condition but never rebuilds or modifies the index.

Relevant metadata, list, and search results expose the nullable `conversation_id` catalog field. The list and search filters require the exact lowercase, hyphenated UUID and use parameterized equality rather than inference or partial matching. List and search calls remain bounded, index-only operations; they do not hash every returned file. Use direct session metadata or excerpt retrieval when a disk comparison is required.

## Prompt Pairing Rules

Prompt-specific excerpts accept only Prompt #1 through Prompt #35. Values outside that range are rejected rather than clamped.

The parser numbers USER prompts chronologically and associates a response only when the immediately following normalized message is an ASSISTANT message. It does not independently number all USER and ASSISTANT messages. Consequently, a missing response does not shift a later assistant response onto the wrong prompt. Prompt-specific results include `pairing_status` and transcript-level `pairing_diagnostics` for missing adjacent responses and orphan assistant messages.

## Local Maintenance

Run non-destructive checks:

```bash
make check
```

The check target verifies paths, documentation strings, Python compilation, unit tests, and MCP tool/resource registration when the `mcp` package is installed. It does not launch a long-running server, rebuild the SQLite index, or modify archived transcripts.

## Design Limits

The first version intentionally omits write operations. Future write-capable tools, if ever added, should be limited to explicitly safe locations such as generated reports outside official transcript folders and should require separate documentation and validation rules.
