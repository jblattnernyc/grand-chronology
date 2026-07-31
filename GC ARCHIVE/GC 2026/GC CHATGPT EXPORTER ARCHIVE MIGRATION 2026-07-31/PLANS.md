# Phase 1 Plan

## Objective

Create an additive, auditable governance and baseline-control package for possible future consideration of a ChatGPT-exporter archive migration. Phase 1 is planning-only and must not operate an exporter, migrate a transcript, or implement an application or repository safeguard change.

## Ordered Work Plan

1. **Authority review.** Read the governing skill, canonical methodology, root and nested instructions, user guide, Phase 0 report, and required historical evidence.
2. **Initial safety gate.** Confirm the destination is absent, the Phase 0 report matches its expected bytes and hash, Git is clean on the expected branch and revision, and the corpus matches the Phase 0 baseline.
3. **Read-only inventory.** Reconcile filesystem, SQLite, historical audit, and workbook evidence without application or database writes.
4. **Baseline construction.** Assign deterministic baseline record IDs and record exact path, hash, format, timestamps, turns, workbook relation, SQLite relation, migration status, evidence, and uncertainty for all 432 transcripts.
5. **Population reconciliation.** Construct the 164-record hosted candidate manifest and the 268-record exclusion manifest.
6. **Identity modeling.** Create provisional logical-session and rendition references, map supported source evidence, and preserve unresolved identities and branch questions.
7. **Collision analysis.** Record active-path conflicts, legacy time-only timestamps, duplicated timestamp prefixes, duplicate titles, and known or unresolved conversation/time collision conditions.
8. **Workbook design.** Reconcile all 45 workbooks and specify stable fields and external-manifest alternatives without changing any workbook.
9. **SQLite design.** Document schema version 4 and extraction rules `2026-07-07.1`; specify normalized logical-session, rendition, source, branch, migration, preference, and full-text-search structures without implementation.
10. **Application compatibility.** Specify required future changes, fixtures, versions, deployment order, and stop conditions for the Runner, Verifier, index builder, NLP, MCP, Git safeguards, CI, and workbook relationships.
11. **Policy and recovery design.** Prepare owner decision briefs, backup/rollback/recovery controls, and a manifest-bound exceptional Git migration validator design.
12. **Decision records.** Record the four approved foundational positions and every unresolved owner-only choice.
13. **Validation and closeout.** Validate counts, hashes, references, prohibited-content exclusions, Phase 0 identity, and final read-only repository state; then issue the nonrecursive artifact checksum record and final report.

## Dependencies

- Canonical Grand Chronology governance and the July 31, 2026 Phase 1 authorization.
- A clean local repository state at `main`, HEAD `860b1d8530d0cff99f1b1992e36c2ebd28d696a7`.
- The verified Phase 0 report.
- The 432-file current transcript corpus and 432-row local SQLite index.
- The July 22 Superpower fidelity audit for historical source reconciliation.
- Forty-five readable `.xlsx` workbooks.
- Required historical exporter, converter, Stager, adoption, pilot, and cessation evidence.

## Validation Gates

- Exactly 432 baseline records and valid existing paths.
- Exactly 171 Markdown and 261 TXT records.
- Exactly 164 hosted candidates: 97 `DIRECT_ID`, 64 `PREVIOUSLY_RECONCILED`, and three `UNMATCHED`.
- Exactly seven GPT-OSS/Ollama exclusions and 261 TXT exclusions.
- Exactly 45 workbook records, with 432 uniquely mapped transcript rows.
- Exactly 432 SQLite relationships, each with exact relative-path and SHA-256 agreement.
- All SHA-256 values are 64 lowercase hexadecimal characters.
- No provisional identifier is represented as canonical.
- No missing source value is inferred.
- No transcript, database, sidecar, cache, dependency, build product, or browser artifact is present.
- No preexisting file changes outside the authorized project.

## Explicitly Deferred Work

Exporter installation or operation; source-conversation access; current availability testing; branch selection; export repetition; transcript copying, movement, replacement, or placement; workbook edits; SQLite changes or rebuilds; application changes; test-suite execution; Git safeguard changes; Git staging or publication; network recovery testing; Public Edition work; and all Phase 2 activity.

## Proposed Later-Phase Sequence—Not Authorized

1. Owner resolves the Phase 1 decision register.
2. Owner issues a narrowly bounded Phase 2 authorization for implementation and offline fixture validation only.
3. A later, separate authorization may permit one controlled pilot export and human fidelity review.
4. Only after a pilot decision may the owner consider manifest-bound migration waves.
5. Each operational wave would require its own authority, backups, event records, integrity checks, recovery controls, and owner disposition.

This sequence is a planning proposal. It grants no authority.
