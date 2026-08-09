# GC GPT-5.6 Workbook Formatting Rollout Plan — 2026-08-09

## Status and boundary

**PLANNING RECORD ONLY — NO ROLLOUT HAS BEEN AUTHORIZED OR PERFORMED**

This plan is phased, reversible, and limited to a possible later formatting-only operation. It does not authorize workbook editing, documentation adoption, committing, or pushing.

## Inventory-based cohorts

### Cohort 0 — Pilot-conforming; no formatting work proposed

- `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`

These workbooks already implement the accepted pilot. A later rollout should use them as read-only references and should not resave them.

### Cohort 1 — Substantially conforming; optional low-priority normalization

- `GC TEXT FILES/GC GPT-5.6/GC EXTRA CHATS/GC EXTRA CHATS.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx`

- `GC EXTRA CHATS.xlsx` has no body rows. Its differences are presently nonoperative; normalization may be deferred until the first completed record.
- `GC MUSIC.xlsx` is readable with a completed record. A later normalization would principally align widths and convert medium-weight Topic values to the pilot's actual bold flag.

### Cohort 2 — Straightforward formatting-update candidates

- `GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx`

Fields and Math are placeholder-only indexes with no current clipping. They are low-content candidates for a controlled width-and-bold pass, followed by full rendering.

### Cohort 3 — Width-rebalancing candidates requiring focused visual review

- `GC TEXT FILES/GC GPT-5.6/GC AI/GC AI.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC QUANTUM/GC QUANTUM.xlsx`
- `GC TEXT FILES/GC GPT-5.6/GC TECHNOLOGY/GC TECHNOLOGY.xlsx`

AI, Quantum, and Technology have substantially overwide Topic columns. The pilot width will wrap some long labels and increase their row heights. That behavior is expected, but every affected row requires focused post-change review.

### Schema exceptions

- None identified.

### Manual-review-required or damaged files

- None identified.

## Phased implementation plan

### Phase 0 — Separate authorization and exact target lock

1. Obtain written owner authorization naming the exact cohort and workbook paths.
2. Reconfirm repository identity, branch, clean status, and absence of exact or case-only path ambiguity.
3. Record fresh whole-file checksums and file metadata.
4. Stop if any workbook has changed since this inventory unless the owner accepts a refreshed baseline.

### Phase 1 — Staged-copy preparation

1. Copy one authorized workbook to a newly created, nonsymbolic local staging directory outside the active workbook tree.
2. Preserve the source file unchanged until the staged copy passes every check.
3. Record the staged copy's initial checksum and semantic inventory.

### Phase 2 — Minimal formatting operation

1. Apply only the authorized semantic widths.
2. Preserve 24-point title and 30-point header heights.
3. Preserve or enable wrapping over the intentionally used/reserved range.
4. Apply actual bold formatting only to nonempty Topic values.
5. AutoFit body rows after width changes.
6. Do not alter values, formulas, schemas, number formats, fills, borders, alignment properties other than the authorized wrap-text flag, merged ranges, or workbook objects.

### Phase 3 — Semantic and visual verification

1. Compare every value and formula before and after.
2. Compare schemas, header order, number formats, fills, borders, all alignment properties other than the authorized wrap-text flag, merged ranges, worksheet identities, and object inventories.
3. Scan formulas for visible errors even though the current baseline contains no formulas.
4. Render every worksheet's complete used range.
5. Review headers, long Topic labels, all completed records, every Notes cell, and every row whose height materially changed.
6. Reject clipping, hidden text, awkward wrapping, unexplained extreme height, or any non-target semantic difference.

### Phase 4 — Reversible owner review

1. Present the staged workbook, semantic diff, before/after renders, and checksums to the owner.
2. If rejected, discard only the staged copy; the active workbook remains untouched.
3. If accepted under separate replacement authority, replace exactly one active workbook and immediately recompute its checksum and semantic inventory.
4. Retain an auditable event record outside the active workbook.

### Phase 5 — Cohort progression

1. Complete and review one workbook before proceeding to the next.
2. Begin with Cohort 2 if the objective is to validate empty/placeholder-only behavior.
3. Proceed to Cohort 3 only after the long-Topic wrapping behavior is accepted.
4. Treat Cohort 1 as optional and defer it if uniformity does not justify a resave.
5. Never resave Cohort 0 merely to prove conformance.

### Phase 6 — Later Git action only under separate authority

1. Run `make git-check` before any authorized commit.
2. Confirm that only the authorized workbook files and additive rollout evidence changed.
3. Commit and push only under separate explicit authorization.

## Rollback model

The primary rollback is prevention: the source workbook remains unchanged until a staged copy passes and replacement is separately authorized. After an authorized replacement, Git can restore the immediately preceding tracked workbook content, but restoration itself is a separate deliberate operation. Never use broad or destructive Git commands.

## Stop conditions

Stop on a checksum mismatch, path ambiguity, source change since baseline, unsupported workbook object, semantic difference outside the authorized formatting properties, incomplete render, formula error, clipping, unexplained tall row, or any request to broaden the operation beyond the named cohort.

## Recommended next authorization

If the owner wishes to proceed, authorize a **single-workbook staged formatting implementation and verification** on one Cohort 2 file—preferably `GC FIELDS.xlsx`—without replacement, commit, or push. This would test the proposed procedure while leaving the active workbook unchanged.
