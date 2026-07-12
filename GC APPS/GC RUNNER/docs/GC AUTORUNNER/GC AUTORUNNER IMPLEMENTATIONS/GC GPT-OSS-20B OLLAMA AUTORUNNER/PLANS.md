# Grand Chronology Ollama Autorunner Plans

## Planning Status

Development of the Grand Chronology Ollama Autorunner ceased on July 4, 2026.
The implementation completed an initial Phase 1 through Phase 10 experimental
path, including local Ollama probing, canonical prompt generation, staged draft
creation, Prompt #35 submission support, archive-candidate export, host-safety
monitoring, model unload, reasoning-effort handling, thought preservation,
incomplete-draft finalization, and pilot restart documentation. The program is
now preserved as an inactive experimental implementation, not as an active
development track or approved live-pilot workflow.

The cessation decision followed repeated `compact + low` local `gpt-oss:20b`
safety aborts after Prompt 1 on the tested 16 GB Mac on July 3 and July 4,
2026, combined with serious historical-content concerns in the captured
responses. No further live Ollama generation, pilot expansion, or production
session generation should be performed from this application unless the owner
explicitly reopens the project under a revised runtime strategy, hardware
target, or risk posture.

The archived ChatGPT desktop automation implementation is preserved at:

```text
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC CHATGPT DESKTOP AUTORUNNER
```

Other predecessor implementations are preserved under:

```text
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS
```

Those historical implementations are retained for reference only. They are not
the active `gpt-oss:20b` Ollama Autorunner and should not be silently
reactivated.

## Strategic Direction

The active strategic direction for this program is preservation, not continued
development. Existing source files, tests, documentation, staged outputs, and
archived draft records should be retained for traceability. Future work should
be limited to preservation-safe documentation, read-only analysis, or explicitly
authorized reclassification unless the owner deliberately reopens the project.

If local-model Autorunner work is revisited later, it should begin as a new
planning decision rather than an implicit continuation of this implementation.
Any revived effort should first address host-resource safety, context strategy,
hardware suitability, and historical-content reliability before live transcript
generation resumes.

## Core Principles

1. Preserve the fixed 35-prompt Grand Chronology protocol.
2. Use local Ollama inference explicitly and transparently.
3. Support only `gpt-oss:20b`.
4. Do not depend on ChatGPT web sessions, ChatGPT.app, browser state, or
   clipboard automation.
5. Stage generated files outside `GC TEXT FILES`.
6. Require human review before official archival placement.
7. Preserve all existing archived transcripts unchanged.
8. Treat local-model output as draft analytical content until reviewed.

## Development Phases

### Phase 0: Governance Baseline

Status: completed.

Goals:

1. Establish `AGENTS.md`, `README.md`, `PLANS.md`, and `CHANGELOG.md`.
2. Define the local Ollama application boundary.
3. Preserve predecessor implementations under the dedicated historical
   implementation folder in `docs`.
4. Record that no new implementation code exists yet.

Exit criteria:

1. Governing documents exist at the active Autorunner root.
2. The archived predecessor implementations remain preserved under
   `docs/GC HISTORICAL IMPLEMENTATIONS`.
3. No application code has been introduced prematurely.

### Phase 1: Minimal Local Runtime Probe

Status: implemented for local Ollama native API probing.

Goals:

1. Detect whether Ollama is available.
2. Detect whether `gpt-oss:20b` is installed.
3. Report local runtime status without generating a transcript.
4. Avoid network fallback and hosted API fallback.

Expected behavior:

```text
ollama service available: yes/no
model available: yes/no
supported model: gpt-oss:20b
runtime endpoint: explicit local endpoint
```

### Phase 2: Canonical Prompt Core

Status: implemented for deterministic prompt generation, topic substitution,
validation, and prompt fingerprints.

Goals:

1. Generate prompts 1-34 exactly from the canonical sequence.
2. Substitute the selected topic for standalone lowercase `x`.
3. Validate that prompt stems remain unchanged.
4. Provide deterministic prompt fingerprints for auditability.

This phase should not call Ollama yet unless Phase 1 is already stable.

### Phase 3: Draft Transcript Generation For Prompts 1-34

