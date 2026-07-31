# Grand Chronology ChatGPT Exporter Archive Migration — Phase 1

## Purpose and Current Status

This project converts the July 30, 2026 Phase 0 design into a durable Phase 1 governance, inventory, identity, specification, decision-support, and checksum package. It does not migrate any transcript.

Current status: **planning and control package only**. Mark Zhao 6.8.1 is adopted as the primary individual-conversation Markdown exporter under separate project governance, but operational use remains unauthorized here. Phase 2 is also unauthorized.

## Phase 0 Relationship

The Desktop Phase 0 report is preserved byte-for-byte under `EVIDENCE/PHASE 0`. Its original filename and Desktop path are recorded in `CHECKSUMS/PHASE_0_REPORT_SHA256.txt`. The copy is 51,917 bytes and has SHA-256 `9f3dcd57f6fdae52fbcbffac31a66f156b510a955b9ae688fde210ec309fe6bd`.

Phase 0 is analytical evidence, not implementation authority. Phase 1 refines its recommendations into controlled manifests and specifications.

## Population Boundary

The prospective hosted-ChatGPT migration population is a ceiling of 164 existing Markdown candidates:

- 97 with a directly recognizable full conversation ID;
- 64 without an embedded ID but previously reconciled by the July 22 historical audit; and
- three unmatched records that remain unresolved.

The 261 legacy TXT transcripts and seven GPT-OSS/Ollama Markdown files are excluded from this migration program. They remain part of the Grand Chronology corpus and must remain supported by applications. Exclusion does not mean deletion, rejection, deprecation, or loss of archival status.

## Logical Sessions and Renditions

A **logical session** is the scholarly conversation-level object that applications should count once. A **rendition** is one immutable physical representation of that session, such as a preserved Superpower Markdown file or a future accepted Mark Zhao Markdown file. Source conversation, source branch snapshot, logical session, rendition, export event, workbook row, and SQLite record are related but distinct.

All identifiers beginning `PROVISIONAL-GC-` are Phase 1 working references only. They are not canonical. A conversation UUID may establish hosted-source identity when known, but it does not replace branch identity or serve as a universal logical-session key.

## Directory Structure

- `AGENTS.md` — local governance and preservation rules.
- `PLANS.md` — ordered Phase 1 plan, gates, and explicitly deferred work.
- `MANIFESTS/` — machine-readable baseline, population, identity, collision, workbook, and SQLite relationships.
- `REPORTS/` — technical, policy, recovery, safeguard, risk, inspection, and final reports.
- `EVIDENCE/` — additive Phase 1 evidence, including the byte-identical Phase 0 copy.
- `DECISIONS/` — approved foundational positions and unresolved owner decisions.
- `CHECKSUMS/` — exact source and finalized-artifact SHA-256 records.

## Evidence and Authority Model

The package distinguishes established evidence from recommendations and uncertainty. Current filesystem and read-only SQLite evidence establish physical file identity. The July 22 audit supplies historical source-reconciliation and fidelity evidence. Exporter tests and pilots establish bounded historical outcomes only. No record in this package claims present source availability because no source access was authorized.

Manifests provide machine-readable relationships. Reports interpret those relationships and specify future designs. Decision records distinguish approved owner positions from open questions. Checksum records bind records to exact bytes.

## Current Prohibitions

No exporter, browser, ChatGPT conversation, extension, application, test suite, builder, indexer, recovery test, spreadsheet application, or archived Stager may be operated under this project. No transcript, workbook, SQLite database, application source, test, schema, safeguard, canonical document, or preexisting archive record may be changed. No Git write or network action is authorized.

## Future Additive Interpretation

Once finalized, these Phase 1 records are immutable historical evidence. A later erratum, owner decision, implementation authorization, pilot record, or migration event must be additive, dated, and explicit about which earlier record it supplements or supersedes. Later evidence does not silently rewrite the state documented here.
