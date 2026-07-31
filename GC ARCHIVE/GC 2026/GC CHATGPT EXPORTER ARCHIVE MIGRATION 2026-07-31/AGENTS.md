# AGENTS.md

## Project Identity and Status

Project: Grand Chronology ChatGPT Exporter Archive Migration  
Phase: Phase 1 — Governance, Baseline Manifest, and Control Specification  
Owner: John Blattner  
Authorization date: July 31, 2026  
Status: Planning and control package only; exporter operation and migration are not authorized.

This directory is an additive historical record under `GC ARCHIVE`. Once finalized, its records are immutable historical evidence. Corrections must be made through a dated additive superseding record, never by silently revising a finalized record.

## Authority Order

Apply authority in this order:

1. `GC_GUIDELINES.md`
2. Root `AGENTS.md`
3. Any applicable nested `AGENTS.md`
4. Applicable component documentation
5. The owner’s July 31, 2026 Phase 1 authorization
6. Historical plans, reports, tests, and evidence

Historical records establish evidence, not current operational authority. Superseded plans and ceased software must not be treated as active workflows.

## Permitted Phase 1 Actions

Within this exact project directory, Phase 1 may create and validate:

- governance documents;
- baseline, candidate, exclusion, identity, collision, workbook, and SQLite relationship manifests;
- technical and policy specifications;
- decision records and unresolved-decision registers;
- checksum records;
- a read-only inspection log; and
- the Phase 1 final report and a draft prompt for possible later owner consideration.

Read-only inspection may be performed when it cannot create application state, caches, sidecars, or other repository changes. Compact validation scripts may read current source records and this package, but may write only authorized Phase 1 artifacts inside this directory.

## Prohibited Actions

Phase 1 must not:

1. Operate a browser, ChatGPT conversation, extension, exporter, or external service.
2. Export, download, copy, move, replace, rename, edit, delete, normalize, or repair a transcript.
3. Place a transcript rendition in this project or under `GC TEXT FILES`.
4. Run, copy, revive, adapt, or imitate the archived OpenAI Export Stager.
5. Run the Runner, Verifier, NLP application, MCP Server, indexer, builders, application test suites, or recovery test.
6. Open or save a workbook through Excel or another spreadsheet application.
7. Modify a workbook, SQLite database, schema, query, application, test, Makefile, Git hook, CI workflow, canonical document, or repository-owned skill.
8. Create a SQLite journal, WAL, SHM, backup, replacement, or sidecar.
9. Modify any preexisting `GC ARCHIVE` record.
10. Perform a Git write, including staging, committing, pushing, pulling, fetching, branching, tagging, merging, rebasing, stashing, resetting, restoring, changing Git configuration, or creating a pull request.
11. Access the network.
12. Infer Phase 2 authority or begin any migration.

## Preservation and Immutability

All existing transcripts under `GC TEXT FILES` are immutable preservation records. All preexisting tracked records under `GC ARCHIVE` are immutable historical evidence. The Phase 1 package may reference those materials by path, hash, identifier, or summarized finding, but must not duplicate transcript bytes or modify the sources.

The prospective 164-file population is a planning ceiling. The 261 legacy TXT files and seven GPT-OSS/Ollama Markdown files remain full members of the Grand Chronology corpus and remain application-compatibility requirements; their exclusion applies only to the contemplated Mark Zhao migration program.

## Identity and No-Inference Rules

- One logical session may have multiple immutable renditions.
- Source conversation, source branch snapshot, logical session, rendition, export event, workbook row, and SQLite row are distinct objects.
- A known ChatGPT conversation UUID is the primary hosted-source identifier, but it is not a universal logical-session key.
- Conversation identity and branch identity must remain separate.
- Missing IDs, titles, timestamps, branch identities, or source states must remain `MISSING`, `UNAVAILABLE`, `UNPARSEABLE`, `UNRESOLVED`, or `NOT_APPLICABLE` as appropriate.
- Titles and timestamps alone must never be used to invent a conversation ID.
- Historical reconciliation must not be represented as current source accessibility.
- All Phase 1 logical-session and rendition references are explicitly `PROVISIONAL` and are not canonical identifiers.

## Manifest and Checksum Integrity

Every baseline record must identify exactly one current transcript path. Every candidate, exclusion, identity, unresolved-source, workbook, and SQLite relationship must resolve to a valid baseline record or clearly state that the relation is not applicable.

Checksums are lowercase SHA-256 values calculated from exact bytes. Source bytes must not be normalized. The Phase 1 artifact checksum record uses a documented nonrecursive procedure and excludes itself.

## Additive Revision Rule

Before Phase 1 closeout, draft records may be corrected as part of construction and validation. After the final checksum record and final report are issued, the package is finalized. Any later correction requires a dated additive erratum or superseding record that identifies the earlier record and preserves it unchanged.

## Stop Conditions

Stop and request owner direction if a preservation discrepancy, dirty preexisting worktree, governing conflict, unavailable essential source, identity inference, prohibited write, required network access, exporter operation, application implementation, workbook modification, SQLite rebuilding, Git write, or operational migration would be required.

## Definition of Phase 1 Completion

Phase 1 is complete only when:

1. The 432-file baseline and all required population reconciliations validate.
2. All 45 workbooks and 432 current SQLite rows are represented.
3. Required specifications, policy briefs, decisions, unresolved decisions, checksums, and the read-only inspection log are complete.
4. The Phase 0 copy remains exactly 51,917 bytes with SHA-256 `9f3dcd57f6fdae52fbcbffac31a66f156b510a955b9ae688fde210ec309fe6bd`.
5. The project contains no transcript, database, sidecar, cache, dependency, build product, or browser artifact.
6. Final read-only Git and filesystem checks identify only this newly created project as the expected change.
7. The final report expressly confirms that migration did not begin and Phase 2 remains unauthorized.

Any later phase requires a new, explicit, owner-approved authorization defining its exact population, actions, safeguards, and stop conditions.
