# Grand Chronology Ollama Autorunner Changelog

This changelog records changes to the active Grand Chronology Ollama Autorunner
application located at `GC APPS/GC AUTORUNNER`.

Archived predecessor implementations remain preserved under `docs/` and retain
their own historical documentation where present.

## [Unreleased]

### Added

- Established the active application identity as the Grand Chronology Ollama
  Autorunner.
- Defined `gpt-oss:20b` as the sole supported local model target.
- Defined Ollama as the intended local runtime.
- Added governing documentation for the local-model Autorunner:
  - `AGENTS.md`
  - `README.md`
  - `PLANS.md`
  - `CHANGELOG.md`
- Added initial Phase 1/2 source files:
  - `gc_ollama_autorunner.py`
  - `gc_ollama_autorunner_core.py`
  - `test_gc_ollama_autorunner.py`
- Added a non-destructive Ollama runtime probe for the native local API endpoint.
- Added deterministic generation and validation of canonical prompts 1-34.
- Added focused unit tests for prompt generation, topic substitution, prompt
  validation, endpoint normalization, and runtime probe behavior.
- Added Phase 3 draft generation through Ollama's native non-streaming
  `/api/chat` endpoint.
- Added full-conversation context accumulation for prompts 1-34.
- Added staged Markdown transcript draft writing under the Autorunner output
  directory.
- Added JSON metadata sidecar writing for staged draft runs.
- Added focused unit tests for chat request payloads, full-context preservation,
  staged transcript writing, and mocked Phase 3 draft generation.
- Added per-prompt progress reporting for Phase 3 draft runs.
- Added partial draft preservation after each successful Phase 3 assistant
  response.
- Added configurable retry for empty Phase 3 assistant responses.
- Added failure metadata sidecars for interrupted Phase 3 runs.
- Added focused unit tests for empty-response retry and partial-draft failure
  preservation.
- Added structured Phase 3 run directories under `outputs/runs/<run-id>/`.
- Added `state.json` snapshots for active Phase 3 runs.
- Added the `resume-34` command for continuing incomplete structured Phase 3
  runs from `state.json`.
- Added resume-state validation for prompt sequence, prompt fingerprint, model,
  endpoint, path consistency, and completed exchanges.
- Added archive-boundary refusal for resume state paths under `GC TEXT FILES`.
- Added focused unit tests for structured resume behavior and `GC TEXT FILES`
  resume refusal.
- Added initial pre-Pilot 1 Phase 3 Ollama generation profiles:
  - `safe`: `num_ctx=16384`, `num_predict=2048`
  - `balanced`: `num_ctx=32768`, `num_predict=3072`
  - `high`: `num_ctx=65536`, `num_predict=4096`
- Added `--profile`, `--num-ctx`, and `--num-predict` CLI options for local
  generation controls.
- Added metadata/state recording for the Ollama options used in Phase 3 runs.
- Added metadata/state recording for the selected resource profile.
- Added per-exchange submit and capture timestamps in operational `state.json`
  files.
- Added `--stop-after-prompt` for deliberately paused controlled Phase 3
  pilots.
- Added `--cooldown-seconds` for optional pauses between successful prompt
  captures.
- Added high-context warnings for settings that can stress 16 GB-class local
  systems.
- Added the `finalize-draft` CLI command for incomplete experimental Phase 3
  drafts.
- Added run-local finalized incomplete draft Markdown output at
  `draft_finalized_for_gc_drafts.md`.
- Added run-local incomplete draft finalization reports at
  `draft_finalization.json`.
- Added focused unit tests for non-generative incomplete draft finalization,
  overwrite refusal, and completed-state refusal.
- Added an Autorunner-generated non-model conversation summary block to
  incomplete draft finalization output so future draft candidates follow a
  structured Grand Chronology final metadata and summary pattern more closely.
- Added model-generated incomplete draft final summaries through local
  `gpt-oss:20b`.
- Added focused unit coverage for the standard 10-prompt pilot shape followed
  by a final metadata/summary-request prompt and final summary response.
- Added `--final-metadata-note` for adding a single-line note to incomplete
  draft final metadata, including the United States 250th-anniversary
  commemoration note.
- Added README documentation for a nine-run American Revolutionary War battle
  pilot matrix covering all resource-profile and reasoning-effort combinations.
- Changed `draft-34`, `resume-34`, `prompt-35`, and `finalize-draft` so local
  final metadata prompts are submitted automatically by default.
- Removed user-facing Prompt #35 pre-submission gates from the active CLI.
- Changed incomplete draft finalization to use a program-specific
  `gpt-oss:20b` Ollama Autorunner final metadata template with no
  `AI-GENERATED TITLE` field.
- Removed cross-context compatibility wording from the active incomplete-draft
  final metadata prompt.
