# Grand Chronology Ollama Autorunner Host-Resource Safety

This document describes the active post-Pilot 1 host-resource safety standard
for the Grand Chronology `gpt-oss:20b` Ollama Autorunner.

Development of the Grand Chronology `gpt-oss:20b` Ollama Autorunner ceased on
July 4, 2026. This document is preserved as the final host-resource safety
record for the inactive implementation and does not authorize further live
local-model pilots.

## Purpose

The first controlled live pilot mechanically completed its intended prompt
window but caused a macOS host-stability incident on a 16 GB Apple Silicon Mac
immediately after incomplete-draft finalization. The active safety design now
treats that host class as the conservative default target.

This document does not authorize another live pilot. It records the final
runtime policy and safety observations from the ceased experimental
implementation.

## Active Resource Profiles

| Profile | `num_ctx` | `num_predict` | Intended Use |
|---|---:|---:|---|
| `compact` | 4096 | 512 | Default 16 GB profile; July 3 and July 4, 2026 live restart tests safety-aborted after Prompt 1 on the 16 GB Mac. |
| `light` | 8192 | 1024 | Limited expansion only after `compact` stability is demonstrated or runtime strategy changes. |
| `standard` | 16384 | 2048 | Former Pilot 1 setting; requires explicit host-risk override on 16 GB hosts. |
| `expanded` | 32768 | 3072 | High-risk local test setting; requires explicit host-risk override. |
| `stress` | 65536 | 4096 | Stress-test setting only; requires explicit host-risk override. |

The retired names `safe`, `balanced`, and `high` are historical labels only.
They may appear in older run records, but they are not active CLI choices for
new runs.

## Default Policy

1. New runs default to `compact`.
2. `standard`, `expanded`, and `stress` require `--allow-host-risk` on a
   16 GB-class host.
3. Host-safety monitoring is enabled by default for generation commands.
4. Model unload is requested by default after generation paths.
5. A state file that records a retired profile name must be resumed with an
   explicit new `--profile` value before another model call is submitted.

## Live Eligibility On A 16 GB Mac

The live pilot restart policy is intentionally narrower than the full settings
matrix:

1. `compact + low` was tested on July 3 and retested on July 4, 2026; both
   runs safety-aborted after Prompt 1 on the 16 GB Mac.
2. Further `compact` combinations are blocked on that host until the runtime
   strategy changes or the user explicitly approves a new risk posture.
3. `light` is conditional only after `compact` stability is demonstrated or a
   larger-host/runtime strategy is approved.
4. `standard`, `expanded`, and `stress` are accounted for in tests and
   documentation but are not live-approved on a 16 GB Mac by default.
5. All high-risk live tests require a separate explicit approval decision.

The detailed restart plan is maintained in `docs/PILOT_RESTART_PLAN.md`.

## July 3, 2026 Restart Pilot Observation

The first controlled post-incident restart pilot used the primary control topic
`the Battles of Lexington and Concord` with `compact` profile, `low` reasoning
effort, host-safety monitoring enabled, model unload enabled, and an intended
stop after Prompt 3. Preflight checks were acceptable: `memory_pressure`
reported 80% free memory, swapouts were 0, thermal status reported no warnings,
and only the lightweight Ollama service process was visible.

After Prompt 1 was captured, the host-safety monitor aborted the run before
Prompt 2. The safety report recorded:

```text
free memory: 11.0%
llama-server RSS: approximately 11.5 GiB
swapout growth since previous sample: approximately 4.0 GiB
status: safety-aborted
```

The abort was therefore a successful safety-control intervention, not a passed
host-stability result. On this 16 GB Mac, even the smallest approved live
profile and lowest reasoning effort exceeded the active safety envelope during
the first response. This result blocks expansion to `compact + medium`,
`compact + high`, `light`, or broader production-style local pilots unless the
runtime strategy changes, a larger host is used, or the user explicitly
approves a new risk posture after review.

## July 4, 2026 Telemetry Retest Observation

A controlled same-host telemetry retest was run on July 4, 2026 after the
post-incident telemetry and automatic-finalization updates. It used the same
primary control topic, `the Battles of Lexington and Concord`, with `compact`
profile, `low` reasoning effort, host-safety monitoring enabled, model unload
enabled, a 30-second cooldown setting, and an intended stop after Prompt 3.
Preflight checks were acceptable: `memory_pressure` reported 80% free memory,
swapouts were 0, thermal status reported no warnings, and only the lightweight
Ollama service process was visible.

After Prompt 1 was captured, the host-safety monitor again aborted the run
before Prompt 2. The safety report recorded:

```text
free memory: 9.0%
llama-server RSS: approximately 11.2 GiB
swapout growth since previous sample: approximately 4.4 GiB
status: safety-aborted
```

