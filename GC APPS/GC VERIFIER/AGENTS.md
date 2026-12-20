# AGENTS.md

## Scope
This file governs agent behavior for:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER`

This local policy inherits and specializes:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`

If conflicts occur, follow the canonical guidelines first, then root `AGENTS.md`, then this file.

## Component Mission
`gc_verifier.py` is an optional structural and protocol audit application for Grand Chronology transcripts.
The former `gc_verify_v2.py` launcher is preserved under `docs/Old Builds and Builders`.

Primary responsibilities:
1. Validate transcript conformance to the canonical 35-prompt framework.
2. Parse and verify Prompt #35 metadata fields.
3. Produce reproducible audit exports (JSON, CSV, HTML, PDF when available).
4. Surface protocol signals and diagnostics without distorting source material.

## Optional Advisory Status
Use of the Verifier is entirely optional. Its results describe how a selected file compares with the application's current rules, but they do not determine official status or supersede the canonical methodology. Running the application, obtaining `PASS`, or generating a report is never required to complete, classify, archive, index, retain, or recognize a Grand Chronology session as official. The absence of a Verifier result is not a protocol defect.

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
Apply the [canonical Runner and Verifier release versioning rule](../../GC_GUIDELINES.md#runner-and-verifier-release-versioning) to each future Verifier release. Record the increment rationale and any owner-designated exception in the [Verifier changelog](CHANGELOG.md).

When changing verifier behavior:
1. Keep rule intent transparent and explicitly encoded.
2. Prefer additive diagnostics over opaque heuristics.
3. Treat backward compatibility of exports as a first-class constraint.
4. Avoid introducing hidden policy changes through UI-only wording changes.

## Validation for Verifier Source Changes
1. Run source-level regression checks through the local `Makefile`.
2. Validate representative fixtures for expected PASS/FAIL behavior when rule semantics change.
3. A GUI smoke test or ad hoc analysis of archived transcripts is optional and should be performed only when relevant or explicitly requested.
4. Confirm export generation when export behavior changes.
5. If rule semantics or output fields changed, update docs and changelog in the same work unit.

## Definition of Done (Verifier Changes)
A Verifier change is complete only when:
1. Structural checks operate deterministically.
2. Prompt #35 metadata parsing remains reliable.
3. Exports are generated correctly when export behavior is within the change scope.
4. User-facing documentation and changelog reflect any behavior or schema changes.

## December 19, 2026 compatibility update

Keep the new Mark Zhao suffixes limited to Response headers. Preserve both preference labels in raw metadata and extras. Never impose current model choices retrospectively.
