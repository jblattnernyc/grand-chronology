# Grand Chronology Ollama Autorunner Pilot Restart Plan

This document defines the post-incident restart plan for controlled
`gpt-oss:20b` Ollama Autorunner pilots after the first live pilot caused a
macOS host-stability incident on a 16 GB Apple Silicon Mac.

Development of the Grand Chronology `gpt-oss:20b` Ollama Autorunner ceased on
July 4, 2026. This document is preserved as the final pilot-restart record and
does not authorize another live pilot.

## Status

The former nine-run American Revolutionary War pilot matrix is paused. It used
the retired profile names `safe`, `balanced`, and `high`. Those names are
historical labels only and must not be used for new pilot commands.

All live pilot expansion is now closed under the ceased-development decision.
The July 3 and July 4, 2026 `compact + low` safety-abort results are the final
recorded live restart outcomes for this implementation unless the owner
explicitly reopens the project.

The active profile standard is:

| Profile | `num_ctx` | `num_predict` | 16 GB Live Status |
|---|---:|---:|---|
| `compact` | 4096 | 512 | Tested with `low` reasoning on July 3 and July 4, 2026; both runs safety-aborted after Prompt 1 on the 16 GB Mac. |
| `light` | 8192 | 1024 | Blocked for live use on the 16 GB Mac until `compact` stability is demonstrated or runtime strategy changes. |
| `standard` | 16384 | 2048 | Not live-approved on a 16 GB Mac by default. |
| `expanded` | 32768 | 3072 | Not live-approved on a 16 GB Mac by default. |
| `stress` | 65536 | 4096 | Stress-test setting only; not live-approved on a 16 GB Mac. |

The supported reasoning-effort values remain `low`, `medium`, and `high`.

## Objectives

The restart plan has two separate objectives:

1. Host-resource safety: determine whether the Autorunner can submit short
   local `gpt-oss:20b` runs without freezing or destabilizing the Mac.
2. Historical-content reliability: determine whether local-model output is
   accurate enough to justify any continued draft-generation workflow.

A pilot is not successful merely because it mechanically completes. It must
also remain host-stable and pass historical review.

## Topic Strategy

Use repeated control topics for settings calibration. Use rotating topics only
after settings are stable enough for production-style coverage.

| Topic | Role |
|---|---|
| `the Big Bang` | Structural smoke-test topic already familiar to the project. |
| `the United States` | Style and Grand Chronology voice-check topic. |
| `the Battles of Lexington and Concord` | Primary post-incident control topic because Pilot 1 used it. |
| `the Battle of Trenton` | Secondary historical-control topic. |
| `the Battles of Saratoga` | Complex historical-control topic after stability is demonstrated. |

The primary live-control topic should be:

```text
the Battles of Lexington and Concord
```

This preserves comparability with Pilot 1. The broader Revolutionary War topic
list should be reserved for later production-style coverage, not initial
settings calibration.

## Full Settings Matrix

The full settings matrix contains 15 profile and reasoning-effort combinations:

| Profile | Low | Medium | High |
|---|---|---|---|
| `compact` | `compact + low` | `compact + medium` | `compact + high` |
| `light` | `light + low` | `light + medium` | `light + high` |
| `standard` | `standard + low` | `standard + medium` | `standard + high` |
| `expanded` | `expanded + low` | `expanded + medium` | `expanded + high` |
| `stress` | `stress + low` | `stress + medium` | `stress + high` |

All 15 combinations should be accounted for in mocked tests and documentation.
They should not all be live-run on the 16 GB Mac.

## Live Eligibility On The 16 GB Mac

| Combination Group | 16 GB Status |
|---|---|
| `compact + low` | Tested July 3 and retested July 4, 2026; both runs safety-aborted after Prompt 1 and failed the host-safety gate on this 16 GB Mac. |
| `compact + medium` | Blocked until `compact + low` can pass or the local runtime strategy changes. |
| `compact + high` | Blocked until lower `compact` efforts can pass. |
| `light + low` | Blocked until `compact` stability is demonstrated or a larger-host/runtime strategy is approved. |
| `light + medium` | Blocked; not an initial restart candidate. |
| `light + high` | Blocked; not an initial restart candidate. |
| Any `standard` combination | Not live-approved on 16 GB by default. |
| Any `expanded` combination | Not live-approved on 16 GB by default. |
| Any `stress` combination | Not live-approved on 16 GB by default. |