The telemetry retest confirmed that the host-safety controls preserved
responsiveness and captured run-local evidence, but it did not pass the
host-stability gate. The Autorunner requested model unload automatically, and
`state.json` recorded that unload succeeded via `ollama stop (PATH)`. Later
host checks showed memory recovery and no resident `llama-server` process, but
the run had already created substantial swapout activity.

Because the state was `safety-aborted`, no automatic follow-up model call was
made. The draft was preserved through the non-generative safety fallback and
later exported as an incomplete-draft archive candidate for manual `GC DRAFTS`
review. The user subsequently moved the candidate into
`GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS` and updated
the SQLite index and draft spreadsheet. This archival handoff does not change
the host-safety conclusion: on this 16 GB Mac, `compact + low` remains outside
the acceptable live envelope under the current runtime strategy.

## Host-Safety Signals

The current monitor samples lightweight macOS host signals before local model
submission and between prompt calls:

1. `memory_pressure` output when available.
2. `vm_stat` page counters when available.
3. Resident memory for local `ollama` or `llama-server` processes when visible
   through `ps`.

The monitor warns or aborts using conservative thresholds for:

1. Low free-memory percentage.
2. Excessive local model-process resident memory.
3. Compressor growth between samples.
4. Swapout growth between samples.
5. Explicit high-risk profile use on a 16 GB-class host without override.

When an abort threshold is crossed, the Autorunner writes run-local safety
evidence to `safety_abort.json`, marks state `safety-aborted`, and stops before
submitting the next local model call.

## Run-Local Audit Records

Generation and model-finalization paths now preserve lightweight host telemetry
inside the run directory at:

```text
host_safety_samples.json
```

This file is a run-local operational sidecar. It records sampled stages such as
preflight checks, before-prompt checks, after-prompt checks, finalization
checks, and before/after unload checks when host-safety monitoring is enabled.
It also records model-unload events, including whether unload was requested,
whether it succeeded, the method used, and the completed prompt count at the
time of unload.

The current `metadata.json`, `state.json`, and `draft_finalization.json` files
record `host_safety_samples_path` and `model_unload` fields when those audit
records are available. These fields are operational evidence only. They do not
make a staged draft official and do not authorize copying sidecars into
`GC TEXT FILES`.

## Finalization Policy

Controlled pilots should normally use model-generated finalization. The final
assistant response should be produced by local `gpt-oss:20b` so the staged
draft remains a model-authored conversation.

Non-generative finalization is a fallback for safety-aborted states, failed
finalization attempts, or explicitly approved maintenance preservation. It is
not the preferred design for ordinary controlled pilots.

The automatic policy is state-gated:

| Source state | Automatic finalization behavior |
|---|---|
| Phase 3 `completed` | Submit Prompt #35 if runtime and host-safety checks pass. |
| Phase 3 `paused` | Submit the incomplete-draft final summary if runtime and host-safety checks pass. |
| Phase 3 `safety-aborted` | Do not submit another automatic model call; preserve only through non-generative fallback. |
| Phase 3 `failed` or `running` | Do not finalize automatically; inspect, recover, or resume first. |
| Files under `GC TEXT FILES` | Never modify or finalize automatically. |

## Model Unload

After generation paths, the Autorunner requests best-effort unload through:

```bash
ollama stop gpt-oss:20b
```

If `ollama` is not available on `PATH`, the Autorunner also checks common local
macOS/Homebrew install locations, including:

```text
/opt/homebrew/opt/ollama/bin/ollama
/opt/homebrew/bin/ollama
/usr/local/bin/ollama
```

This is intentionally best effort. Failure to unload is reported as operational
metadata but does not modify archived Grand Chronology records.

During the July 3, 2026 restart pilot, the large `llama-server` process remained
resident after the safety abort until a manual unload was issued through:

```bash
/opt/homebrew/opt/ollama/bin/ollama stop gpt-oss:20b
```

That unload restored memory pressure to an acceptable state. The fallback path
support was added so future unload attempts can use the same installed binary
even when `ollama` is not on the shell `PATH`.

During the July 4, 2026 telemetry retest, the Autorunner recorded a successful
automatic unload via `ollama stop (PATH)` in `state.json`; subsequent process
inspection showed no resident `llama-server` process.

## Archive Boundary

Host-safety files are run-local operational records. They do not belong in
official transcript folders. The Autorunner must not write, modify, move,
rename, overwrite, or delete archived transcript files under `GC TEXT FILES`.

## Testing Policy

Post-pilot safety changes should be tested with mocked host-resource snapshots,
mocked Ollama responses, parser tests, and run-local temporary directories.
Tests must not submit live prompts to Ollama, run the Grand Chronology Verifier,
perform archive exports, write to `GC TEXT FILES`, or use browser automation.
