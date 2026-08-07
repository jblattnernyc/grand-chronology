# Grand Chronology User Guide

This guide explains how to use the Grand Chronology repository as a working archive. It is intended for day-to-day operation: planning topics, running sessions, exporting transcripts, storing files, validating results, and handling exceptions.

For the full canonical methodology, use `GC_GUIDELINES.md`. If this guide and `GC_GUIDELINES.md` appear to conflict, follow `GC_GUIDELINES.md`.

## 1. Project Overview

Grand Chronology is a structured archive of AI-assisted research conversations. Each official session uses a fixed 35-prompt protocol to examine a topic chronologically, historically, conceptually, and historiographically.

The project covers:

- Cosmology and astronomy
- Geological and biological history
- Prehistory and human history
- Topical histories, including technology, artificial intelligence, music, industry, science, and culture
- Future-oriented and speculative chronological frameworks when appropriate

The primary archival unit for current sessions is a Markdown export of a ChatGPT conversation. Preserved legacy `.txt` session files remain part of the archive and are accounted for in the official session-file index. Once a transcript file is archived under `GC TEXT FILES`, it is an immutable preservation record.

## 2. Essential Files and Folders

Use the following files and folders as the main orientation points.

| Path | Purpose |
| --- | --- |
| `README.md` | Top-level overview of the repository. |
| `GC_GUIDELINES.md` | Canonical Grand Chronology methodology. |
| `USER_GUIDE.md` | Day-to-day workflow for operating the project archive. |
| `GIT_RECOVERY.md` | Private-repository recovery boundary and temporary-clone validation procedure. |
| `AGENTS.md` | Repository-level instructions for AI agents and contributors. |
| `skills/grand-chronology/` | Repository-owned Codex skill source and interface metadata. |
| `GC TEXT FILES/` | Session-file archive containing current Markdown exports and preserved legacy text exports. |
| `GC TEXT FILES/GC INDEX/` | Official local SQLite index package for searching, auditing, and reviewing archived session files. |
| `GC APPS/` | Working applications. |
| `GC ARCHIVE/` | Historical project material and superseded documentation snapshots. |

### Git Repository and Backup Boundary

The private Git repository includes the root methodology and documentation, the repository-owned Grand Chronology Codex skill, `GC APPS` source and active builder files, append-only historical evidence under `GC ARCHIVE`, archived transcripts and spreadsheet indexes under `GC TEXT FILES`, and reproducible index source under `GC TEXT FILES/GC INDEX`.

The following remain local and are not restored by cloning the private repository:

- `GC PUBLIC EDITION`, which is maintained as an independent public repository
- `GC TEXT FILES/GC INDEX/gc_text_files.sqlite`, which is rebuilt locally
- Downloaded NLP models, virtual environments, build products, historical builder snapshots, generated reports, and Autorunner `outputs/runs` directories

Maintain independent backups of every excluded tree. Also maintain a metadata-preserving backup of `GC ARCHIVE`, because Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps. After cloning the private repository, obtain `GC PUBLIC EDITION` separately and run `make index-rebuild-check` to create and validate the local SQLite database.

Use `make git-check` before committing. The repository safeguards reject forbidden tracked paths and prevent modifications, deletions, renames, or moves of existing archived transcripts and tracked `GC ARCHIVE` records while allowing new preservation additions. The sole current archive-source exception is the owner-designated active private Draft Runner at `GC ARCHIVE/GC 2026/GC DRAFT RUNNER`: its source, README, and changelog may be modified only with explicit owner authorization, while deletion, renaming, movement, and all unrelated archive changes remain prohibited.

After cloning, activate the tracked local pre-push hook once:

```bash
make git-hooks-install
```

The hook protects `main` against deletion and non-fast-forward pushes, scans for high-confidence credential patterns, checks transcript and historical-archive immutability against the remote branch, and runs the full project and SQLite validation. This local protection applies only to clones in which the hook has been activated.

The current private repository does not have server-side `main` protection under its present GitHub plan. Every new clone must therefore run `make git-hooks-install` before it is permitted to push `main`.

