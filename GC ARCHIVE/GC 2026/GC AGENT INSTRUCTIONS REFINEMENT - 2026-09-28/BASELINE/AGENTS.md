# AGENTS.md

## Project Identity
Project: Grand Chronology  
Owner: John Blattner  
Primary Purpose: Build a rigorous, chronologically structured archive of AI-assisted research sessions spanning cosmology, natural history, prehistory, history, and topical human developments.

This document defines the operational standard for all AI agents and contributors working in this repository.

## Authoritative Sources
1. The canonical project methodology is defined in:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
2. If any instruction in this file appears to conflict with the canonical guidelines, the canonical guidelines take precedence.
3. The current default ChatGPT model-generation tree and destination for new template-conforming exemplars is:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.6`
4. The project-level user guide is located at:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/USER_GUIDE.md`

## Mission and Scope
The Grand Chronology is an archival and historiographic framework designed to periodize and synthesize:
1. Cosmological time
2. Geological and biological time
3. Human prehistory and history
4. Topical historical domains (for example: AI, technology, music, industry, media)

The project must preserve methodological consistency across sessions while supporting long-term scholarly reuse.

## Non-Negotiable Standards
1. Use the fixed 35-prompt protocol for official chronology sessions.
2. Maintain strict metadata integrity for Prompt #35.
3. Preserve historical and scientific accuracy.
4. Use formal, professional, textbook-level American English.
5. Do not use slang, casual internet vernacular, or speculative claims presented as fact.
6. Preserve archival traceability: each session must remain uniquely identifiable by timestamp and filename.
7. Treat existing archived transcript files under `GC TEXT FILES` as immutable preservation records.

## Canonical 35-Prompt Protocol
For official sessions, prompts 2 to 34 must follow this exact canonical sequence (substitute `x` with the primary topic). Prompt 1 must use the exact frame `What is <nonempty subject>?`; its subject normally equals `x` but may include a contextual qualifier needed to disambiguate the initial query:

1. What is x?
2. Could you please explain x in depth?
3. Are there any other terms for x?
4. Why is it known as x?
5. What is the history of x?
6. Could you please provide a timeline of the history of x?
7. Where did x occur?
8. Why did x occur?
9. How did x occur?
10. When did x occur?
11. When did x begin?
12. When did x end?
13. What was the duration of x?
14. Could you please provide a timeline of x?
15. What occurred before x?
16. What occurred during x?
17. What occurred after x?
18. What were the causes of x?
19. What were the main events of x?
20. What were the effects of x?
21. What forms our understanding of x?
22. What are the main concepts of x?
23. What are the main theories of x?
24. When was x proposed?
25. Who proposed x?
26. When was x named?
27. What developments contributed to the naming of x?
28. What is the history of the concept of x?
29. Could you please provide a timeline of the history of the concept of x?
30. What is the historiography of x?
31. Could you please provide a timeline of the historiography of x?
32. What is the significance of x?
33. What is the importance of x?
34. Could you please provide a detailed alphanumeric outline of the topics of this conversation?
35. [TIMESTAMP BLOCK]

