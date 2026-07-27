---
name: grand-chronology
description: Operate, analyze, audit, maintain, and extend the Grand Chronology repository and its archival research workflow. Use when Codex works on Grand Chronology methodology, official 35-prompt sessions, Prompt #35 metadata, immutable transcripts, topic spreadsheets, the SQLite index, Runner, Verifier, NLP, MCP server, archival QA, recovery safeguards, or project documentation. Also use for requests to assess protocol compliance, classify drafts and protocol errors, reconcile archive metadata, or design source-backed chronological research layers.
---

# Grand Chronology

## Establish authority and scope

1. Locate the Grand Chronology root by finding `GC_GUIDELINES.md` and `AGENTS.md`.
2. Read `GC_GUIDELINES.md` completely before changing methodology, session workflow, protocol text, metadata requirements, or archival policy.
3. Read the root `AGENTS.md` completely before acting in the repository.
4. Read the nearest applicable nested `AGENTS.md` before inspecting or changing files in `GC APPS`, `GC TEXT FILES/GC INDEX`, or an Autorunner implementation.
5. Apply authority in this order: `GC_GUIDELINES.md`, root `AGENTS.md`, applicable nested `AGENTS.md`, then component documentation.
6. Use formal, professional, textbook-level American English. Distinguish established evidence, interpretation, uncertainty, and speculation.

Do not treat this skill as a substitute for the canonical project documents. Use it to route work and enforce their operational boundaries.

## Protect the archival record

- Treat every existing `.md` and `.txt` transcript under `GC TEXT FILES` as an immutable preservation record.
- Never modify, overwrite, rename, move, delete, reformat, or repair an existing archived transcript.
- Do not unlock a transcript to facilitate a change.
- Handle corrections through additive errata, annotations, revised sessions, spreadsheet or SQLite metadata, supplementary documentation, or a separately created replacement session.
- Preserve user-owned changes in a dirty worktree. Inspect `git status --short --branch` before repository edits and avoid unrelated files.
- Keep generated reports, caches, build products, temporary exports, and scratch files outside official transcript folders.
- Treat existing tracked files under `GC ARCHIVE` as append-only historical evidence. Permit new records, but do not modify, rename, move, or delete existing tracked archive files.
- Rebuild generated artifacts only in locations explicitly authorized by project policy, such as `GC TEXT FILES/GC INDEX/gc_text_files.sqlite`.
- Do not infer permission to commit, push, create a pull request, modify GitHub settings, or run the network recovery test.

If a request would require changing an existing transcript, stop and propose a preservation-safe additive alternative.

## Route the task

### Analyze, explain, or audit

Perform read-only inspection. Use the canonical documents, repository state, SQLite catalog, spreadsheets, application source, and non-destructive checks as evidence. Separate conclusions into:

1. Archival integrity
2. Protocol conformance
3. Metadata quality
4. Software and operational quality
5. Factual or scholarly reliability

If the optional Verifier is used, do not equate `PASS` with official status or factual correctness. State that `PASS` is an advisory result describing structural validity under the application's current rules. The absence of a Verifier run or report is not a defect, protocol error, or incomplete workflow.

### Create an official session

1. Select the current model-generation tree and intended topic folder.
2. Use the exact canonical 35-prompt protocol from `GC_GUIDELINES.md`.
3. Preserve the controlled Prompt #1 rule: `What is <nonempty subject>?` may contain a contextual qualifier.
4. Preserve prompts #2 through #34 exactly and in order, substituting only the primary topic.
5. Build Prompt #35 with the required identity, settings, timestamp, archival marker, and closing summary request.
6. Use `SESSION PROFILE: LOCAL_OLLAMA` only for the approved Local Ollama exception; do not waive other Prompt #35 requirements.
7. Export into a temporary staging location outside `GC TEXT FILES`.
8. Review the staged export against the canonical protocol and classify it before final placement as official, extra chat, draft, or protocol error. The Grand Chronology Verifier may be used as an optional aid but is never required.
9. Place the new export directly into its final authorized folder, then treat it as immutable.
10. Update the corresponding `.xlsx` index and rebuild or audit the SQLite index as required.
11. Complete the final documented review of protocol conformance and the timestamp convention without requiring any particular application.

Never correct a failed export in place. Preserve it in the appropriate supplementary classification and create a new session if correction is required.

### Verify or classify transcripts