### Codex Skill Activation After Cloning

A clone restores the repository-owned skill source at `skills/grand-chronology`, but it does not recreate the local Codex discovery link in the user's home directory. From the Grand Chronology repository root, activate the skill with:

```bash
mkdir -p "$HOME/.codex/skills"
if [ ! -e "$HOME/.codex/skills/grand-chronology" ] && \
   [ ! -L "$HOME/.codex/skills/grand-chronology" ]; then
  ln -s "$PWD/skills/grand-chronology" \
    "$HOME/.codex/skills/grand-chronology"
fi
```

If the destination already exists, inspect it before changing it. Do not overwrite an unrelated directory or skill installation. Verify the active link with:

```bash
readlink "$HOME/.codex/skills/grand-chronology"
test -f "$HOME/.codex/skills/grand-chronology/SKILL.md"
```

The repository copy is the version-controlled source of truth. The path under `~/.codex/skills` should remain a symbolic link rather than an independently edited duplicate. A new Codex task or application reload may be required before a newly activated skill appears in the available-skills catalog.

Run the deterministic clean-clone recovery test from a clean, synchronized `main` checkout:

```bash
make recovery-test
```

The command validates the private remote and its exact GitHub Actions result, creates an isolated temporary clone, activates and simulates the hook guards, runs the complete project and SQLite checks, compares archived-transcript and historical-archive SHA-256 manifests, confirms that the clone remains clean, and removes the temporary clone. See `GIT_RECOVERY.md` for prerequisites, safety guarantees, failure interpretation, and the explicitly authorized implementation-testing mode.

## 3. Working Applications

The active applications are located in `GC APPS/`.

| Application | Source | Primary Use |
| --- | --- | --- |
| Grand Chronology Runner | `GC APPS/GC RUNNER/gc_runner.py` | Guides the canonical 35-prompt session workflow. |
| Grand Chronology Verifier | `GC APPS/GC VERIFIER/gc_verifier.py` | Optionally checks Markdown exports for prompt count, alternation, prompt stems, and Prompt #35 metadata. |
| GC NLP | `GC APPS/GC NLP/gc_nlp.py` | Performs retrieval and grounded question answering over selected archived transcripts. |
| GC MCP Server | `GC APPS/GC MCP SERVER/run_gc_mcp_server.py` | Provides read-only MCP tools and resources for archive search, metadata inspection, audits, and optional Verifier summaries. |

Each application has its own `README.md`, `AGENTS.md`, and `CHANGELOG.md`. Use the application-specific documentation for build steps, app-specific troubleshooting, and release details.

The Runner, Verifier, GC NLP, and GC MCP Server have local `Makefile` interfaces for routine source maintenance. From the repository root, use `make runner-check`, `make verifier-check`, `make nlp-check`, and `make mcp-check` to delegate to those local checks. From inside one of those application folders, use `make help` to view local targets. The local `check` targets are non-destructive and compile the Python entry point without launching the GUI, starting an interactive NLP session, or launching the MCP server.

### Private Six-Prompt Draft Runner

The owner-designated Grand Chronology Draft Runner is an active private, nonofficial tool stored at:

```text
GC ARCHIVE/GC 2026/GC DRAFT RUNNER/gc_draft_runner.py
```

Version `0.5.0-personal` presents canonical Prompts #1, #2, #14, #30, #31, and #35 without renumbering them. It follows Runner 2.9.0 Prompt #35 behavior, including a manually transcribed Conversation ID, Black-default Icon Color, and default-off Library Search, but retains a separate personal state file and draft-only classification. It does not access ChatGPT, a browser, ChatGPT Library, account data, files, or any external service.

