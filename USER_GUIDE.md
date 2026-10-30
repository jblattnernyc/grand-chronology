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

Maintain independent backups of excluded material that cannot be reconstructed from tracked sources, except Active GC Project Workspaces, which follow the risk-based policy below. `GC PUBLIC EDITION` retains its separate backup coverage. Committed and pushed `GC ARCHIVE` file contents and paths are recoverable from the private Git remote; project policy does not require a separate external or metadata-preserving backup of that tree. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps, so a clone cannot restore those properties. Archive additions are not protected by the remote until pushed. After cloning the private repository, obtain `GC PUBLIC EDITION` separately and run `make index-rebuild-check` to create and validate the local SQLite database.

Use `make git-check` before committing. The repository safeguards reject forbidden tracked paths and prevent modifications, deletions, renames, or moves of existing archived transcripts and tracked `GC ARCHIVE` records while allowing new preservation additions. Active application source is maintained outside `GC ARCHIVE`.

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

## 2A. Active GC Project Workspaces and Archival Accession

Use an Active GC Project Workspace for a finite project, assessment, report, experiment, remediation campaign, or similar undertaking that needs ordinary revision before it becomes historical evidence.

The owner must authorize the exact top-level path and scope. Use a distinct root-level name such as:

```text
GC INDEX QUALITY ASSESSMENT/
GC VERIFIER REMEDIATION PHASE 1/
GC GPT-5.6 PROTOCOL REVIEW/
```

These are temporary project workspaces, not new permanent repository roots. The established roots `GC APPS`, `GC ARCHIVE`, `GC TEXT FILES`, and `GC PUBLIC EDITION` retain their existing roles.

### Development state

While active, the workspace:

- remains outside `GC ARCHIVE`;
- is mutable within its exact authorized scope;
- is ordinarily untracked;
- must not be staged, committed, or pushed at its root-level development path; and
- does not authorize changes to transcripts, existing archive records, unrelated application source, spreadsheets, the SQLite index, exporter staging, or `GC PUBLIC EDITION`.

The private Git remote does not protect an untracked workspace before authorized accession and push. Independent backup is recommended when the work will remain active for an extended period or would be difficult to recreate, but neither backup availability nor backup verification is a prerequisite for authorized workspace creation, development, or closeout. The owner may accept temporary loss risk or use shorter phases to limit the amount of unbacked work.

### Closeout state

Complete closeout before moving the folder. The final report or status record should identify:

- the project and purpose;
- the final status and outcome;
- known limitations;
- the preservation purpose;
- applicable test results; and
- any continuing canonical active-source location.

A terminal status may be successful or unsuccessful. `COMPLETE`, `COMPLETE WITH LIMITATIONS`, `CEASED`, `FAILED`, `SUPERSEDED`, and `ABANDONED` are all legitimate when accurately documented.

Remove credentials, caches, virtual environments, dependency folders, bytecode, application bundles, disk images, disposable build output, temporary files, and symbolic links. Confirm the exact destination, the absence of exact and case-only collisions, and owner acceptance. If continuing application source was accepted, incorporate it into its separately authorized canonical location under `GC APPS` before accessioning the completed development record.

### Accession state

Archival accession requires separate authorization. Move the whole accepted folder once into the year in which closeout and accession occur:

```text
GC <PROJECT NAME>/
    ↓
GC ARCHIVE/GC <ACCESSION YEAR>/GC <PROJECT NAME>/
```

Do not leave competing active and archival copies. Verify that the source path is absent and that the destination contains the complete accepted inventory. After verified placement, treat the folder as immutable immediately. Apply and verify `uchg` on the preserved files as a mandatory step covered by the standing owner authorization. Stage, run `make git-check`, commit, and push only when those Git operations are expressly authorized.

The Git scope safeguard rejects tracked noncanonical root-level `GC ` folders, so an active workspace cannot be committed accidentally at its development path. It permits a new archive addition at a valid `GC ARCHIVE/GC YYYY` destination while continuing to reject every modification, deletion, rename, or move of an existing archive record. It also rejects case-only tracked-path collisions, archive symbolic links, and ineligible dependencies, caches, bytecode, and application build products.

### Filesystem protection

