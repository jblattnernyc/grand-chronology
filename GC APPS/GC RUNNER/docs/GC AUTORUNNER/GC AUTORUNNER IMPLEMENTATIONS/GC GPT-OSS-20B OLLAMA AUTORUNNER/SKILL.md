---
name: maintain-gc-ollama-autorunner
description: Preserve, inspect, audit, test, document, or explicitly reopen the Grand Chronology gpt-oss:20b Ollama Autorunner. Use for work inside the preserved GC GPT-OSS-20B OLLAMA AUTORUNNER implementation, including canonical prompt fidelity, Prompt #35 metadata, run-state and sidecar analysis, host-safety controls, incomplete-draft handling, archive-candidate boundaries, and non-generative source maintenance. Treat live Ollama generation and project reactivation as prohibited unless the owner explicitly authorizes reopening.
---

# Maintain the Grand Chronology Ollama Autorunner

## Establish the operating mode

Treat this implementation as a preserved, inactive experiment by default. Development ceased on July 4, 2026, after two `compact + low` pilots on the tested 16 GB Mac safety-aborted after Prompt 1 and produced serious historical-content concerns.

Perform only preservation-safe inspection, auditing, documentation, and non-generative maintenance unless the owner explicitly reopens the implementation. Do not interpret a request to review, test, repair, or document the code as authorization to run Ollama, reinstall the runtime or model, or resume a pilot.

If reopening is explicitly authorized, follow the reopening gate below before making any local model call.

## Follow the authority order

Apply these sources in order:

1. Read the repository's `GC_GUIDELINES.md` for the canonical methodology.
2. Read the repository-level `AGENTS.md`.
3. Read this implementation's `AGENTS.md`.
4. Use `README.md`, `USER_GUIDE.md`, `PLANS.md`, and `CHANGELOG.md` for implementation context.
5. Read the applicable specialist document before changing related behavior:
   - Use `docs/HOST_RESOURCE_SAFETY.md` for safety thresholds, telemetry, and unload policy.
   - Use `docs/PILOT_RESTART_PLAN.md` for pilot history and any proposed restart.
   - Use `docs/THOUGHT_CAPTURE_AND_REASONING_EFFORT.md` for reasoning effort and `message.thinking` handling.

Resolve every conflict in favor of the higher authority. Preserve historical records even when current policy has changed.

## Protect immutable and historical records

- Do not modify, overwrite, rename, move, or delete any existing transcript under `GC TEXT FILES`.
- Do not write drafts, reports, caches, sidecars, or archive candidates into `GC TEXT FILES`.
- Do not rewrite preserved run artifacts to make a failed or safety-aborted pilot appear successful.
- Do not delete operational evidence, including telemetry, failure history, unload results, safety reports, finalized-draft records, or export reports.
- Do not normalize retired resource-profile names in historical state. Interpret `safe`, `balanced`, and `high` as historical aliases only; preserve their original text.
- Keep this preserved directory structurally restorable. Do not update former active paths merely because the folder now resides under `GC RUNNER/docs`.

When correction is necessary, use new documentation, additive errata, tests, or revised code. Never repair an archived transcript in place.

## Preserve the application boundary

Maintain the following invariants:

- Support only local Ollama and `gpt-oss:20b` unless governance is explicitly revised.
- Reject hidden hosted API fallbacks, browser automation, ChatGPT session automation, cookies, OAuth material, and API-key dependencies.
- Keep generated material in the Autorunner's own staging and run directories.
- Keep final archival classification, spreadsheet updates, SQLite index updates, and placement under `GC TEXT FILES` outside this application.
- Treat local-model historical content as an unverified draft requiring expert review.
- Preserve native `message.thinking` content as `## Thoughts` when exposed; do not invent, reconstruct, paraphrase, or silently omit it.

## Maintain protocol fidelity

Before changing prompt or transcript logic, compare it directly with `GC_GUIDELINES.md`.

Require all of the following for a complete staged session:

1. Generate Prompt #1 with the canonical `What is <nonempty subject>?` frame.
2. Generate prompts #2 through #34 in their exact canonical wording and order.
3. Preserve exactly 35 `## USER` blocks and 35 `## ASSISTANT` blocks for a complete transcript.
4. Place an optional `## Thoughts` block only between its associated user prompt and assistant response.
5. Construct Prompt #35 with the bracketed topic, `SESSION PROFILE: LOCAL_OLLAMA`, required identity and runtime metadata, all required timestamp representations, and the closing summary request.
6. Omit `AI-GENERATED TITLE` only under the approved `LOCAL_OLLAMA` session profile.
7. Distinguish protocol validity from factual quality. Preserve awkward category mismatches in canonical prompts; do not rewrite the protocol to fit a topic.