## Prompt #35 Metadata Contract
Prompt #35 must include:
1. `[TOPIC OF CONVERSATION]`
2. `SESSION PROFILE: LOCAL_OLLAMA` when invoking the approved Local Ollama exception
3. `AI-GENERATED TITLE: "..."` (quoted and non-placeholder), except under the approved Local Ollama exception
4. `CONVERSATION ID: ...` immediately after `AI-GENERATED TITLE` for current and future ChatGPT sessions; the value must be the full canonical ChatGPT conversation UUID
5. `ASSISTANT: ...`
6. `DEVELOPER: ...`
7. `USER: ...`
8. Settings and personalization details, when applicable. Runner 3.1.0 records composer `MODEL` and `THINKING EFFORT` before `SETTINGS`; `GENERAL` contains `LANGUAGE` and `ENABLE DICTATION`. `PERSONALIZATION` follows `CHATGPT MEMORY`, `CUSTOM INSTRUCTIONS`, `WRITING`, `CHATGPT CHARACTERISTICS`, and `ADDITIONAL CHATGPT SETTINGS`, with exact fields and order in `GC_GUIDELINES.md`. Higher Intelligence and Canvas are omitted as absent from the observed Plus interface. Appearance, Pets, and Account are excluded by scope. Record actual selections; Runner presets are not product defaults. Preserve the 3.0.0 radio-button and text-entry interface conventions. Migrate English (US) to English. Retain unsupported model/effort values without a selected radio and require an explicit supported selection before copying or marking Prompt #35. Preserve unfamiliar and legacy state values. The active Runner has no Local Ollama interface; historical Local Ollama rules remain unchanged. John Blattner accepted the 3.1.0 source interface on September 26, 2026 after running it and supplying review screenshots. Source acceptance does not authorize building or installation.
9. Terminal timestamp line with required timestamp fields:
   - Human-readable local date-time in Eastern Time (America/New_York) with time-zone abbreviation and UTC offset
   - RFC 2822 with numeric UTC offset
   - ISO 8601 converted to UTC `Z` at second-level precision
   - `UNIX TIMESTAMP`
10. Closing phrase:
   - `Could you please provide a summary of this conversation?`

An approved local Ollama session may omit `AI-GENERATED TITLE` only when Prompt #35 includes `SESSION PROFILE: LOCAL_OLLAMA`. A ChatGPT `CONVERSATION ID` does not apply to Local Ollama. Existing preserved local Ollama transcripts created before adoption of the profile field may remain recognizable through unambiguous local Ollama runtime metadata. No other Prompt #35 requirement is waived.

Reference timestamp pattern:
`TIMESTAMP: <Weekday>, <Month> <DayOrdinal>, <Year> at <HH:MM:SS> <EST/EDT> (<UTC offset>) - RFC 2822: <local RFC 2822 with numeric offset> - ISO 8601: <UTC YYYY-MM-DDTHH:MM:SSZ> - UNIX TIMESTAMP: <epoch seconds> - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?`

## Directory and File Policy
1. Official transcripts belong in:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES`
   Existing archived transcript files in this tree, including official Markdown exports and preserved legacy text exports, must not be modified, overwritten, renamed, moved, or deleted by applications, scripts, Makefile targets, or agents.
2. Active generation directories:
   - `GC GPT-5.6` (current standards)
   - `GC GPT-5.5`, `GC GPT-5.4`, `GC GPT-5.2`, `GC GPT-5.0`, `GC GPT-4.1`, `GC GPT-4` (historical phases)
3. Topic-level organization must remain explicit (for example: `GC COSMOLOGY`, `GC AI`, `GC FIELDS`, `GC MUSIC GENRES`).
4. Each active topic directory should include its associated Microsoft Excel `.xlsx` index where applicable. Legacy Apple Numbers `.numbers` files may remain as preserved originals or historical migration sources, but they should not be treated as the active working spreadsheet format.
5. Archived historical material and superseded documentation snapshots remain in:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE`
   This tree is tracked in the private repository as append-only historical evidence. Existing tracked files must not be modified, renamed, moved, or deleted; new historical records may be added. Active application source is maintained outside `GC ARCHIVE`.
