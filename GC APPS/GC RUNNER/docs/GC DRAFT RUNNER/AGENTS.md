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

1. Preserve the six selected prompt identifiers, wording, relative order, fixed draft declaration, and draft-only classification.
2. Preserve the separate state file `~/.grand_chronology_draft_runner_state.json` and refuse use of `~/.grand_chronology_state.json`.
3. Do not submit prompts, control ChatGPT or a browser, access ChatGPT Library, account data, files, or external services, export conversations, update spreadsheets, rebuild the SQLite index, or run the Verifier.
4. Do not write to, modify, rename, move, or delete archived transcripts under `GC TEXT FILES`.
5. Do not modify or replace the official `gc_runner.py`; the Draft Runner remains self-contained and independently maintained.
6. Preserve Runner v3 timestamp behavior: generate all four fields from one clock reading on each Prompt #35 copy; retain only a placeholder in previews and never save generated timestamps as reusable state. Keep one NOTES heading and the fixed declaration before the automatic timestamp. Separate populated Custom text from the declaration with exactly one blank line. Preserve internal paragraphs. None or blank Custom must leave the original output intact. Match Runner 4.1.0 placement, retention and Hard reset behavior using private state only.
7. Do not package, sign, build, or distribute the Draft Runner unless a later owner authorization establishes a separate packaging workflow.

## Accepted Notes behavior · January 1, 2027

John Blattner accepted Draft Runner 0.14.0-personal from source after visual and functional review. Preserve the single blank line specified above, private schema 11 and the separate source-only maintenance process.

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

## October 8, 2026 prospective alignment

Runner 3.3.0 and Draft Runner 0.10.0-personal implement the owner-authorized GPT-6 presets and revised metadata order, including `LAYOUT AND VISUALS`. Preserve supported saved selections and exact retired values; GPT-5.5 and Nerdy require explicit supported replacements for Prompt #35. Preserve fixed ChatGPT/OpenAI identities, inactive dictation data, and the separate state paths. Packaging follows owner visual acceptance; formal GPT-6 activation follows installation and final owner acceptance. Archival accession remains separately authorized.

Shared interface policy (owner-confirmed October 8, 2026): Draft Runner must match official Runner in shared appearance and behavior. Differences are limited to the six-prompt workflow and its identification, the draft-specific final prompt, and required state and operational separation. The October 1 accepted Runner conventions remain the baseline. Radio groups retain their established maximum columns and reflow only when necessary to fit; long custom-instruction captions wrap at narrow widths. Prompt viewers fit the available right pane. The common closing guidance retains its explicit sentence break. The applications remain independently maintained; regression checks compare their shared controls without importing Runner into the Draft application at runtime.

## December 19, 2026 compatibility update

Preserve one GPT-6.2 Sol radio and two effort rows (Instant and Medium, then High and Extra High). Fresh state and Hard reset use Extra High and automatic On. Keep `observed_higher_intelligence` and emit `AUTOMATIC HIGHER INTELLIGENCE` after LANGUAGE. Keep GPT-6.2 Sol permanently selected like ChatGPT and OpenAI. Treat saved model strings as inactive, with no model warning or final-action restriction. Both ASSISTANT and MODEL must identify GPT-6.2 Sol. Require a supported effort independently. This supersedes earlier model replacement rules. Require valid selections at both final actions. The manual merger experiment handoff is external to the application.
