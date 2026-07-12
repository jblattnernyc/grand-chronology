# Grand Chronology gpt-oss:20b Ollama Autorunner Skills

## Purpose

This document defines the specialized skills, competencies, and controls
required to understand, preserve, audit, or explicitly reopen the Grand
Chronology `gpt-oss:20b` Ollama Autorunner implementation.

This implementation is currently a preserved inactive experimental application.
Development ceased on July 4, 2026 after controlled local `gpt-oss:20b` pilots
on the tested 16 GB Mac safety-aborted after Prompt 1 on both July 3 and
July 4, 2026 and produced serious historical-content concerns.

This document does not authorize live local-model generation. Future
development may resume only after the owner explicitly reopens the project,
moves the preserved folder back under `GC APPS`, and approves a revised runtime
strategy, host-safety posture, and archival workflow.

## Authority

Contributors working with this preserved implementation must follow these
sources in order:

1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
3. This implementation's `AGENTS.md`
4. This implementation's `README.md`, `PLANS.md`, `CHANGELOG.md`, and `docs/`
5. This `SKILLS.md`

If a local Autorunner instruction conflicts with the canonical Grand Chronology
methodology, `GC_GUIDELINES.md` takes precedence.

## Preservation Status

Former active location:

```text
GC APPS/GC AUTORUNNER
```

Preserved location:

```text
GC APPS/GC RUNNER/docs/GC AUTORUNNER/GC AUTORUNNER IMPLEMENTATIONS/GC GPT-OSS-20B OLLAMA AUTORUNNER
```

Restoration principle:

The implementation is intentionally preserved close to its former active layout
so future development could resume by moving this folder back under `GC APPS`.
Do not rewrite internal historical paths merely because the implementation is
currently stored under `GC RUNNER/docs`.

## Core Competencies

Work on this implementation requires competency in:

1. Grand Chronology archival boundaries and transcript immutability.
2. The canonical 35-prompt Grand Chronology protocol.
3. Local Ollama runtime behavior and `gpt-oss:20b` constraints.
4. Host-resource safety on memory-constrained macOS systems.
5. Autorunner state, metadata, telemetry, and export sidecar interpretation.
6. Incomplete-draft finalization and non-generative safety fallback handling.
7. Historical-content review for local-model draft output.
8. Preservation-safe testing without live model calls.
9. Documentation of inactive, historical, and restorable implementations.
10. Formal, professional, American English technical writing.

## Skill 1: Preservation-Aware Application Handling

Purpose:

Maintain the implementation as a self-contained dormant application without
mistaking it for an active production tool.

Required practices:

1. Preserve source files, tests, documentation, run records, and sidecars unless
   the owner explicitly approves a reorganization.
2. Keep the implementation structurally restorable under `GC APPS`.
3. Clearly distinguish preserved code from approved live workflow.
4. Do not run local generation from the preserved location.
5. Do not silently reactivate the implementation.

Failure conditions:

1. Treating the preserved folder as an active application without explicit
   reopening approval.
2. Deleting operational evidence such as safety reports, telemetry records, or
   finalized draft sidecars.
3. Rewriting historical run metadata to make a failed pilot appear successful.

## Skill 2: Grand Chronology Protocol Fidelity

Purpose:

Ensure the Autorunner preserves the Grand Chronology session method when
generating or validating prompts.

Required practices:

1. Generate prompts 1 through 34 from the canonical sequence without wording
   drift.
2. Preserve Prompt #35 as an archival metadata and timestamp prompt.
3. Distinguish complete official sessions from incomplete pilot drafts.
4. Do not treat category mismatch in a model response as a prompt-protocol
   defect.
5. Preserve role-block structure in staged Markdown drafts:
   `## USER`, optional `## Thoughts`, and `## ASSISTANT`.

Key standard:

A complete official staged transcript requires exactly 35 user turns and
35 assistant turns, with Prompt #35 metadata and timestamp fields present.
Incomplete pilot drafts must be classified and preserved as drafts.

## Skill 3: Ollama Runtime And Model Boundary

Purpose:

Maintain transparent separation between the local Ollama runtime and other
Grand Chronology or OpenAI workflows.

Required practices:

1. Treat `gpt-oss:20b` as the sole supported model for this implementation
   unless governance is deliberately revised.
