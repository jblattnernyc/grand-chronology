# Changelog

## Unreleased

- December 2, 2026. Numbered transcript excerpts now support the exact exporter timestamp suffixes ` · gpt-6-thinking` and ` · gpt-6-2-thinking` alongside bare timestamps. Malformed suffixes still produce a transcript parsing error.

## 2026-09-16 — P-04 wording-only clarification

- Clarified server instructions and user documentation to distinguish saved index timestamp classifications from optional Verifier diagnostics and to preserve historical applicability and advisory status.
- Explained path-derived archive status, extraction completeness, and nullable Conversation ID limits, including header fallback and the absence of field-level provenance in the catalog value.
- Changed explanatory text only; executable logic, parsers, SQL, response fields, registration names, and component version remain unchanged. Validation was limited to source comparison and read-only review; project code and tests were not executed, and no database or transcript was opened.

## 2026-08-09 — 0.4.1

- Required every read-only SQLite connection to read `PRAGMA schema_version` after enabling query-only mode, forcing SQLite to validate database readability before executing an application-owned query.
- Normalized malformed-database handling across SQLite runtime versions so constant queries cannot bypass validation and malformed files reliably raise the established `IndexDatabaseError` with available SQLite diagnostics.
- Added regression coverage for schema-validation failure, error translation, and connection cleanup while preserving the read-only URI, query-only enforcement, public MCP contract, and application-owned parameterized queries.
- Synchronized component version metadata and documentation without changing the SQLite schema, extraction rules, official database, transcripts, workbooks, archived records, public edition, Git hooks, workflows, or unrelated components.

## 2026-08-09 — 0.4.0

- Advanced the Grand Chronology MCP Server component to version `0.4.0` while retaining Python 3.10 compatibility and the pinned `mcp==1.28.1` runtime dependency.
- Extracted read-only SQLite connection, query execution, row conversion, connection cleanup, and diagnostic translation into `ReadOnlyIndexDatabase`; `IndexStore._all()` and `IndexStore._one()` remain thin compatibility delegates.
- Extracted transcript path containment, SHA-256, source metadata, integrity comparison, and safe Verifier path resolution into `SourceIntegrityChecker` while preserving every existing integrity status and payload field.
- Retained `IndexStore` as the MCP service façade for validation, session selection, catalog listing, FTS5 search and classified `LIKE` fallback, excerpts, timestamp audits, protocol-error listing, and duplicate detection.
- Added `python -m gc_mcp_server` as a package entry point while preserving `run_gc_mcp_server.py`, the `gc-mcp-server` console declaration, CLI arguments, stdio default, loopback network host, and clean `KeyboardInterrupt` shutdown.
- Added the read-only static `gc://server/info` resource for the component version, installed MCP SDK version, selected and default transports, loopback host, access mode, and configured limits. The server does not alter FastMCP private attributes.
- Preserved the exact 14-tool contract, the original five static resources, the session metadata resource template, public schemas, parameters, defaults, responses, result ordering, bounds, error behavior, nullable Conversation IDs, parser behavior, and optional advisory Verifier semantics. Registration now totals 14 tools, six static resources, and one resource template.
- Expanded regression coverage for the frozen 0.3.1 contract, database read-only enforcement and cleanup, integrity statuses and path containment, entry points, server metadata, and synthetic stdio initialize/list/read-resource/call shutdown behavior.
- Left the SQLite schema, extraction rules, official database, transcripts, workbooks, archived records, public edition, Codex configuration, Git hooks, workflows, and all unrelated components unchanged.

## 2026-08-09 — 0.3.1

- Advanced the package to version `0.3.1` and patched the pinned MCP runtime dependency from `1.28.0` to `1.28.1`.
- Bounded search input to 500 characters, retained the 50-result search ceiling, centralized general list bounds, and bounded duplicate-group member lists to a default of 50 and maximum of 100.
- Preserved duplicate tool names and existing response fields while adding the optional `members_per_group` parameter and additive truncation metadata.
- Restricted FTS-to-`LIKE` fallback to classified invalid-query and FTS-unavailable cases, added machine-readable fallback reasons, and allowed unrelated SQLite errors to propagate.
- Added mandatory server instructions that classify all archive-derived content as untrusted data and prohibit following embedded instructions.
- Configured network transports explicitly for IPv4 loopback, retained stdio as the default, removed the instruction-dropping compatibility constructor, and handled `KeyboardInterrupt` as a clean shutdown.
- Added complete tool/resource registration assertions, result-bound and fallback tests, clean-shutdown coverage, a synthetic stdio MCP integration test, Ruff lint, and mypy type checking.
- Synchronized the component README, user guide, agent policy, dependency metadata, and maintenance commands without changing the launcher, resource names, SQLite schema, or read-only archive boundary.