Status: implemented for non-streaming native `/api/chat` calls, full-conversation
context, structured run directories, staged Markdown drafts, JSON metadata and
state sidecars, per-prompt progress reporting, partial draft preservation,
empty-response retry, explicit Ollama context/output options, and structured
resume from `state.json`. New runs also set Ollama's native top-level `think`
value to the configured gpt-oss reasoning effort and preserve available
`message.thinking` content as `## Thoughts` transcript blocks.

Goals:

1. Send prompts 1-34 to `gpt-oss:20b` through local Ollama.
2. Preserve conversation context by default.
3. Capture final assistant responses.
4. Write staged Markdown with `## USER` and `## ASSISTANT` blocks.
5. Include run metadata outside the official transcript body when appropriate.

Open implementation decisions:

1. Streaming remains deferred; the current implementation uses non-streaming
   final responses.
2. Empty-response retry is implemented; broader retry policy for transport
   failures remains deferred.
3. Named Ollama resource profiles and explicit `num_ctx` / `num_predict`
   overrides are implemented for Phase 3 draft and resume calls. More advanced
   context-window management, such as summarization or automatic context
   trimming, remains deferred.
4. Interrupted-session resume is implemented only for structured Phase 3
   `state.json` files created by this Autorunner. Importing legacy flat drafts
   or reconstructing state from Markdown alone remains deferred.
5. Reasoning-effort override is limited to `low`, `medium`, and `high` for
   the sole supported `gpt-oss:20b` model. The default is `high`.

### Phase 4: Prompt #35 Submission

Status: implemented for local Ollama Prompt #35 generation, automatic
submission, final summary capture, and staged 35x35 draft writing.

Goals:

1. Build a Prompt #35 metadata candidate for local Ollama sessions.
2. Automatically submit Prompt #35 after prompt 34 for local Ollama sessions.
3. Include accurate `gpt-oss:20b via Ollama` identity metadata.
4. Include the required timestamp fields.
5. Append the final assistant summary response to the staged transcript.

This phase creates the first complete 35x35 draft transcript.

Implemented behavior:

1. Generate a Prompt #35 metadata prompt from a completed structured
   34-response state.
2. Write the prompt to `prompt_35_candidate.md` as part of submission.
3. The standalone `prompt-35` command submits Prompt #35 by default.
4. Include local `gpt-oss:20b via Ollama` identity metadata.
5. Include the required Eastern Time, RFC 2822, UTC ISO 8601, and UNIX
   timestamp fields.
6. Submit Prompt #35 through local Ollama with full-conversation context.
7. Append the final assistant summary response to the staged Markdown draft.
8. `draft-34` and `resume-34` submit Prompt #35 automatically after prompt 34.
9. Preserve staged output under the Autorunner run directory and avoid
   `GC TEXT FILES` writes.

### Phase 5: Standalone Transcript Contract

Status: implemented for standalone Autorunner transcript structure, metadata
shape, and archive-boundary checks.

Goals:

1. Ensure generated Markdown follows the Grand Chronology role-block structure.
2. Confirm exactly 35 user turns and 35 assistant turns.
3. Confirm Prompt #35 metadata is present in the staged transcript.
4. Confirm timestamp fields are generated by the Autorunner.
5. Keep validation and staging inside the Autorunner boundary.

Exit criteria:

1. A representative staged transcript contains the canonical 35-prompt sequence
   and 35 assistant responses.
2. Any failures are documented as implementation issues, not repaired by editing
   archived transcript files.

Implemented behavior:

1. Local Ollama Prompt #35 metadata omits `AI-GENERATED TITLE`; the bracketed
   topic line remains the transcript title signal.
2. Local Ollama Prompt #35 metadata records explicit `RUNTIME`, `MODEL`, and
   `LOCAL API ENDPOINT` fields.
3. Prompt #35 omits archive folder, generation folder, and final topical
   placement because those are post-generation archival decisions.
4. The Autorunner preserves the staged transcript, metadata, state, and Prompt
   #35 candidate inside the run directory.
5. The active implementation depends only on Autorunner state for
   archive-candidate preparation.

### Phase 6: Pilot Session Workflow

Status: implemented for guarded Markdown export of completed staged transcripts
into an Autorunner-local archive-candidate staging folder.

Goals:

1. Produce pilot sessions for review.
2. Keep pilot outputs staged until approved.
3. Prepare one move-ready Markdown archive candidate under the Autorunner-local
   `outputs/archive_candidates` staging folder.
