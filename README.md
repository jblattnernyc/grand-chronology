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
- `GC TEXT FILES/GC GPT-6` is the active routine-workflow generation, activated with owner acceptance on October 8, 2026. GPT-5.6 is closed.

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
2. Prompt 35 must contain the required metadata block and live timestamp.
3. The terminal timestamp line must include human-readable local Eastern Time (America/New_York) with abbreviation and offset, RFC 2822 with numeric offset, ISO 8601 converted to UTC `Z` at second-level precision, `UNIX TIMESTAMP`, the archival marker, and the closing summary request.
4. The exported conversation must be saved as Markdown.
5. The transcript must be stored in the correct topic directory.
6. The corresponding Microsoft Excel `.xlsx` spreadsheet record should be updated.
7. The session record must satisfy the canonical protocol; no Verifier run or result is required.

The complete prompt sequence and metadata contract are defined in `GC_GUIDELINES.md`.

For current and future ChatGPT sessions, Prompt #35 requires a quoted, non-placeholder `AI-GENERATED TITLE` followed immediately by `CONVERSATION ID`, containing the exact full canonical lowercase, hyphenated ChatGPT conversation UUID. An approved Local Ollama session may omit `AI-GENERATED TITLE` only when it declares `SESSION PROFILE: LOCAL_OLLAMA`; a ChatGPT Conversation ID does not apply to that profile. The title exception and Conversation ID inapplicability do not waive the other required identity, settings, timestamp, or summary-request metadata. Preserved Local Ollama sessions that predate the explicit profile field remain historically recognizable from their local runtime metadata.

GPT-6 became the active routine-workflow generation on October 8, 2026, under the owner-invoked activation authorization, with accepted Runner 3.3.0 and private Draft Runner 0.10.0-personal. John Blattner accepted both source interfaces on October 8, 2026. Runner 3.3.0 was subsequently built, packaged, installed at `/Applications/Grand Chronology Runner.app`, and verified; all 36 tests passed against its installed embedded code using synthetic state. The DMG and installed application passed strict ad-hoc signature verification; the application is not notarized. Draft Runner remains an unpackaged script. John Blattner inspected the installed Runner and updated Draft Runner, confirmed that their interfaces and saved settings appeared correct, and explicitly accepted the completed result for GPT-6 activation on October 8, 2026. The active generation tree is `GC TEXT FILES/GC GPT-6`, containing the eleven previously transitioned workbooks. GPT-5.6 closeout remains accepted and closed; retaining GPT-5.6 Sol as a selectable model does not reopen that cohort. No new-session, exporter, workbook, SQLite, Git, or archival-accession authority follows from this activation.

Historical release record: the owner-authorized Runner `3.2.0` source revision (October 1, 2026) uses the supplied October 1 settings screenshots and the approved design. Source validation is complete, and John Blattner accepted the source interface, including the completed-button color, on October 1, 2026. The source phase is complete. Under separate authorization, the 3.2.0 application and DMG were built and validated across October 1–2, 2026. Runner 3.2.0 was installed from the verified DMG on October 2, 2026; installed version, complete file contents, and strict signature verification passed. The application was not launched during installation. On October 2, 2026, John Blattner confirmed that the installed application displays his saved settings and updated interface correctly, completing owner acceptance. The DMG application also passes strict signature verification. The repository build copy retains the documented macOS metadata-related signature limitation. The previously accepted 3.1.0 application was built on September 26 and installed on September 27, 2026.

The completed revision folder was moved and verified on October 2, 2026, at [GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01>). Its contents are immutable historical evidence; continuing Runner maintenance remains in `GC APPS/GC RUNNER`.

Assistant and Developer remain visible in their existing positions as single-option, preselected radio buttons for `ChatGPT` and `OpenAI`. Prompt #35 enforces those identities independently of saved legacy values. The Assistant line retains the selected model in parentheses, matching the separate `MODEL` line. User remains editable. `MODEL` and `THINKING EFFORT` appear after the identity fields and before `SETTINGS`; they describe composer selections. `GENERAL` contains only `LANGUAGE`, which records the app UI language. `PERSONALIZATION` contains these groups, in order:

1. `CHATGPT MEMORY`: `ENABLE MEMORY`.
2. `WRITING`: `REFERENCE MY WRITING STYLE`.
3. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `EMOJI`, `LAYOUT AND VISUALS`, `HEADERS AND LISTS`.
4. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
5. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `SUGGESTED PROMPTS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`.

