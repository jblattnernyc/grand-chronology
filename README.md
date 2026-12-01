# Grand Chronology

Grand Chronology is John Blattner’s collection of AI-assisted research conversations on cosmology, natural history, prehistory, history, and other subjects studied over time. Each official session uses the same sequence of 35 prompts. Readers can follow one subject from its opening definition through its chronology and historiography, or compare how different sessions address the same question.

## Find a session

Open the session collection, choose a model-generation folder, then browse its topic folders. For example, open `GC GPT-6`, then `GC MUSIC`, to find sessions on medieval, Renaissance, and other periods of music. Open a Markdown (`.md`) or older plain-text (`.txt`) file to read the conversation. Topic workbooks list titles and filenames for archived sessions. Active workbooks may also list subjects under consideration for future sessions. Look for a transcript filename to find a conversation you can read. [Browse the collection](<GC TEXT FILES/>) · [Explore the music sessions](<GC TEXT FILES/GC GPT-6/GC MUSIC/>)

Official topic folders contain full 35-prompt sessions. In the GPT-6 collection, the intentional drafts use six prompts. Extra chats are separately classified conversations, and a response-alternatives companion preserves additional wording from an existing session. The transcripts document what the assistant said. When using a historical or scientific claim, consult the underlying evidence cited in the response. [Project methodology](GC_GUIDELINES.md)

## Cite the collection or a session

For the collection as a whole, cite John Blattner, *Grand Chronology*, and include the repository URL and the revision you consulted. The citation file supplies the project title and creator in machine-readable form. [Project citation metadata](CITATION.cff)

For an individual session, give its recorded title, model generation, and collection name. Link to the exact file at a specific commit so another reader can retrieve the same text. When quoting a response, also identify the prompt by number or opening words. If you quote a work reproduced in a response, credit its original author and source as well.

**Example citation**