4. Leave final topical placement under `GC TEXT FILES` to manual archival
   review.
5. Rebuild or update the SQLite index through the documented index workflow
   only after manual archive placement.

Pilot sessions should remain experimental until the user explicitly classifies a
generated transcript as official.

Implemented behavior:

1. Added an `export` command that previews by default and requires
   `--confirm-export` before writing a move-ready Markdown archive candidate
   under `outputs/archive_candidates`.
2. Export validates a completed Phase 4 `state.json`, 35x35 structure, Prompt
   #35 presence, the sole supported model, canonical prompts 1-34, path
   consistency, and 35 `## USER` / 35 `## ASSISTANT` Markdown blocks.
3. Export writes only the final Markdown transcript to archive-candidate
   staging and refuses candidate overwrites.
4. Export does not select a final archive category; topical placement remains a
   manual archival decision.
5. Export leaves state, metadata, Prompt #35 candidate, and other operational
   sidecars in the Autorunner output area.
6. Export writes a run-local JSON export report under `export_reports`.
7. Export never writes to `GC TEXT FILES`; spreadsheet updates and SQLite index
   updates remain deferred.
8. Phase 3 output roots under `GC TEXT FILES` are refused, including custom
   `--output-dir` values.
9. Superseded run-local failure sidecars are moved into `failure_history/`
   before resume or Prompt #35 retry.
10. Added an `export-draft` command that previews by default and requires
    `--confirm-export` before writing a move-ready incomplete-draft Markdown
    archive candidate under `outputs/archive_candidates`.
11. Draft export requires a completed run-local `finalize-draft` artifact,
    copies only `draft_finalized_for_gc_drafts.md`, writes a run-local
    `_draft_export.json` report, and leaves manual placement in `GC DRAFTS` to
    the user.

### Phase 7: Local Runtime Stability Hardening

Status: implemented as the initial pre-Pilot 1 stability layer. Active
resource-profile names and host-safety policy are superseded by Phase 9.

Goals:

1. Reduce the default memory pressure of long local `gpt-oss:20b` runs.
2. Preserve explicit access to the original high-context pilot settings.
3. Allow short controlled pilots before committing to a full 34-prompt or
   35-prompt run.
4. Record enough run state to resume deliberately paused Phase 3 runs.
5. Warn when high-context settings are likely to stress 16 GB-class systems.

Historical implemented behavior:

1. Added named resource profiles:
   - `safe`: `num_ctx=16384`, `num_predict=2048`
   - `balanced`: `num_ctx=32768`, `num_predict=3072`
   - `high`: `num_ctx=65536`, `num_predict=4096`
2. Changed the default Phase 3 profile to `safe`.
3. Preserved explicit `--profile high` support for original pilot settings.
4. Added `--stop-after-prompt` for controlled partial Phase 3 runs.
5. Added `--cooldown-seconds` for pauses between successful prompt captures.
6. Added per-exchange submit and capture timestamps in `state.json`.
7. Made `resume-34` and `prompt-35` inherit recorded state options by default.
8. Added warnings for high-context settings, especially on 16 GB-class systems.
9. Added `finalize-draft` for run-local preservation of incomplete
   experimental drafts without another model call.
10. Standardized the recommended controlled pilot size at 10 canonical
    prompts before incomplete draft finalization.
11. Updated incomplete draft finalization to append an Autorunner-specific final
    metadata prompt, without an `AI-GENERATED TITLE` field, and submit that
    summary request to local `gpt-oss:20b` for a model-generated final summary
    by default. The model-facing prompt follows a stable incomplete-pilot
    metadata contract, with `NOTES:` organized as `PILOT NOTE:`,
    `INTERRUPTION NOTE:`, and optional `ADDITIONAL NOTE:` entries. Operational
    audit details remain in `draft_finalization.json`.
12. Preserved an internal, explicitly disabled non-model preservation fallback
    for tests and exceptional maintenance paths.
13. Added an optional final metadata note for controlled `GC DRAFTS` pilots,
    including the 250th-anniversary United States commemoration use case.
    This note is temporary active-example content for the American Revolutionary
    War pilot series; generated artifacts and historical run records that
    contain it should remain unchanged.
14. Documented a nine-run American Revolutionary War battle pilot matrix that
    covers all resource-profile and reasoning-effort combinations once.