6. Official topic folders are reserved for protocol-compliant official sessions. Their status depends on the session record, not on a required application run.
7. `GC EXTRA CHATS` is reserved for legitimate duplicate or test conversations that use the complete 35-prompt sequence.
8. `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` is reserved for incomplete drafts, partial exports, and unfinished experimental runs.
9. `GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS` is reserved for authentic completed sessions that were intended to be official but failed the protocol because of a prompt omission, malformed Prompt #35 metadata, or a significant prompt wording error.
10. `GC TEXT FILES/GC INDEX` contains the official local SQLite index package for searching, auditing, and reviewing archived session files. Contributors working in that directory must also follow:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/AGENTS.md`
11. The index package may update index databases and index sidecar artifacts inside `GC TEXT FILES/GC INDEX`; this exception does not authorize changes to archived transcript files elsewhere under `GC TEXT FILES`.
12. `GC PUBLIC EDITION` is a curated public-release tree with its own publication boundary and may contain customized application behavior; do not assume it is a direct synchronization source for the private working archive.
13. An explicitly owner-authorized Active GC Project Workspace may be created as a top-level `GC <PROJECT NAME>` directory outside `GC ARCHIVE` for one finite undertaking. It is mutable while active, must remain within its exact authorized scope, and must not be staged, committed, or pushed at its development path.
14. After closeout, owner acceptance, and separate accession authority, move the complete accepted workspace once into `GC ARCHIVE/GC <accession year>`. After verified placement it is immutable historical evidence. Continuing work requires a new successor workspace or the applicable canonical active-source directory.

## Private Git Repository Policy

1. Track the canonical methodology, project documentation, repository-owned project skills, application source, active builder source and assets, `GC ARCHIVE` historical evidence, archived transcripts, spreadsheet indexes, and reproducible SQLite index source.
2. Track `GC ARCHIVE` as an append-only historical-preservation tree. Existing tracked archive files may not be modified, deleted, renamed, or moved; new historical records remain permitted. Active application source is maintained outside the archive.
3. Do not track `GC PUBLIC EDITION`; it retains its own Git history and requires separate backup coverage.
4. Do not track the reproducible `GC TEXT FILES/GC INDEX/gc_text_files.sqlite` database, SQLite sidecars, downloaded models, dependency folders, active application build products, generated reports outside `GC ARCHIVE`, or Autorunner `outputs/runs` directories. Historical snapshots and reports deliberately preserved under `GC ARCHIVE` are eligible for tracking as fixed evidence.
5. Existing archived `.md` and `.txt` transcript files may not be modified, deleted, renamed, or moved in Git. New transcript additions remain permitted through the official archival workflow.
6. After an authorized archive addition is committed and pushed, the private Git remote preserves its tracked contents and paths. No separate external or metadata-preserving backup of `GC ARCHIVE` is required. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps; do not claim that a clone restores them. Unpushed additions are not protected by the remote.
7. Run `make git-check` before committing. Run `make index-rebuild-check` when a local database must be generated or refreshed.
8. Do not treat a Git remote as a complete backup of excluded local workspace material or untracked filesystem metadata.
9. Every new clone must run `make git-hooks-install` before it is permitted to push `main`; the current private repository has no server-side `main` protection under its present GitHub plan.
10. Run `make recovery-test` only as an explicit network operation from a clean, synchronized `main` checkout. An authorized pre-commit implementation test may use `RECOVERY_ALLOW_SOURCE_CHANGES=1`, but transcript or historical-archive changes remain prohibited.
11. A recovery test must use only its program-created temporary directory, remove that directory afterward, and never infer authorization to commit, push, create tags, or modify GitHub settings.
12. Do not track a noncanonical top-level `GC ` project workspace. The Git scope safeguard reserves tracked top-level `GC ` trees for the established canonical roots and rejects an active workspace if it is staged or committed at its development path.
13. A new project-folder accession is eligible for Git only at its approved `GC ARCHIVE/GC YYYY` destination after closeout and verified placement. Stop on exact or case-only collisions, symbolic links, credentials, dependencies, caches, bytecode, application bundles, disk images, or disposable build products.
14. Workspace authorization, archival accession, filesystem immutable flags, Git staging, committing, and pushing are distinct operations. Do not infer authority for a later operation from an earlier one.

## Filename Convention

GPT-5.6 is the exporter and filename-policy transition boundary. For any later-authorized GPT-5.6 export made with the current official Chrome Web Store release of Mark Zhao, retain the exact filename emitted by the authorized workflow. Do not reconstruct, normalize, retimestamp, slugify, or rename it. Earlier model generations retain their historical timestamp-leading filename conventions unchanged unless a future universal conversion is separately authorized.

Stop on any filename collision, case-only ambiguity, source or branch identity uncertainty, or mismatch between the approved active directory and the exact workflow-emitted filename.

## Required Session Workflow
1. Select a topic from the current research plan or established scholarly priorities.
2. Generate and run the fixed 35 prompts.
3. Insert Prompt #35 metadata block and live timestamp.
4. Export the chat as Markdown to the approved staging directory through the adopted exporter policy and only when separate owner authorization permits operational use.
5. Before placement, confirm from the staged export and session record that the applicable protocol requirements are satisfied, complete John Blattner's mandatory direct human source comparison, and confirm the classification, exact filename, destination, and absence of collisions under `GC_GUIDELINES.md`. The Grand Chronology Verifier is optional and is never a completion requirement. Keep failed, questionable, or exporter-damaged output outside `GC TEXT FILES`.
6. Under applicable placement authorization, move only an accepted new official transcript into the correct topic directory under `GC TEXT FILES`, preserving its exact workflow-emitted filename and bytes. Classify accepted faithful exports of incomplete or protocol-error sessions for the applicable supplementary destination instead. Treat every placed transcript as immutable immediately after placement.
7. Confirm the placed file and destination read-only.
8. Under applicable workbook authorization, record metadata in the corresponding `.xlsx` spreadsheet and validate the saved entry read-only:
   - Conversation title
   - Date in `YYYY-MM-DD` format
   - ISO 8601 timestamp
   - AI-generated title
   - Conversation ID, when applicable
   - Filename
   - Notes, when applicable

## Adopted ChatGPT Exporter Policy

Effective August 25, 2026, the current official Chrome Web Store release of Mark Zhao / ChatGPTExporter.com is the adopted primary Grand Chronology individual-conversation Markdown exporter under a rolling-current-version policy. The current adopted version is `6.10.0`.

**Status: ADOPTED — EACH OPERATION REQUIRES SEPARATE OWNER AUTHORIZATION**

The owner decision authorizes the synchronized documentation amendments. It does not authorize installation, activation, browser operation, ChatGPT access, any production export, transcript placement, spreadsheet work, or SQLite-index work. Agents must not infer operational authority from adoption status.

GPT-5.6 is the transition boundary, and the exact current official release of Mark Zhao is the default beginning with that generation. Earlier generations remain unchanged. Existing Mark tests, pilots, and regression outputs are inactive historical evidence and do not count as official preservation exports. The historical adoption and transition use of version `6.8.1` remain unchanged facts.

For any later separately authorized export operation:

1. Use only the current release installed from the official Chrome Web Store distribution for extension ID `ilmdofdhpnhffldihboadndccenlnfll`; do not sideload. Version `6.10.0` is current as of August 25, 2026.
2. Use a dedicated local, nonsynchronized Grand Chronology browser profile containing no unrelated extensions.
3. Verify and record the exact installed version, identity, official distribution, permissions, disclosures, account and payment requirements, relevant interface and network behavior, settings, output format, filename behavior, and visible-content fidelity before every operation. A version-number change alone is not a suspension trigger; stop on any material difference.
4. Enable the exporter only during one authorized event and disable it immediately after download.
5. Export exactly one current conversation and choose Markdown only.
6. Use filename option `{Timestamp}-{Custom Part}-{Conversation Title}` with Custom Part `ChatGPT`.
7. Keep `Show / Hide Export Buttons` and `Auto-close Selector After Export` on. Keep `Content Title` on; enable User Info Name as `John Blattner`; keep User Info Email off; use Date & Time `All`, date order `Year/Month/Day`, and time format `24h`; and keep Copy to Clipboard off.
8. Require Chrome to ask where each file should be saved.
9. Include all visible user and assistant messages, explicit role labels when configurable, the conversation link, Message Timestamps, Web Search Sources, and Deep Research References when applicable and available.
10. Disable or avoid selected-message, assistant-only, folder, project, date-range, bulk, export-all, thought, reasoning, analysis, hidden-process, PDF, cloud, synchronization, upload, Drive, remote-conversion, and public-sharing functions.
11. Do not create a public share link or open external citation links.
12. Stage the download in a separately approved ordinary local directory outside the repository and `GC TEXT FILES`, not in a symbolic link or cloud-synchronized location.
13. Confirm the exact conversation title and ID, exporter version, settings, source state, and exporter disablement in the private Codex task. Routine exports do not require a separate JSON package, checksum manifest, network summary, regression matrix, technical checklist, or event directory unless a later authorization expressly requires one.
14. Preserve the raw Markdown byte-for-byte. Do not edit, normalize, annotate, repair, or add provenance to it.
15. Preserve the exact workflow-emitted filename throughout staging and any later-authorized placement. Do not reconstruct, normalize, retimestamp, or rename it. Stop on an exact or case-only collision. Treat `Year/Month/Day` as the exporter's presentation order, not as a replacement for Prompt #35 or workbook timestamps, and do not infer the `{Timestamp}` component's semantics from its label.
16. Require direct human comparison with the visible source before placement. Review the first and final messages, every response boundary, an interior anchor in every assistant response, the five longest responses paragraph by paragraph, Prompt #35 and final summary or the declared draft-final exchange, citations and visible links, complex content, fragments, branches, hidden process, and unresolved internal tokens.
17. Require John Blattner to complete direct source comparison before placement; Codex then confirms the exact destination, filename, classification, and preserved structure before and after placement by the authorized operator.
18. Keep failed, questionable, partial, or exporter-damaged outputs outside `GC TEXT FILES`; never correct them in place.
19. Do not repeat a passing export. Preserve a failed or ambiguous file unchanged in staging, and do not repeat it without explicit owner disposition.
20. John Blattner or Codex may perform placement of accepted new transcripts and `.xlsx` editing when the applicable owner task authorization covers those actions. Codex identifies destinations and entries and validates the saved results read-only. SQLite and Git require later, separate authorization.
21. Treat the transcript as immutable immediately after authorized placement.

John Blattner or Codex may perform browser inspection or control, export, accepted-new-transcript placement, and specified workbook edits within the applicable owner task authorization. John remains responsible for mandatory direct human source comparison. Follow applicable tool instructions and ordinary safe interaction practices; inspection or export authority does not authorize messages or other source-conversation changes. Distinguish owner attestations from independent observations. The current operator policy in `GC_GUIDELINES.md` controls; policy adoption grants no operational authority and does not revive terminated or completed authorizations.

### Completed-workflow boundaries

The August 25 six-source workflow is `COMPLETE — CLOSED AUGUST 27, 2026; NO CONTINUING OPERATIONAL AUTHORITY`. Its accepted transcripts, confirmed workbook records, source-specific disposition, retired roadmap, and archived staging tree are documented in `GC_GUIDELINES.md`. Preserve those completed records. Do not recreate the former external staging location, reuse the archived tree, repeat accepted exports, or resume the completed authorization. Future operations require separate owner authorization and a separately approved ordinary local staging directory outside the repository and `GC TEXT FILES`; SQLite and Git remain separate stages.

The four-record GPT-5.6 replacement exception completed on August 2, 2026, and is closed. Follow its exact scope, classifications, and evidence-preservation requirements in `GC_GUIDELINES.md`. Do not reuse or expand the exception, replace any other transcript, or infer authority for future operations. Preserve the manifest, archived originals, active successors, and confirmed workbook records; ordinary transcript immutability remains controlling.

Pionxzh version `2.32.3` is the approved fallback candidate, but installation, Tampermonkey use, activation, and operation require a separate owner decision. Mark Zhao unavailability or failure does not activate the fallback automatically.

Superpower ChatGPT version `8.3.0` must not be used for Grand Chronology preservation exports. No Superpower version may be substituted without new controlled evidence and a new owner decision. Preserve existing Superpower records and Verifier compatibility as historical evidence.

Suspend operation after a material ChatGPT-interface change, permissions or disclosure change, identity or official-distribution mismatch, new account or payment requirement, unexpected cloud, network, format, filename, or remote behavior, source uncertainty, or mandatory review failure. Do not suspend solely because the current official version number changed. Do not use the archived OpenAI Export Stager. The Grand Chronology Verifier remains entirely optional and advisory.

Use `GC_GUIDELINES.md` for the canonical exporter requirements, linked owner decisions, and binding source-specific preservation dispositions.

## Archived OpenAI Export Stager Status

1. Active development and operational use of Grand Chronology OpenAI Export Stager version `1.0.1-phase5` ceased by owner decision on July 28, 2026.
2. Its controlling statuses are `development_status: CEASED` and `operational_status: INACTIVE`.
3. Its complete application directory is preserved at `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI EXPORT STAGER`.
4. Preserve the archived directory and the existing development, testing, validation, adoption, and operational-use records as historical evidence.
5. Do not treat the archived source, a preserved package, or a historical technical outcome as an active workflow or as authority for transcript placement, spreadsheet work, index work, factual approval, publication, or external transmission.

## Application Stack Responsibilities
1. Runner:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`
   - Purpose: Generate and guide the canonical 35-prompt workflow.