Runner 3.3.0 preserves the accepted interface conventions: radio buttons, uppercase setting labels, the original None/Custom text controls, two-column layout, and existing navigation. Prompt #35 uses uppercase labels and recognized setting values; model names and custom text retain their capitalization. Higher Intelligence and Canvas are absent from the observed Plus settings and are omitted, not recorded as OFF. The former INTELLIGENCE, ABOUT YOU, RECORD MODE, and ADVANCED groupings are retired from this standard form. Appearance and Pets remain supported pages but are excluded by scope; Account settings are also excluded. Memory summary / Manage is an action, not a toggle.

Enable Dictation is on the separate Voice settings page in the October 1 evidence. That page is excluded from the standard Runner form and new Prompt #35 output. The existing `CHATGPT VOICE` toggle under Additional ChatGPT Settings remains included. Codex custom instructions and both reference-photo controls are excluded; `MORE ABOUT YOU` remains supported and is visible in the October 8 evidence. The approved October 8 presets apply only to fresh state, Hard reset, and missing fields; existing supported selections remain unchanged. Screenshot custom instructions and profile text are not imported as defaults.

The saved `assistant_name`, `developer_name`, and `enable_dictation` values are retained exactly as inactive compatibility data through loading, unrelated edits, ordinary saves, and Reset progress. They do not control the current identities or produce a dictation metadata line. Hard reset deliberately clears retained data and restores defaults. The revised order and LAYOUT AND VISUALS field apply prospectively to Runner 3.3.0 and Draft Runner 0.10.0-personal; earlier session records remain unchanged. Draft Runner also adopts the fixed identity controls, inactive dictation preservation, and completed-button color introduced in Runner 3.2.0, while retaining its six-prompt profile and fixed Notes.

Session-specific values are manually recorded; Assistant and Developer are fixed. Runner 3.3.0 and Draft Runner 0.10.0-personal offer only GPT-5.6 Sol and GPT-6 (preset). Thinking effort offers Instant, Medium, and High (preset). Language retains the owner-selected subset Auto-detect and English (preset), not the complete ChatGPT language catalog. Base style and tone offers Default, Professional (preset), Friendly, Candid, Quirky, Efficient, and Cynical. Warmth, Enthusiasm, Emoji, and Headers and lists offer More, Default, and Less; their presets are Less, Less, Less, and More, respectively. Layout and visuals offers Default and Simple (preset). Web search defaults to On; other supported toggles default to Off. Text inclusion remains None (preset) or Custom with empty initial text. These are the owner's preferred application presets, not universal ChatGPT defaults. Neither application reads or changes ChatGPT settings or accesses an external service.

Saved `English (US)` and `ENGLISH (US)` migrate to `English`, emitted as `ENGLISH`. Recognized setting spellings normalize to their radio values. Unsupported model, thinking-effort, base-style, and layout values are retained exactly, with no selected radio; Copy and Mark asked for Prompt #35 show a warning until the owner selects supported values. Other prompts and navigation remain available. No model alias silently becomes a newer model. Saved GPT-5.5 and retired Nerdy selections require explicit supported replacements before copying or completing Prompt #35. The new saved field is `layout_visuals`; missing values use `SIMPLE`. Unknown language values remain intact and do not become English.

The active Runner provides only the ChatGPT session form. Legacy profile/runtime keys remain inert saved data. Historical Local Ollama metadata rules and preserved transcripts remain unchanged; they do not add a profile selector or local-runtime workflow to the Runner. The dated semantic-contract release remains unchanged. The September 8 semantic contract's General/Advanced ordering is a historical baseline; a separately authorized successor should incorporate this revision.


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
8. Confirm the placed file and destination read-only.
9. Under applicable workbook authorization, update the corresponding Microsoft Excel `.xlsx` spreadsheet index and validate the saved entry read-only.

## Contributor Rules

- Do not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`.
- Prefer additive corrections, errata, annotations, revised sessions, index metadata, or supplementary documentation over retroactive alteration.
- Do not place generated reports, build artifacts, cache files, or temporary files in official transcript folders.
- Keep the 35-prompt protocol stable.
- Document substantive workflow, application, or index-package changes in the relevant README, AGENTS file, changelog, or project notes.

## Current Standard

The active GPT-6 generation tree, activated with owner acceptance on October 8, 2026, is:

```text
GC TEXT FILES/GC GPT-6
```

The canonical methodology remains:

```text
GC_GUIDELINES.md
```
