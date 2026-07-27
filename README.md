# Grand Chronology

Grand Chronology is an archival and historiographic project created by John Blattner. It uses a fixed 35-prompt ChatGPT session protocol to build a structured archive of AI-assisted research conversations across cosmology, natural history, prehistory, history, topical human developments, and speculative futures.

The project is designed for long-term scholarly reuse. Its core priorities are chronological clarity, methodological consistency, metadata integrity, and preservation of the original exported conversation record.

## Project History and Recognition

The Grand Chronology methodology originated in 2023 and developed through a sequence of increasingly standardized AI-assisted research workflows. In 2025, John Blattner developed and submitted a Python software toolchain comprising the Grand Chronology Template Generator, Runner, and Verifier as his Final Project for CS50x, Harvard University's online offering of *CS50: Introduction to Computer Science*.

Grand Chronology was subsequently selected for inclusion in the official [CS50x Gallery of Final Projects](https://cs50.harvard.edu/x/gallery/). The CS50x submission represents a major software-productization and institutional-recognition milestone within the project's longer history; it does not represent the conceptual origin of the Grand Chronology methodology.

## Authoritative Documents

- `GC_GUIDELINES.md` is the canonical methodology for Grand Chronology sessions, metadata, folder taxonomy, and application responsibilities.
- `USER_GUIDE.md` explains the day-to-day workflow for creating, exporting, storing, validating, and preserving sessions.
- `GIT_RECOVERY.md` defines the private-repository recovery boundary and deterministic temporary-clone validation procedure.
- `AGENTS.md` defines operational standards for AI agents and contributors working in this repository.
- `GC TEXT FILES/GC GPT-5.6` is the current model-generation tree and location for new template-conforming examples.

If another document conflicts with `GC_GUIDELINES.md`, follow `GC_GUIDELINES.md`.

## Repository Layout

- `GC TEXT FILES/` stores official and supplementary Grand Chronology session files, including current Markdown exports and preserved legacy text exports.
- `GC TEXT FILES/GC INDEX/` contains the official local SQLite index package for searching, auditing, and reviewing archived session files.
- `GC APPS/` stores working Grand Chronology applications.
- `skills/grand-chronology/` stores the repository-owned Grand Chronology Codex skill and its interface metadata.
- `GC ARCHIVE/` preserves historical project material and superseded documentation snapshots.
- `GC_GUIDELINES.md` defines the canonical project methodology.
- `USER_GUIDE.md` defines the day-to-day operating workflow.
- `AGENTS.md` defines repository-level agent and contributor rules.

### Private Git Repository Boundary

The private Grand Chronology Git repository tracks the canonical methodology, project documentation, repository-owned Codex skill, application source and active builders, append-only historical evidence under `GC ARCHIVE`, archived transcripts, spreadsheet indexes, and reproducible SQLite index source. The following local workspace tree is intentionally excluded from the private repository and requires separate backup coverage:

- `GC PUBLIC EDITION/`, which retains its own independent public Git history

The generated `GC TEXT FILES/GC INDEX/gc_text_files.sqlite` database is also excluded because it can be rebuilt from tracked transcripts, schema, queries, and builder source. Downloaded models, virtual environments, active build products, generated audit reports outside `GC ARCHIVE`, and Autorunner `outputs/runs` directories remain untracked. Historical snapshots and reports deliberately preserved under `GC ARCHIVE` are tracked as fixed evidence.

A clone of the private repository restores the scholarly transcript corpus, historical project archive, and reproducible project source, but it does not replace backups of excluded workspace material or macOS filesystem metadata. Existing transcript files and tracked `GC ARCHIVE` records remain immutable; repository safeguards permit new additions while rejecting modifications, deletions, renames, or moves of existing preservation records.

Run `make git-hooks-install` once after cloning to activate the tracked local pre-push protection. The hook blocks deletion and non-fast-forward updates of `main`, rejects changes to existing archived transcripts and `GC ARCHIVE` records, checks for high-confidence credential patterns, and runs the full project and SQLite validation before a `main` push. The current private repository has no server-side `main` protection under its present GitHub plan, so every clone must activate the hook before it is permitted to push `main`.

Run `make recovery-test` from a clean, synchronized `main` checkout to clone the private repository into a program-owned temporary directory, validate the recovered project and rebuilt SQLite index, compare archived-transcript and historical-archive checksums, and remove the temporary clone. See `GIT_RECOVERY.md` for the complete procedure and safety model.

## Transcript Immutability

Existing archived Grand Chronology transcript files under `GC TEXT FILES`, including official Markdown exports and preserved legacy text exports, are immutable preservation records. They must not be modified, overwritten, renamed, moved, or deleted by applications, scripts, Makefile targets, or agents.

Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation. New transcript files may be added through the normal archival workflow, and the SQLite index package may rebuild its own index artifacts inside `GC TEXT FILES/GC INDEX`; these activities do not authorize alteration of existing transcript records.

## Session Standard

Official Grand Chronology sessions must follow the fixed 35-prompt protocol:

1. Prompt 1 must use the canonical `What is <nonempty subject>?` frame and may include a contextual qualifier needed to disambiguate the initial query; prompts 2 through 34 must follow the canonical sequence exactly.
2. Prompt 35 must contain the required metadata block and live timestamp.
3. The terminal timestamp line must include human-readable local Eastern Time (America/New_York) with abbreviation and offset, RFC 2822 with numeric offset, ISO 8601 converted to UTC `Z` at second-level precision, `UNIX TIMESTAMP`, the archival marker, and the closing summary request.
4. The exported conversation must be saved as Markdown.
5. The transcript must be stored in the correct topic directory.
6. The corresponding Microsoft Excel `.xlsx` spreadsheet record should be updated.
7. The session record must satisfy the canonical protocol; no Verifier run or result is required.

The complete prompt sequence and metadata contract are defined in `GC_GUIDELINES.md`.

For standard sessions, Prompt #35 requires a quoted, non-placeholder `AI-GENERATED TITLE`. An approved local Ollama session may omit that field only when it declares `SESSION PROFILE: LOCAL_OLLAMA`; all other required metadata remains mandatory. Preserved local Ollama sessions that predate the explicit profile field remain historically recognizable from their local runtime metadata.

### Optional Verifier Results and Timestamp Conventions

The Grand Chronology Verifier is an entirely optional advisory application. If used, it reports a binary document-level status of `PASS` or `FAIL`. `PASS` means that the file is structurally valid under the Verifier's current rules; it does not determine official status or by itself mean that the file uses the newest timestamp convention. Running the application, obtaining `PASS`, or generating a report is never required for a Grand Chronology session.

For new official sessions, the current Prompt #35 timestamp convention remains required. If the Verifier is used, it can also identify recognized former timestamp conventions as timestamp convention statuses, so older or transitional files can remain historically classifiable without being automatically treated as whole-document failures.

## Folder Taxonomy

Official topic folders are reserved for protocol-compliant sessions. Their status depends on the session record, not on a Verifier run.

- `GC EXTRA CHATS` is reserved for legitimate duplicate or test conversations that use the complete 35-prompt sequence.
- `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` is reserved for incomplete drafts, partial exports, and unfinished experimental runs.
- `GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS` is reserved for completed authentic sessions that were intended to be official but failed the protocol because of a prompt omission, malformed Prompt #35 metadata, or a significant prompt wording error.

Protocol-error transcripts should be preserved as exported. They must not be corrected in place.

## Archive Index

The session-file archive can be searched and audited through the official local SQLite index package:

```text
GC TEXT FILES/GC INDEX
```

The index catalogs current `.md` exports and preserved legacy `.txt` session files. It records paths, source formats, extracted metadata, timestamps, detailed timestamp convention statuses, checksums, transcript statistics, turn counts, and full-text searchable content. It is the official Grand Chronology suite component for archive cataloging and review.

Common commands:

```bash
make index-source-check
make index-check
make index-quality
make index-gaps
make index-timestamps
make git-check
```

The index package has its own `README.md`, `USER_GUIDE.md`, `AGENTS.md`, `CHANGELOG.md`, and `Makefile`.

## Application Stack

The working Grand Chronology applications are:

| Application | Path | Purpose |
| --- | --- | --- |
| Grand Chronology Runner | `GC APPS/GC RUNNER/gc_runner.py` | Generates and guides the canonical 35-prompt workflow. |
| Grand Chronology OpenAI Export Stager | `GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py` | Locally selects one exact conversation from an official OpenAI export ZIP and creates a deterministic technical-fidelity evidence package for human review. |
| Grand Chronology Verifier | `GC APPS/GC VERIFIER/gc_verifier.py` | Optionally analyzes exported Markdown transcripts for protocol and metadata indicators. |
| GC NLP | `GC APPS/GC NLP/gc_nlp.py` | Provides retrieval and grounded question answering over archived transcripts. |
| GC MCP Server | `GC APPS/GC MCP SERVER/run_gc_mcp_server.py` | Exposes read-only MCP tools and resources over the SQLite index, archive metadata, and optional Verifier summaries. |

Each working application has its own local `AGENTS.md`, `README.md`, and `CHANGELOG.md`.

The Runner, Verifier, GC NLP, and GC MCP Server have local `Makefile` interfaces for source-level maintenance. Those Makefiles provide `help`, `run`, `check`, `python-check`, `docs-check`, `clean-preview`, and `clean` targets. The Runner and Verifier Makefiles also delegate to their tracked macOS builder scripts through `build`, `build-app`, and `build-dmg`; both expose version-related maintenance where applicable. The GC NLP Makefile includes `env-check` for validating its environment definition files. The GC MCP Server Makefile includes `test` and `run-http` targets. The Stager uses its documented four-command CLI and the deterministic validation commands in its own `README.md`.

### OpenAI Export Stager Boundary

The validated Stager, version `1.0.1-phase5`, is adopted as an available local preparation workflow. It supplements the existing Superpower Markdown-export workflow; it does not replace it. The Stager requires an explicit official export ZIP, an exact conversation ID, and new output paths in an authorized staging location outside `GC TEXT FILES`.

Operational adoption is limited initially to asset-free sessions. Asset-bearing operational use remains unauthorized until a separately authorized asset-bearing official pilot completes the required same-export asset-resolution, copy, digest, signature, decoder, package-inventory, verification, and preservation checks.

The Stager reports technical `READY`, `QUARANTINE`, or `REFUSED` outcomes. `READY` establishes technical transformation and package fidelity only. It does not establish protocol conformance, timestamp currency, official status, session classification, filename or topic approval, factual reliability, spreadsheet completion, or archive authorization. `prepare-review` leaves all human determinations incomplete by default.

The Grand Chronology Verifier remains entirely optional and is never a Stager prerequisite. An empty generic optional-advisory-evidence list is valid. Direct human review of the session record remains authoritative for every protocol, classification, naming, placement, spreadsheet, factual, and archival decision.

Operational adoption does not authorize a live run. Separate owner authorization is required before the first operational use with an official OpenAI export, and later archival placement or spreadsheet work remains a distinct authorization-controlled action.

## Grand Chronology Codex Skill

The repository-owned Codex skill is located at `skills/grand-chronology`. It directs Codex to the canonical methodology and applicable `AGENTS.md` files, enforces transcript and historical-archive immutability, routes work across the Runner, OpenAI Export Stager, Verifier, NLP, MCP server, SQLite index, and spreadsheet workflows, and preserves the distinction between technical preparation, archival integrity, protocol conformance, and scholarly validation.

The skill does not replace `GC_GUIDELINES.md`, the root `AGENTS.md`, or an applicable nested `AGENTS.md`. Those documents retain their established authority. The repository stores the skill source, while a local symbolic link under `~/.codex/skills/grand-chronology` makes the same source discoverable to Codex. See `USER_GUIDE.md` for post-clone activation instructions.

## Quick Commands

Run from the repository root:

```bash
make help
make check
make docs
```

Inspect the adopted Stager interface without running a live export:

```bash
python3 "GC APPS/GC OPENAI EXPORT STAGER/gc_openai_export_stager.py" --help
```

Project-wide application commands delegate to the local app Makefiles:

```bash
make runner-check
make verifier-check
make nlp-check
make mcp-check
make runner-run
make verifier-run
make nlp-run
make mcp-run
make verifier-build
make verifier-version
```

GC NLP may require its environment before full functionality is available:

```bash
mamba env create -f "GC APPS/GC NLP/environment.yml"
mamba activate gc-nlp
```

The earlier root aliases `make run-runner`, `make run-verifier`, `make run-nlp`, `make build-runner`, and `make build-verifier` remain available for compatibility.

## Standard Workflow

1. Select a topic from the current research plan or established scholarly priorities.
2. Use Grand Chronology Runner to guide the fixed 35-prompt sequence.
3. Insert the Prompt #35 metadata block in ChatGPT, then insert the terminal Time Stamper line as the final line.
4. Export the conversation as Markdown through the established workflow. As a separately authorization-gated alternative preparation path, the adopted Stager can produce a technical-evidence package from an official OpenAI export ZIP and an exact conversation ID.
5. Move the new Markdown file into the appropriate folder under `GC TEXT FILES/`.
6. Update the corresponding Microsoft Excel `.xlsx` spreadsheet index.
7. Review the session record against the canonical protocol and classify it appropriately; no particular application is required.
8. Optionally run Grand Chronology Verifier and review its advisory results.
9. Preserve protocol-error or incomplete sessions in the appropriate supplementary folder instead of editing the exported transcript.

The Stager alternative does not perform steps 5–9, and technical `READY` does not authorize them. The first operational use with an official OpenAI export requires separate owner authorization and must remain asset-free unless the operational scope is later expanded through a distinct owner decision following the required asset-bearing official pilot.

## Contributor Rules

- Do not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`.
- Prefer additive corrections, errata, annotations, revised sessions, index metadata, or supplementary documentation over retroactive alteration.
- Do not place generated reports, build artifacts, cache files, or temporary files in official transcript folders.
- Keep the 35-prompt protocol stable.
- Document substantive workflow, application, or index-package changes in the relevant README, AGENTS file, changelog, or project notes.

## Current Standard

The current model-generation tree and destination for new template-conforming examples is:

```text
GC TEXT FILES/GC GPT-5.6
```

The canonical methodology remains:

```text
GC_GUIDELINES.md
```