2. Verifier:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/gc_verifier.py`
   - Purpose: Optionally analyze structure, alternation, prompt stems, metadata completeness, and protocol indicators.
3. NLP:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/gc_nlp.py`
   - Purpose: Retrieval and grounded Q/A over archived transcripts.
4. MCP Server:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py`
   - Purpose: Read-only MCP access to archive search, metadata inspection, timestamp audits, duplicate checks, and optional Verifier-backed transcript summaries.
5. Private Draft Runner:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py`
   - Purpose: Guide the owner-authorized, nonofficial six-prompt draft profile using canonical Prompts #1, #2, #14, #30, #31, and #35.
   - Status: Active private program outside the official application stack; maintenance requires explicit owner authorization and must preserve its separate state path, draft-only classification, and external-service prohibition.

## Application Development Change Control

For owner-authorized changes to any Grand Chronology application in this private repository, use accepted behavior as the baseline and stay within the authorized scope. Assessment, brainstorming, or design approval alone does not authorize implementation. When implementation is authorized and the intended behavior is precise, proceed without another approval. Before coding an unresolved material choice affecting the interface, prompts or outputs, saved state, version, or component boundary, present a concise before-and-after proposal for owner direction. Stop if a finding requires a material departure from the approved result. Use focused validation and report the relevant behavior; obtain owner visual acceptance of material GUI changes before packaging. Create reports, manifests, or workspace evidence when requested or proportionate to the work, without requiring them for routine changes. Build, installation, publication, Git, and archival actions require authority expressly covering them; one request may cover multiple specified actions. Existing component and preservation rules remain in force.