The owner-confirmed rule of October 23, 2026 covers existing preserved records and future placements. After accepted placement and content verification, the operator applies and verifies macOS `uchg` flags on preserved transcript files and finalized archive files without another flag-specific approval. Preserve all other flags and file bytes. Accepted completed supplementary response companion records, including preserved RTF originals and new Markdown records, receive the same protection. Maintainable blank templates, working indexes, active applications and workspaces, live documentation, disposable files, and the separate public edition are excluded. Leave shared directories available for additions and preserve existing directory flags. See [Filesystem protection of preserved records](GC_GUIDELINES.md#filesystem-protection-of-preserved-records) for exact scope, failure handling, and recovery requirements.

This is a mandatory archival-workflow step, not a background service. Git does not retain these flags; reapply them after validating a retained clone or restoration. Do not apply them to disposable recovery-test clones. A protection failure must be reported, and preserved records must never be unlocked for editing.

### Later work

Never reopen an accessioned folder. Create a separately authorized successor workspace, erratum, addendum, or revised assessment, or continue maintenance in the applicable canonical active-source directory. The archived predecessor remains unchanged.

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
GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py
```

Version `0.10.0-personal` presents canonical Prompts #1, #2, #14, #30, #31, and #35 without renumbering. Its settings and Prompt #35 follow Runner 3.3.0, including Layout and visuals and the October 8 presets, with fixed draft Notes before the copy-time timestamp. It incorporates Runner 3.2.0 fixed identities, inactive dictation preservation, and completed-button color. Personal state schema 8 reads earlier states without changing files on load and preserves session information, retired values, and unfamiliar keys. It remains a separate, unpackaged, draft-only script with no external-service operation. The owner accepted its source interface on October 8, 2026; he subsequently confirmed its interface and saved settings and accepted the completed result for GPT-6 activation on the same date. See the [Draft Runner README](GC%20APPS/GC%20RUNNER/docs/GC%20DRAFT%20RUNNER/README.md) for details.

Launch it with the managed Python runtime:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py"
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

The active GPT-6 generation tree, activated with owner acceptance on October 8, 2026, is:

```text
GC TEXT FILES/GC GPT-6
```

## 5. Running an Official Session

Use the fixed 35-prompt sequence exactly, subject to one controlled allowance: Prompt #1 must retain the frame `What is <nonempty subject>?` but may include a contextual qualifier needed to disambiguate the initial query. Prompts #2 through #34 must not be rewritten, shortened, merged, reordered, or adapted to the topic.

Recommended procedure:

1. Open Grand Chronology Runner.
2. Enter the primary topic and metadata values. Transcribe the full canonical ChatGPT Conversation ID exactly; the Runner does not retrieve, infer, generate, normalize, or fabricate it.
3. Use the Runner's single Topic field for the standard ChatGPT workflow. Prepare any approved contextual Prompt #1 exception manually outside the Runner.
4. Copy each prompt into ChatGPT in order.
5. After each response, advance to the next prompt.
6. At Prompt #35, complete the metadata and use the Runner’s Copy control to generate the complete block, including its timestamp.
7. Paste promptly. Before submission, confirm that the pasted terminal line ends with the closing summary request and has no trailing characters. If delayed or if the pasted block is altered, copy Prompt #35 again, replace the entire unsent block, and check it once more.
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
- Composer Model and Thinking effort, followed by General and Personalization settings as specified below
- Terminal timestamp line
- Closing summary request phrase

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

An approved local Ollama session may omit `AI-GENERATED TITLE` only when the metadata block includes `SESSION PROFILE: LOCAL_OLLAMA`. A ChatGPT `CONVERSATION ID` does not apply to Local Ollama. This exception does not waive any other identity, settings, timestamp, or summary-request requirement. Existing preserved local Ollama sessions created before the explicit profile field may remain recognizable through their unambiguous local runtime metadata.

The timestamp line must include:

- Human-readable local date and time in Eastern Time (America/New_York) with time-zone abbreviation and UTC offset
- RFC 2822 timestamp with numeric UTC offset
- ISO 8601 timestamp converted to UTC `Z` at second-level precision
- `UNIX TIMESTAMP`
- `[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE]`
- `Could you please provide a summary of this conversation?`

Beginning with Runner `3.0.0`, each Copy action for Prompt #35 generates the complete terminal timestamp line from one system-clock reading. Eastern Time is derived through `America/New_York`, including automatic daylight saving transitions. The human-readable, RFC 2822, UTC ISO 8601, and Unix fields represent the same instant at second-level precision. The existing archival marker and closing summary request remain on the final line.

Time Stamper is no longer required once you actually use the updated Runner source or application build. Older installed builds retain their previous behavior. The separately maintained private Draft Runner adopts the same copy-time timestamp workflow beginning with `0.8.0-personal`. Use the Runner’s Copy button or its copy-current-prompt shortcut outside text fields, and paste promptly. If delayed before submission, copy again and replace the unsent block. The timestamp records copying time, not submission time. Confirm that the computer clock is correct.

The preview retains an explicit copy-time placeholder. Selecting and copying preview text directly does not generate a timestamp. Generated timestamps are never saved as reusable session state or presented as live previews. Copies within the same second may legitimately agree.

The former Time Stamper configuration remains documented as historical reference in `GC_GUIDELINES.md`.

Use `GC_GUIDELINES.md` for the exact template.

For new official sessions, the current timestamp convention remains the expected standard. Older or transitional timestamp conventions may be identified through review of the session record or, optionally, by the Verifier. Those classifications do not replace the current requirement for newly created sessions.

## 7. Exporting a Session

Effective August 25, 2026, the current official Chrome Web Store release of Mark Zhao / ChatGPTExporter.com is the adopted primary individual-conversation Markdown exporter under a rolling-current-version policy. Version `6.10.0` was documented as current on August 25, 2026. Use the current official release supplied through Chrome's update process; older versions are historical references, not available operating alternatives. Routine updates do not require separate requalification. Availability does not establish preservation fidelity or acceptance of an export.

**Status: ADOPTED — EACH OPERATION REQUIRES SEPARATE OWNER AUTHORIZATION**

This adoption does not itself authorize installation, browser or extension operation, ChatGPT access, any production export, transcript placement, spreadsheet work, or SQLite-index work. Do not begin those activities without separate owner authorization. The complete controlling procedure and linked owner decisions are in `GC_GUIDELINES.md`.

GPT-5.6 is the transition boundary. The exact current official Mark Zhao release is the default beginning with GPT-5.6; earlier generations retain their historical exporter and filename conventions. Existing Mark tests, pilots, and regression outputs remain inactive historical evidence rather than official preservation exports.

### Pre-export authority and environment

Before any separately authorized operation:

1. Confirm that the authority covers the specific export event or an approved routine workflow.
2. Confirm that the source is not part of a transcript-replacement or repair operation.
3. Record the conversation title, full conversation ID, intended classification, expected user and assistant counts, and intended active path.
4. Use a dedicated local, nonsynchronized Grand Chronology Chrome profile containing no unrelated extensions.
5. Confirm that the extension is Mark Zhao / ChatGPTExporter.com, extension ID `ilmdofdhpnhffldihboadndccenlnfll`, installed only from the official authorized Chrome Web Store distribution.
6. Confirm and record the exact installed version for the authorized operation. This provides traceability, not a requirement to investigate every update. Routine updates alone require no separate audit, regression export, decision record, version approval, or suspension.
7. Confirm that identity, official distribution, permissions, disclosures, account and payment requirements, relevant interface and network behavior, output and filename behavior, and visible-content fidelity remain within the approved boundary. Stop on a material difference.
8. Confirm that no exporter account, payment, trial, OAuth grant, synchronization, cloud, upload, remote-conversion, or public-sharing function is enabled.
9. Confirm that the exact staging root was separately approved and is an ordinary local, nonsymbolic, nonsynchronized directory outside the repository and `GC TEXT FILES`.
10. Keep all unrelated ChatGPT conversations closed and do not create a public share link or open external citations.

You may perform browser inspection or control, export, accepted-new-transcript placement, and workbook editing yourself or authorize Codex to perform specified steps. John Blattner performs the mandatory direct human source comparison. Follow applicable tool instructions, ordinary safe interaction practices, and the exporter and preservation requirements. Inspection or export authority does not authorize messages or other source-conversation changes. Distinguish your attestations from Codex's observations. The current operator policy in `GC_GUIDELINES.md` controls; it grants no operational authority and does not reopen a terminated or completed workflow.

### Required settings

Use the following current preferred configuration as an evolving baseline. Preserve its intended functions as the extension evolves; update the active guidance when substantive changes warrant it. Cosmetic interface changes do not require a new settings decision.

| Setting | Required value |
| --- | --- |
| Show / Hide Export Buttons | On |
| Auto-close Selector After Export | On |
| Filename Format | `{Timestamp}-{Custom Part}-{Conversation Title}` |
| Custom Part | `ChatGPT` |
| Download handling | Chrome asks where each file should be saved |
| Conversation scope | Exactly one current conversation |
| Output format | Markdown only |
| Visible user and assistant messages | Include all |
| Explicit role labels | On when configurable |
| User role label | `Prompt` |
| Assistant role label | `Response` |
| Model name | On |
| Content Title | On |
| Conversation Link | On |
| Message Timestamps | On |
| User Info — Name | On; `John Blattner` |
| User Info — Email | Off |
| Date & Time | `All` |
| Date order | `Year/Month/Day` |
| Time format | `24h` |
| Web Search Sources | On |
| Deep Research References | On when applicable and available |
| Thought Process, reasoning, analysis, and hidden process | Off |
| Copy to Clipboard | Off |

Effective October 13, 2026, Model name: On and the exact role labels `Prompt` (User) and `Response` (Assistant) are part of the preferred configuration. The model name is supplementary exporter metadata, not independent model verification or a replacement for Prompt #35. All other settings and the unresolved export-fidelity disposition of the affected 6.13.0 staged exports remain unchanged.

Disable or do not use:

- selected-message and assistant-only modes;
- folder, project, date-range, bulk, and export-all modes;
- thought, reasoning, analysis, or hidden-process export;
- PDF, text, CSV, JSON, image, or other parallel formats; and
- cloud, synchronization, upload, Drive, remote conversion, and public sharing.

Review unavailable, renamed, moved, combined, or new controls according to their substantive effects on preservation, attribution, privacy, and output. Use a clear equivalent within the authorized operation without stopping solely for a label or location change. Investigate uncertain effects before relying on the control; stop the affected operation if a material uncertainty remains unresolved or preservation requirements cannot be met. Required source comparison and restrictions on external transmission remain in force; this flexibility does not accept defective output.

The exporter selection `Year/Month/Day` controls only the exporter's Date & Time presentation. It does not replace the Prompt #35 timestamp or the workbook Date and ISO 8601 values. Treat `{Timestamp}` as exporter-supplied filename metadata and verify its rendered form from the actual export. Preserve the complete emitted filename exactly; never reconstruct it from Prompt #35 or workbook metadata.

### Current export-staging folder

John Blattner uses `/Users/john-blattner/GC EXPORT STAGER` as the current holding directory for exported Grand Chronology sessions. Files remain there pending the required review, direct human source comparison, classification, and accepted placement in their respective folders under `GC TEXT FILES`. Corresponding Excel workbook updates and saved-entry validation follow accepted placement under the applicable owner authorization.

The existing authorization, staging-directory, exact-filename, raw-byte preservation, failure-handling, and transcript-immutability requirements continue to apply.

### Export and staging

When operation is separately authorized:

1. Open exactly one recorded private conversation without editing, regenerating, branching, renaming, sharing, archiving, or deleting it.
2. Enable Mark Zhao only for the authorized operation.
3. Export exactly one Markdown file into the approved ordinary local current-export staging directory.
4. Wait for download completion, then disable the extension immediately and confirm disablement in the private Codex task.
5. Confirm the exact source title and UUID, exact exporter version and official identity, required settings, expected counts, unchanged source state, and expected active branch.
6. Codex identifies exactly one newly added regular `.md` file and confirms that it is not a symbolic link.
7. Preserve the raw Markdown byte-for-byte. Do not add provenance, correct text, normalize Markdown, or allow an editor to autosave it.
8. Preserve the exact workflow-emitted filename. Do not reconstruct, normalize, retimestamp, slugify, or rename it.
9. Stop on zero, multiple, partial, ambiguous, unexpected, exact-collision, or case-only-collision candidates, or on source-conversation, branch, or destination uncertainty.

Routine authorized exports do not require a per-export JSON file, checksum manifest, network summary, regression matrix, technical checklist, or event subdirectory. Codex reports its staged-file finding in ordinary prose as `ACCEPTABLE FOR OWNER SOURCE COMPARISON` or `NOT ACCEPTABLE — OWNER DISPOSITION REQUIRED`.

### Mandatory human review

Compare the staged Markdown directly with the visible source while the exporter is disabled. For every export:

- match title and conversation ID between the source and embedded Markdown link;
- compare the complete first user message and final assistant response;
- verify role counts, order, attribution, and consecutive assistant fragments;
- compare the opening, ending, and at least one interior anchor of every assistant response;
- compare the five longest or densest responses paragraph by paragraph;
- compare Prompt #35 and the final summary literally for a completed official session;
- compare the declared final metadata-summary exchange for an intentionally abbreviated draft;
- compare all visible citation groups, source labels, and link targets without opening them;
- inspect lists, tables, quotations, code, mathematics, Unicode, punctuation, and long-response interior content;
- reject unresolved internal `turn...` tokens, hidden reasoning or system/tool material, unintended branches, duplication, reordering, or cross-conversation content.

Any anomaly or reviewer uncertainty requires complete review of the affected response. Grand Chronology Verifier remains optional and advisory; it is not a substitute for direct review.

### Acceptance and placement

Only a file that passes every applicable gate may proceed to a separately authorized placement step. Before placement:

1. classify the source session as official, extra chat, draft, protocol error, or other supplementary material;
2. retain the exact filename emitted by the authorized Mark workflow;
3. confirm the source conversation and branch identity and the approved active directory;
4. confirm that neither an exact nor a case-only destination collision exists;
5. obtain John Blattner's direct-comparison acceptance.

John Blattner or Codex, as authorized, moves the accepted new file into the exact final directory without editing or renaming it. Codex then confirms the destination, classification, exact filename, expected structure, absence of overwrite, and absence of an exact or case-only duplicate. After a transcript has been placed under `GC TEXT FILES`, do not modify, overwrite, rename, move, delete, unlock, normalize, repair, or replace it.

After accepted placement, Codex identifies the `.xlsx` workbook, sheet, row, schema, formatting convention, and exact transcript-supported values. John Blattner or Codex, as authorized, edits and saves only the approved entries. Codex validates the saved workbook read-only, including sequence, title, conversation ID, Date, ISO timestamp, exact filename, Notes, formatting consistency, and absence of unrelated logical changes. Perform SQLite-index work only under a later separate index authorization.

The exact workflow-emitted filename is both the recorded exporter filename and, after separately authorized acceptance and placement, the placed transcript filename in GPT-5.6 or a subsequent generation. Earlier model generations retain their historical timestamp-leading filenames.

The four-record GPT-5.6 replacement exception completed on August 2, 2026, and is closed. Its exact records, classifications, and evidence-preservation requirements are in `GC_GUIDELINES.md`. Do not reuse or expand the exception, replace any other transcript, or treat it as authority for future operations. Preserve the completed evidence and ordinary transcript immutability.

After the exported transcript has been placed under `GC TEXT FILES`, do not modify, overwrite, rename, move, or delete that archived transcript file. Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation.

### Completed-workflow boundaries

The August 25 six-source workflow is `COMPLETE — CLOSED AUGUST 27, 2026; NO CONTINUING OPERATIONAL AUTHORITY`. All six transcript placements and workbook records are complete. `GC_GUIDELINES.md` records their classifications, source-specific disposition, archived staging location, and retired roadmap.

Do not recreate the former external staging location, reuse the archived staging tree, repeat accepted exports, or resume the completed authorization. Preserve the completed records and use a separately approved ordinary local staging directory outside the repository and `GC TEXT FILES` for a future owner-authorized operation. SQLite and Git remain separate stages.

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
| `GC SUPPLEMENTARY MATERIALS/GC PAIRWISE COMPARISONS` | Companion records of explicit preference comparisons and actual choices. |
| `GC SUPPLEMENTARY MATERIALS/GC ITERATIVE REFINEMENTS` | Companion records of an original response, actual feedback or intervention, and resulting response. |
| `GC SUPPLEMENTARY MATERIALS/GC RESPONSE ALTERNATIVES` | Companion records of substantive alternatives generated without a user-requested retry and not presented as an explicit pairwise preference comparison. |
| Controlled staging or separately authorized evidence location outside transcript folders | Exporter-damaged, questionable, failed, or unresolved output. |

Do not use `GC EXTRA CHATS` for protocol-error sessions. Reserve it for complete duplicate or test conversations.

Existing archived transcript files in all of these folders remain immutable preservation records. A corrected session should be added as a new transcript; the flawed original should remain preserved in its appropriate location.

### Preparing supplementary response records

Use the coordinated GPT-6 Markdown templates in the corresponding category directories under `GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS`. These records accompany a session; they do not replace its transcript or count as additional official sessions.

1. Copy the appropriate blank template into a separate working record. Identify the ChatGPT model, interaction date, and category. Enter the topic in uppercase, such as `TOPIC: PROTO-MUSIC`. Replace `QUESTION NUMBER: #_/35` with the actual question number, such as `QUESTION NUMBER: #13/35`. Use `QUESTION:` for the complete question exactly as asked; do not uppercase or rewrite the question merely because the topic field is uppercase. These conventions apply to all three supplementary response categories and do not authorize retrofitting preserved records.
2. Fill `CONVERSATION ID: [UUID]` with the exact source ChatGPT conversation UUID copied from a verified source identifier. Do not infer it from a title, topic, date, or filename, and do not use a response/message ID. Resolve an unavailable or uncertain identifier with John Blattner before finalizing. This prospective requirement does not authorize changes to preserved records.
3. Paste complete responses faithfully. Pairwise records contain the actual preference-comparison notice, response not chosen, and response chosen. Refinements contain the original response, actual feedback or intervention, and resulting response. Alternatives contain a no-retry statement, response not included in the preserved session transcript, and response included in the preserved session transcript.
4. Preserve factual claims, wording, citations, links, and structured content without silent correction. Keep editorial notes clearly labeled outside reproduced responses. Compare the complete copied content and identification with the available source before acceptance; resolve missing content or uncertain attribution with the owner.
5. Use the underlying interaction date in both the document and filename, not the preparation date. Use `PAIRWISE COMPARISON - [TOPIC] - YYYY-MM-DD.md`, `ITERATIVE REFINEMENT - [TOPIC] - YYYY-MM-DD.md`, or `RESPONSE ALTERNATIVES - [TOPIC] - YYYY-MM-DD.md`. The UUID does not alter naming. Stop on exact or case-only collisions; never overwrite a record.
6. Under applicable acceptance and placement authority, place the completed record in its category, verify it read-only, and apply and verify `uchg` without changing bytes or other flags. Report protection failures. Accepted records are immutable; corrections are additive.

For these records, John Blattner copies and pastes the complete responses directly from ChatGPT. Codex may prepare metadata and blank response sections when authorized; it must not fill them from audit evidence, account exports, or other transcripts without explicit authorization. Keep the working file outside preserved-record category directories until you have completed, reviewed, and accepted it.

Use **ChatGPT Copy response → ordinary Paste (`⌘V`) in Visual Studio Code’s Markdown source editor** as the accepted default preparation method. Paste and Match Style (`⌥⇧⌘V` in many Mac applications) changes presentation to match surrounding text; it is not a guarantee of Markdown fidelity. The commands may be equivalent in plain-text mode, while visual editors may handle them differently. Use the latter only after verifying equivalent preservation of content and structure.

Compare the complete pasted answer against ChatGPT, including headings, emphasis, lists, table cells, citations and actual link destinations, code, mathematics, and the final paragraph. Inspect source text and a preview when available. Neither command can restore a URL or structure missing from the clipboard. Check for automatic text substitutions; keep incomplete or altered copies unfinished until resolved. Save UTF-8 Markdown, not renamed rich text. See [Copying and pasting response content](GC_GUIDELINES.md#copying-and-pasting-response-content) for the controlling procedure and its application-specific limitations.

Before copying an alternative response, verify the conversation UUID, exact question, and response identity against the preserved transcript and available accepted evidence. If the interface offers See versions, inspect the existing versions; a displayed version number alone does not establish chronological order or inclusion in the preserved transcript. Use the response-specific Copy control only when it is actually available for the identified response. Do not confuse Copy message for the user question with copying the assistant answer. If the versions view offers no response-copy control, stop and establish a separately tested copying procedure or an explicitly authorized source-retrieval fallback with the owner; do not assume that the main conversation’s Copy button copies the version displayed in a separate view. Do not regenerate, retry, edit the prompt, or create a new branch merely to obtain a copy. Viewing versions is not a preference vote or record acceptance.

The owner-accepted preparation method, adopted October 27, 2026, is **ChatGPT Copy response → ordinary Paste (`Command-V`) in Visual Studio Code**. Open the working `.md` file in the text editor, paste the complete response into its designated section, inspect the source, and use **Markdown: Open Preview to the Side** for comparison with ChatGPT. John Blattner performs the copying and pasting. Acceptance of this preparation method does not accept an individual record or waive complete source comparison and explicit resolution of discrepancies before placement.

The proto-music tests found identical text from ordinary Paste and the named Paste as Text command in VS Code. In TextEdit, ordinary Paste and Paste and Match Style also produced identical text and stored formatting, apart from saved window dimensions; their extracted text matched the VS Code Copy-response samples. Paste and Match Style added no source information, and RTF did not restore rendered tables, mathematics, or rich-text hyperlinks. The Copy-response samples retained Markdown structure and the final DOI URL but had recorded citation, emphasis, and mathematical-formatting deficiencies. Selecting displayed text for the VS Code tests lost additional structure and all URL destinations. These findings are specific to the tested response and do not certify other clipboard content, applications, or versions. Neither test sample was accepted as a completed companion record.

Invoke alternate commands by name when shortcuts are ambiguous: in the VS Code test, `Shift-Command-V` opened Markdown Preview even though the palette displayed that shortcut beside Paste as Text. Inspect actual results for paste transformations, formatting extensions, and automatic substitutions. This procedure does not authorize application-setting changes or source-conversation operation.

### Preparing a verified Markdown derivative

Effective October 28, 2026, an unchanged source capture and a readable preparation copy serve different purposes. Keep the unchanged capture as evidence; use a verified Markdown derivative when necessary presentation conversions make the response readable without changing its content. A preview interprets a Markdown file; it does not make that file an unchanged extraction. Successful pasting alone does not establish completeness.

Use this checklist:

1. **Verify identity.** Confirm the exact conversation UUID, question, and response. Do not infer order or transcript inclusion from interface version labels.
2. **Check the capture.** Direct owner copying remains the default when complete comparison confirms adequate capture. If it loses meaningful content or structure, preserve the sample unchanged and establish an explicitly authorized fallback. Retrieval from an existing OpenAI export ZIP requires separate authorization for the specified source and response. Neither a new export nor the inactive OpenAI Export Stager is authorized by this guidance.
3. **Preserve the source.** Retain the unchanged capture or extraction and original export source when used. Describe a decoded response string as such, not as a byte-identical copy of JSON serialization. Keep supporting evidence in the authorized location outside official transcript directories; stop on exact or case-only collisions.
4. **Prepare a separate copy.** Preserve wording, claims, qualifications, numbers, table entries, code, and mathematical content. Document only necessary source-verified presentation conversions, such as headings and emphasis, table structure, an explicitly supplied link converted to Markdown with its label and destination unchanged, or equation display delimiters with the expression unchanged. Do not silently correct content or infer citation destinations.
5. **Validate source and preview.** Compare the complete response and identification with the available source, then inspect headings, emphasis, lists, table cells, quotations, code, mathematics, citations, actual link destinations, and the ending in the intended reader. Record any renderer limitation. John Blattner performs complete source comparison and acceptance; a preview is not factual validation.
6. **Disclose limitations.** Keep unresolved citation markers visible and explain them outside the reproduced response. A separate final DOI does not establish an inline citation destination. Obtain explicit owner acceptance of any retained citation limitation and its disclosure. Missing substantive content or uncertain identity prevents finalization.
7. **Separate acceptance from placement.** Approval of a source, disclosure, or review copy does not by itself authorize incorporating it into a companion draft or establish a completed, placed, or accessioned record. Respect instructions to keep drafts unchanged. Technical evidence need not become routine companion metadata.

On October 28, 2026, the owner accepted both export-derived proto-music response review copies and their citation disclosures, separately authorized their incorporation, and subsequently accepted the completed companion and authorized its placement. The companion is now preserved in the GPT-6 GC RESPONSE ALTERNATIVES directory. Source approval, assembly authorization, completed-record acceptance, and placement authorization remain distinct decisions. The disclosed inline citation destinations remain unresolved. The trials do not establish that exports are always more complete than the interface or that one successful preview certifies other applications.

These rules apply to supplementary companions only. Official transcript exports retain their raw-byte, exact-filename, unresolved-token rejection, and acceptance rules. Existing preserved records remain immutable. See [Source preservation and verified Markdown preparation](GC_GUIDELINES.md#source-preservation-and-verified-markdown-preparation) for the controlling procedure.

The designations “included in the preserved session transcript” and “not included in the preserved session transcript” describe only the contents of that archival record. They do not establish the availability or deletion of other response versions in ChatGPT. Continuation from an answer is not a preference vote. Alternatives may be documented from the owner's reported occurrence without a verified technical generation trigger; distinguish reported and independently established facts. Preliminary plans, progress messages, reasoning recaps, and formatting-only differences do not qualify.

Record only feedback and actions that occurred. Do not require ratings or presume a resulting answer is superior. Different-session dates distinguish refinements; no repeated-same-day refinement structure or mixed-case workflow is needed. Apart from the required Conversation ID, routine records do not require response/message IDs, hashes, technical incident metadata, elaborate provenance fields, or evidence scoring.

Blank templates remain maintainable and are excluded from immutable-file protection. Preserve pre-GPT-6 RTF originals in place; no retrospective conversion is authorized. Only verified unused GPT-6 templates may be retired under applicable authority after accepted Markdown replacements are available. Preserve their exact filenames and bytes. See [Supplementary response companion records](GC_GUIDELINES.md#supplementary-response-companion-records) for the controlling definitions and procedures.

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

Follow the binding source-specific dispositions in `GC_GUIDELINES.md`; a completed preservation record is not authority to modify its source, transcript, or archival documentation.

Do not repeat a passing export. A failed, interrupted, materially discrepant, or ambiguous first export remains unchanged in staging and may be repeated only after John Blattner provides an explicit disposition. Preserve every output unchanged under its exact exporter-emitted filename. A first failure followed by an apparent pass requires owner disposition before placement.

Pionxzh version `2.32.3` remains the approved fallback candidate, but it and Tampermonkey require separate owner authorization before installation, activation, or use. Mark Zhao failure does not activate the fallback automatically.

Superpower ChatGPT version `8.3.0` must not be used for Grand Chronology preservation exports. Existing Superpower records and Verifier compatibility remain preserved historical evidence.

Suspend operation if the ChatGPT interface materially changes, a required setting disappears, identity or official distribution fails verification, permissions or disclosures change materially, a new account or payment requirement appears, embedded conversation identity is lost, unexpected cloud, network, format, filename, or remote behavior appears, source state is uncertain, or a mandatory review gate fails. A routine change in the current official version number alone is not a suspension trigger. Leave all staged and archived files unchanged and request owner direction.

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

Use the following list to identify where documentation updates belong. It describes documentation responsibilities, not authority precedence.

For authority precedence, follow `GC_GUIDELINES.md`, root `AGENTS.md`, applicable nested `AGENTS.md`, then component documentation. The list below does not change that order:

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
- Preserve earlier generations under their documented historical filename conventions. For GPT-5.6 and subsequent-generation exports under the adopted workflow, preserve the exact exporter-emitted filename; never reconstruct, normalize, rename, or retimestamp it.
- Stop on exact or case-only filename collisions. Do not infer filename timestamp semantics or change a filename to resolve a collision.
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
9. Preserve existing tracked historical material under `GC ARCHIVE` unchanged; corrections use additive records under the governing archival policy.
10. Treat tracked `GC ARCHIVE` files as append-only preservation records; add new evidence instead of revising existing files.
11. Confirm that no noncanonical top-level `GC ` project workspace is staged or tracked at its active path.
12. Confirm that every new project-folder accession is under the correct `GC ARCHIVE/GC YYYY` year, contains no ineligible artifacts or symbolic links, and has no exact or case-only collision.
13. Run `make git-check` before committing repository changes.
14. After substantive Git recovery or safeguard changes, run the network `make recovery-test` only under explicit applicable authorization and its documented prerequisites; confirm that its program-created temporary clone was removed. Without that authority, report the network test as pending rather than performing it.

The root Makefile provides an aggregate project check, whose dependencies must fit the authorized scope:

```bash
make check
```

The root `make check` target includes path and documentation checks, all four official application checks, index-source checks, Git-scope checks, and credential checks. It is not a documentation-only or strictly read-only command. GC NLP development remains paused, while its existing functionality and routine validation, including pre-push checks, may continue within the applicable task authorization. Changes to GC NLP application source or resumption of development require a later explicit owner instruction. All GC Autorunner development remains paused; do not edit, execute, test, or reactivate any GC Autorunner as part of other maintenance without a later explicit owner instruction. Select focused checks after inspecting their dependencies. Documentation-only work ordinarily uses scoped text and reference inspection. If authorized compile checks create local `__pycache__` directories, use scoped cleanup consistent with the task and preserve unrelated files.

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

Active generation tree (owner-accepted activation: October 8, 2026):

```text
GC TEXT FILES/GC GPT-6
```