“Medieval Music Explained.” GPT-6 session in *Grand Chronology*, collected by John Blattner, response to “What is medieval music?” [Transcript at the cited revision](https://github.com/jblattnernyc/grand-chronology-private/blob/497e92e8ff7ba0cb7b10f9c44069a0b73df911d3/GC%20TEXT%20FILES/GC%20GPT-6/GC%20MUSIC/20261102-1247-ChatGPT-Medieval%20Music%20Explained.md)

For reuse permissions by material type, see the [attribution notice](NOTICE.md) and [licensing terms](LICENSE).

## Project History and Recognition

The Grand Chronology methodology originated in 2023 and developed through a sequence of increasingly standardized AI-assisted research workflows. In 2025, John Blattner developed and submitted a Python software toolchain comprising the Grand Chronology Template Generator, Runner, and Verifier as his Final Project for CS50x, Harvard University's online offering of *CS50: Introduction to Computer Science*.

Grand Chronology was subsequently selected for inclusion in the official [CS50x Gallery of Final Projects](https://cs50.harvard.edu/x/gallery/). The CS50x submission represents a major software-productization and institutional-recognition milestone within the project's longer history; it does not represent the conceptual origin of the Grand Chronology methodology.

## Authoritative Documents

- `GC_GUIDELINES.md` is the canonical methodology for Grand Chronology sessions, metadata, folder taxonomy, and application responsibilities.
- `USER_GUIDE.md` explains the day-to-day workflow for creating, exporting, storing, validating, and preserving sessions.
- `GIT_RECOVERY.md` defines the private-repository recovery boundary and deterministic temporary-clone validation procedure.
- `AGENTS.md` defines operational standards for AI agents and contributors working in this repository.
- `GC TEXT FILES/GC GPT-6.2` is the active routine-workflow tree effective November 29, 2026. GPT-6 and GPT-5.6 are closed.

If another document conflicts with `GC_GUIDELINES.md`, follow `GC_GUIDELINES.md`.

## Repository Layout

- `GC TEXT FILES/` stores official and supplementary Grand Chronology session files, including current Markdown exports and preserved legacy text exports.
- `GC TEXT FILES/GC INDEX/` contains the official local SQLite index package for searching, auditing, and reviewing archived session files.
- `GC APPS/` stores working Grand Chronology applications.
- `skills/grand-chronology/` stores the repository-owned Grand Chronology Codex skill and its interface metadata.
- `GC ARCHIVE/` preserves historical project material and superseded documentation snapshots.
- An explicitly owner-authorized root-level `GC <PROJECT NAME>/` may serve as a mutable, untracked workspace for one finite undertaking before separately authorized archival accession.
- `GC_GUIDELINES.md` defines the canonical project methodology.
- `USER_GUIDE.md` defines the day-to-day operating workflow.
- `AGENTS.md` defines repository-level agent and contributor rules.

### Private Git Repository Boundary

The private Grand Chronology Git repository tracks the canonical methodology, project documentation, repository-owned Codex skill, application source and active builders, append-only historical evidence under `GC ARCHIVE`, archived transcripts, spreadsheet indexes, and reproducible SQLite index source. The following local workspace tree is intentionally excluded from the private repository and requires separate backup coverage:

- `GC PUBLIC EDITION/`, which retains its own independent public Git history

The generated `GC TEXT FILES/GC INDEX/gc_text_files.sqlite` database is also excluded because it can be rebuilt from tracked transcripts, schema, queries, and builder source. Downloaded models, virtual environments, active build products, generated audit reports outside `GC ARCHIVE`, Autorunner `outputs/runs` directories, and Active GC Project Workspaces at their root-level development paths remain untracked. Historical snapshots and reports deliberately preserved under `GC ARCHIVE` are tracked as fixed evidence.

A clone of the private repository restores committed and pushed scholarly transcripts, historical project archive contents and paths, and reproducible project source. Project policy does not require a separate external backup of `GC ARCHIVE`. A clone does not restore untracked Active GC Project Workspaces or macOS extended attributes, Finder metadata, immutable flags, or creation timestamps. Independent backup of an Active GC Project Workspace is recommended according to the duration and replaceability of its work, but is not a prerequisite for authorized work; `GC PUBLIC EDITION` retains its separate backup coverage. Existing transcript files and tracked `GC ARCHIVE` records remain immutable; repository safeguards permit new additions while rejecting modifications, deletions, renames, or moves of existing preservation records. The scope guard rejects active project workspaces staged at their development paths, invalid year-based archive accession paths or artifacts, case-only collisions, and archive symbolic links. Active application source is maintained outside the historical archive.

After validating a retained clone or restoration, reapply and verify macOS `uchg` on eligible preserved files under the standing [filesystem-protection rule](GC_GUIDELINES.md#filesystem-protection-of-preserved-records). Disposable recovery-test clones are excluded so their authorized cleanup remains possible. Never clear protections on existing preserved records to facilitate edits.

Run `make git-hooks-install` once after cloning to activate the tracked local pre-push protection. The hook blocks deletion and non-fast-forward updates of `main`, rejects changes to existing archived transcripts and `GC ARCHIVE` records, checks for high-confidence credential patterns, and runs the full project and SQLite validation before a `main` push. The current private repository has no server-side `main` protection under its present GitHub plan, so every clone must activate the hook before it is permitted to push `main`.

Run `make recovery-test` from a clean, synchronized `main` checkout to clone the private repository into a program-owned temporary directory, validate the recovered project and rebuilt SQLite index, compare archived-transcript and historical-archive checksums, and remove the temporary clone. See `GIT_RECOVERY.md` for the complete procedure and safety model.

## Transcript Immutability

Existing archived Grand Chronology transcript files under `GC TEXT FILES`, including official Markdown exports and preserved legacy text exports, are immutable preservation records. They must not be modified, overwritten, renamed, moved, or deleted by applications, scripts, Makefile targets, or agents.

Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation. New transcript files may be added through the normal archival workflow, and the SQLite index package may rebuild its own index artifacts inside `GC TEXT FILES/GC INDEX`; these activities do not authorize alteration of existing transcript records.

## Session Standard

Official Grand Chronology sessions must follow the fixed 35-prompt protocol:

1. Prompt 1 must use the canonical `What is <nonempty subject>?` frame and may include a contextual qualifier needed to disambiguate the initial query; prompts 2 through 34 must follow the canonical sequence exactly.
2. Prompt 35 must contain the required metadata block, including `USER` with an actual user name, and live timestamp.
3. The terminal timestamp line must include human-readable local Eastern Time (America/New_York) with abbreviation and offset, RFC 2822 with numeric offset, ISO 8601 converted to UTC `Z` at second-level precision, `UNIX TIMESTAMP`, the archival marker, and the closing summary request.
4. The exported conversation must be saved as Markdown.
5. The transcript must be stored in the correct topic directory.
6. The corresponding Microsoft Excel `.xlsx` spreadsheet record should be updated.
7. The session record must satisfy the canonical protocol; no Verifier run or result is required.

The complete prompt sequence and metadata contract are defined in `GC_GUIDELINES.md`.

For current and future ChatGPT sessions, Prompt #35 requires a quoted, non-placeholder `AI-GENERATED TITLE` followed immediately by `CONVERSATION ID`, containing the exact full canonical lowercase, hyphenated ChatGPT conversation UUID. An approved Local Ollama session may omit `AI-GENERATED TITLE` only when it declares `SESSION PROFILE: LOCAL_OLLAMA`; a ChatGPT Conversation ID does not apply to that profile. The title exception and Conversation ID inapplicability do not waive the other required identity, settings, timestamp, or summary-request metadata. Preserved Local Ollama sessions that predate the explicit profile field remain historically recognizable from their local runtime metadata.

John Blattner accepted formal closeout of GPT-6 and activated GPT-6.2 as the routine-workflow generation effective November 29, 2026. The final GPT-6 cohort contains 44 preserved sessions with none pending. At activation, `GC TEXT FILES/GC GPT-6.2` contained twelve workbooks with 266 planned topics and zero filed sessions. GPT-6 previously became active on October 8, 2026, with eleven transitioned workbooks. GPT-5.6 remains closed. Session creation, export, placement, workbook and SQLite operations, Git operations, and archival accession retain their separate authorization requirements. The accepted releases are installed Runner 3.4.0 and private source-only Draft Runner 0.11.0-personal. [November 29 compatibility closeout](<GC ARCHIVE/GC 2026/GC GPT-6.2 COMPATIBILITY REVIEW - 2026-11-29/CLOSEOUT.md>)

[The October 8 activation closeout](<GC ARCHIVE/GC 2026/GC GPT-6 ACTIVATION - 2026-10-08/CLOSEOUT.md>) records final acceptance and release-validation limitations. [The October 2 closeout](<GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01/CLOSEOUT.md>) records the earlier Runner 3.2.0 outcome. These are historical evidence, not current installation instructions. Current behavior and release details remain in the [Runner documentation](<GC APPS/GC RUNNER/README.md>), [Runner changelog](<GC APPS/GC RUNNER/CHANGELOG.md>) and [Draft Runner documentation](<GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/README.md>).

Use the [canonical Prompt #35 contract](GC_GUIDELINES.md#official-35-prompt-grand-chronology-template) for exact metadata and the [user guide](USER_GUIDE.md#6-prompt-35-requirements) for practical preparation. Interface controls, presets and saved-state compatibility are maintained in the component documentation linked above. Application presets do not establish actual ChatGPT settings; preserved sessions and historical Local Ollama exceptions remain unchanged.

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

The index catalogs current `.md` exports and preserved legacy `.txt` session files. It records paths, source formats, extracted metadata, timestamps, detailed timestamp convention statuses, checksums, transcript statistics, turn counts, and full-text searchable content. Its nullable `conversation_id` field is extracted conservatively from Prompt #35, with fallback to a directly parsed Mark Zhao conversation-header UUID only when the Prompt #35 field is absent. Missing identifiers remain null and do not alter historical classifications or metadata-quality behavior. The index is the official Grand Chronology suite component for archive cataloging and review.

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
| Grand Chronology Verifier | `GC APPS/GC VERIFIER/gc_verifier.py` | Optionally analyzes exported Markdown transcripts for protocol and metadata indicators. |
| GC NLP | `GC APPS/GC NLP/gc_nlp.py` | Provides retrieval and grounded question answering over archived transcripts. |
| GC MCP Server | `GC APPS/GC MCP SERVER/run_gc_mcp_server.py` | Exposes read-only MCP tools and resources over the SQLite index, archive metadata, and optional Verifier summaries. |

Relevant index metadata, list, and search results exposed by the read-only MCP server include nullable `conversation_id`. Session listing and search support an optional bounded exact-match filter for a canonical Conversation ID; they do not infer, normalize, partially match, or write identifiers.

Each working application has its own local `AGENTS.md`, `README.md`, and `CHANGELOG.md`.

The Runner, Verifier, GC NLP, and GC MCP Server have local `Makefile` interfaces for source-level maintenance. Those Makefiles provide `help`, `run`, `check`, `python-check`, `docs-check`, `clean-preview`, and `clean` targets. The Runner and Verifier Makefiles also delegate to their tracked macOS builder scripts through `build`, `build-app`, and `build-dmg`; both expose version-related maintenance where applicable. The GC NLP Makefile includes `env-check` for validating its environment definition files. The GC MCP Server Makefile includes `test` and `run-http` targets.

### Private Draft Runner

Grand Chronology Draft Runner is an owner-designated active private program stored at `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py`. It presents canonical Prompts #1, #2, #14, #30, #31, and #35, uses a separate personal state file, performs no ChatGPT or external-service operation, and produces intentional drafts rather than official 35-prompt sessions. It remains outside the official application stack and is maintained only with explicit owner authorization. See the [Grand Chronology User Guide](USER_GUIDE.md) for the current Draft Runner metadata and copy-time timestamp workflow.

### Archived OpenAI Export Stager

Active development and operational use of Grand Chronology OpenAI Export Stager version `1.0.1-phase5` ceased by owner decision on July 28, 2026. Its statuses are `development_status: CEASED` and `operational_status: INACTIVE`. The complete application directory is preserved as historical evidence at `GC ARCHIVE/GC 2026/GC OPENAI EXPORT STAGER`; its preserved development, testing, validation, adoption, and operational-use records remain valid historical records but do not define an active export workflow.

## Grand Chronology Codex Skill

The repository-owned Codex skill is located at `skills/grand-chronology`. Its main file states essential safeguards and routes relevant tasks to maintained project documents and focused references for session review, spreadsheet metadata, maintenance, and workspaces. It preserves the distinction between archival integrity, protocol conformance, and scholarly validation. GC NLP development remains paused, while its existing functionality and routine validation, including pre-push checks, may continue within the applicable task authorization. All GC Autorunner development remains paused; shared component descriptions do not authorize Autorunner maintenance, execution, testing, or reactivation.

The skill does not replace `GC_GUIDELINES.md`, the root `AGENTS.md`, or an applicable nested `AGENTS.md`. Those documents retain their established authority. The repository stores the skill source, while a local symbolic link under `~/.codex/skills/grand-chronology` makes the same source discoverable to Codex. See `USER_GUIDE.md` for post-clone activation instructions.

## Quick Commands

Run from the repository root:

```bash
make help
make check
make docs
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
3. In Runner 3.0.0 or later, complete the Prompt #35 metadata and use Copy to generate the complete block with its terminal timestamp line. Paste promptly; if delayed before submission, copy again and replace the unsent block. Time Stamper is no longer required for this workflow.
4. Under applicable owner authorization, export the conversation as Markdown to the approved staging directory through the adopted exporter workflow in `GC_GUIDELINES.md`.
5. Before placement, review the staged export and session record, complete John Blattner's mandatory direct human source comparison, and determine the appropriate classification and destination under `GC_GUIDELINES.md`. The Grand Chronology Verifier may assist protocol review but is optional and advisory.
6. Keep failed, questionable, or exporter-damaged output outside `GC TEXT FILES`. Classify accepted faithful exports of incomplete or protocol-error sessions for the appropriate supplementary folder.
7. Under applicable placement authorization, move only the accepted new file into its confirmed destination, preserving its exact workflow-emitted filename and bytes. Treat the transcript as immutable immediately after placement.
8. Confirm the placed file and destination read-only, then apply and verify `uchg` under the canonical standing filesystem-protection rule, preserving bytes and other flags. Report any protection failure as outstanding; later explicit task restrictions remain controlling.
9. Under applicable workbook authorization, update the corresponding Microsoft Excel `.xlsx` spreadsheet index and validate the saved entry read-only.

## Contributor Rules

- Do not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`.
- Prefer additive corrections, errata, annotations, revised sessions, index metadata, or supplementary documentation over retroactive alteration.
- Do not place generated reports, build artifacts, cache files, or temporary files in official transcript folders.
- Keep the 35-prompt protocol stable.
- Document substantive workflow, application, or index-package changes in the relevant README, AGENTS file, changelog, or project notes.

## Current Standard

Use the following generation tree for routine work effective November 29, 2026.

```text
GC TEXT FILES/GC GPT-6.2
```

The canonical methodology remains:

```text
GC_GUIDELINES.md
```