- Changed the incomplete-pilot final metadata prompt to keep operational audit
  fields in `draft_finalization.json` while organizing model-facing `NOTES:` as
  `PILOT NOTE:`, `INTERRUPTION NOTE:`, and optional `ADDITIONAL NOTE:` entries.
- Added focused CLI tests for automatic Prompt #35 and pilot-finalization
  dispatch without live Ollama calls.
- Added Phase 4 Prompt #35 candidate generation for completed structured
  34-response runs.
- Added canonical Prompt #35 timestamp generation with Eastern Time, RFC 2822,
  UTC ISO 8601, and UNIX timestamp fields.
- Added the `prompt-35` CLI command for submitting Prompt #35 for completed
  structured 34-response runs.
- Added local Ollama Prompt #35 submission and final assistant summary capture
  for staged 35x35 drafts.
- Added Phase 4 metadata/state snapshots for completed or failed Prompt #35
  submission attempts.
- Added focused unit tests for Prompt #35 candidate formatting, internal
  disabled-submission safety, and mocked submission.
- Added Phase 5 standalone transcript-contract checks for staged local Ollama
  transcripts.
- Added representative staged Big Bang draft review outside official transcript
  folders.
- Added Phase 6 guarded Markdown archive-candidate export support for completed
  staged transcripts.
- Added the `export` CLI command with preview-by-default behavior and explicit
  `--confirm-export` archive-candidate writes.
- Added Autorunner-local archive-candidate staging under
  `outputs/archive_candidates`.
- Added run-local JSON export reports under `export_reports`.
- Added focused unit tests for export preview, confirmed Markdown-only candidate
  preparation, standalone state validation, filename generation, no
  `GC TEXT FILES` writes, and overwrite refusal.
- Added a dedicated historical implementation grouping under
  `docs/GC HISTORICAL IMPLEMENTATIONS`.
- Added a README manual archival handoff checklist for moving from staged
  local Ollama output to manual `GC TEXT FILES` placement.
- Added a targeted Prompt #35 regression test to ensure local Ollama metadata
  omits archive folder, generation folder, and final topical placement claims.
- Added a hard Phase 3 output-root guard so custom `--output-dir` values under
  `GC TEXT FILES` are refused before any run directory is created.
- Added run-local `failure_history/` preservation for superseded `failure.json`
  sidecars before resume or Prompt #35 retry.
- Added standalone source and archive-candidate SHA-256 recording for export
  reports.
- Added explicit high-level Phase 3 enforcement that `gpt-oss:20b` is the only
  supported transcript-generation model.
- Added default gpt-oss reasoning-effort handling for local Ollama requests
  using the native top-level `think` value.
- Added `--reasoning-effort` for `draft-34`, `resume-34`, and `prompt-35`,
  limited to `low`, `medium`, and `high`.
- Added default preservation of available Ollama `message.thinking` content as
  transcript `## Thoughts` blocks.
- Added metadata/state recording for reasoning effort, thought-capture policy,
  thought source, and thought-block count.
- Added per-exchange state recording for captured thoughts and response-level
  reasoning effort.
- Added focused unit tests for reasoning-effort validation, native `think`
  request payloads, thought capture, transcript `## Thoughts` rendering, and
  lower-level model rejection.
- Added standalone archive-candidate export behavior that depends only on
  Autorunner state and staged Markdown validation.
- Added the post-Pilot 1 resource-profile standard:
  - `compact`: `num_ctx=4096`, `num_predict=512`
  - `light`: `num_ctx=8192`, `num_predict=1024`
  - `standard`: `num_ctx=16384`, `num_predict=2048`
  - `expanded`: `num_ctx=32768`, `num_predict=3072`
  - `stress`: `num_ctx=65536`, `num_predict=4096`
- Added host-safety monitoring for local model generation paths, including
  preflight and inter-prompt memory-pressure checks.
- Added run-local `safety_abort.json` reports for host-safety aborts.
- Added the `safety-aborted` state status for runs interrupted by host-safety
  checks.
- Added best-effort model unload requests through `ollama stop gpt-oss:20b`
  after generation paths.
- Added `--allow-host-risk`, `--disable-host-safety-monitor`, and
  `--no-model-unload` CLI controls for generation commands.
- Added mocked tests for post-pilot profile selection, legacy-profile refusal,
  safety-abort state/report writing, non-generative safety finalization, model
  unload dispatch, and CLI safety options without live Ollama generation.
- Added `docs/PILOT_RESTART_PLAN.md` for the post-incident pilot restart
  strategy.
- Added mocked coverage for all 15 active profile/reasoning-effort
  combinations without live Ollama generation.
- Added 16 GB live-eligibility guidance to the host-resource safety
  documentation.
- Added `export-draft` for preparing a timestamp-leading archive-candidate
  Markdown file from a run-local finalized incomplete draft.