Launch it with the managed Python runtime:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/gc_draft_runner.py"
```

Use it only for intentionally abbreviated sessions destined for `GC SUPPLEMENTARY MATERIALS/GC DRAFTS`. It is not a substitute for the official 35-prompt Runner and cannot produce an official session.

## 4. Before Starting a Session

Before creating a new official session:

1. Select a topic from the current research plan or established scholarly priorities.
2. Confirm the correct model-generation folder under `GC TEXT FILES/`.
3. Confirm the topic directory where the final transcript should be stored.
4. Confirm the Microsoft Excel `.xlsx` spreadsheet index associated with that topic directory.
5. Open Grand Chronology Runner or prepare the canonical prompt sequence from `GC_GUIDELINES.md`.
6. Confirm the metadata values that will be used in Prompt #35, including the exact full ChatGPT conversation UUID for a current ChatGPT session.
7. The Runner uses one topic for all applicable prompts. If an approved contextual Prompt #1 exception is required, prepare that first prompt manually outside the Runner.
8. If a preserved or separately conducted session uses the approved Local Ollama title exception, record `SESSION PROFILE: LOCAL_OLLAMA` outside the ChatGPT-only Runner workflow.

The current model-generation tree and destination for new template-conforming examples is:

```text
GC TEXT FILES/GC GPT-5.6
```

## 5. Running an Official Session

Use the fixed 35-prompt sequence exactly, subject to one controlled allowance: Prompt #1 must retain the frame `What is <nonempty subject>?` but may include a contextual qualifier needed to disambiguate the initial query. Prompts #2 through #34 must not be rewritten, shortened, merged, reordered, or adapted to the topic.

Recommended procedure:

1. Open Grand Chronology Runner.
2. Enter the primary topic and metadata values. Transcribe the full canonical ChatGPT Conversation ID exactly; the Runner does not retrieve, infer, generate, normalize, or fabricate it.
3. Use the Runner's single Topic field for the standard ChatGPT workflow. Prepare any approved contextual Prompt #1 exception manually outside the Runner.
4. Copy each prompt into ChatGPT in order.
5. After each response, advance to the next prompt.
6. At Prompt #35, insert the generated metadata block.
7. Add the live timestamp using the required timestamp format.
8. Submit Prompt #35 and allow ChatGPT to produce the conversation summary.

The prompt sequence is intentionally stable even when a prompt seems awkward for a particular topic. Category mismatch is not itself a protocol error.

## 6. Prompt #35 Requirements

Prompt #35 must include the required metadata block. At minimum, it must preserve:

- Topic line in brackets
- `AI-GENERATED TITLE: "..."` with a quoted, non-placeholder value for standard sessions
- `CONVERSATION ID: ...` immediately after `AI-GENERATED TITLE`, containing the full canonical lowercase, hyphenated ChatGPT conversation UUID for current and future ChatGPT sessions
- `ASSISTANT: ...`
- `DEVELOPER: ...`
- `USER: ...`
- Settings details when applicable, including the current `GENERAL` subsection (`APPEARANCE`, `CONTRAST`, `ACCENT COLOR`, `ICON COLOR`, `LANGUAGE`, `HIGHER INTELLIGENCE`, `ENABLE DICTATION`), `INTELLIGENCE` subsection (defaulting to `GPT-5.6 Sol` and `HIGH`), and exact `ADVANCED` order (`WEB SEARCH`, `CANVAS`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`)
- Personalization details when applicable, including the current `PET` field between Custom Instructions and About You
- Terminal timestamp line
- Closing summary request phrase

`LIBRARY SEARCH` defaults to `OFF` and is only a manual record of the setting observed for the session. The Runner does not access or configure ChatGPT, a browser, ChatGPT Library, account data, files, or an external service.

An approved local Ollama session may omit `AI-GENERATED TITLE` only when the metadata block includes `SESSION PROFILE: LOCAL_OLLAMA`. A ChatGPT `CONVERSATION ID` does not apply to Local Ollama. This exception does not waive any other identity, settings, timestamp, or summary-request requirement. Existing preserved local Ollama sessions created before the explicit profile field may remain recognizable through their unambiguous local runtime metadata.

The timestamp line must include:

- Human-readable local date and time in Eastern Time (America/New_York) with time-zone abbreviation and UTC offset
- RFC 2822 timestamp with numeric UTC offset
- ISO 8601 timestamp converted to UTC `Z` at second-level precision
- `UNIX TIMESTAMP`
- `[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE]`
- `Could you please provide a summary of this conversation?`

The timestamp line is inserted as the final line of Prompt #35 using the Time Stamper extension. Configure Time Stamper's `$1` helper as the UTC-conversion field: use `$1 offset = 4` during EDT and `$1 offset = 5` during EST, with `$1 Format` set to `Y-m-d\TH:i:s\Z`.

Use `GC_GUIDELINES.md` for the exact template.

For new official sessions, the current timestamp convention remains the expected standard. Older or transitional timestamp conventions may be identified through review of the session record or, optionally, by the Verifier. Those classifications do not replace the current requirement for newly created sessions.

## 7. Exporting a Session

Effective July 29, 2026, Mark Zhao / ChatGPTExporter.com version `6.8.1` is the adopted primary individual-conversation Markdown exporter.

**Status: ADOPTED — EACH OPERATION REQUIRES SEPARATE OWNER AUTHORIZATION**

This adoption does not itself authorize installation, browser or extension operation, ChatGPT access, any production export, transcript placement, spreadsheet work, or SQLite-index work. Do not begin those activities without separate owner authorization. The complete controlling procedure is in `GC_GUIDELINES.md`, and the additive decision record is:

```text
GC ARCHIVE/GC 2026/GC MARK ZHAO CHATGPT EXPORTER ADOPTION DECISION - 2026-07-29.md
```

GPT-5.6 is the transition boundary. Mark Zhao `6.8.1` is the default beginning with GPT-5.6; earlier generations retain their historical exporter and filename conventions. Existing Mark tests and pilots remain inactive historical evidence rather than official preservation exports.

### Pre-export authority and environment

Before any separately authorized operation:

1. Confirm that the authority covers the specific export event or an approved routine workflow.
2. Confirm that the source is not part of a transcript-replacement or repair operation.
3. Record the conversation title, full conversation ID, intended classification, expected user and assistant counts, and intended active path.
4. Use a dedicated local, nonsynchronized Grand Chronology Chrome profile containing no unrelated extensions.
5. Confirm that the extension is Mark Zhao / ChatGPTExporter.com, extension ID `ilmdofdhpnhffldihboadndccenlnfll`, installed only from the official authorized Chrome Web Store distribution.
6. Confirm that the installed version is exactly `6.8.1`. Stop if it differs.
7. Confirm that permissions, disclosures, account requirements, payment requirements, cloud behavior, and export behavior match the approved evidence. Stop on a material difference.
8. Confirm that no exporter account, payment, trial, OAuth grant, synchronization, cloud, upload, remote-conversion, or public-sharing function is enabled.
9. Confirm that the exact staging root was separately approved and is an ordinary local, nonsymbolic, nonsynchronized directory outside the repository and `GC TEXT FILES`.
10. Keep all unrelated ChatGPT conversations closed and do not create a public share link or open external citations.

### Required settings

Use exactly one current conversation and Markdown only. Include all visible user and assistant messages, explicit role labels when configurable, the title, export and message timestamps, conversation link, web sources, and Deep Research references. Disable or do not use:

- selected-message and assistant-only modes;
- folder, project, date-range, bulk, and export-all modes;
- thought, reasoning, analysis, or hidden-process export;
- PDF, text, CSV, JSON, image, or other parallel formats; and
- cloud, synchronization, upload, Drive, remote conversion, and public sharing.

If any required setting is unavailable, renamed, combined, or materially changed, stop rather than infer equivalence.

### Export, staging, and provenance

When operation is separately authorized:

1. Open exactly one recorded private conversation without editing, regenerating, branching, renaming, sharing, archiving, or deleting it.
2. Enable Mark Zhao only for the authorized operation.
3. Create a new event directory:
   `YYYYMMDDTHHMMSSZ__chat-<full-conversation-id>__mark-zhao-6.8.1`
