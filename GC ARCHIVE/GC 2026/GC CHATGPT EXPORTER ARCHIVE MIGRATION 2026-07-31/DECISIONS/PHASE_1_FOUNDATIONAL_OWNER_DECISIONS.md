# Phase 1 Foundational Owner Decisions

Decision record date: July 31, 2026  
Authority: John Blattner’s Phase 1 authorization  
Scope: Phase 1 planning and modeling only

## Decision 1 — Migration Population

The prospective migration population is limited to the 164 hosted-ChatGPT Markdown candidates identified during Phase 0. This is a candidate ceiling; it is not authorization to export or migrate any file.

## Decision 2 — Excluded Populations

All 261 legacy TXT transcripts and all seven GPT-OSS/Ollama Markdown files are excluded from this migration program. They remain part of the Grand Chronology corpus and remain application-compatibility requirements. Exclusion does not authorize deletion, rejection, modification, or loss of archival status.

## Decision 3 — Logical-Session and Rendition Working Model

For Phase 1 design:

- one logical Grand Chronology session may have multiple immutable renditions;
- historical Superpower and future accepted Mark Zhao files are separate renditions when identity is established;
- source conversation, branch snapshot, logical session, rendition, export event, workbook row, and SQLite record are distinct objects;
- exactly one rendition may eventually be application-visible as preferred;
- applications and catalogs should count logical sessions, not every rendition;
- a known ChatGPT conversation UUID is the primary hosted-source identifier but not a universal logical-session key;
- branch identity remains distinct from conversation identity; and
- missing IDs remain missing or unresolved and are never inferred.

All Phase 1-created logical-session and rendition references are `PROVISIONAL` and noncanonical. This working model does not amend `GC_GUIDELINES.md` and does not authorize operational use.

## Decision 4 — Phase 1 Is Planning-Only

Phase 1 may create governance documents, manifests, reports, specifications, decisions, and checksums only inside the authorized new project. It may not operate an exporter, copy or move a transcript, change an application, edit a workbook, modify or rebuild SQLite, perform a Git write, access the network, or begin migration.

## Effect and Limit

These four positions control Phase 1 artifacts. They do not resolve pathname succession, timestamp authority, branch selection, preferred-rendition activation, schema implementation, pilot composition, wave size, or any Phase 2 authority. Those questions remain open in `UNRESOLVED_OWNER_DECISION_REGISTER.csv`.