- Added run-local `_draft_export.json` reports for incomplete-draft exports,
  including source and candidate hashes, intended `GC DRAFTS` placement, and
  explicit `GC TEXT FILES` non-write status.
- Added focused tests for incomplete-draft export preview, confirmed export,
  overwrite refusal, missing-finalization refusal, `GC TEXT FILES` path
  refusal, filename generation, and CLI dispatch.
- Added fallback local Ollama executable discovery for model unload when
  `ollama` is not available on `PATH`, including common macOS/Homebrew install
  locations.
- Added focused tests for model unload through PATH, fallback executable paths,
  and no-executable handling.
- Added documentation of the July 3, 2026 `compact + low` restart pilot
  safety-abort result in the pilot restart and host-resource safety documents.
- Added documentation of the July 4, 2026 `compact + low` telemetry retest
  safety-abort result, successful automatic model unload, non-generative
  safety-fallback finalization, and manual `GC DRAFTS` handoff in the pilot
  restart and host-resource safety documents.
- Added run-local `host_safety_samples.json` telemetry for host-safety samples
  and model-unload events across Phase 3, Phase 3 resume, Prompt #35, and
  incomplete-draft finalization paths.
- Added persisted `model_unload` and `host_safety_samples_path` fields in
  current run state/metadata snapshots and finalization reports when audit
  records are available.
- Added focused mocked tests for telemetry recording, safety-abort sample
  retention, Prompt #35 unload persistence, and incomplete-draft finalization
  unload persistence without live Ollama generation.
- Added state-gated incomplete-draft finalization audit fields:
  `source_state_status`, `automatic_finalization_policy`,
  `finalization_trigger`, `safety_fallback_used`, and safety-abort report
  fields when applicable.
- Added mocked tests confirming that `safety-aborted`, `failed`, and `running`
  Phase 3 states do not trigger automatic follow-up model calls.
- Added documentation that development of the Grand Chronology `gpt-oss:20b`
  Ollama Autorunner ceased on July 4, 2026, preserving the implementation as an
  inactive experimental record after repeated `compact + low` safety aborts on
  the tested 16 GB Mac and serious historical-content concerns.
- Added `SKILLS.md` and `USER_GUIDE.md` for the preserved inactive
  Grand Chronology `gpt-oss:20b` Ollama Autorunner implementation, and updated
  local documentation references so future users can identify preservation,
  restoration, safety, and reopened-development requirements.

### Changed

- Replaced the competency-oriented `SKILLS.md` with a valid, discoverable
  `SKILL.md` that defines preservation-safe Codex workflows, protocol and
  Prompt #35 controls, run-evidence interpretation, non-generative validation,
  and the explicit reopening gate.
- Reclassified the active Autorunner direction away from ChatGPT desktop
  automation and toward local Ollama transcript generation.
- Established staged output and manual archival approval as the expected
  workflow for generated transcripts.
- Established that the active Autorunner should not write directly into
  `GC TEXT FILES` official transcript folders.
- Updated local status documentation from governance-only to Phase 1/2/3/4
  implementation.
- Changed new Phase 3 draft output from flat files under `outputs` to structured
  run directories under `outputs/runs`.
- Changed structured `state.json` from future groundwork into the active resume
  source for incomplete Phase 3 runs.
- Changed Phase 3 local model calls to avoid relying on Ollama's smaller
  default context window.
- Changed the pre-Pilot 1 default Phase 3 resource profile from the original
  high-context pilot settings to the lower-memory `safe` profile. This was
  later superseded by the post-Pilot 1 `compact` default.
- Changed `resume-34` and `prompt-35` submission to inherit the
  Ollama generation options recorded in `state.json` unless explicitly
  overridden.
- Changed incomplete draft preservation workflow to prefer run-local finalized
  Markdown artifacts before any manual `GC DRAFTS` archival placement.
- Changed incomplete draft finalization metadata from a standalone draft-note
  ending to a structured final metadata prompt with the exact summary request
  phrase followed by an explicitly labeled non-model summary block.
- Changed incomplete draft finalization guidance to prefer the automatic
  `gpt-oss:20b` final summary path for deliberate pilot tests, while retaining
  the non-model summary as a preservation fallback.
- Changed local status documentation from Phase 1/2/3 to Phase 1/2/3/4
  implementation.
- Changed Prompt #35 local Ollama metadata to exclude non-existent ChatGPT
  generated titles, personalization settings, interface settings, and custom
  style settings.
- Trimmed Prompt #35 local Ollama metadata to omit future archive-category
  placement claims and unnecessary negative runtime assertions.
- Updated local status documentation from Phase 1/2/3/4 implementation to
  Phase 1/2/3/4 implementation with the Phase 5 standalone transcript
  contract.