4. Export exactly one Markdown file into that directory.
5. Wait for download completion, then disable the extension immediately and record disablement.
6. Before opening the file in an editor, confirm it is a regular `.md` file and not a symbolic link.
7. Record the exporter-supplied filename and exact initial path.
8. Record the conversation title and ID, exporter version, export start and completion times, browser and operating-system versions, settings, byte count, and SHA-256 in a separate event record.
9. Preserve the raw Markdown byte-for-byte. Do not add provenance, correct text, normalize Markdown, or allow an editor to autosave it.
10. Preserve the exact workflow-emitted filename. Do not reconstruct, normalize, retimestamp, slugify, or rename it.
11. Stop on an exact or case-only filename collision, source-conversation or branch ambiguity, active-directory mismatch, or checksum discrepancy.

### Mandatory human review

Compare the staged Markdown directly with the visible source while the exporter is disabled. For every export:

- match title and conversation ID across the source, event record, and embedded Markdown link;
- compare the complete first user message and final assistant response;
- verify role counts, order, attribution, and consecutive assistant fragments;
- compare the opening, ending, and at least one interior anchor of every assistant response;
- compare the five longest or densest responses paragraph by paragraph;
- compare Prompt #35 and the final summary literally for a completed official session;
- compare the declared final metadata-summary exchange for an intentionally abbreviated draft;
- compare all visible citation groups, source labels, and link targets without opening them;
- inspect lists, tables, quotations, code, mathematics, Unicode, punctuation, and long-response interior content;
- reject unresolved internal `turn...` tokens, hidden reasoning or system/tool material, unintended branches, duplication, reordering, or cross-conversation content; and
- recalculate byte count and SHA-256 after review.

Any anomaly or reviewer uncertainty requires complete review of the affected response. Grand Chronology Verifier remains optional and advisory; it is not a substitute for direct review.

### Acceptance and placement

Only a file that passes every applicable gate may proceed to a separately authorized placement step. Before placement:

1. classify the source session as official, extra chat, draft, protocol error, or other supplementary material;
2. retain the exact filename emitted by the authorized Mark workflow;
3. confirm the source conversation and branch identity and the approved active directory;
4. confirm that neither an exact nor a case-only destination collision exists;
5. confirm that the pre-placement byte count and SHA-256 match the initial raw values; and
6. obtain the required human acceptance.

Recalculate byte count and SHA-256 after placement. After a transcript has been placed under `GC TEXT FILES`, do not modify, overwrite, rename, move, delete, unlock, normalize, repair, or replace it.

Update the corresponding `.xlsx` spreadsheet only after accepted placement and under separate workflow authority. Perform SQLite-index work only after the transcript and spreadsheet stages and under the separate index workflow.

The exact workflow-emitted filename is both the recorded exporter filename and, after separately authorized acceptance and placement, the active GPT-5.6 transcript filename. Earlier model generations retain their historical timestamp-leading filenames.

The exact four-record GPT-5.6 replacement exception completed on August 2, 2026, under Authorization ID `GC-GPT56-MZ681-CONSOLIDATED-COMPLETION-2026-08-02-PHASE4D`. Its central evidence is `GC ARCHIVE/GC 2026/GC GPT-5.6 MARK ZHAO TRANSITION EVENT MANIFEST - 2026-08-02.json`, and its consolidated transition commit is `bf24be85734c7bfa437348d6609c83e95f35ef6b`. Big Bang, Musical Protolanguage Theory, and Planck Epoch retain official classifications; Battles of Lexington and Concord remains a draft. The completed manifest and validation preserve the exact source, archive, successor, conversation and branch identity, checksum, owner-authored workbook, fidelity-review, and 432-session SQLite evidence. This exception is closed, must not be reused or expanded, and does not authorize replacement of any other transcript or any future exporter, workbook, placement, or SQLite operation. Ordinary transcript immutability remains controlling.

After the exported transcript has been placed under `GC TEXT FILES`, do not modify, overwrite, rename, move, or delete that archived transcript file. Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation.

## 7A. Archived OpenAI Export Stager

