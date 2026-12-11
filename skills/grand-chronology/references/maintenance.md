# Maintenance, validation, and recovery

Read only the sections relevant to the authorized task, together with applicable component instructions. GC NLP development remains paused, while its existing functionality and routine validation, including pre-push checks, may continue within the applicable task authorization. Changes to GC NLP application source or resumption of development require a later explicit owner instruction. All GC Autorunner development remains paused; do not edit, execute, test, or reactivate any GC Autorunner as part of other maintenance. A later explicit owner instruction is required to resume Autorunner work. Historical ceased or inactive dispositions remain historical evidence.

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
- Treat the canonical Git remote as the required recovery layer for committed and pushed `GC ARCHIVE` contents and paths; project policy does not require a separate external or metadata-preserving backup of that tree. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps. Do not claim metadata-complete recovery or remote protection for unpushed archive additions.
- After validating a retained clone or restoration, reapply and verify macOS `uchg` on eligible preserved files under the standing owner authorization in `GC_GUIDELINES.md`, FILESYSTEM PROTECTION OF PRESERVED RECORDS. Exclude disposable recovery-test clones so their authorized temporary lifecycle remains intact. Never clear protections on existing preserved records to facilitate edits.
- Maintain separate backup coverage for the independent May checkout outside the primary repository.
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


## Check the maintained skill documentation

For changes to the repository-owned skill or its references, run the focused check from the repository root:

```bash
make skill-docs-check
```

This target checks the fixed skill files, supported inline Markdown links and ATX heading fragments, discovery of the four references, selected stale path spellings, and expected metadata field conventions. It uses Python's standard library, performs no network requests or writes, and does not invoke applications, databases, Git, NLP, or Autorunners. It does not parse all Markdown forms, fetch external links, verify policy equivalence, or prove agent behavior. It is a separate target; the aggregate `make check` retains its existing dependencies.

For changes to the checker itself, run its synthetic tests:

```bash
python3 -B -m unittest discover -s skills/grand-chronology/scripts -p test_check_docs.py -v
```

Tests create and remove only their own temporary fixtures. They do not access production application or archival data.

### Bundled validator and isolated dependency

The bundled Skill Creator validator requires PyYAML. For an authorized dependency/validation operation, the following configuration was tested on September 28, 2026: uv 0.12.19, existing Python 3.14.5, and PyYAML 6.0.3. From the repository root:

```bash
/opt/homebrew/bin/uv run --no-project --no-config --no-env-file --isolated --no-cache --no-python-downloads \
  --python /Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 \
  --with PyYAML==6.0.3 python -B \
  /Users/john-blattner/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  skills/grand-chronology
```

This is a dated, host-specific tested configuration, not a requirement to install another interpreter on every clone. Confirm the interpreter and installed validator paths before reuse. Supply PyYAML only within applicable installation authority; the command can download a package even though its environment is isolated. With `--no-cache`, uv uses temporary storage for the invocation. Do not put dependencies, caches, or environments in an archival accession. Do not install the package into shared application environments merely to run this check.

Record the actual Python and PyYAML versions, exact command, validator checksum, exit status, and output. The installed validator can change when Codex tooling is updated. A successful run validates only its implemented frontmatter/scaffold checks; inspect interface YAML with a YAML parser and retain separate document, policy, and behavior review as applicable. The focused check's metadata field conventions do not replace YAML parsing.