- Updated local status documentation for Phase 6 export support.
- Changed Phase 6 export semantics so `export --confirm-export` prepares a
  single move-ready Markdown archive candidate outside `GC TEXT FILES` instead
  of copying directly into a final archive category.
- Removed active export category selection from the Ollama Autorunner CLI;
  final topical placement is now a manual archival decision.
- Clarified that Prompt #35 metadata must not include archive folders,
  generation folders, or final topical placement because those are
  post-generation archival decisions.
- Clarified that local Ollama Prompt #35 omits `AI-GENERATED TITLE` as an
  explicit local-runtime metadata-profile exception, not as a ChatGPT-profile
  rule.
- Moved archived predecessor implementation directories under
  `docs/GC HISTORICAL IMPLEMENTATIONS`.
- Updated `PLANS.md` to describe Phase 6 as archive-candidate staging plus
  manual final placement, not direct final archive export.
- Renamed the active README implementation section from planned implementation
  to current implementation.
- Marked each moved historical implementation README as reference-only and not
  the active `gpt-oss:20b` Ollama Autorunner.
- Updated stale active-root wording in preserved assisted-workflow support
  documentation to point to the current local Ollama Autorunner.
- Removed user-facing CLI model override options from the active Ollama
  Autorunner; `probe` and `draft-34` now use the program's sole supported model,
  `gpt-oss:20b`.
- Clarified local documentation that `gpt-oss:20b` is the only supported model,
  not merely the default model.
- Changed Prompt #35 local Ollama metadata to record `REASONING EFFORT` as a
  run configuration field.
- Clarified that ordinary `## Thoughts` preservation is transcript content, not
  routine Prompt #35 metadata.
- Changed the default gpt-oss reasoning effort from `medium` to `high`.
- Changed Phase 6 export so it no longer accepts or requires a separate JSON
  report before preparing an archive candidate.
- Removed report input from the `export` CLI.
- Removed prior report-status fields from newly written Autorunner state and
  reports.
- Updated active documentation to describe the Autorunner as standalone, like
  the manual Grand Chronology Runner.
- Changed the default Phase 3 resource profile from `safe` to `compact`.
- Changed the active profile vocabulary by retiring `safe`, `balanced`, and
  `high` as CLI choices. Those names remain historical labels only in older run
  records and documentation about the first pilot.
- Changed 16 GB-class host behavior so `standard`, `expanded`, and `stress`
  require `--allow-host-risk`.
- Changed resume behavior so a state file that records a retired profile name
  requires an explicit new `--profile` value before another local model call.
- Changed safety-aborted incomplete-draft finalization to use a non-generative
  final summary by default.
- Changed the default incomplete-draft interruption note to a neutral local
  Ollama-inference interruption statement instead of referring to repeated
  host-system freezes.
- Changed 16 GB live-eligibility documentation to block further `compact`,
  `light`, and broader production-style local pilots after the July 3, 2026
  safety-aborted restart result unless the runtime strategy or risk posture is
  explicitly changed.
- Paused the former nine-run American Revolutionary War pilot matrix until the
  revised safety controls pass review and a smaller controlled pilot is
  approved.
- Changed the README pilot section to point to the post-incident restart plan
  instead of presenting the old nine-run matrix as the active planning table.
- Clarified the pilot-restart finalization policy so model-generated
  finalization remains the normal controlled-pilot path, while non-generative
  finalization remains a fallback for safety-aborted or failed finalization
  states.
- Changed model-unload handling so generation and model-finalization paths use
  a telemetry-aware wrapper that records before/after unload samples when the
  host-safety monitor is enabled.
- Clarified automatic finalization as a state-gated policy across the README,
  host-safety guide, and pilot restart plan.

### Preserved

- Preserved the existing completed Big Bang Ollama pilot
  archive records and reclassification notes as historical records of the
  earlier Phase 6 direct-export workflow.
- Preserved the former ChatGPT desktop automation implementation under:

  ```text
  GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC CHATGPT DESKTOP AUTORUNNER
  ```

- Preserved existing archived Autorunner lineages:

  ```text
  GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER
  GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API
  GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER
  ```

### Not Added

- No command for invoking another application as part of export was added.
- No spreadsheet update support was added.
- No SQLite index update support was added.
- No live post-incident Ollama pilot, transport retry, streaming, automatic
  context summarization/trimming, thermal control, macOS power-setting changes,
  automatic `GC DRAFTS` copy, or legacy flat-draft import was added.
- No Makefile was created.
- No root project Makefile integration was added.
- No archived transcript editing, moving, deletion, spreadsheet update, or
  SQLite index update support was added under `GC TEXT FILES`.

### Policy

- The active Autorunner must preserve the fixed 35-prompt Grand Chronology
  protocol.
- Prompt #35 metadata must accurately identify local `gpt-oss:20b via Ollama`
  sessions.
- Generated transcripts must remain staged until reviewed and manually approved
  for archival placement.
