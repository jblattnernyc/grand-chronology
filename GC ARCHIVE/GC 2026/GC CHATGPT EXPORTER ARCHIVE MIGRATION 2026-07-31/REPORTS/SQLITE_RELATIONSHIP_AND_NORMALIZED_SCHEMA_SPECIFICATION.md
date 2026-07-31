# SQLite Relationship and Normalized-Schema Specification

## Status and Boundary

This is a planning specification. It does not authorize or implement a database, schema, query, indexer, parser, test, or documentation change.

## Established Current State

- Database: `GC TEXT FILES/GC INDEX/gc_text_files.sqlite`
- Schema version: 4
- Extraction rules: `2026-07-07.1`
- Indexed rows: 432
- Filesystem reconciliation: 432 exact relative-path, byte-count, and SHA-256 matches
- Access used for Phase 1: SQLite URI `mode=ro&immutable=1`, `PRAGMA query_only=ON`
- Sidecars before and after inspection: none

The current `sessions` table models one physical `.md` or `.txt` file as one session row. `relative_path` and `absolute_path` are unique. The stored body, metadata, path, size, modification time, checksum, and turn counts therefore describe a physical rendition, even though the row is named a session.

`sessions_fts` is an external-content FTS5 table keyed to `sessions.id` and indexes topic, conversation title, AI-generated title, filename, and the complete body. If two renditions of one logical session were inserted as two current rows, both would appear as separate search results and corpus counts unless a preference layer intervened.

## Current Parsing and Extraction Assumptions

The index builder recognizes Markdown role headings `USER`, `YOU`, `ASSISTANT`, `CHATGPT`, and `THOUGHTS` at heading depths 2–6. It ignores inactive alternative-branch `<details>` blocks and coalesces consecutive assistant fragments for turn counts. Legacy text uses `>> USER:` and `>> ASSISTANT:`.

The URL extractor expects a ChatGPT URL on a standalone line and retains the entire nonwhitespace suffix. It does not provide a normalized conversation UUID field. Phase 1’s stricter manifest extraction recognizes only complete UUIDs under supported ChatGPT conversation/share URL paths.

Timestamp and metadata extraction are tailored to Grand Chronology Prompt #35 and historical preserved formats. The current database has 35 current-convention timestamps, 74 transitional pre-Unix timestamps, and 323 other legacy partial timestamps.

## Why Mark Zhao Files Are Not Drop-In Compatible

Mark Zhao 6.8.1 uses `Prompt:` and `Response:` message headings rather than the current Grand Chronology `USER`/`ASSISTANT` heading vocabulary. The current turn parser would therefore return incorrect or zero message counts unless adapted. A Markdown-formatted conversation link may also fail the present standalone-line URL rule. Inserting a new Mark rendition as another current `sessions` row would double-count the logical conversation, duplicate full-text results, and leave preference and lineage unstated.

The fidelity evidence supports Mark Zhao for visible narrative and citations under the adopted controls, but format fidelity alone does not supply logical-session, branch-snapshot, migration-event, or preferred-rendition semantics.

## Proposed Normalized Model

The following names are conceptual and require later owner-approved schema design.

### `logical_sessions`

One row per Grand Chronology scholarly session. Proposed fields: stable logical-session ID; lifecycle status; topic and collection classification; official/draft/protocol-error state; creation and retirement audit fields; identity-resolution status; owner-decision reference; and integrity version. No conversation UUID is required because local or unresolved sessions also exist.

### `renditions`

One row per immutable physical or preserved logical rendition. Proposed fields: rendition ID; format; exporter/provider and version; original and current path; filename; byte count; SHA-256; preservation state; source-format parser version; message counts; fidelity status; citation status; Prompt #35 metadata status; creation/export evidence; and immutable-event record. Physical paths and checksums receive uniqueness rules appropriate to preserved copies, not a universal single-path identity rule.

### `session_rendition_relationships`