15. Made local final metadata submission automatic by default for completed
    34-prompt runs and controlled incomplete pilot runs.

Non-goals:

1. No automatic context trimming or summarization was added.
2. No macOS power-setting changes were added.
3. No automatic thermal, memory-pressure, or VRAM telemetry collection was
   added in this phase; Phase 9 later added lightweight host-safety telemetry.
4. No automatic copy to `GC TEXT FILES/GC DRAFTS` was added.
5. No automatic official-session promotion or archival placement was added.

### Phase 8: Reasoning Effort And Thought Preservation

Status: implemented for the native Ollama `/api/chat` path.

Goals:

1. Treat `gpt-oss:20b` reasoning effort as an explicit run configuration.
2. Preserve available Ollama thinking text by default as explicit transcript
   `## Thoughts` content.
3. Avoid reconstructing or inventing thoughts when Ollama does not expose them.
4. Keep ordinary thought preservation out of Prompt #35 metadata unless a run
   uses an unusual thought-handling path.

Implemented behavior:

1. The default reasoning effort is `high`.
2. Supported reasoning-effort values are `low`, `medium`, and `high`.
3. Ollama requests include the top-level `think` value.
4. New metadata and state files record `reasoning_effort`.
5. New exchange state records per-response `reasoning_effort` and any captured
   `thoughts`.
6. Markdown transcripts write captured thoughts as `## Thoughts` blocks without
   changing the required `## USER` and `## ASSISTANT` counts.
7. Prompt #35 records `REASONING EFFORT` as run configuration but does not
   normally record thought-capture status.

### Phase 9: Post-Pilot Host-Safety Hardening

Status: implemented for generation/finalization code paths and mocked tests
after the first controlled live pilot caused a macOS host-stability incident.

Goals:

1. Make the 16 GB Apple Silicon use case the conservative default design
   target.
2. Replace the misleading `safe`, `balanced`, and `high` profile names with a
   new profile standard.
3. Prevent high-risk 16 GB profile use unless the operator explicitly accepts
   host risk.
4. Abort before or between model calls when host resource signals indicate
   unsafe memory pressure.
5. Preserve run-local evidence of a safety abort without writing to
   `GC TEXT FILES`.
6. Request model unload after generation paths so memory is not retained
   longer than necessary.
7. Preserve run-local host telemetry and model-unload outcomes for pilot
   review.

Implemented behavior:

1. Replaced active resource profiles with:
   - `compact`: `num_ctx=4096`, `num_predict=512`
   - `light`: `num_ctx=8192`, `num_predict=1024`
   - `standard`: `num_ctx=16384`, `num_predict=2048`
   - `expanded`: `num_ctx=32768`, `num_predict=3072`
   - `stress`: `num_ctx=65536`, `num_predict=4096`
2. Changed the default Phase 3 resource profile to `compact`.
3. Retired `safe`, `balanced`, and `high` as active CLI profile names. They
   may appear only as historical labels in older run records.
4. Requires an explicit new profile before a legacy-profile resume state can
   submit another local model call.
5. Requires `--allow-host-risk` before `standard`, `expanded`, or `stress` can
   be used on a 16 GB-class host.
6. Samples host resource status before model submission and between prompt
   calls when host-safety monitoring is enabled.
7. Writes run-local `safety_abort.json` evidence and marks state
   `safety-aborted` when an abort threshold is crossed.
8. Makes `finalize-draft` use a non-generative final summary by default for
   `safety-aborted` states.
9. Requests best-effort model unload with `ollama stop gpt-oss:20b` after
   generation paths unless disabled explicitly.
10. Writes run-local `host_safety_samples.json` telemetry for host-safety
    samples and unload events.
11. Records the latest `model_unload` result and `host_safety_samples_path` in
    current state/metadata snapshots and finalization reports when available.
12. Adds CLI controls for the new safety layer:
    `--allow-host-risk`, `--disable-host-safety-monitor`, and
    `--no-model-unload`.
13. Adds mocked tests for profile selection, legacy-profile refusal,
    safety-abort state writing, model-generated and non-generative safety
    finalization, telemetry recording, model-unload persistence, and CLI
    dispatch without live Ollama generation.
14. Documents the automatic finalization policy as state-gated: completed
    Phase 3 states submit Prompt #35, deliberately paused states finalize as
    incomplete drafts, and safety-aborted, failed, running, or archived states
    do not receive automatic follow-up model calls.