2. Use Ollama's local runtime explicitly; do not add hidden hosted API
   fallbacks.
3. Do not require or store `OPENAI_API_KEY`, browser cookies, OAuth material,
   or account credentials.
4. Do not use Chrome, ChatGPT.app, Playwright, Selenium, browser debugging
   protocols, or web-session automation in this implementation.
5. Record local endpoint, model, resource profile, reasoning effort, and Ollama
   options accurately in operational metadata.

Inactive status:

Ollama and `gpt-oss:20b` were uninstalled from the tested host after
development ceased. That host-maintenance fact does not alter the preserved
historical implementation record.

## Skill 4: Host-Resource Safety

Purpose:

Prevent local-model experiments from destabilizing the host system.

Required practices if the project is ever reopened:

1. Run lightweight preflight checks before any approved local model call:
   `memory_pressure`, `vm_stat`, `pmset -g therm`, and an Ollama/llama process
   listing.
2. Keep host-safety monitoring enabled by default.
3. Keep best-effort model unload enabled by default.
4. Use short stop limits for any renewed pilot.
5. Stop immediately after a safety abort; do not submit another model call
   unless the governing plan explicitly permits it.
6. Preserve `safety_abort.json` and `host_safety_samples.json` as operational
   evidence.

Historical safety finding:

On the tested 16 GB Mac, `compact + low` local `gpt-oss:20b` runs
safety-aborted after Prompt 1 on July 3 and July 4, 2026. This implementation
therefore has no approved live-generation path under its last tested runtime
strategy.

## Skill 5: Resource Profile Discipline

Purpose:

Interpret and preserve the profile system used during the post-incident safety
work.

Active profile vocabulary at cessation:

| Profile | `num_ctx` | `num_predict` | Status |
|---|---:|---:|---|
| `compact` | 4096 | 512 | Failed host-safety gate with `low` reasoning on the tested 16 GB Mac. |
| `light` | 8192 | 1024 | Blocked on the tested 16 GB Mac after `compact + low` failed. |
| `standard` | 16384 | 2048 | Not live-approved on 16 GB by default. |
| `expanded` | 32768 | 3072 | Not live-approved on 16 GB by default. |
| `stress` | 65536 | 4096 | Stress-test setting only; not live-approved on 16 GB. |

Required practices:

1. Treat `safe`, `balanced`, and `high` as retired historical labels.
2. Preserve old run records using their original labels.
3. Require explicit risk review before any high-risk profile is used in a
   reopened project.
4. Do not rename historical run records to match later profile vocabulary.

## Skill 6: State, Metadata, And Sidecar Interpretation

Purpose:

Read and preserve the Autorunner's operational evidence accurately.

Important sidecars:

1. `state.json`
2. `metadata.json`
3. `draft.md`
4. `prompt_35_candidate.md`
5. `safety_abort.json`
6. `host_safety_samples.json`
7. `draft_finalization.json`
8. `draft_finalized_for_gc_drafts.md`
9. `export_reports/`
10. `failure_history/`

Required practices:

1. Treat sidecars as run-local operational evidence.
2. Do not copy operational sidecars into official transcript folders.
3. Use state status to determine permissible next actions.
4. Distinguish `completed`, `paused`, `failed`, `running`, and
   `safety-aborted` states.
5. Preserve unload results and telemetry fields when analyzing a pilot.

## Skill 7: Incomplete-Draft Finalization

Purpose:

Preserve incomplete experimental runs in a reviewable form without
misclassifying them as official sessions.

Required practices:

1. Use model-generated finalization only for eligible deliberate pause states
   when host-safety checks pass.
2. Use the non-generative safety fallback for `safety-aborted` states.
3. Do not submit Prompt #35 for incomplete or safety-aborted pilot drafts.
4. Preserve finalization reports as run-local evidence.
5. Make clear that the final incomplete-draft metadata prompt is noncanonical.

Historical pilot rule:

The July 4, 2026 telemetry retest used the non-generative safety fallback
because the run safety-aborted after Prompt 1. No additional Ollama model call
was made for finalization.

## Skill 8: Archive-Candidate Export Boundary

Purpose:

Prepare reviewable Markdown candidates without writing directly into the
official archive.

Required practices:

