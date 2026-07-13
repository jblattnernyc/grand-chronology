# Grand Chronology gpt-oss:20b Ollama Autorunner User Guide

## 1. Purpose

This user guide explains how to understand, preserve, audit, and, if explicitly
approved in the future, restore the Grand Chronology `gpt-oss:20b` Ollama
Autorunner.

The implementation is currently inactive. Development ceased on July 4, 2026
after controlled local `gpt-oss:20b` pilots on the tested 16 GB Mac
safety-aborted after Prompt 1 on both July 3 and July 4, 2026 and produced
serious historical-content concerns. This guide therefore describes two
separate modes:

1. Preserved-inactive use: reading, auditing, documenting, and maintaining the
   historical implementation without live generation.
2. Reopened-development use: the controlled process that would be required
   before future local Ollama generation could resume.

This guide does not authorize live local-model generation.

## 2. Authority And Scope

Use this guide together with:

1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
3. This implementation's `AGENTS.md`
4. This implementation's `README.md`
5. This implementation's `SKILL.md`
6. `docs/HOST_RESOURCE_SAFETY.md`
7. `docs/PILOT_RESTART_PLAN.md`

If this guide conflicts with the canonical Grand Chronology methodology,
`GC_GUIDELINES.md` takes precedence.

## 3. Current Status

Current classification:

```text
Implementation: Grand Chronology gpt-oss:20b Ollama Autorunner
Former active location: GC APPS/GC AUTORUNNER
Preserved location: GC APPS/GC RUNNER/docs/GC AUTORUNNER/GC AUTORUNNER IMPLEMENTATIONS/GC GPT-OSS-20B OLLAMA AUTORUNNER
Runtime: Ollama
Model: gpt-oss:20b
Development status: ceased July 4, 2026
Live generation status: not approved
Restoration status: possible only after explicit owner approval
```

The implementation is preserved as a self-contained historical application.
Its internal layout intentionally remains close to the former active layout so
that it could be restored by moving the folder back under `GC APPS` if the
owner formally reopens development.

## 4. What This Implementation Was Designed To Do

The Autorunner was designed to automate staged local-model Grand Chronology
draft generation through Ollama.

Its intended workflow was:

```text
select topic
generate canonical Grand Chronology prompts
submit prompts to local gpt-oss:20b through Ollama
capture assistant responses
preserve available Ollama thinking blocks
write staged Markdown draft
build and submit Prompt #35 for complete runs
finalize incomplete drafts when appropriate
prepare archive candidates outside GC TEXT FILES
support manual review and archival placement
```

It did not implement spreadsheet updates or SQLite index updates. Those actions
remained manual archival steps.

## 5. What Users May Do Now

Permitted preserved-inactive actions:

1. Read the source code and documentation.
2. Review historical run records, telemetry, and safety reports.
3. Audit staged drafts and export reports.
4. Run documentation searches.
5. Run non-generative source checks if the implementation is restored to a
   working source location.
6. Update documentation to clarify preservation, status, or historical context.

Not permitted without explicit reopening approval:

1. Reinstalling Ollama or `gpt-oss:20b` as an implicit project reactivation.
2. Running `draft-34`, `resume-34`, `prompt-35`, or any command that submits a
   model call.
3. Running new live local-model pilots.
4. Writing generated drafts directly into `GC TEXT FILES`.
5. Presenting any incomplete pilot output as an official Grand Chronology
   session.

## 6. Folder Orientation

Important files and folders:

| Path | Purpose |
|---|---|
| `AGENTS.md` | Local agent and contributor rules. |
| `README.md` | Preserved implementation overview and status. |
| `SKILL.md` | Codex workflow for preservation-safe maintenance, auditing, testing, and explicitly authorized reopening. |
| `PLANS.md` | Historical planning status and design decisions. |
| `CHANGELOG.md` | Implementation history and cessation record. |
| `gc_ollama_autorunner.py` | CLI entry point. |
| `gc_ollama_autorunner_core.py` | Core implementation logic. |
| `test_gc_ollama_autorunner.py` | Unit tests. |
| `docs/HOST_RESOURCE_SAFETY.md` | Host-safety policy and pilot observations. |
| `docs/PILOT_RESTART_PLAN.md` | Final pilot-restart record. |
| `docs/THOUGHT_CAPTURE_AND_REASONING_EFFORT.md` | Thought-capture and reasoning-effort policy. |
| `outputs/runs/` | Preserved run-local draft, state, telemetry, and sidecar records. |
| `outputs/archive_candidates/` | Preserved archive-candidate staging outputs. |