Connects logical sessions and renditions. Proposed fields: logical-session ID; rendition ID; relation type; identity evidence; confidence; resolution state; effective time; owner-decision reference; and supersession note. It must support unresolved provisional links without treating them as accepted identity. An accepted rendition ordinarily belongs to one logical session, but the relationship table permits controlled review before resolution.

### `source_conversations`

One row per known hosted source conversation or other provider source. Proposed fields: provider; normalized conversation UUID when present; source title evidence; source-created-time evidence; current-access status with observation date and authority; source account/context boundary; and evidence locator. Current accessibility must never be inferred from historical data.

### `source_branch_snapshots`

Separates branch from conversation identity. Proposed fields: snapshot ID; source-conversation ID; provider branch identifier when available; branch ancestry evidence; observation/export time; visible-message-sequence hash; branch-state status; regenerated-answer indicator; comparison evidence; and unresolved branch note.

### `migration_events`

One immutable row per authorized attempt. Proposed fields: event ID; authorization record; exact population manifest and its hash; exporter identity/version; source conversation and branch snapshot; preflight outcome; export hash/bytes; review outcome; failure retention; placement outcome; rollback status; timestamps; operator; and incident/decision references.

### `preferred_renditions`

One effective preferred rendition per logical session. Proposed fields: logical-session ID; rendition ID; preference reason; owner authority; effective time; rollback predecessor; validation status; and preference generation. Preference changes are additive events; they do not delete or rewrite historical renditions.

## Search and Retrieval Requirements

1. Default corpus counts and search results must count logical sessions once.
2. Default full-text search must index or filter to the effective preferred rendition only.
3. A separate historical-rendition search must permit explicit retrieval of preserved Superpower, TXT, Mark Zhao, GPT-OSS/Ollama, and other renditions.
4. Search results must disclose logical-session ID, preferred rendition ID, source-format class, checksum, and whether historical renditions exist.
5. Preference changes must support deterministic FTS refresh without altering rendition bytes.
6. Unresolved identity records must not enter the preferred logical-session index as confident duplicates.

One viable implementation is a materialized `preferred_rendition_search` table or FTS table rebuilt from an owner-approved preferred-rendition view. Another is a rendition FTS table joined through an effective-preference table at query time. The choice requires performance testing and an owner-approved schema.

## Integrity Constraints

- Lowercase 64-hex SHA-256 and nonnegative byte count are mandatory for accepted renditions.
- Paths must be normalized as repository-relative records while preserving original absolute-path evidence separately.
- Conversation UUIDs, when present, must be syntactically validated and unique per provider; unresolved values remain null with explicit status fields.
- Branch snapshots require independent identity and must not default to the conversation UUID.
- Exactly one effective preferred rendition may exist per logical session.
- Every preference must reference an accepted relationship and validated rendition.
- Migration events and preference changes are append-only.
- Deletion cascades are inappropriate for preserved renditions, migration events, source evidence, or decisions.

## Duplicate-Counting Controls

During any transition, the existing `sessions` table must not be populated with both old and new renditions as if they were independent logical sessions. A compatibility view may temporarily preserve the existing API while selecting preferred renditions. Corpus totals, workbook totals, topic totals, duplicate checks, MCP results, and NLP retrieval must all be regression-tested against the approved logical count of 432 unless a later authorized corpus addition changes that count.

## Migration Path—Specification Only

1. Approve identity, branch, preference, and pathname policies.
2. Approve a versioned normalized schema and data-migration plan.
3. Add offline fixtures and parser tests, including Mark `Prompt`/`Response` headings.
4. Build a temporary generated database outside preservation sources.
5. Reconcile every normalized record with this Phase 1 baseline.
6. Validate default logical count, preferred-only FTS, historical retrieval, integrity, and rollback.
7. Only after separate authorization, replace the generated index through its established rebuild workflow.

Stop on any identity ambiguity, checksum mismatch, duplicate logical count, missing historical rendition, broken legacy parser, sidecar/write outside the generated database workflow, or preference that lacks explicit authority.