Active development and operational use of Grand Chronology OpenAI Export Stager version `1.0.1-phase5` ceased by owner decision on July 28, 2026.

- `development_status: CEASED`
- `operational_status: INACTIVE`

The complete application directory is preserved at:

```text
GC ARCHIVE/GC 2026/GC OPENAI EXPORT STAGER
```

Its preserved development, testing, validation, adoption, and operational-use records remain part of the historical record. The archived application is not an active export method and should not be run as part of the current session workflow.

## 8. Storing Files Correctly

Official topic folders are reserved for protocol-compliant sessions. Their status depends on the session record and does not require a Verifier run or report.

Use this classification:

| Folder | Use |
| --- | --- |
| Official topic folder | Protocol-compliant official session with the complete 35-prompt protocol and valid Prompt #35 metadata. |
| `GC EXTRA CHATS` | Legitimate duplicate or test session using the complete 35-prompt sequence. |
| `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` | Incomplete drafts, partial exports, unfinished runs, or experimental material not completed as an official 35-prompt session. |
| `GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS` | Completed authentic sessions intended to be official but invalidated by an omitted prompt, malformed Prompt #35 metadata, or significant prompt wording error. |
| Controlled staging or separately authorized evidence location outside transcript folders | Exporter-damaged, questionable, failed, or unresolved output. |

Do not use `GC EXTRA CHATS` for protocol-error sessions. Reserve it for complete duplicate or test conversations.

Existing archived transcript files in all of these folders remain immutable preservation records. A corrected session should be added as a new transcript; the flawed original should remain preserved in its appropriate location.

## 9. Using the SQLite Text Files Index

The official local SQLite index catalogs session files under `GC TEXT FILES`, including current `.md` exports and preserved legacy `.txt` files. It is useful for archive search, metadata review, timestamp convention review, duplicate detection, and post-addition checks after new session files are added. The session catalog includes a nullable `conversation_id` extracted from Prompt #35, with fallback to a directly parsed Mark Zhao header UUID only when the Prompt #35 field is absent. It never uses spreadsheets or inferred identifiers, and absence does not change historical metadata-quality labels.

The index package is located at:

```text
GC TEXT FILES/GC INDEX
```

Rebuild the index after adding new session files or after an approved archival reorganization has occurred outside application workflows:

```bash
make index-rebuild
```

Run the standard index checks:

```bash
make index-check
```

Review extracted metadata quality:

```bash
make index-quality
```

Review remaining metadata gaps:

```bash
make index-gaps
```

Review timestamp convention classifications:

```bash
make index-timestamps
```

Do not invoke or rebuild the index as part of exporter operation. Export review, transcript placement, spreadsheet entry, and SQLite indexing are separate stages. Exporter adoption alone does not authorize provenance columns or further index-schema changes.

Use the local index documentation for details:

```text
GC TEXT FILES/GC INDEX/README.md
GC TEXT FILES/GC INDEX/USER_GUIDE.md
```

## 10. Optional Use of Grand Chronology Verifier

Grand Chronology Verifier may be used to examine a completed Markdown session, but its use is entirely optional and is not required for completion, classification, archival placement, indexing, retention, or official status. Protocol compliance is determined from the session record itself rather than from the presence or absence of a Verifier result.

To launch the optional application from the repository root:

```bash
make verifier-run
```

Equivalent direct source command:

```bash
python3 "GC APPS/GC VERIFIER/gc_verifier.py"
```

Independently of whether the Verifier is used, a valid official session should satisfy:

1. Exactly 35 normalized USER prompts.
2. Exactly 35 normalized ASSISTANT responses.
3. Correct USER/ASSISTANT alternation.
4. The canonical `What is <nonempty subject>?` frame for Prompt #1 and canonical prompt stems for prompts 2 through 34. A contextual Prompt #1 qualifier is permitted.
5. Required Prompt #35 identity metadata fields.
6. Recognizable Prompt #35 timestamp metadata.
7. Closing summary request phrase.

