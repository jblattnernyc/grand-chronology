# Implementation Sequence

## Objective

The following sequence minimizes preservation risk by separating production-code work, methodology adoption, dry-run validation, and live archive authority.

## Phase 5A — Authorization and Baseline

1. Obtain the bounded Phase 5 authorization quoted in the Executive Decision Memorandum.
2. Re-read all governing and nested `AGENTS.md` files and the current `GC_GUIDELINES.md`.
3. Resolve or explicitly preserve the then-current dirty working tree; do not assume the July 22 baseline remains current.
4. Create a new Phase 5 preservation baseline covering source, applications, methodology, Phase 1–4 evidence, official exports, and Git state.
5. Designate a new Phase 5 staging root and protected-root list.

**Exit:** written authorization and passing baseline. No code edit before this exit.

## Phase 5B — Production-Owned Stager

1. Create a new governed application directory and nested `AGENTS.md`.
2. Copy, do not move, validated Phase 3 converter source into the production component.
3. Record Phase 3 source checksums and the initial production source identity.
4. Remove prototype fixed-path defaults from production operation; require explicit sources and destinations.
5. Implement status, refusal-receipt, protected-path, and immutable-manifest contracts.
6. Add decoder validation and resource limits.
7. Add schema-profile comparison and fail-closed future-schema behavior.
8. Add evidence-unit, review-record, and acceptance-request outputs.

**Exit:** all unit tests and safe staging tests pass; Phase 1–4 evidence remains unchanged.

## Phase 5C — Verifier Handoff

1. Prefer a documented headless single-file JSON mode using current `analyze_file` semantics.
2. Preserve PASS/FAIL rules and export fields unless an explicitly approved schema version changes them.
3. Test GUI/headless semantic equivalence and Markdown hash equality.
4. Update Verifier tests, README, user guide, changelog, version, and builder metadata together.

If Verifier modification is not authorized, document a manual GUI/export handoff instead.

**Exit:** deterministic independent protocol results with stable source checksums.

## Phase 5D — Optional Runner Handoff Field

1. Add a backward-compatible optional conversation-ID field and state migration.
2. Preserve canonical prompts, Prompt #35, and current session behavior.
3. Add copyable handoff metadata without export or archive authority.
4. Update Runner tests, documentation, changelog, version, and builder metadata together.

**Exit:** Runner checks pass and prompt output is unchanged except for separately displayed handoff metadata.

## Phase 5E — Application Documentation, Then Methodology

1. Finalize Stager documentation and changelog.
2. Finalize any Runner and Verifier documentation and changelogs.
3. Reconcile the exact proposed replacement language with the current `GC_GUIDELINES.md`.
4. Update project-level user guidance and repository skill only if explicitly included in authorization.
5. Remove Superpower from operational instructions and document its historical-evidence status.

This order follows the current rule that application behavior and documentation should be updated before methodology text reflects it.

## Phase 5F — Full Dry Run

1. Run all fifty acceptance tests in a new staging root.
2. Exercise known READY, citation QUARANTINE, missing-asset REFUSED, Verifier PASS, and Verifier FAIL cases.
3. Verify no network use after export acquisition.
4. Verify all protected-source and Git comparisons.
5. Obtain independent review of test and preservation results.

**Exit:** complete PASS and final preservation comparison. Still no live archive write.

## Phase 6 — Separately Authorized Single-Session Pilot

Request a new authorization naming one newly completed session, one strict READY package, one final transcript path, and one exact spreadsheet row. Use no citation or asset exception. After placement, reverify immutability and retention. Review the pilot before authorizing routine operations.

## Phase 7 — Operational Adoption

Only after pilot review should the owner authorize routine use, specify who may approve archive and spreadsheet actions, set retention and backup locations, and remove or isolate Superpower from the operational profile.