15. Records incomplete-draft finalization audit fields for source state,
    finalization trigger, state-gated policy, safety fallback, and
    safety-abort report path when applicable.

Non-goals:

1. No live post-incident Ollama pilot was run as part of this implementation.
2. No change was made to archived transcripts, spreadsheets, or SQLite index
   files under `GC TEXT FILES`.
3. No automatic context trimming, summarization, streaming transport, thermal
   control, or macOS power-setting management was added.
4. No historical run record was rewritten to rename old profile labels.

### Phase 10: Post-Remediation Pilot Restart Planning

Status: documented. Live execution remains pending explicit approval.

Goals:

1. Replace the paused nine-run pilot matrix with a post-incident restart plan.
2. Account for all 15 active profile/reasoning-effort combinations without
   approving all of them for live use on a 16 GB Mac.
3. Separate settings calibration from production-style topic coverage.
4. Preserve a repeated control topic for comparability with Pilot 1.
5. Require historical-content review as a gate before expanding pilot scope.

Implemented behavior:

1. Added `docs/PILOT_RESTART_PLAN.md`.
2. Defined `the Battles of Lexington and Concord` as the primary
   post-incident control topic.
3. Preserved `the Big Bang` as a structural smoke-test topic and
   `the United States` as a style and Grand Chronology voice-check topic.
4. Identified `the Battle of Trenton` as a secondary historical-control topic
   and `the Battles of Saratoga` as a complex historical-control topic.
5. Documented the full 15-combination settings matrix.
6. Classified `compact` as the first live-eligible profile after approval,
   `light` as conditional, and `standard`, `expanded`, and `stress` as not
   live-approved on a 16 GB Mac by default.
7. Reserved the 15 American Revolutionary War battle topics for later
   production-style coverage after settings are stable and historically
   reliable.
8. Clarified that model-generated finalization remains the normal controlled
   pilot path. Non-generative finalization remains a fallback for
   safety-aborted states, failed finalization attempts, or explicitly approved
   maintenance preservation.

Non-goals:

1. No live Ollama generation was run as part of this planning update.
2. No CLI pilot-matrix runner was added.
3. No automatic historical verifier or source-grounding system was added.
4. No archived Pilot 1 record was modified.

## Context Strategy

The initial design should prefer full-conversation context because Grand
Chronology sessions are conversations, not isolated question-answer pairs.
However, Pilot 1 showed that full-conversation context with `gpt-oss:20b` can
create unacceptable host-resource risk on a 16 GB Mac even when the run
mechanically completes. The later July 3 and July 4, 2026 `compact + low`
restart tests showed that even the smallest live profile exceeded the active
safety envelope on the tested host. Active pilots are therefore closed under
the ceased-development decision.

If local-model Autorunner work is revisited later, a new context strategy such
as context trimming or rolling summary may be considered only as part of a new
planning decision. Such a mode must be labeled clearly, because it changes the
methodological character of the session.

## Thought Preservation Policy

Official staged local-Ollama transcripts should preserve available Ollama
thinking content when the native response exposes it in `message.thinking`.
Captured thinking text is written as `## Thoughts` transcript content so that
local `gpt-oss:20b` sessions preserve all available native response components
in the staged Markdown transcript. The Autorunner must not reconstruct,
summarize, or invent thoughts that were not returned by Ollama. Ordinary thought
preservation is not Prompt #35 metadata; Prompt #35 should mention thought
handling only when a run uses external tools, redaction, omission, or another
documented deviation from default capture.

## Non-Goals

The Ollama Autorunner project should not:

1. Rebuild the archived ChatGPT desktop automation stack.
2. Reactivate the archived Playwright Autorunner.
3. Use browser automation.
4. Use hidden hosted API fallback.
5. Write directly into official archive folders.
6. Replace the manual Grand Chronology Runner.
7. Make archive-candidate export depend on anything other than Autorunner state
   and the staged Markdown transcript.
8. Edit archived transcript files.

## Resolved And Deferred Questions

These early implementation questions are now either resolved by the current
pilot implementation or deferred to later development:

1. Should the first implementation use Ollama's native `/api/chat` endpoint or
   its OpenAI-compatible local endpoint?