If the Verifier is used, its document-level status remains binary: `PASS` or `FAIL`. These are advisory application outputs rather than determinations of official status. A present Conversation ID is checked for canonical UUID syntax and placement; if a directly parsed Mark Zhao header UUID differs, the Verifier reports an advisory discrepancy. Absence of this newer field in an immutable historical transcript does not by itself change classification, metadata quality, or document status. A `PASS` indicates that the file is structurally valid under the Verifier's current rules, but it does not necessarily indicate that the file uses the newest timestamp convention. The optional timestamp convention status can help identify whether the timestamp is `current`, transitional, legacy, missing, or unrecognized.

If the optional Verifier reports `FAIL`, review the source record to determine whether the session is a draft, a protocol error, or a file that needs to be redone as a new official session. The application result is diagnostic evidence and is not, by itself, an archival ruling. If the Verifier reports `PASS` with a former timestamp convention, preserve the file as exported and record the convention status rather than modifying the transcript.

## 11. Handling Failed or Imperfect Sessions

Do not repair official transcripts in place.

Use the following rule:

- If the session is incomplete, partial, or unfinished, place it under `GC SUPPLEMENTARY MATERIALS/GC DRAFTS`.
- If the session was completed and intended to be official but has a structural protocol defect, place it under `GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS`.
- If the session is a complete legitimate duplicate or model test with all 35 prompts, place it under `GC EXTRA CHATS`.
- If the problem is only a minor typo that does not break the protocol, preserve the file and document the issue separately if needed.
- If the exporter output is damaged, questionable, incomplete, or unresolved, keep it outside `GC TEXT FILES`; do not classify the damaged file as a faithful draft or protocol error merely because the source session belongs to one of those categories.

When a protocol-error session is redone correctly, the corrected session should be stored in the proper official topic folder, while the flawed original should remain preserved in the appropriate supplementary location.

A faithful export of a defective source and an exporter-damaged file are different. Preserve a faithful raw export and classify the source session. Preserve an exporter-damaged file outside transcript folders until the owner decides its evidentiary disposition.

Do not repeat a passing export. One repeat may occur only after a failed, interrupted, materially discrepant, or ambiguous first export and only when the applicable operational authorization permits it. Preserve both outputs unchanged and record separate filenames, timestamps, byte counts, SHA-256 values, and review results. A first failure followed by an apparent pass requires an independently authorized reference and owner disposition before placement. More than one repeat requires separate owner authorization.

Pionxzh version `2.32.3` remains the approved fallback candidate, but it and Tampermonkey require separate owner authorization before installation, activation, or use. Mark Zhao failure does not activate the fallback automatically.

Superpower ChatGPT version `8.3.0` must not be used for Grand Chronology preservation exports. Existing Superpower records and Verifier compatibility remain preserved historical evidence.

Suspend operation if the installed Mark Zhao version changes, the ChatGPT interface materially changes, a required setting disappears, permissions or disclosures change, embedded conversation identity is lost, an unexpected format or remote function appears, or a mandatory review gate fails. Leave all staged and archived files unchanged and request owner direction.

## 12. Using GC NLP

GC NLP can answer questions over selected Markdown transcripts. It is intended for grounded retrieval and analysis, not protocol validation.

Install with mamba when dependencies are needed:

```bash
mamba env create -f "GC APPS/GC NLP/environment.yml"
mamba activate gc-nlp
```

Run from the repository root:

```bash
python3 "GC APPS/GC NLP/gc_nlp.py"
```

For app-specific usage examples, see:

```text
GC APPS/GC NLP/README.md
```

## 13. Using GC MCP Server

GC MCP Server provides read-only Model Context Protocol access to the local archive index and selected verification summaries. It is intended for AI clients that need controlled access to Grand Chronology metadata, search, timestamp audits, duplicate checks, and bounded transcript excerpts. Relevant metadata, list, and search results expose nullable `conversation_id`; session listing and full-text search accept an optional exact canonical Conversation ID filter.

Install the MCP dependency when needed:

```bash
cd "GC APPS/GC MCP SERVER"
python3 -m pip install -r requirements.txt
```

