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
3. GPT-6.2 is the active routine-workflow generation, effective November 29, 2026, with final acceptance by John Blattner. Its active generation tree is:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-6.2`
   - GPT-6 closed with 44 preserved sessions and none pending. GPT-5.6 remains closed. The accepted GPT-6.2 transition placed twelve workbooks in the active tree.
4. The project-level user guide is located at:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/USER_GUIDE.md`

## Mission and Scope
Grand Chronology periodizes and synthesizes cosmological, geological, biological and human history, including topical domains, while preserving methodological consistency and long-term scholarly reuse.

## Non-Negotiable Standards
1. Use the fixed 35-prompt protocol for official chronology sessions.
2. Maintain strict metadata integrity for Prompt #35.
3. Preserve historical and scientific accuracy.
4. Use formal, professional, textbook-level American English.
5. Do not use slang, casual internet vernacular, or speculative claims presented as fact.
6. Preserve archival traceability: retain each session’s timestamp, applicable conversation identity and exact filename; second-level timestamps alone do not guarantee uniqueness.
7. Treat existing archived transcript files under `GC TEXT FILES` as immutable preservation records.

## Canonical Session Contract

Before preparing or reviewing an official session, read the complete CHAT FORMAT, UNIVERSAL APPLICATION OF THE GRAND CHRONOLOGY TEMPLATE, OFFICIAL 35-PROMPT GRAND CHRONOLOGY TEMPLATE, and HOW TO CREATE LIVE TIMESTAMPS sections of [GC_GUIDELINES.md](GC_GUIDELINES.md). Those sections retain the exact prompt sequence, complete Prompt #35 schema and example, current metadata conventions and references to Runner state rules, Local Ollama historical exceptions, and timestamp requirements.

Official sessions require 35 USER prompts and 35 ASSISTANT responses in order. Prompt #1 uses `What is <nonempty subject>?` and may include the permitted contextual qualifier. Prompts #2 through #34 retain exact canonical wording and order. Prompt #35 includes the required identity and settings metadata, the exact canonical ChatGPT conversation UUID immediately after the quoted non-placeholder AI-generated title for current ChatGPT sessions, the required `USER` field with an actual user name, and the terminal timestamp and summary request. Apply the documented Local Ollama exception only within its approved scope; it does not add an active Local Ollama interface to Runner.

