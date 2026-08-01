# Phase 4A Simplified Implementation Authorization

Owner: John Blattner

Authorization date: 2026-08-01

Record identifier: GC-GPT56-MZ681-TRANSITION-SIMPLIFIED-PREPARATION-2026-08-01-PHASE4A

Scope: GPT-5.6 four-file Mark Zhao 6.8.1 transition preparation

`phase_4a_simplified_preparation_authorized: true`

`operational_migration_authorized: false`

`central_manifest_authorized: false`

`phase_4b_status: NOT AUTHORIZED`

## Purpose and Authority

John Blattner authorizes one narrowly bounded preparation operation that simplifies the existing fail-closed transition validator, its synthetic tests, and directly applicable active documentation. This operation may add this authorization record, create one preparation commit directly on `main`, perform one ordinary fast-forward push to `origin/main`, and verify the resulting Grand Chronology checks workflow.

This authorization supersedes the withdrawn Phase 4A workbook-preparation design. It does not authorize an exporter operation, browser or ChatGPT operation, transcript access or replacement, workbook modification, central-manifest creation, manual SQLite editing, archive placement, active-successor placement, or any Phase 4B action.

## Exact Transition Population

Any later transition remains limited to these four conversations, in this order and one conversation per commit:

1. Big Bang — official — conversation `6a529656-9908-83ea-9cc3-b15ee3efdb05`.
2. Musical Protolanguage Theory — official — conversation `6a5ae2cb-6884-83ea-963a-30f9786df86b`.
3. Planck Epoch — official — conversation `6a592882-c6d4-83ea-8f4e-9676cbe94212`.
4. Battles of Lexington and Concord — draft — conversation `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908`.

The fourth record must remain a draft. Preparation of this validator does not activate the exception to ordinary transcript immutability.

## Workbook Policy

Workbook changes are not part of this preparation operation. During a later separately authorized transition, John Blattner will manually change only the applicable pre-existing filename cell:

| Order | Workbook | Worksheet | Filename cell |
|---:|---|---|---|
| 1 | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx` | `Sheet 1 - GRAND CHRONOLOGY - CO` | `E3` |
| 2 | `GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx` | `Sheet 1 - GRAND CHRONOLOGY - MU` | `E3` |
| 3 | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx` | `Sheet 1 - GRAND CHRONOLOGY - CO` | `E4` |
| 4 | `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx` | `Sheet 1 - GRAND CHRONOLOGY - DR` | `E3` |

The filename cell must already exist. Its value may change only from the approved Superpower source filename to the exact workflow-emitted Mark filename for that same event. The manifest must affirm `updated_by_owner: true`.

Notes headers, Notes cells, Notes values, workbook schemas, formulas, styles, worksheet views, relationships, and every unrelated logical workbook component must remain unchanged. A Notes field must not be added to a workbook that does not already contain one. Codex validates the owner-authored filename change but does not author a workbook change unless John Blattner provides new, separate, explicit authority.

## SQLite Policy

The transition validator must not require a reproducible whole-file SHA-256 for the generated SQLite database. A later transition must instead prove all of the following:

1. `PRAGMA integrity_check` returns exactly `ok`.
2. The active-session population is exactly 432.
3. The `sessions` table agrees completely with the active source-transcript tree by repository-relative path and SHA-256.

The generated database remains excluded from Git. This preparation does not authorize a manual database edit or a database schema change.

## Activation Boundary

The central transition manifest remains unauthorized and absent. Phase 4B will require a separate owner decision that expressly identifies the exact preparation base revision and authorizes the operational transition. Phase 4A completion alone must not be interpreted as authority to access an exporter, inspect or replace a transcript, modify a workbook, create the central manifest, place an archive original, place a Mark successor, rebuild or edit SQLite for the transition, create any of the four operational commits, or push a transition.