## Repository-Owned Codex Skill

1. The repository-owned Grand Chronology skill source is:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/SKILL.md`
2. Its Codex interface metadata is:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/agents/openai.yaml`
3. The skill provides task routing and operational safeguards; it does not supersede `GC_GUIDELINES.md`, this file, or an applicable nested `AGENTS.md`.
4. Track the repository-owned skill source in Git. Treat `~/.codex/skills/grand-chronology` as a local discovery link that must be recreated after cloning and must not become a second independently maintained copy.
5. Do not make routine checks or recovery tests create or alter personal Codex configuration under `~/.codex`; local skill activation remains an explicit user setup operation.

## Quality Assurance Gates
Before finalizing a session, review the session record and confirm:
1. Exactly 35 USER prompts and 35 ASSISTANT responses.
2. Correct USER/ASSISTANT alternation.
3. Prompt #1 uses the canonical `What is <nonempty subject>?` frame, and prompt stems 2 to 34 match the canonical sequence. A contextual qualifier in Prompt #1 is permitted.
4. Prompt #35 metadata fields are present and parseable, including the canonical ChatGPT Conversation ID for a newly prepared ChatGPT session.
5. Timestamp includes local human-readable, RFC 2822, UTC ISO 8601, and UNIX timestamp fields.
6. Summary request phrase is present in Prompt #35.
7. Transcript is stored in the correct topic directory.
8. Spreadsheet metadata is updated.