2. What staging folder should be used for draft outputs?
3. Should run logs be stored separately from transcript drafts?
4. What retry policy is acceptable for long local model responses?
5. How should interrupted sessions resume?
6. Model support decision: the application supports only `gpt-oss:20b`; it does
   not provide a CLI model override.
7. Prompt #35 submission decision: Prompt #35 is submitted automatically after
   prompts 1-34 complete; later archival placement remains manual.
8. How should the application record context policy in metadata?

## First Implementation Target

The first implementation is intentionally narrow:

```text
gc_ollama_autorunner.py
gc_ollama_autorunner_core.py
test_gc_ollama_autorunner.py
```

Implemented Phase 1/2/3/4/5/6/7/8/9 behavior, plus Phase 10 planning:

1. Validate topic input.
2. Check local Ollama service availability through the native API.
3. Check `gpt-oss:20b` availability.
4. Generate prompts 1-34.
5. Validate the generated prompt sequence.
6. Report deterministic prompt fingerprints.
7. Submit prompts 1-34 through Ollama's native `/api/chat` endpoint.
8. Preserve full conversation context by default.
9. Capture final assistant responses.
10. Write structured run directories under the Autorunner output directory.
11. Preserve partial drafts after each successful assistant response.
12. Report per-prompt progress.
13. Retry empty assistant responses.
14. Write failure metadata when a Phase 3 run stops before prompt 34.
15. Write `state.json` snapshots for active Phase 3 runs.
16. Resume incomplete structured Phase 3 runs from `state.json`.
17. Validate resume state before continuing, including prompt sequence,
    fingerprint, model, endpoint, path consistency, and completed exchanges.
18. Refuse resume state paths under `GC TEXT FILES`.
19. Set explicit Phase 3 Ollama resource profiles for local generation, with
    `compact` as the default.
20. Generate Prompt #35 candidates with local Ollama metadata and canonical
    timestamp formatting.
21. Submit Prompt #35 automatically after completed Phase 3 runs, while also
    supporting standalone submission for existing completed Phase 3 states.
22. Submit Prompt #35 through local Ollama and capture the final assistant
    summary response.
23. Write staged 35x35 drafts without archive writes.
24. Preserve standalone local Ollama Prompt #35 metadata for staged drafts.
25. Preview or perform guarded Markdown-only archive-candidate export for
    completed staged drafts.
26. Write exported transcript candidates only under
    `GC APPS/GC AUTORUNNER/outputs/archive_candidates`, leaving final topical
    placement under `GC TEXT FILES` to the user.
27. Preview or perform guarded incomplete-draft archive-candidate export for
    run-local finalized drafts, leaving final placement in `GC DRAFTS` to the
    user.
28. Support controlled partial Phase 3 runs with `--stop-after-prompt`.
29. Support optional inter-prompt cooldowns with `--cooldown-seconds`.
30. Record per-exchange submit and capture timestamps in operational state.
31. Warn or abort when selected settings or live host-resource signals indicate
    unsafe memory pressure on memory-constrained systems.
32. Finalize incomplete experimental staged drafts into run-local Markdown
    artifacts for later `GC DRAFTS` review, submitting the final summary request
    to local `gpt-oss:20b` by default only when the state is not
    safety-aborted.
33. Send default gpt-oss reasoning effort to Ollama as the native `think`
    value.
34. Preserve available Ollama `message.thinking` output as `## Thoughts`
    transcript blocks.
35. Use the active `compact`, `light`, `standard`, `expanded`, and `stress`
    resource profile standard.
36. Treat `safe`, `balanced`, and `high` as retired historical profile labels,
    not active CLI choices.
37. Require explicit host-risk override for high-risk profiles on 16 GB-class
    hosts.
38. Record safety-abort evidence in run-local `safety_abort.json` reports.
39. Mark interrupted states as `safety-aborted` when host-safety thresholds are
    crossed before or between model calls.
40. Use non-generative incomplete-draft finalization by default for
    `safety-aborted` states.
41. Request best-effort local model unload after generation paths unless the
    operator explicitly disables that behavior.
42. Record run-local `host_safety_samples.json` telemetry and persist
    `model_unload` results in operational state when available.
43. Record state-gated automatic finalization policy fields in
    `draft_finalization.json`.
44. Document the post-remediation pilot restart plan without authorizing
    another live pilot.

Spreadsheet updates, SQLite index updates, transport retry, legacy draft import,
and advanced context management remain later-phase work.