Run local checks:

```bash
make mcp-check
```

Run over stdio from the repository root:

```bash
make mcp-run
```

For app-specific tool and resource details, see:

```text
GC APPS/GC MCP SERVER/README.md
GC APPS/GC MCP SERVER/USER_GUIDE.md
```

The MCP server is read-only. It must not be used to edit, overwrite, rename, move, or delete archived transcript files.

## 14. Updating Project Documentation

Update documentation when behavior, workflow, or directory rules change.

Use this hierarchy:

1. `GC_GUIDELINES.md` for canonical methodology.
2. `README.md` for top-level orientation.
3. `USER_GUIDE.md` for day-to-day usage.
4. `GC TEXT FILES/GC INDEX/README.md` and `GC TEXT FILES/GC INDEX/USER_GUIDE.md` for index-specific operation.
5. Application `README.md` files for application-specific operation.
6. `CHANGELOG.md` files for index, application, and other behavioral or release changes.
7. `AGENTS.md` files for AI-agent and contributor rules.

Do not embed full application source code in `GC_GUIDELINES.md`. Source code belongs in the application folders. Historical code-heavy documentation snapshots may be preserved in `GC ARCHIVE/`.

## 15. Preservation Rules

The archive should preserve provenance and traceability.

Follow these rules:

- Do not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`.
- Treat official Markdown exports and preserved legacy text exports as immutable preservation records.
- Prefer errata, annotations, revised sessions, index metadata, and supplementary notes over transcript edits.
- Do not place generated reports, build artifacts, cache files, or temporary files in official transcript folders.
- Preserve timestamp-leading filenames.
- Do not reuse filename timestamps.
- Keep protocol failures visible rather than hiding them in official topic folders.
- Keep archived builders, old builds, and superseded files clearly separated from active application source.

## 16. Routine Maintenance Checklist

Use this checklist after major documentation or application changes:

1. Confirm `GC_GUIDELINES.md` still reflects the canonical methodology.
2. Confirm `README.md` points to the correct current applications and folders.
3. Confirm this user guide matches the active workflow.
4. Confirm app-specific README and changelog files match actual behavior.
5. Confirm `GC TEXT FILES/GC INDEX` documentation matches the current index behavior.
6. Check for incorrect variants of `GC SUPPLEMENTARY MATERIALS`.
7. Confirm active Verifier references use `gc_verifier.py`.
8. Remove disposable files such as `.DS_Store` or `__pycache__` when appropriate.
9. Preserve archived historical material unless removal is explicitly authorized.
10. Treat tracked `GC ARCHIVE` files as append-only preservation records; add new evidence instead of revising existing files.
11. Run `make git-check` before committing repository changes.
12. Run `make recovery-test` after substantive Git recovery or safeguard changes and confirm that the temporary clone was removed.

The root Makefile provides a non-destructive documentation and path check:

```bash
make check
```

The root `make check` target also delegates to all four official application Makefiles and runs the reproducible index-source and Git-scope checks. If Python compile checks create local `__pycache__` directories, remove them after validation or use the relevant `clean-preview` target to review disposable files before cleaning.

## 17. Quick Reference

List primary root and SQLite index documentation paths:

```bash
make docs
```

Run active applications from the repository root:

```bash
make runner-run
make verifier-run
make nlp-run
make mcp-run
```

Equivalent direct commands:

```bash
python3 "GC APPS/GC RUNNER/gc_runner.py"
python3 "GC APPS/GC VERIFIER/gc_verifier.py"
python3 "GC APPS/GC NLP/gc_nlp.py"
python3 "GC APPS/GC MCP SERVER/run_gc_mcp_server.py" --help
```

Compatibility aliases remain available:

```bash
make run-runner
make run-verifier
make run-nlp
make run-mcp
```

Primary documentation:

```text
README.md
GC_GUIDELINES.md
USER_GUIDE.md
AGENTS.md
```

Current model-generation tree and destination for new template-conforming examples:

```text
GC TEXT FILES/GC GPT-5.6
```