No particular application is required to complete this review. If the optional Verifier is used, its document-level status remains binary (`PASS` or `FAIL`). A `PASS` is advisory: it indicates structural validity under the Verifier's current rules, does not determine official status, and does not by itself prove that the file uses the newest timestamp convention. For newly created official sessions, the timestamp in the session record must use the current convention independently of whether the Verifier is used.

## Writing and Content Standards
All AI-generated analytical content for this project must:
1. Use formal, professional, authoritative American English.
2. Prioritize historical and scientific precision.
3. Distinguish established fact from uncertainty.
4. Avoid unsupported claims and fabricated references.
5. Use explicit dates and chronology where relevant.
6. Preserve clear periodization and historiographic framing.

## Agent Conduct Rules
1. Do not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`.
2. Handle corrections through additive errata, annotations, revised sessions, index metadata, or supplementary documentation rather than altering preserved transcript records.
3. Do not place generated reports, build artifacts, cache files, or temporary files in official transcript folders.
4. Keep methodology stable across sessions; avoid ad hoc prompt drift.
5. Document any substantive workflow change in the relevant changelog, documentation file, or project notes.
6. When working on the SQLite index package, do not modify archived session transcripts; improve the indexer, schema, queries, or documentation instead.
7. Treat clone creation, validation, and removal as one recovery-test operation. Never redirect recovery cleanup toward the primary workspace or another existing directory.
8. Treat existing tracked files under `GC ARCHIVE` as immutable historical evidence. Add new records rather than revising or replacing existing ones. Maintain active private applications only at their designated nonarchive paths.
9. Do not execute or treat the archived OpenAI Export Stager as an active Grand Chronology application.
10. Work in an Active GC Project Workspace only when the owner has identified the exact top-level path and scope. Preserve unrelated user work and all canonical repository boundaries; do not use a workspace as a general exception to transcript, archive, application, spreadsheet, index, exporter, or public-edition policy.
11. Complete and validate the closeout record before archival movement. After verified accession, never unlock or reopen the archived directory for development; use an additive successor workspace or canonical active-source location.

## Recommended Source-Maintenance Commands
From repository root:

```bash
make check
make runner-check
make verifier-check
make nlp-check
make mcp-check
python3 "GC APPS/GC RUNNER/gc_runner.py"
python3 "GC APPS/GC VERIFIER/gc_verifier.py"
python3 "GC APPS/GC NLP/gc_nlp.py"
python3 "GC APPS/GC MCP SERVER/run_gc_mcp_server.py" --help
```

For source-maintenance validation, prefer the Makefile checks because they are non-destructive and do not launch GUI applications. Direct Python launch commands remain optional and useful when an application launch is explicitly requested or relevant to a software change. These commands do not define the completion requirements for an official session.

## Definition of Done (Official Session)
A session is complete only when all conditions are met:
1. Canonical 35-prompt conversation completed.
2. Prompt #35 metadata and timestamp fully present.
3. Markdown export archived in the correct directory.
4. Corresponding `.xlsx` spreadsheet record updated.
5. The session record satisfies the required structural protocol.
6. The timestamp uses the current convention for newly created official sessions.

## Definition of Done (Project-Workspace Accession)

A project-workspace accession is complete only when all applicable conditions are met:

1. The exact workspace and scope were owner-authorized.
2. The workspace reached an explicit terminal disposition and its closeout record identifies the outcome, limitations, preservation purpose, and any continuing active-source location.
3. Applicable tests passed and ineligible artifacts, credentials, caches, dependencies, build products, temporary files, and symbolic links were removed.
4. The exact `GC ARCHIVE/GC YYYY` destination used the accession year and had no exact or case-only collision.
5. The complete accepted folder was moved once, the source path no longer existed, and the destination contents were verified against the accepted inventory.
6. The accessioned folder was treated as immutable immediately after verified placement.
7. Filesystem flags, Git staging, `make git-check`, commit, and push were performed only when separately authorized, and their exact results were verified.
8. No existing transcript or tracked historical-archive record was changed.

## Change Control
When updating this document:
1. Preserve backward compatibility with canonical guidelines.
2. Prefer explicit, testable rules over vague guidance.
3. Keep operational steps deterministic and reproducible.