Follow the [routine Sol model policy](GC_GUIDELINES.md#routine-sol-model-policy). Use the most advanced conversational Sol available on ChatGPT Plus at maximum manually selectable effort. Verify explicit GPT-6.2 Sol Extra High for the current generation. Review compatibility and archival transition before adopting a successor. Stop on a mismatch with Runner’s fixed identity or unresolved attribution.

Routine research, exports, placement and Excel indexing resumed December 20, 2026. Apply the existing authorization and acceptance requirements for each activity.

Record `AUTOMATIC HIGHER INTELLIGENCE` after LANGUAGE in GENERAL. Preserve earlier labels in historical records. The manual timestamp exception was confined to the completed merger experiments. Both Runners retain automatic copy-time generation.

On January 1, 2027, John Blattner accepted installed Runner 4.1.0 and private Draft Runner 0.14.0-personal from source. Follow [Optional session notes in Prompt #35](GC_GUIDELINES.md#optional-session-notes-in-prompt-35). Review retained Notes before copying, including after a change of conversation. In official Runner, omit the entire section for None or blank Custom text. In Draft Runner, always retain the fixed declaration. Separate populated Custom text from it with exactly one blank line within the same field. None and blank Custom preserve the original output. Preserve historical transcripts and independent workbook annotations.

The timestamp records one instant using Eastern local human-readable and RFC 2822 forms, UTC ISO 8601 with `Z` at second precision, and Unix seconds. Preserve the archival marker and exact closing summary request. Record actual settings; Runner presets are not product defaults. Preserve unsupported and historical state as specified by the canonical contract. Accepted source behavior does not itself authorize building or installation.

## Directory and File Policy
1. Official transcripts belong in:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES`
   Existing archived transcript files in this tree, including official Markdown exports and preserved legacy text exports, must not be modified, overwritten, renamed, moved, or deleted by applications, scripts, Makefile targets, or agents.
2. Active generation directories:
   - `GC GPT-6.2` (active effective November 29, 2026)
   - `GC GPT-6` (activated October 8, 2026, closed November 29, 2026)
   - `GC GPT-5.6` (closed historical cohort)
   - `GC GPT-5.5`, `GC GPT-5.4`, `GC GPT-5.2`, `GC GPT-5.0`, `GC GPT-4.1`, `GC GPT-4` (historical phases)
3. Topic-level organization must remain explicit (for example: `GC COSMOLOGY`, `GC AI`, `GC FIELDS`, `GC MUSIC GENRES`).
4. Each active topic directory should include its associated Microsoft Excel `.xlsx` index where applicable. Legacy Apple Numbers `.numbers` files may remain as preserved originals or historical migration sources, but they should not be treated as the active working spreadsheet format.
   For future generation closeouts, verify successor files, remove source folders emptied by the approved moves, and remove any temporary recovery copies after successful verification. Follow the [canonical directory policy](GC_GUIDELINES.md#directories).
5. Archived historical material and superseded documentation snapshots remain in:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE`
   This tree is tracked in the canonical repository as append-only historical evidence. Existing tracked files must not be modified, renamed, moved, or deleted; new historical records may be added. Active application source is maintained outside `GC ARCHIVE`.
6. Official topic folders are reserved for protocol-compliant official sessions. Their status depends on the session record, not on a required application run.
7. `GC EXTRA CHATS` is reserved for legitimate duplicate or test conversations that use the complete 35-prompt sequence.
8. `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` is reserved for incomplete drafts, partial exports, and unfinished experimental runs.
9. `GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS` is reserved for authentic completed sessions that were intended to be official but failed the protocol because of a prompt omission, malformed Prompt #35 metadata, or a significant prompt wording error.
10. `GC TEXT FILES/GC INDEX` contains the official local SQLite index package for searching, auditing, and reviewing archived session files. Contributors working in that directory must also follow:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/AGENTS.md`
11. The index package may update index databases and index sidecar artifacts inside `GC TEXT FILES/GC INDEX`; this exception does not authorize changes to archived transcript files elsewhere under `GC TEXT FILES`.
12. The retired May edition is preserved in an independent local checkout outside the primary repository.
13. An explicitly owner-authorized Active GC Project Workspace may be created as a top-level `GC <PROJECT NAME>` directory outside `GC ARCHIVE` for one finite undertaking. It is mutable while active, must remain within its exact authorized scope, and must not be staged, committed, or pushed at its development path.
14. After closeout, owner acceptance, and separate accession authority, move the complete accepted workspace once into `GC ARCHIVE/GC <accession year>`. After verified placement it is immutable historical evidence. Continuing work requires a new successor workspace or the applicable canonical active-source directory.
15. Do not create a repository-root `PLANS.md`. Future `PLANS.md` files belong within their respective authorized individual projects. The closed six-project program roadmap was retired from the root on October 20, 2026, and preserved unchanged at [GC SIX-PROJECT IMPROVEMENT PROGRAM ROADMAP - 2026-09-25.md](<GC ARCHIVE/GC 2026/GC SIX-PROJECT IMPROVEMENT PROGRAM ROADMAP - 2026-09-25.md>). Its filename records its final revision date; it grants no continuing authority.

## Supplementary Response Companion Records

Follow [SUPPLEMENTARY RESPONSE COMPANION RECORDS](GC_GUIDELINES.md#supplementary-response-companion-records) for `GC PAIRWISE COMPARISONS`, `GC ITERATIVE REFINEMENTS`, and `GC RESPONSE ALTERNATIVES`. These are companion records, not replacement transcripts or additional official sessions. Newly prepared records require the exact source conversation UUID copied from a verified identifier; resolve uncertainty with the owner and never infer or invent it. This is prospective, with no retrofit of preserved records.

Maintainable blank templates are editable working aids excluded from `uchg`; accepted completed companion records are immutable and receive verified `uchg` protection after authorized placement. Preserve pre-GPT-6 RTF originals in place. Review replacement templates with the owner before operational placement or retiring verified unused GPT-6 RTF templates. Preserve complete response content and actual feedback faithfully, keep editorial notes separate, use interaction dates in documents and filenames, and stop on filename collisions. Application, workbook, SQLite, exporter, Git, and archival-accession authority remain separate.

## Git Repository Policy

Pushing commits to public `main` makes the commits and their tracked files available to readers.

1. Track the canonical methodology, project documentation, repository-owned project skills, application source, active builder source and assets, `GC ARCHIVE` historical evidence, archived transcripts, spreadsheet indexes, and reproducible SQLite index source.
2. Track `GC ARCHIVE` as an append-only historical-preservation tree. Existing tracked archive files may not be modified, deleted, renamed, or moved; new historical records remain permitted. Active application source is maintained outside the archive.
3. Maintain separate backup coverage for the retired May checkout and its Git history.
4. Do not track the reproducible `GC TEXT FILES/GC INDEX/gc_text_files.sqlite` database, SQLite sidecars, downloaded models, dependency folders, active application build products, generated reports outside `GC ARCHIVE`, or Autorunner `outputs/runs` directories. Historical snapshots and reports deliberately preserved under `GC ARCHIVE` are eligible for tracking as fixed evidence.
5. Existing archived `.md` and `.txt` transcript files may not be modified, deleted, renamed, or moved in Git. New transcript additions remain permitted through the official archival workflow.
6. After an authorized archive addition is committed and pushed, the canonical Git remote preserves its tracked contents and paths. No separate external or metadata-preserving backup of `GC ARCHIVE` is required. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps; do not claim that a clone restores them. Unpushed additions are not protected by the remote.
7. Run `make git-check` before committing. Run `make index-rebuild-check` when a local database must be generated or refreshed.
8. Do not treat a Git remote as a complete backup of excluded local workspace material or untracked filesystem metadata.
9. Every new clone must run `make git-hooks-install` before it is permitted to push `main`. GitHub reported `main` as unprotected on December 1, 2026.
10. Run `make recovery-test` only as an explicit network operation from a clean, synchronized `main` checkout. An authorized pre-commit implementation test may use `RECOVERY_ALLOW_SOURCE_CHANGES=1`, but transcript or historical-archive changes remain prohibited.
11. A recovery test must use only its program-created temporary directory, remove that directory afterward, and never infer authorization to commit, push, create tags, or modify GitHub settings.
12. Do not track a noncanonical top-level `GC ` project workspace. The Git scope safeguard reserves tracked top-level `GC ` trees for the established canonical roots and rejects an active workspace if it is staged or committed at its development path.
13. A new project-folder accession is eligible for Git only at its approved `GC ARCHIVE/GC YYYY` destination after closeout and verified placement. Stop on exact or case-only collisions, symbolic links, credentials, dependencies, caches, bytecode, application bundles, disk images, or disposable build products.
14. Workspace authorization, archival accession, filesystem immutable flags, Git staging, committing, and pushing are distinct operations. Applying and verifying `uchg` on existing preserved files and accepted new placements is covered by the standing owner authorization in `GC_GUIDELINES.md`, FILESYSTEM PROTECTION OF PRESERVED RECORDS. Other operations retain their separate authorization boundaries.

## Filename Convention

GPT-5.6 is the exporter and filename-policy transition boundary. For any later-authorized export in GPT-5.6 or a subsequent generation made with the current official Chrome Web Store release of Mark Zhao, retain the exact filename emitted by the authorized workflow. Do not reconstruct, normalize, retimestamp, slugify, or rename it. Earlier model generations retain their historical timestamp-leading filename conventions unchanged unless a future universal conversion is separately authorized.

Stop on any filename collision, case-only ambiguity, source or branch identity uncertainty, or mismatch between the approved active directory and the exact workflow-emitted filename.

## Required Session Workflow
1. Select a topic from the current research plan or established scholarly priorities.
2. Generate and run the fixed 35 prompts.
3. Insert Prompt #35 metadata block and live timestamp.
4. Export the chat as Markdown to the approved staging directory through the adopted exporter policy and only when separate owner authorization permits operational use.
5. Before placement, confirm from the staged export and session record that the applicable protocol requirements are satisfied, complete John Blattner's mandatory direct human source comparison, and confirm the classification, exact filename, destination, and absence of collisions under `GC_GUIDELINES.md`. The Grand Chronology Verifier is optional and is never a completion requirement. Keep failed, questionable, or exporter-damaged output outside `GC TEXT FILES`.
6. Under applicable placement authorization, move only an accepted new official transcript into the correct topic directory under `GC TEXT FILES`, preserving its exact workflow-emitted filename and bytes. Classify accepted faithful exports of incomplete or protocol-error sessions for the applicable supplementary destination instead. Treat every placed transcript as immutable immediately after placement.
7. Confirm the placed file and destination read-only, then apply and verify `uchg` under the canonical standing filesystem-protection rule and confirm unchanged bytes. Do not request repeated flag-specific authorization.
8. Under applicable workbook authorization, record metadata in the corresponding `.xlsx` spreadsheet and validate the saved entry read-only:
   - Conversation title
   - Date in `YYYY-MM-DD` format
   - ISO 8601 timestamp
   - AI-generated title
   - Conversation ID, when applicable
   - Filename
   - Notes, when applicable

For authorized Excel index work, follow the [Microsoft Excel workbook formatting standard](GC_GUIDELINES.md#microsoft-excel-workbook-formatting-standard). Apply native Excel AutoFit Row Height to affected body rows, check text visibility and validate the saved workbook read-only. Preserve unrelated formatting and records. For formatting-only work, verify that every value and formula is unchanged. Report any unverified visual result.

## Adopted ChatGPT Exporter Policy

Before any authorized exporter inspection or operation, transcript acceptance, or placement, read the complete HOW TO ARCHIVE CHATGPT CONVERSATIONS chapter of [GC_GUIDELINES.md](GC_GUIDELINES.md) and the applicable task authorization. That chapter governs exporter identity and official distribution, the rolling-current version policy, exact settings, dedicated browser profile, approved external staging, complete visible-content capture, exact filenames and bytes, required direct human comparison, classification, placement, workbook validation, failure disposition, repetition, fallback, and suspension.

**ADOPTED — EACH OPERATION REQUIRES SEPARATE OWNER AUTHORIZATION.** Adoption does not authorize installation, activation, browser operation, ChatGPT access, export, placement, workbook work, or SQLite work. John Blattner or Codex may perform the steps covered by the current authorization; John remains responsible for direct human source comparison. Inspection or export authority does not authorize messages or changes to the source conversation. SQLite and Git remain later, separately authorized stages.

GPT-5.6 remains the exporter and filename transition boundary. Earlier generations and existing historical exporter evidence retain their documented status. The current adopted version and its dated evidence are maintained in the canonical chapter; confirm the actual installed official version for every authorized operation. A version change alone is not a suspension trigger; material differences are governed by the canonical suspension rules.

Visible Worked content is accepted under the [canonical distinction](GC_GUIDELINES.md#visible-worked-content-and-hidden-content-boundary); hidden system/tool/process material remains prohibited, and Thought Process remains Off.

### Completed-workflow boundaries

The August 25 six-source workflow is complete and closed, with no continuing operational authority. The August 2 four-record replacement exception is also complete and closed. Read the canonical chapter's completed-workflow, staging-closure, and source-specific disposition sections when the task touches those records. Do not resume either authorization, repeat accepted exports, recreate retired staging, reuse archived staging, expand the exception, or alter its evidence. Future operations require separate authority and a separately approved ordinary local staging directory outside the repository and `GC TEXT FILES`.

Pionxzh is only an approved fallback candidate; failure of Mark Zhao does not authorize its installation or operation. Superpower 8.3.0 must not be used for preservation exports, and another version requires new evidence and an owner decision. Do not operate the archived OpenAI Export Stager. The Verifier remains optional and advisory.

## Archived OpenAI Export Stager Status

OpenAI Export Stager `1.0.1-phase5` has been `development_status: CEASED` and `operational_status: INACTIVE` since July 28, 2026. Do not operate it as a current export method. See [the canonical status and preserved location](GC_GUIDELINES.md#archived-openai-export-stager). Its historical records grant no current operational authority.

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

For owner-authorized changes to any Grand Chronology application in this repository, use accepted behavior as the baseline and stay within the authorized scope. Assessment, brainstorming, or design approval alone does not authorize implementation. When implementation is authorized and the intended behavior is precise, proceed without another approval. Before coding an unresolved material choice affecting the interface, prompts or outputs, saved state, version, or component boundary, present a concise before-and-after proposal for owner direction. Stop if a finding requires a material departure from the approved result. Use focused validation and report the relevant behavior; obtain owner visual acceptance of material GUI changes before packaging. Create reports, manifests, or workspace evidence when requested or proportionate to the work, without requiring them for routine changes. Build, installation, publication, Git, and archival actions require authority expressly covering them; one request may cover multiple specified actions. Existing component and preservation rules remain in force.

Within an authorized implementation, complete the requested edits, relevant documentation, and applicable permitted validation. Correct failures introduced by the change and rerun affected checks without requesting repeated approval for work already covered. If completion depends on an unresolved material decision, owner acceptance, or a separately authorized operation, complete independent work and identify the exact remaining dependency. Do not claim that source completion establishes deployment, archival completion, or production database validation.

## Paused Development

GC NLP development remains paused by owner direction. Its existing functionality and routine validation, including pre-push checks, may continue within the applicable task authorization; the development pause does not prohibit that use or validation. Changes to GC NLP application source or resumption of its development require a later explicit owner instruction. All GC Autorunner development remains paused; do not edit, execute, test, or reactivate any GC Autorunner as part of other maintenance. Resumption of Autorunner work requires a later explicit owner instruction. Preserve historical ceased or inactive dispositions; this current development boundary does not rewrite historical evidence.

## Repository-Owned Codex Skill

1. The repository-owned Grand Chronology skill source is:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/SKILL.md`
2. Its Codex interface metadata is:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/agents/openai.yaml`
3. The skill provides task routing and operational safeguards; it does not supersede `GC_GUIDELINES.md`, this file, or an applicable nested `AGENTS.md`.
4. Track the repository-owned skill source in Git. Treat `~/.codex/skills/grand-chronology` as a local discovery link that must be recreated after cloning and must not become a second independently maintained copy.
5. Do not make routine checks or recovery tests create or alter personal Codex configuration under `~/.codex`; local skill activation remains an explicit user setup operation.

## Quality Assurance Gates

Use the Canonical Session Contract for protocol review: confirm exactly 35 USER prompts and 35 ASSISTANT responses, correct alternation, the permitted Prompt #1 frame and canonical wording/order for Prompts #2–#34, complete parseable Prompt #35 identity and settings metadata (including the required current ChatGPT UUID and actual user name), all four timestamp representations of one instant, and the exact closing summary request. Historical timestamp and Local Ollama exceptions remain governed by `GC_GUIDELINES.md`; new official sessions require the current timestamp convention.

A Verifier run is optional and advisory. Its document-level status remains binary (`PASS` or `FAIL`); PASS indicates structural validity under its current rules, not official status, complete visible-content preservation or necessarily the newest timestamp convention.

Complete the Required Session Workflow and the Official Session Definition of Done before reporting completion. Those requirements include mandatory human source comparison, correct accepted placement, saved workbook validation and verified filesystem protection. No application run substitutes for these requirements.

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

Select checks by their actual dependencies and effects. The aggregate root `make check` includes NLP validation, which may continue within the applicable task authorization, including pre-push checks. The NLP development pause does not by itself exclude this validation. The listed commands are references, not independent operational authorization, and GC Autorunner restrictions remain in force. For documentation-only work, use scoped document and reference inspection; application execution is not required solely because documentation changed.

For source-maintenance validation, prefer the Makefile checks because they are non-destructive and do not launch GUI applications. Direct Python launch commands remain optional and useful when an application launch is explicitly requested or relevant to a software change. These commands do not define the completion requirements for an official session.

## Definition of Done (Official Session)
A session is complete only when all conditions are met:
1. Canonical 35-prompt conversation completed.
2. Prompt #35 metadata and timestamp fully present.
3. Markdown export archived in the correct directory.
4. Corresponding `.xlsx` spreadsheet record updated.
5. The session record satisfies the required structural protocol.
6. The timestamp uses the current convention for newly created official sessions.
7. The preserved transcript carries a verified `uchg` flag under the canonical filesystem-protection rule; any unavailable protection is reported explicitly.

## Definition of Done (Project-Workspace Accession)

A project-workspace accession is complete only when all applicable conditions are met:

1. The exact workspace and scope were owner-authorized.
2. The workspace reached an explicit terminal disposition and its closeout record identifies the outcome, limitations, preservation purpose, and any continuing active-source location.
3. Applicable tests passed and ineligible artifacts, credentials, caches, dependencies, build products, temporary files, and symbolic links were removed.
4. The exact `GC ARCHIVE/GC YYYY` destination used the accession year and had no exact or case-only collision.
5. The complete accepted folder was moved once, the source path no longer existed, and the destination contents were verified against the accepted inventory.
6. The accessioned folder was treated as immutable immediately after verified placement.
7. Eligible preserved files received verified `uchg` protection under the standing owner authorization; Git staging, `make git-check`, commit, and push were performed only when separately authorized, and their exact results were verified.
8. No existing transcript or tracked historical-archive record was changed.

## Change Control
When updating this document:
1. Preserve backward compatibility with canonical guidelines.
2. Prefer explicit, testable rules over vague guidance.
3. Keep operational steps deterministic and reproducible.