- Inspect the transcript directly against the canonical protocol. The Grand Chronology Verifier may be used as an optional aid but must never be treated as required.
- Check exactly 35 normalized USER and 35 normalized ASSISTANT turns, alternation, canonical prompt stems, Prompt #35 identity metadata, terminal timestamp structure, and the closing request.
- Report protocol conformance and timestamp-convention status separately, regardless of the review method.
- Treat recognized historical timestamp conventions as archival classifications according to canonical policy.
- When an existing official-folder transcript fails current rules, do not relocate it. Record the discrepancy additively and recommend a replacement session when appropriate.

### Work on the SQLite index

- Read `GC TEXT FILES/GC INDEX/AGENTS.md` completely.
- Treat transcripts as authoritative sources and the SQLite database as a reproducible generated catalog.
- Extract metadata conservatively; never fabricate missing values.
- Preserve `.md` and legacy `.txt` coverage, SHA-256 checksums, FTS search, and timestamp classifications.
- Update schema or extraction-rule versions and documentation when required by the index change-control contract.
- Prefer `make index-source-check` for source validation and `make index-rebuild-check` when an approved rebuild is required.

### Work on applications

Respect component boundaries:

- Runner: canonical prompt generation, Prompt #35 preparation, and session state
- Verifier: optional structural and metadata auditing
- NLP: grounded retrieval and citation-backed answers over selected transcripts
- MCP server: bounded, read-only archive access

Do not move responsibilities between components without explicit authorization and synchronized documentation. Preserve public entry points and compatibility where practical.

### Work on topic spreadsheets

- Treat `.xlsx` files as active human-facing indexes and legacy spreadsheet formats as preservation sources.
- Determine the current default ChatGPT model generation from the current model-generation tree identified in the root `AGENTS.md`.
- Retain topic-only placeholder rows only in spreadsheet indexes for the current default ChatGPT model generation, and require every placeholder row to contain a nonempty Topic field.
- Require spreadsheet indexes for previous ChatGPT model generations to contain only completed session records; do not retain rows without a Topic field as placeholders in any model generation.
- Reconcile topic, Date in `YYYY-MM-DD` format, ISO timestamp, generated title, and filename against the transcript and SQLite catalog, and preserve applicable Notes fields.
- Preserve existing workbook style and schema unless the user requests a redesign.
- Recognize documented legacy schemas that predate the filename column; report them as historical limitations rather than inventing values.
- Do not edit a workbook when the user requested only analysis.

### Work on Git recovery or safeguards

- Read `GIT_RECOVERY.md` and the index-package recovery instructions completely.
- Run `make git-check` before a commit when committing is explicitly authorized.
- Run `make recovery-test` only as an explicit network operation from a clean, synchronized `main` checkout.
- Treat Git as a content-recovery layer for tracked `GC ARCHIVE` files, not as a metadata-complete backup; Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps.
- Never treat Git as a complete backup of excluded trees such as `GC PUBLIC EDITION`.
- Never broaden a recovery test into permission to push, tag, or change remote settings.

## Validate proportionately

Use the smallest non-destructive command set that establishes the requested result:

```bash
make check
make git-check
make index-source-check
make index-check
make index-quality
make index-gaps
make index-timestamps
```

Run the Verifier GUI only when the user expressly requests it or chooses it as an optional aid. Run other GUI applications, interactive NLP sessions, database rebuilds, packaging, or network recovery only when the task requires them. Report skipped dependencies and untested surfaces explicitly.

For archive-wide audits, reconcile at least:

- Filesystem transcript count against SQLite session count
- Duplicate checksums and duplicate ISO timestamps
- Topic-folder classification against canonical protocol requirements
- Spreadsheet filename records against existing files
- Current versus historical timestamp conventions
- Git and filesystem immutability protections

## Preserve scholarly distinctions

Treat the transcript corpus as evidence of AI-assisted research activity, not automatically as an authoritative chronology. For scholarly synthesis:

- Require independent primary or reliable secondary sources for promoted factual claims.
- Record disagreements, date uncertainty, competing periodizations, and speculative status.
- Prefer additive structured claims, events, relationships, citations, and review status linked back to immutable transcripts.
- Keep archival authenticity, protocol validity, and scholarly validation as separate fields or judgments.

## Complete the task

Before reporting completion:

1. Confirm that no existing archived transcript changed.
2. Confirm that generated artifacts remained within authorized boundaries.
3. Run applicable checks and report exact results.
4. Review `git status` and identify only files created or changed for the request.
5. Link to created or modified files using absolute paths.
6. State material limitations, including unavailable dependencies, skipped GUI checks, unrun network recovery, or unresolved historical classifications.