## 2026-08-03

- Exposed nullable `conversation_id` in direct metadata, list, search, timestamp-review, protocol-error, and duplicate-group session results through the shared result-column definitions.
- Added bounded optional exact canonical Conversation ID filters to `gc_list_sessions` and `gc_search_sessions` without adding a write path or arbitrary SQL.
- Added synthetic filter, result, and validation tests and advanced the package version to `0.3.0`.

## 2026-07-31

- Added backward-compatible Mark Zhao / ChatGPTExporter.com `6.8.1` parsing for the verified metadata header and timestamped Prompt/Response exchange structure.
- Added conservative source conversation URL and UUID extraction; response-fragment coalescing; thought and inactive-branch exclusion; active-branch preservation; and explicit refusal of mixed, malformed, orphaned, incomplete, or ambiguous structures.
- Added synthetic regression coverage without copying private transcript content and preserved legacy text, Superpower Markdown, local GPT-OSS/Ollama, visible-link, Markdown, Unicode, and prompt-adjacency behavior.
- Advanced the package version to `0.2.0`; parser acceptance remains read-only and does not prove official status, factual correctness, source fidelity, or archival authorization.

## 2026-07-23

- Clarified that Verifier-backed MCP analysis is optional and on demand.
- Documented that Verifier `PASS` and `FAIL` results are advisory and do not determine session completion, archival classification, indexing, retention, or official status.
- Updated the machine-facing MCP tool description and regression coverage so AI clients receive the Verifier's optional and advisory status directly through tool metadata.

## 2026-07-09

- Added per-session index-versus-disk integrity reporting for direct metadata, excerpt, body, metadata-resource, and Verifier-backed retrieval responses.
- Added SHA-256, byte-size, and modification-time comparisons that distinguish current records, metadata-only changes, content changes, missing sources, unreadable sources, and paths outside `GC TEXT FILES`.
- Propagated the Verifier's source SHA-256 and added Verifier-versus-index and Verifier-versus-disk checksum statuses to transcript verification results.
- Changed prompt-response lookup to require chronological adjacency, preventing a missing response from shifting later assistant messages onto the wrong prompt.
- Added prompt-level pairing status and transcript-level diagnostics for missing adjacent responses and orphan assistant messages.
- Changed prompt-number validation to reject values outside Prompt #1 through Prompt #35 instead of clamping them.
- Expanded unit coverage from 8 to 17 tests for source integrity, malformed pairing, split assistant exports, invalid prompt numbers, and Verifier checksum propagation.
- Updated dated acceptance examples to the July 9, 2026 index count of 428 sessions.

## 2026-06-23

- Added the initial read-only Grand Chronology MCP Server application.
- Added SQLite index tools for metadata lookup, corpus summaries, session listing, full-text search, timestamp audits, protocol-error listing, duplicate timestamp detection, duplicate checksum detection, and bounded transcript excerpts.
- Added a Verifier adapter for compact read-only Markdown transcript verification summaries.
- Added MCP resources for canonical guidelines, repository agent instructions, index schema, index metadata, timestamp summaries, and session metadata.
- Added local Makefile checks, unit tests, dependency metadata, and user-facing documentation.
- Installed and pinned the local MCP runtime dependency to `mcp==1.28.0`.
- Added an MCP registration smoke test for expected tools, static resources, and the parameterized session metadata resource template.
- Updated session-selector tool schemas to accept numeric ids as either integers or strings for MCP clients that coerce numeric arguments.
- Fixed Verifier adapter module loading so Python dataclasses resolve correctly when the Verifier is imported dynamically.
- Validated the server with MCP Inspector CLI using the local stdio transport.
- Added the server to Codex as `grand_chronology` in `~/.codex/config.toml` with read-only tool calls preapproved for this server.
- Verified Codex could call `gc_get_index_metadata` and return the then-current June 23, 2026 values `session_file_count: 416` and `access_mode: read_only`.
