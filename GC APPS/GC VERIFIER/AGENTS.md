# AGENTS.md

## Scope
This file governs agent behavior for:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER`

This local policy inherits and specializes:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`

If conflicts occur, follow the canonical guidelines first, then root `AGENTS.md`, then this file.

## Component Mission
`gc_verifier.py` is the structural and protocol audit system for Grand Chronology transcripts.
The former `gc_verify_v2.py` launcher is preserved under `docs/Old Builds and Builders`.

Primary responsibilities:
1. Validate transcript conformance to the canonical 35-prompt framework.
2. Parse and verify Prompt #35 metadata fields.
3. Produce reproducible audit exports (JSON, CSV, HTML, PDF when available).
4. Surface protocol signals and diagnostics without distorting source material.

## Non-Negotiable Invariants
1. PASS/FAIL semantics must remain explicit, deterministic, and documented.
2. Core structural checks must remain stable:
   - 35 normalized USER and 35 normalized ASSISTANT entries
   - correct alternation
   - canonical stem matching for prompts #1 to #34
   - required Prompt #35 metadata presence
3. Export schemas must remain stable where possible; schema-breaking changes require explicit approval.
4. Audit output must never mutate, overwrite, rename, move, or delete source transcript content.

## Read-Only Archive Policy
The Verifier treats transcript files under `GC TEXT FILES` as read-only source records. It may read, parse, validate, classify, cite, and report on those files, but it must not modify, overwrite, rename, move, or delete them. Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation rather than by altering preserved transcript records.

## Allowed Work
1. Parser hardening and format-compatibility improvements.
2. Protocol and analytics improvements that are clearly labeled.
3. Export quality improvements (readability, consistency, reliability).
4. UI improvements for run workflow, filtering, and diagnostics.
5. Documentation updates in:
   - `README.md`
   - `USER_GUIDE.md`
   - `CHANGELOG.md`

## Out of Scope
1. Session-generation workflow logic (belongs to Runner).
2. Open-domain retrieval and Q/A features over archives (belongs to NLP).
3. Editing, overwriting, renaming, moving, or deleting official archived transcripts in `GC TEXT FILES`.

## Edit Discipline
When changing verifier behavior:
1. Keep rule intent transparent and explicitly encoded.
2. Prefer additive diagnostics over opaque heuristics.
3. Treat backward compatibility of exports as a first-class constraint.
4. Avoid introducing hidden policy changes through UI-only wording changes.

## Required Validation Before Completion
1. Run:
   - `python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/gc_verifier.py"`
2. Validate representative `GC GPT-5.5` and older clean-export files for expected PASS/FAIL behavior.
3. Confirm export generation for selected enabled artifacts.
4. If rule semantics or output fields changed, update docs and changelog in the same work unit.

## Definition of Done (Verifier Changes)
A Verifier change is complete only when:
1. Structural checks operate deterministically.
2. Prompt #35 metadata parsing remains reliable.
3. Exports are generated correctly for the selected artifact set.
4. User-facing documentation and changelog reflect any behavior or schema changes.
