# Maintenance, validation, and recovery

Read only the sections relevant to the authorized task, together with applicable component instructions. GC NLP and all GC Autorunner development are paused by owner direction; do not edit, execute, test, or reactivate them as part of other maintenance. Historical ceased or inactive dispositions remain historical evidence. A later explicit owner instruction is required to resume their work.

### Work on the SQLite index

- Read `GC TEXT FILES/GC INDEX/AGENTS.md` completely.
- Treat transcripts as authoritative sources and the SQLite database as a reproducible generated catalog.
- Extract metadata conservatively; never fabricate missing values.
- Keep `conversation_id` nullable. Prefer a canonical Prompt #35 value and use a directly parsed Mark Zhao header UUID only when the Prompt #35 field is absent; do not let absence change historical metadata-quality behavior.
- Preserve `.md` and legacy `.txt` coverage, SHA-256 checksums, FTS search, and timestamp classifications.
- Update schema or extraction-rule versions and documentation when required by the index change-control contract.
- Prefer `make index-source-check` for source validation and `make index-rebuild-check` when an approved rebuild is required.

### Work on applications

Respect component boundaries:

- Runner: canonical prompt generation, Prompt #35 preparation, and session state
- Private Draft Runner: the explicitly owner-authorized six-prompt draft profile at `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER`, with separate personal state, draft-only classification, and no external-service operation
- Verifier: optional structural and metadata auditing
- NLP: grounded retrieval and citation-backed answers over selected transcripts
- MCP server: bounded, read-only archive access

Do not move responsibilities between components without explicit authorization and synchronized documentation. Preserve public entry points and compatibility where practical.

### Work on Git recovery or safeguards

- Read `GIT_RECOVERY.md` and the index-package recovery instructions completely.
- Run `make git-check` before a commit when committing is explicitly authorized.
- Run `make recovery-test` only as an explicit network operation from a clean, synchronized `main` checkout.
- Treat the private Git remote as the required recovery layer for committed and pushed `GC ARCHIVE` contents and paths; project policy does not require a separate external or metadata-preserving backup of that tree. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps. Do not claim metadata-complete recovery or remote protection for unpushed archive additions.
- Never treat Git as a complete backup of excluded trees such as `GC PUBLIC EDITION`.
- Never broaden a recovery test into permission to push, tag, or change remote settings.

## Validate proportionately

Choose the smallest checks that establish the requested result within the applicable authorization. Non-destructive checks are not necessarily read-only:

- **Read-only inspection:** Use scoped document or filesystem inspection and explicitly read-only catalog access. Confirm that the catalog exists before querying it; do not create or rebuild it as part of an inspection. Do not assume `make index-quality`, `make index-gaps`, or `make index-timestamps` is strictly read-only: inspect opening behavior and prerequisites, because an ordinary SQLite invocation can create a missing catalog.
- **Source-maintenance checks:** `make check`, `make index-source-check`, and `make index-check` may create caches or temporary test artifacts; `make index-check` also requires an existing catalog. Check the selected targets for Git or database operations and run only those permitted by the task.
- **Git safeguards:** Run `make git-check` only when Git inspection is permitted; it does not authorize a commit or push.
- **Rebuilds:** Use `make index-rebuild-check` only under applicable rebuild authority. A missing catalog does not itself authorize a rebuild.

Run the Verifier GUI only when the user expressly requests it or chooses it as an optional aid. Run other GUI applications, interactive NLP sessions, database rebuilds, packaging, or network recovery only when the task requires them. Report skipped dependencies and untested surfaces explicitly.

For archive-wide audits, reconcile at least:

- Filesystem transcript count against SQLite session count
- Duplicate checksums and duplicate ISO timestamps
- Topic-folder classification against canonical protocol requirements
- Spreadsheet filename records against existing files
- Current versus historical timestamp conventions
- Git and filesystem immutability protections