The `outputs/` tree is operational evidence. Do not delete it merely because
the implementation is inactive.

## 7. Archive Boundary

The Autorunner must not modify archived transcripts under:

```text
GC TEXT FILES
```

During active development, the Autorunner staged generated drafts inside its
own `outputs/` tree and prepared archive candidates outside `GC TEXT FILES`.
Final placement into `GC TEXT FILES` was a manual archival decision.

Current preserved-inactive rule:

Do not run the Autorunner to generate new outputs. If reviewing old outputs,
treat them as historical operational records.

## 8. Historical Pilot Record

The final local `gpt-oss:20b` pilot sequence ended with two failed
host-stability results on the tested 16 GB Mac:

1. July 3, 2026: `compact + low` safety-aborted after Prompt 1.
2. July 4, 2026: `compact + low` safety-aborted after Prompt 1 during the
   post-incident telemetry retest.

The July 4 telemetry retest recorded:

```text
free memory: 9.0%
llama-server RSS: approximately 11.2 GiB
swapout growth since previous sample: approximately 4.4 GiB
status: safety-aborted
model unload: succeeded via ollama stop (PATH)
```

The July 4 draft was preserved through the non-generative safety-fallback path,
exported as an incomplete-draft archive candidate, manually placed in
`GC DRAFTS`, and indexed separately by the user.

These results mean the preserved implementation has no approved live-generation
path under its last tested runtime strategy.

## 9. Reading A Run Directory

A run directory may contain:

```text
draft.md
metadata.json
state.json
prompt_35_candidate.md
failure.json
safety_abort.json
host_safety_samples.json
draft_finalized_for_gc_drafts.md
draft_finalization.json
failure_history/
export_reports/
```

Interpretation guide:

1. `state.json` records operational status and exchange state.
2. `metadata.json` records run configuration and failure details.
3. `draft.md` is the staged draft as captured during generation.
4. `safety_abort.json` records why host-safety controls stopped a run.
5. `host_safety_samples.json` records host telemetry and unload events.
6. `draft_finalization.json` records incomplete-draft preservation details.
7. `draft_finalized_for_gc_drafts.md` is the finalized incomplete draft used
   for later review.
8. `export_reports/` records archive-candidate preparation.

Do not copy sidecars into official transcript folders. They are operational
evidence, not final transcript records.

## 10. State Status Guide

Common state values:

| Status | Meaning | Normal action |
|---|---|---|
| `completed` | Prompt sequence completed for that phase. | Review staged output; do not archive automatically. |
| `paused` | Controlled stop point reached. | Eligible for incomplete-draft finalization if safety checks pass. |
| `safety-aborted` | Host-safety thresholds were exceeded. | Do not submit another model call; preserve through non-generative fallback if needed. |
| `failed` | Runtime or application failure occurred. | Inspect failure metadata before any recovery decision. |
| `running` | State was active when last written. | Treat as interrupted or stale until inspected. |

Historical note:

Safety-aborted states must not receive automatic follow-up model calls. This
rule was central to the post-incident safety design.

## 11. Non-Generative Review Workflow

Use this workflow while the implementation remains inactive:

1. Read `README.md`, `AGENTS.md`, `SKILL.md`, and this guide.
2. Review `docs/HOST_RESOURCE_SAFETY.md` and `docs/PILOT_RESTART_PLAN.md`.
3. Inspect relevant run-local sidecars.
4. Confirm that any draft under `GC TEXT FILES` has already been manually
   classified and indexed.
5. Do not run Ollama commands.
6. Do not run live Autorunner generation commands.
7. Document any findings through preservation-safe documentation updates.

If source checks are needed after restoration to a working source location, use
non-generative checks first:

```bash
python3 -m py_compile "gc_ollama_autorunner.py"
python3 -m unittest discover .
```

These commands should not submit prompts to a model.

## 12. Reopening Development

Reopening development requires an explicit owner decision. It should not happen
implicitly because a preserved folder exists or because Ollama is installed.

A reopening note should record:

1. Reopening date.
2. Owner approval.
3. Host hardware and memory.
4. Runtime installation plan.
5. Whether `gpt-oss:20b` remains the sole model.
6. Revised context strategy.
7. Host-safety monitoring policy.
8. Model unload policy.
9. Archive-boundary policy.
10. First non-generative validation steps.
11. First approved live pilot scope, if any.

Recommended restoration sequence:

1. Move this folder back under:

   ```text
   GC APPS/GC AUTORUNNER
   ```

