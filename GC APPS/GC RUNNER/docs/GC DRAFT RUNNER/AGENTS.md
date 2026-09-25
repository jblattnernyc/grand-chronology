# AGENTS.md

## Scope

This file governs work in:

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER
```

It supplements the repository and Grand Chronology Runner policies. If instructions conflict, follow `GC_GUIDELINES.md`, then the repository-level `AGENTS.md`, then this file.

## Status and Purpose

Grand Chronology Draft Runner is an owner-authorized, private, nonofficial Python/Tkinter application. It guides only canonical Prompts #1, #2, #14, #30, #31, and #35 for intentional drafts. It is maintained beside the Runner for organization but remains separate from the official 35-prompt Grand Chronology Runner and does not alter the canonical protocol.

## Non-Negotiable Boundaries

1. Preserve the six selected prompt identifiers, wording, relative order, fixed draft Notes field, and draft-only classification.
2. Preserve the separate state file `~/.grand_chronology_draft_runner_state.json` and refuse use of `~/.grand_chronology_state.json`.
3. Do not submit prompts, control ChatGPT or a browser, access ChatGPT Library, account data, files, or external services, export conversations, update spreadsheets, rebuild the SQLite index, or run the Verifier.
4. Do not write to, modify, rename, move, or delete archived transcripts under `GC TEXT FILES`.
5. Do not modify or replace the official `gc_runner.py`; the Draft Runner remains self-contained and independently maintained.
6. Preserve Runner v3 timestamp behavior: generate all four fields from one clock reading on each Prompt #35 copy; retain only a placeholder in previews and never save generated timestamps as reusable state. Preserve the fixed draft Notes before the timestamp line.
7. Do not package, sign, build, or distribute the Draft Runner unless a later owner authorization establishes a separate packaging workflow.

## Authorized Maintenance

Source, README, changelog, and this local policy may be changed only with explicit owner authorization. Keep the README, changelog, source provenance, prompt-profile description, and launch commands synchronized with behavior. Do not alter the official Runner's prompt or metadata contracts through this private application.

## Validation

Run the managed Python runtime after an authorized source change:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "gc_draft_runner.py" --self-test
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "gc_draft_runner.py" --ui-smoke-test
```

Also run `python3 -m unittest test_gc_draft_runner.py` with the managed runtime from this directory.

Confirm that the tests preserve personal-state isolation, Prompt #35 field ordering, and the six-prompt draft profile. A Draft Runner result does not make a session official.