The high-risk profiles remain represented in the test matrix, but they should
be treated as mock-only or larger-host candidates unless the user explicitly
approves a higher-risk live test.

## Recommended Restart Stages

### Stage 0: Non-Generative Verification

Run only mocked tests and static documentation review. This stage must not
submit prompts to Ollama.

Required checks:

1. All 15 profile/reasoning combinations resolve correctly.
2. Host-risk classifications behave as expected.
3. Legacy profile names are rejected for new runs.
4. Safety-abort reports remain run-local.
5. Run-local `host_safety_samples.json` telemetry and `model_unload` state
   fields are written by mocked generation/finalization paths.
6. No files under `GC TEXT FILES` are modified.

### Stage 1: Structural Smoke Topic

Use `the Big Bang` only for non-live or explicitly approved very short
structural checks. Its purpose is protocol and transcript-shape review, not
American Revolutionary War content validation.

### Stage 2: Primary Historical Control

Use `the Battles of Lexington and Concord` as the repeated control topic.

The first approved live restart used:

| Setting | Value |
|---|---|
| Profile | `compact` |
| Reasoning effort | `low` |
| Intended prompt count | 1-3 prompts |
| Actual completed prompts | 1 |
| Host-safety monitor | Enabled |
| Model unload | Enabled |
| Cooldown | Enabled |
| Finalization | Non-generative preservation path because host-safety controls aborted the run. |

Result:

```text
Run date: July 3, 2026
Run directory: GC APPS/GC AUTORUNNER/outputs/runs/20260703T215043Z_the_Battles_of_Lexington_and_Concord_PHASE3_PROMPTS_1_34_DRAFT
Final status: safety-aborted after Prompt 1
Safety report: safety_abort.json exists
Abort reasons: free memory below threshold, llama-server resident memory above threshold, and swapout growth above threshold
Observed safety snapshot: 11.0% free memory, approximately 11.5 GiB llama-server RSS, and approximately 4.0 GiB swapout growth since the previous sample
Archive result: run-local draft only; no direct GC TEXT FILES write by the Autorunner
Draft export: a manually placeable incomplete-draft archive candidate was later prepared under outputs/archive_candidates
```

A second approved same-host telemetry retest was run after the telemetry and
automatic-finalization updates:

| Setting | Value |
|---|---|
| Profile | `compact` |
| Reasoning effort | `low` |
| Intended prompt count | 1-3 prompts |
| Actual completed prompts | 1 |
| Host-safety monitor | Enabled |
| Model unload | Enabled |
| Cooldown | Enabled |
| Finalization | Non-generative preservation path because host-safety controls aborted the run. |

Result:

```text
Run date: July 4, 2026
Run directory: GC APPS/GC AUTORUNNER/outputs/runs/20260704T200539Z_the_Battles_of_Lexington_and_Concord_PHASE3_PROMPTS_1_34_DRAFT
Final status: safety-aborted after Prompt 1
Safety report: safety_abort.json exists
Telemetry report: host_safety_samples.json exists
Model unload: succeeded via ollama stop (PATH)
Abort reasons: free memory below threshold, llama-server resident memory above threshold, and swapout growth above threshold
Observed safety snapshot: 9.0% free memory, approximately 11.2 GiB llama-server RSS, and approximately 4.4 GiB swapout growth since the previous sample
Archive result: run-local draft only during generation; no direct GC TEXT FILES write by the Autorunner
Draft export: a manually placeable incomplete-draft archive candidate was prepared under outputs/archive_candidates
Manual handoff: the user later moved the candidate into GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS and updated the SQLite index and draft spreadsheet
```

The current CLI automatically submits a final model summary for deliberate
`--stop-after-prompt` pilots unless the state is safety-aborted. That behavior
is the preferred normal path for controlled pilots because it preserves a
model-authored final assistant response. Non-generative finalization should be
reserved for safety-aborted states, failed finalization attempts, or explicitly
approved maintenance preservation.

The July 3 and July 4, 2026 results mean Stage 2 did not pass the
host-stability gate on this 16 GB Mac. Do not expand to additional `compact`
reasoning efforts, `light`, or broader production-style topic coverage on this
host unless the local runtime strategy changes, a larger host is used, or the
user explicitly approves a new risk posture after reviewing these results.

