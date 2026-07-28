# Supplemental Transient-Workspace Authorization Receipt

## Decision Identity

- Project: Grand Chronology
- Owner: John Blattner
- Authorization status: `APPROVED_TRANSIENT_WORKSPACE_EXCEPTION_AS_WRITTEN`
- Receipt recorded at: `2026-07-28T03:34:32Z`
- Exercise: the currently paused first bounded operational exercise
- Continuity rule: resume the same exercise and existing output directory; preserve the two records already created; do not create another destination or restart the exercise

## Exact Transient Workspace

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION/working-evidence`

## Authorized Transient Operations

The Grand Chronology OpenAI Export Stager may create, use, and deterministically remove only its program-created `.gc-stager-work-*` directories beneath the exact transient workspace during the authorized `inspect`, `stage`, `verify-package`, and `prepare-review` sequence.

The workspace must be empty before and after each Stager command. No persistent output may remain there, and no preexisting entry may be modified, renamed, moved, or deleted. The owner acknowledges that creating and removing temporary children may update the workspace directory's filesystem metadata.

## Persistent-Output Boundary

All persistent records must remain exclusively within:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION/FIRST OPERATIONAL USE - BIG BANG - 6a529656-9908-83ea-9cc3-b15ee3efdb05 - 2026-07-27`

No other persistent write location is authorized.

## Preserved Boundaries

All original authorization boundaries and prohibitions remain unchanged, including:

- asset-bearing operational use remains unauthorized;
- `GC TEXT FILES` writes remain unauthorized;
- spreadsheet, SQLite, database, index, and sidecar operations remain unauthorized;
- factual or scholarly review remains unauthorized;
- archival placement and archive-acceptance requests remain unauthorized;
- the Grand Chronology Verifier remains prohibited for this exercise;
- network access, external retrieval, citation repair, and asset repair remain unauthorized;
- application, test, documentation, methodology, `AGENTS.md`, and skill modification remain unauthorized;
- Git write operations remain unauthorized; and
- publication or external transmission remains unauthorized.