2. Update `AGENTS.md`, `README.md`, `PLANS.md`, `CHANGELOG.md`,
   `docs/HOST_RESOURCE_SAFETY.md`, and `docs/PILOT_RESTART_PLAN.md` to state
   that development has reopened.
3. Reinstall runtime dependencies only after governance is updated.
4. Run non-generative tests.
5. Run a runtime probe only after Ollama and the model are intentionally
   reinstalled.
6. Run a live pilot only if explicitly approved.

## 13. Runtime Reinstallation If Reopened

Ollama and `gpt-oss:20b` were removed from the tested host after development
ceased. If development is formally reopened, install runtime components only
after documentation and safety governance are updated.

Example installation sequence:

```bash
brew install ollama
brew services start ollama
ollama pull gpt-oss:20b
ollama list
```

Then run a probe before any generation:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" probe
```

Do not treat successful installation or probing as approval for live transcript
generation.

## 14. Live Pilot Requirements If Reopened

Before any future live pilot:

1. Confirm the implementation has been restored under `GC APPS`.
2. Confirm governance has been updated from inactive to reopened.
3. Confirm host hardware is suitable.
4. Run lightweight host checks:

   ```bash
   memory_pressure
   vm_stat
   pmset -g therm
   ps -axo pid,rss,comm | grep -E 'ollama|llama' | grep -v grep
   ```

5. Use host-safety monitoring.
6. Use model unload.
7. Use a very short stop limit.
8. Do not export or write to `GC TEXT FILES` during the live test.
9. Preserve and review all run-local sidecars.

On a 16 GB Mac, the previous full-context `gpt-oss:20b` strategy should be
treated as failed unless the owner explicitly approves a new risk posture and a
changed runtime strategy.

## 15. Historical-Content Review

Mechanical completion is not enough for pilot success. Any generated response
must be reviewed for:

1. Incorrect dates.
2. Incorrect participants or locations.
3. Confused sequence of events.
4. Unsupported causal claims.
5. Weak historiographic framing.
6. Prompt #35 or final metadata claims that exceed what the run actually did.

The Lexington and Concord pilot outputs contained serious historical-content
concerns. Future pilot expansion should remain blocked unless historical
reliability is addressed.

## 16. Export And Archival Review

If a future reopened run generates a draft:

1. Keep the run-local files under the Autorunner output area.
2. Review the staged transcript and sidecars.
3. Use `export` only for complete staged transcripts.
4. Use `export-draft` only for finalized incomplete drafts.
5. Prepare archive candidates only outside `GC TEXT FILES`.
6. Place files in `GC TEXT FILES` only through manual archival review.
7. Update the relevant `.xlsx` spreadsheet manually.
8. Rebuild or update the SQLite index only through the documented index
   workflow.

The Autorunner does not decide final archive category, does not update
spreadsheets, and does not update the SQLite index.

## 17. Troubleshooting

If the implementation is inactive:

1. Do not troubleshoot by reinstalling Ollama.
2. Do not run live generation to test whether the problem still exists.
3. Use documentation review, sidecar inspection, and non-generative tests.

If the project is reopened and the runtime is unavailable:

1. Confirm Ollama is installed.
2. Confirm the service is running.
3. Confirm `gpt-oss:20b` appears in `ollama list`.
4. Run the Autorunner `probe` command.
5. Do not proceed to generation until the probe and host checks are acceptable.

If host-safety controls abort:

1. Do not submit another model call.
2. Confirm model unload.
3. Preserve `safety_abort.json`.
4. Preserve `host_safety_samples.json`.
5. Use non-generative finalization only if preservation is appropriate.
6. Record the result as a failed host-stability gate.

## 18. Prohibited Actions

Do not:

1. Run live local `gpt-oss:20b` generation from the preserved inactive folder.
2. Reactivate the implementation without explicit owner approval.
3. Write generated files directly into `GC TEXT FILES`.
4. Modify archived transcripts under `GC TEXT FILES`.
5. Delete historical run evidence because a pilot failed.
6. Hide or rewrite safety-abort evidence.
7. Present incomplete pilot drafts as official Grand Chronology sessions.
8. Add hosted OpenAI API fallback, browser automation, cookies, credentials, or
   browser-session dependencies to this local Ollama implementation.

## 19. Completion Checklist

For preservation-safe work on this implementation, confirm:

1. The task stayed within the preserved-inactive boundary.
2. No live model call was submitted.
3. No files under `GC TEXT FILES` were modified.
4. Any documentation changes state the current inactive status accurately.
5. Any run-local evidence reviewed remains preserved.
6. Any checks performed are non-generative unless reopening was explicitly
   approved.
7. The final report states what changed and what was verified.