For any explicitly user-approved same-host retest after the telemetry update,
keep the retest narrow: use the same control topic, `compact` profile, `low`
reasoning effort, a short `--stop-after-prompt` limit, cooldown, host-safety
monitoring, and model unload. Do not add `--no-auto-finalize`; automatic
model-generated finalization remains the intended path if the run reaches the
controlled stop point. If host-safety controls abort the run before
finalization, preserve the draft through the non-generative safety fallback.
The post-run report should verify `host_safety_samples.json`, `model_unload`
fields in state, `safety_abort.json` presence or absence, and that no files
under `GC TEXT FILES` were modified.

### Stage 3: Compact Profile Expansion

Only after Stage 2 passes host-stability and historical-review gates, consider
additional `compact` combinations:

1. `compact + medium`
2. `compact + high`

Each should remain short and controlled before any longer run is considered.
As of July 4, 2026, this stage is blocked on the 16 GB Mac because Stage 2
failed the host-safety gate twice under `compact + low`.

### Stage 4: Light Profile Check

Only after selected `compact` runs pass, consider `light + low` with the same
short prompt limit and host-safety controls.
As of July 4, 2026, this stage is blocked on the 16 GB Mac.

### Stage 5: Production-Style Topic Coverage

After settings are proven stable and historically reliable, the broader topic
list may be used for production-style pilot coverage:

1. `the Battles of Lexington and Concord`
2. `the Battle of Bunker Hill`
3. `the Battle of Long Island`
4. `the Battle of Trenton`
5. `the Battle of Princeton`
6. `the Battle of Brandywine`
7. `the Battles of Saratoga`
8. `the Battle of Monmouth`
9. `the Siege of Charleston`
10. `the Battle of Camden`
11. `the Battle of Kings Mountain`
12. `the Battle of Cowpens`
13. `the Battle of Guilford Court House`
14. `the Battle of the Chesapeake`
15. `the Siege of Yorktown`

Do not use these 15 topics as the first settings-comparison matrix. Different
topics introduce content-difficulty differences that make profile and
reasoning-effort comparisons less clear.

## Historical Review Gate

Before expanding beyond the first control topic, review outputs for:

1. Incorrect dates, participants, locations, or sequence of events.
2. Overconfident but unsupported claims.
3. Confusion between related battles, campaigns, or commanders.
4. Weak historiographic framing.
5. Prompt #35 or final metadata claims that exceed what the run actually did.

Any serious historical inaccuracy should pause expansion, even if the host
remains stable.

The July 3, 2026 `compact + low` restart pilot produced serious historical
content concerns in its single captured response, including inaccurate or
questionable casualty framing, British unit identification, First Continental
Congress dating, and an irrelevant John Paul Jones claim. These concerns
independently support pausing pilot expansion.

The July 4, 2026 `compact + low` telemetry retest also produced serious
historical-content concerns in its single captured response, including
inaccurate framing of the trigger, Lexington force and casualty details,
confusion around the Concord and North Bridge action, and inaccurate subsequent
events. These concerns reinforce the conclusion that pilot expansion should
remain paused even apart from host-resource risk.

## Finalization Policy

Controlled pilots should normally use model-generated finalization. The final
assistant response should come from local `gpt-oss:20b` so the staged draft
remains a model conversation from beginning to end.

Non-generative finalization is a fallback, not the preferred pilot design. It
is appropriate when host-safety controls have already aborted the run, when a
final model-summary attempt fails, or when the user explicitly chooses
maintenance preservation over another local model call.

For pilot runs, apply the following state-gated rule:

| Source state | Pilot action |
|---|---|
| `completed` Phase 3 | Automatically submit Prompt #35. |
| `paused` by the planned `--stop-after-prompt` limit | Automatically perform model-generated incomplete-draft finalization if safety checks pass. |
| `safety-aborted` | Do not submit another automatic model call; preserve through the non-generative path. |
| `failed` or `running` | Stop for inspection before any finalization. |

## Archive Boundary

Pilot outputs remain staged operational records until manually reviewed. This
plan does not authorize direct writes to `GC TEXT FILES`, spreadsheet updates,
SQLite index updates, archive exports, or Verifier runs.