1. Use `export` only for completed 35-prompt staged transcripts.
2. Use `export-draft` only for finalized incomplete drafts.
3. Export only into the Autorunner-local archive-candidate staging area.
4. Never write directly to `GC TEXT FILES`.
5. Treat final placement under `GC TEXT FILES` as a manual archival decision.
6. Do not update spreadsheets or the SQLite index from this Autorunner.

Important distinction:

The Autorunner can prepare a move-ready candidate, but it does not confer
official archival status. Official or supplementary classification occurs only
through manual review and archival placement.

## Skill 9: Historical-Content Review

Purpose:

Evaluate local-model output for factual reliability before any continuation or
reuse.

Required practices:

1. Review generated text for incorrect dates, participants, locations, causes,
   sequences, and terminology.
2. Flag overconfident but unsupported claims.
3. Identify confusion between related battles, campaigns, concepts, or named
   events.
4. Preserve serious content concerns in notes, reports, or draft spreadsheet
   entries.
5. Do not treat local `gpt-oss:20b` output as source-verified historical
   synthesis.

Historical finding:

The Lexington and Concord pilot outputs contained serious historical-content
concerns. These concerns independently supported cessation of live pilot
expansion, apart from host-resource risk.

## Skill 10: Testing Without Live Generation

Purpose:

Maintain the implementation safely while it is inactive.

Permitted non-generative checks:

```bash
python3 -m py_compile "gc_ollama_autorunner.py"
python3 -m unittest discover .
```

Required practices:

1. Prefer mocked tests, parser tests, documentation review, and path audits.
2. Do not call Ollama unless development has been explicitly reopened.
3. Do not run `draft-34`, `resume-34`, `prompt-35`, or finalization commands
   that submit model calls from the preserved inactive state.
4. If tests create cache or bytecode artifacts, clean them before reporting
   completion when appropriate.

## Skill 11: Reopening Discipline

Purpose:

Define what must happen before future development resumes.

A reopening decision should document:

1. Date of reopening.
2. Owner approval.
3. Host hardware and memory.
4. Runtime and model installation plan.
5. Revised context strategy.
6. Host-safety thresholds and monitoring policy.
7. Archive-boundary policy.
8. First non-generative validation steps.
9. First approved live pilot scope, if any.

Required restoration sequence:

1. Move this implementation folder back under `GC APPS`.
2. Update `AGENTS.md`, `README.md`, `PLANS.md`, `CHANGELOG.md`, and relevant
   safety documents from preserved-inactive status to reopened-development
   status.
3. Reinstall runtime dependencies only after governance is updated.
4. Run non-generative tests before any model call.
5. Run a runtime probe before any generation.
6. Use a deliberately small pilot if live generation is approved.

## Skill 12: Documentation And Changelog Control

Purpose:

Keep the preserved implementation understandable to future maintainers.

Required practices:

1. State whether the implementation is active, inactive, preserved, historical,
   or reopened.
2. Record substantive workflow or status changes in `CHANGELOG.md`.
3. Keep `README.md` focused on operator orientation.
4. Keep `PLANS.md` focused on planning status, design decisions, and blocked
   future work.
5. Keep safety conclusions in `docs/HOST_RESOURCE_SAFETY.md` and pilot history
   in `docs/PILOT_RESTART_PLAN.md`.
6. Use exact dates for incident, cessation, restoration, and archival handoff
   events.

## Completion Standard

Work on this implementation is complete only when:

1. The requested task has been completed within the preserved-inactive boundary.
2. No files under `GC TEXT FILES` have been modified by the Autorunner task.
3. Live local-model generation has not been run unless explicitly approved.
4. Documentation accurately reflects whether the implementation is inactive or
   reopened.
5. Run-local operational evidence has been preserved.
6. Any validation performed is reported clearly.

## Prohibited Practices

1. Running live local `gpt-oss:20b` generation from the preserved inactive
   implementation without explicit reopening approval.
2. Reinstalling Ollama or `gpt-oss:20b` as an implicit project reactivation.
3. Writing drafts, reports, or sidecars directly into official transcript
   folders.
4. Modifying archived transcripts under `GC TEXT FILES`.
5. Presenting incomplete pilot drafts as official sessions.
6. Removing historical run evidence because a pilot failed.
7. Rewriting historical pilot records to hide host-safety or content-quality
   problems.
8. Reactivating browser automation, hosted API fallback, or credential-based
   workflows inside this local Ollama implementation.