Do not claim that a staged transcript is official merely because its structure passes validation. Require human content and metadata review plus manual archival placement.

## Inspect run-local evidence

Start with `state.json`, then correlate its paths and status with the available sidecars:

| Artifact | Interpret as |
|---|---|
| `draft.md` | Current staged transcript, not an official archive record. |
| `metadata.json` | Run configuration and operational metadata. |
| `prompt_35_candidate.md` | Generated final metadata prompt candidate. |
| `failure.json` and `failure_history/` | Current and superseded failure evidence. |
| `safety_abort.json` | Host-safety termination evidence. |
| `host_safety_samples.json` | Preflight, between-prompt, and unload telemetry. |
| `draft_finalization.json` | Incomplete-draft finalization audit record. |
| `draft_finalized_for_gc_drafts.md` | Reviewable incomplete draft, not an official session. |
| `export_reports/` | Candidate-export validation and hash evidence. |

Use the state status to constrain the next action:

| Status | Permitted interpretation and action |
|---|---|
| `completed` | Review structure, metadata, content, and export evidence; do not archive automatically. |
| `paused` | Preserve as incomplete; while inactive, do not perform model-generated finalization. |
| `safety-aborted` | Make no further model call; use only the non-generative preservation path if finalization is required. |
| `failed` | Inspect failure evidence; do not retry while the implementation remains inactive. |
| `running` | Treat as interrupted or stale until evidence establishes otherwise. |

Verify path consistency, prompt fingerprints, model identity, endpoint, profile, reasoning effort, transcript counts, timestamps, and sidecar hashes when auditing a run. Report discrepancies without altering the evidence.

## Work safely on source and documentation

Use this maintenance sequence:

1. Inspect the worktree and preserve unrelated user changes.
2. Identify whether the task affects governance, protocol text, safety behavior, run-state compatibility, transcript formatting, or export boundaries.
3. Read the corresponding documentation and focused tests before editing.
4. Make the smallest coherent change.
5. Add or update tests for behavioral changes without making live Ollama calls.
6. Update `CHANGELOG.md` and affected documentation when behavior, status, workflow, metadata, or safety policy changes.
7. Confirm that no archived transcript changed.

Do not execute `draft-34`, `resume-34`, `prompt-35`, or any `finalize-draft` path that can submit a model request while the implementation remains inactive. A runtime `probe` is non-generative but still unnecessary unless the owner authorizes runtime inspection.

## Validate without live generation

Run validation from this implementation directory so imports resolve consistently:

```bash
python3 -m py_compile gc_ollama_autorunner.py gc_ollama_autorunner_core.py
python3 -m unittest discover .
```

Use mocked transport tests for request construction, retries, state transitions, safety aborts, finalization, unload behavior, and export logic. Do not weaken tests merely to accommodate a change. Remove newly created cache or bytecode artifacts when they are not already tracked or intentionally retained.

Validate this skill itself after editing it:

```bash
python3 /Users/john-blattner/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

## Enforce the reopening gate

Require explicit owner approval before reopening. Record, at minimum:

1. The reopening date and approved scope.
2. Host hardware, memory, and operating environment.
3. Ollama and `gpt-oss:20b` installation strategy.
4. Revised context and resource strategy.
5. Host-safety thresholds, telemetry, abort, and unload policy.
6. Archive-candidate and manual archival boundaries.
7. Historical-content review criteria.
8. The first non-generative checks and the maximum scope of any first live pilot.

Move the implementation back under `GC APPS` only as an explicit reopening action. Update `AGENTS.md`, `README.md`, `USER_GUIDE.md`, `PLANS.md`, `CHANGELOG.md`, and the safety documents to identify the new status. Run compilation and mocked tests, then an approved runtime probe. Permit a deliberately small live pilot only after those gates pass.

Keep host-safety monitoring and best-effort model unload enabled. Do not use `standard`, `expanded`, or `stress` on a 16 GB-class host without a documented host-risk override. After any safety abort, stop and preserve evidence; never submit a follow-up generation or summary call.

## Report completion

State:

- What changed or what evidence was reviewed.
- Which validation commands ran and their results.
- Whether live Ollama generation was avoided.
- Whether `GC TEXT FILES` remained unchanged.
- Any unresolved safety, protocol, factual-quality, or archival-classification concern.

Do not describe the Autorunner as active, production-ready, or approved for live generation unless the governing documents have been formally revised after explicit reopening.
