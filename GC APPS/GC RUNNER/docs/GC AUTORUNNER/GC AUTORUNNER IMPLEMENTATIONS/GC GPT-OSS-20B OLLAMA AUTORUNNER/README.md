# Grand Chronology Ollama Autorunner

The Grand Chronology Ollama Autorunner is a preserved inactive experimental
implementation for generating Grand Chronology transcripts with a local Ollama
model. The sole supported target model was `gpt-oss:20b`.

Preservation note: this folder preserves the inactive Grand Chronology
`gpt-oss:20b` Ollama Autorunner implementation as a self-contained historical
application. It was formerly located at `GC APPS/GC AUTORUNNER` and was moved
under `GC APPS/GC RUNNER/docs/GC AUTORUNNER/GC AUTORUNNER IMPLEMENTATIONS` for
archival preservation after development ceased. The implementation is
intentionally kept structurally close to its former active application layout
so that future development could resume by moving this folder back under
`GC APPS`, subject to updated governance, host-safety review, and explicit
owner approval.

Development of this program ceased on July 4, 2026 after controlled
`compact + low` local `gpt-oss:20b` pilots on the tested 16 GB Mac
safety-aborted after Prompt 1 on both July 3 and July 4, 2026 and produced
serious historical-content concerns. The code, documentation, staged outputs,
and archived draft records are retained for methodological and operational
traceability. They are not an approved basis for further live local-model
pilots or production Grand Chronology session generation unless the owner
explicitly reopens the project under a revised runtime strategy, hardware
target, or risk posture.

This preserved implementation contains an initial Phase 1 through Phase 10
experimental path. It includes code for probing the local Ollama runtime,
generating canonical Grand Chronology prompts 1-34, submitting prompts to local
Ollama through the native API, writing staged draft transcripts, resuming
structured Phase 3 runs from `state.json`, building and submitting Prompt #35,
capturing final summary responses, exporting archive candidates outside
`GC TEXT FILES`, recording host-safety telemetry, requesting model unload, and
finalizing incomplete experimental drafts for later `GC DRAFTS` review. These
capabilities are retained for traceability and review; they are not active
approval to run new live local-model pilots.

The application remains standalone and does not implement spreadsheet updates
or SQLite index updates.

## Purpose

The purpose of this application was to produce staged Grand Chronology Markdown
transcripts from the fixed prompt protocol by calling a local Ollama model.

The intended workflow is:

```text
select topic
generate canonical prompts
send prompts to local Ollama
capture assistant responses
preserve available Ollama thinking blocks
construct Markdown transcript
submit final metadata prompt automatically
write staged output
review the staged transcript
manually approve archival placement
```

The application is now retained as an inactive experimental record. It should
not be used for new live generation without an explicit project reopening.

## Current Status

Current status:

```text
Application identity: Grand Chronology Ollama Autorunner
Sole supported model: gpt-oss:20b
Runtime: Ollama
Development status: ceased July 4, 2026
Implementation status: Phase 1/2/3/4/5/6 implemented; Phase 7 stability hardening implemented; Phase 8 reasoning effort and thought preservation implemented; Phase 9 host-safety hardening implemented
Standalone status: archive-candidate export depends only on Autorunner state
Archive status: governing documents established
Transcript generation status: inactive; no further live local-model pilots approved
Reason for cessation: repeated compact + low safety aborts on the 16 GB Mac and serious historical-content concerns
```

Other preserved Autorunner implementations are stored beside this folder under:

```text
GC APPS/GC RUNNER/docs/GC AUTORUNNER/GC AUTORUNNER IMPLEMENTATIONS
```

## Documentation Map

Use these local documents for orientation:

| File | Purpose |
|---|---|
| `AGENTS.md` | Local governance, authority order, and non-negotiable boundaries. |
| `USER_GUIDE.md` | User-facing guide for preserved-inactive review, restoration, and reopened-development requirements. |
| `SKILL.md` | Codex workflow for preservation-safe maintenance, auditing, testing, and explicitly authorized reopening. |
| `PLANS.md` | Historical planning status, design phases, and ceased-development rationale. |
| `CHANGELOG.md` | Implementation history and documented status changes. |
| `docs/HOST_RESOURCE_SAFETY.md` | Host-safety policy and final safety observations. |
| `docs/PILOT_RESTART_PLAN.md` | Final pilot-restart record. |
| `docs/THOUGHT_CAPTURE_AND_REASONING_EFFORT.md` | Thought-capture and reasoning-effort policy. |

## Application Boundary

This application is a local-model transcript runner. It is not a browser
automation tool.

It should not use:

- Chrome automation
- ChatGPT.app automation
- Playwright
- Selenium
- browser debugging protocols
- ChatGPT session cookies or browser profiles
- hidden hosted OpenAI API fallback
- stored API keys or credentials

The application should use local Ollama only. If Ollama is unavailable, the
application should report the problem clearly rather than switching to another
backend.

The application is intentionally limited to `gpt-oss:20b`; it does not expose a
CLI model selector for transcript-generation workflows.

## Transcript Format

Generated drafts should use standard Grand Chronology Markdown role blocks:

```markdown
# Topic

## USER

What is the topic?

## ASSISTANT

Assistant response.
```

When Ollama exposes thinking text in the native chat response
`message.thinking` field, the Autorunner preserves that text by default as
`## Thoughts` blocks between the corresponding `## USER` and `## ASSISTANT`
blocks:

```markdown
## USER

What is the topic?

## Thoughts

Available model thinking text.

## ASSISTANT

Assistant response.
```

Thought preservation is transcript content rather than ordinary Prompt #35
metadata. The Autorunner does not reconstruct, summarize, or invent thoughts
when Ollama does not expose a thinking field.
See `docs/THOUGHT_CAPTURE_AND_REASONING_EFFORT.md` for the active policy.

The final official threshold is a complete 35-prompt transcript:

- 35 `USER` blocks.
- 35 `ASSISTANT` blocks.
- Prompt #35 metadata block.
- Required timestamp line.
- Closing summary request.

## Prompt #35

Prompt #35 records archival metadata. For local Ollama runs, manual timestamp
entry is unnecessary because the Autorunner generates the live timestamp block.
After prompts 1-34 complete, `draft-34` and `resume-34` automatically submit
Prompt #35 to local `gpt-oss:20b` and append the returned summary. The
standalone `prompt-35` command also submits Prompt #35 by default for an
existing completed Phase 3 state.

For `gpt-oss:20b`, the metadata should accurately identify local inference:

```text
ASSISTANT: gpt-oss:20b via Ollama
DEVELOPER: OpenAI
USER: John Blattner

LOCAL RUNTIME
RUNTIME: Ollama
LOCAL API ENDPOINT: http://localhost:11434/api
MODEL: gpt-oss:20b

RUN CONFIGURATION
CONTEXT POLICY: full-conversation
REASONING EFFORT: high
OLLAMA OPTIONS: num_ctx=16384, num_predict=2048
WEB ACCESS: None

PROMPTING AND PROJECT METHOD
GRAND CHRONOLOGY PROTOCOL: Fixed 35-prompt protocol
PROMPTING METHOD: Canonical Grand Chronology prompts with full-conversation context
AUTORUNNER GOVERNANCE: Grand Chronology project rules used for prompt generation, staging, and metadata handling
PROJECT INSTRUCTIONS SUPPLIED TO MODEL BY AUTORUNNER: None
CUSTOM STYLE SETTINGS SUPPLIED TO MODEL BY AUTORUNNER: None
```

Interface settings, generated chat titles, personalization settings, memory
settings, voice settings, canvas settings, and custom-style settings from other
Grand Chronology contexts should not be represented as active local Ollama
metadata when they did not exist in the run. The local Ollama Prompt #35 format
intentionally omits `AI-GENERATED TITLE`; the bracketed topic line remains the
transcript title signal.
Archive folder, generation folder, and final topical placement are not included
in Prompt #35 because they are post-generation archival decisions.
Ordinary preservation of available `## Thoughts` blocks is not listed in
Prompt #35. Thought-related Prompt #35 metadata should be added only when a
run uses a materially unusual thought-handling path, such as external tools,
redaction, omission, or another documented deviation from default capture.

## Staging And Archive Boundary

The Autorunner writes Phase 3 generated drafts to structured run directories
inside the application directory by default. Depending on run progress and
follow-up actions, a run directory may contain:

```text
GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/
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

It refuses Phase 3 output roots under:

```text
GC TEXT FILES
```

This guard applies even when a custom `--output-dir` is supplied.
When a failed run is resumed or Prompt #35 is retried, the current run-local
`failure.json` is moved into `failure_history/` rather than deleted.

The user should review the staged transcript, confirm metadata, and then
manually place the transcript in the appropriate archive folder if the session
is approved.

## Phase 6 Markdown Export

The `export` command prepares one completed staged Markdown transcript as a
move-ready archive candidate under:

```text
GC APPS/GC AUTORUNNER/outputs/archive_candidates
```

The command previews by default and writes no archive candidate unless
`--confirm-export` is supplied. It never writes to `GC TEXT FILES`. Final
placement into a topical folder under `GC TEXT FILES` is a manual archival
decision.

The export command:

- requires a completed Phase 4 `state.json`
- requires 35 user turns and 35 assistant turns
- requires Prompt #35 to be included
- requires the sole supported model, `gpt-oss:20b`
- validates the canonical prompts 1-34 from Autorunner state
- validates that the staged Markdown contains 35 `## USER` blocks and 35
  `## ASSISTANT` blocks
- writes only the final Markdown transcript as a single archive-candidate file
- refuses archive-candidate overwrites
- records source and candidate SHA-256 values in the run-local export report
- writes a run-local export report under `export_reports`
- records that manual archive placement and manual archive category selection
  are required
- does not copy `state.json`, `metadata.json`, `prompt_35_candidate.md`, or
  other sidecars into `GC TEXT FILES`
- does not create, modify, move, rename, overwrite, or delete files under
  `GC TEXT FILES`
- does not update spreadsheets or the SQLite index

Example preview:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" export --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
```

Example confirmed export:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" export --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json" --confirm-export
```

## Incomplete Draft Archive-Candidate Export

The `export-draft` command prepares one finalized incomplete draft as a
move-ready Markdown candidate under:

```text
GC APPS/GC AUTORUNNER/outputs/archive_candidates
```

This command is for incomplete experimental drafts that have already been
finalized with `finalize-draft`. It copies only
`draft_finalized_for_gc_drafts.md` into archive-candidate staging with a
timestamp-leading filename ending in `Incomplete_Ollama_Autorunner_Draft.md`.
It never writes to `GC TEXT FILES`; manual placement into
`GC TEXT FILES/GC SUPPLEMENTARY MATERIALS/GC DRAFTS` remains a separate user
action.

The `export-draft` command:

- requires an incomplete Phase 3 `state.json`
- requires the run-local `draft_finalized_for_gc_drafts.md`
- requires the run-local `draft_finalization.json`
- refuses completed official 35-prompt states
- validates the finalized draft role-block counts
- writes only the finalized Markdown draft as a single archive-candidate file
- refuses archive-candidate overwrites
- writes a run-local draft-export report under `export_reports`
- does not copy `state.json`, `metadata.json`, `safety_abort.json`, or
  `draft_finalization.json` into the archive-candidate folder
- does not create, modify, move, rename, overwrite, or delete files under
  `GC TEXT FILES`
- does not call Ollama, run the Verifier, update spreadsheets, or update the
  SQLite index

Example preview:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" export-draft --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
```

Example confirmed incomplete-draft export:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" export-draft --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json" --confirm-export
```

## Manual Archival Handoff

After a complete local Ollama session has been generated, the handoff sequence
is manual:

1. Review the staged transcript in the run directory.
2. Confirm the Prompt #35 metadata and timestamp fields.
3. Run `export --confirm-export` when the staged transcript is ready for
   archive-candidate preparation.
4. Inspect the single Markdown archive candidate under
   `outputs/archive_candidates`.
5. Manually move the approved Markdown file into the correct topical folder
   under `GC TEXT FILES`.
6. Manually update the corresponding spreadsheet record and SQLite index
   workflow as appropriate.

For incomplete drafts, first review the run-local
`draft_finalized_for_gc_drafts.md`, then run `export-draft --confirm-export`
to prepare a timestamp-leading Markdown candidate under
`outputs/archive_candidates`. If approved, manually place that Markdown file in
`GC TEXT FILES/GC SUPPLEMENTARY MATERIALS/GC DRAFTS`.

## Relationship To Official Sessions

A local `gpt-oss:20b` transcript should be treated as official only after it:

1. Uses the fixed 35-prompt sequence.
2. Preserves accurate Prompt #35 metadata.
3. Uses the required timestamp convention.
4. Is manually reviewed and approved for archival placement.
5. Is manually placed in the correct topical folder under `GC TEXT FILES`.

Until those conditions are met, generated files remain drafts or pilot outputs.

## Current Implementation

Active implementation files include:

```text
gc_ollama_autorunner.py
gc_ollama_autorunner_core.py
test_gc_ollama_autorunner.py
```

Available commands from the repository root:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" probe
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" prompts --topic "the Big Bang"
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" draft-34 --topic "the Big Bang"
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" resume-34 --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" prompt-35 --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" export --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" finalize-draft --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" export-draft --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
```

The `probe` command uses Ollama's native local API endpoint, normally
`http://localhost:11434/api`, checks for `gpt-oss:20b`, and performs no prompt
submission. The `prompts` command deterministically generates prompts 1-34 and validates the resulting
sequence. The `draft-34` command submits prompts 1-34 to local Ollama with
full-conversation context, writes a staged Markdown draft, and writes JSON
metadata and state sidecars. If all 34 prompts complete, it automatically
submits Prompt #35 and appends the returned summary. If a controlled pilot stops
early with `--stop-after-prompt`, it automatically submits the final draft
metadata summary request and writes `draft_finalized_for_gc_drafts.md`. The
`resume-34` command applies the same automatic behavior after resuming from
`state.json`. The standalone `prompt-35` command submits Prompt #35 for an
existing completed Phase 3 state. The `export` command previews or performs the
guarded Markdown-only archive-candidate preparation. It does not select the
final topical archive category and does not write to `GC TEXT FILES`. The
`finalize-draft` command writes a run-local finalized Markdown artifact for an
incomplete experimental Phase 3 draft and submits the final draft metadata
summary request to local `gpt-oss:20b` by default. It never writes to
`GC TEXT FILES`. The `export-draft` command prepares a timestamp-leading
archive candidate from that finalized incomplete draft for later manual
placement in `GC DRAFTS`; it does not call Ollama and does not write to
`GC TEXT FILES`.

## Automatic Finalization Policy

Automatic finalization is default-on only for valid run-local states that have
reached a clear finalization point. It is not a universal action for every
state file.

| Source state | Automatic action | Model call | Output |
|---|---|---|---|
| Phase 3 `completed` | Submit canonical Prompt #35 | Yes, if runtime and host-safety checks pass | Completed 35-prompt staged draft |
| Phase 3 `paused` from `--stop-after-prompt` | Submit incomplete-draft final metadata summary request | Yes, if runtime and host-safety checks pass | Finalized incomplete draft for `GC DRAFTS` review |
| Phase 3 `safety-aborted` | No automatic follow-up model call | No | Optional non-generative preservation through `finalize-draft` |
| Phase 3 `failed` | No automatic follow-up | No | Inspect failure metadata or recover manually |
| Phase 3 `running` | No automatic follow-up | No | Inspect stale/interrupted state or resume |
| Archived transcript under `GC TEXT FILES` | No automatic action | No | Immutable preservation record |

The `draft_finalization.json` report records this policy as `state-gated` and
includes the source state, finalization trigger, safety-fallback status, and
safety-abort report path when applicable.

During `draft-34`, the Autorunner prints per-prompt progress, writes or refreshes
the staged Markdown draft and `state.json` after each successful assistant
response, retries empty assistant responses, and records failure metadata if a
prompt cannot be completed. Phase 3 calls now use the post-pilot resource
profile standard. The default profile is `compact`:

```text
compact:  num_ctx=4096,  num_predict=512
light:    num_ctx=8192,  num_predict=1024
standard: num_ctx=16384, num_predict=2048
expanded: num_ctx=32768, num_predict=3072
stress:   num_ctx=65536, num_predict=4096
```

These options are recorded in `metadata.json` and `state.json`. `compact` is
the default for 16 GB-class Apple Silicon systems. `standard`, `expanded`, and
`stress` require an explicit host-risk override on 16 GB-class systems because
Pilot 1 showed that the former 16k profile could still produce severe memory
pressure with `gpt-oss:20b`.

The retired profile names `safe`, `balanced`, and `high` are historical labels
only. They may appear in older run records, but they are not accepted for new
runs. If a resume state uses one of those legacy names, select an explicit new
profile before submitting another model call.

The Autorunner now includes host-safety checks for local model calls. It samples
host memory before model submission and between prompts, writes a run-local
`safety_abort.json` report when a threshold is crossed, writes run-local host
telemetry to `host_safety_samples.json`, skips automatic model finalization
after a safety abort, and requests model unload after generation paths. The
current `metadata.json` and `state.json` sidecars record the telemetry path and
the latest model-unload result when available. The retry count, profile,
reasoning effort, and Ollama options can be adjusted:

The host-resource safety policy is summarized in
`docs/HOST_RESOURCE_SAFETY.md`.

```bash
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" draft-34 --topic "the Big Bang" --profile compact
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" draft-34 --topic "the Big Bang" --profile compact --stop-after-prompt 3 --cooldown-seconds 30
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" draft-34 --topic "the Big Bang" --profile light --stop-after-prompt 3 --cooldown-seconds 30
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" draft-34 --topic "the Big Bang" --profile standard --allow-host-risk --stop-after-prompt 1
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" resume-34 --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json" --stop-after-prompt 10 --cooldown-seconds 30
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" prompt-35 --state "GC APPS/GC AUTORUNNER/outputs/runs/<run-id>/state.json"
```

The default gpt-oss reasoning effort is `high`, sent to Ollama's native
`/api/chat` endpoint as the top-level `think` value. Supported reasoning
effort values are `low`, `medium`, and `high`. The active value is recorded in
`metadata.json`, `state.json`, per-exchange state for new responses, and
Prompt #35 run configuration. `resume-34` and `prompt-35` inherit the recorded
reasoning effort by default unless `--reasoning-effort` is explicitly supplied.

The `resume-34` and `prompt-35` commands use the generation options recorded in
`state.json` by default. Passing `--profile`, `--num-ctx`, `--num-predict`, or
`--reasoning-effort` explicitly overrides the recorded settings for the resumed
or final call. If a state file records a retired profile name, the command
requires an explicit new `--profile` value before another model call.

The `state.json` file is operational state for the active Autorunner output
area. It is not a preserved Grand Chronology Markdown transcript and should not
be copied into `GC TEXT FILES/GC DRAFTS`. Resume support validates the stored
topic, prompts, fingerprint, model, endpoint, paths, and completed exchange
sequence before submitting another prompt. It refuses state files under
`GC TEXT FILES`, refuses already completed Phase 3 runs, and remains limited to
prompts 1-34. It can resume from failed, interrupted, or deliberately paused
structured Phase 3 state. Prompt #35 submission requires a completed
34-response state, preserves the same archive boundary, and does not write into
`GC TEXT FILES`.

## Incomplete Draft Finalization

The `finalize-draft` command creates a run-local self-contained Markdown file
for an incomplete experimental Phase 3 draft. It is intended for later review
and possible manual placement in `GC DRAFTS`.

The command:

- requires an incomplete Phase 3 `state.json`
- refuses completed Phase 3 states
- submits the final draft metadata summary request to local Ollama by default
- uses a non-generative final summary by default for safety-aborted states
- does not submit canonical Prompt #35
- does not write to `GC TEXT FILES`
- can add a single-line `--final-metadata-note` to the final metadata prompt
- preserves the original `draft.md` unchanged
- writes `draft_finalized_for_gc_drafts.md`
- writes a run-local `draft_finalization.json` report
- records the model-unload result and host telemetry path in the finalization
  report when those audit records exist

The recommended controlled pilot pattern is 10 canonical prompts followed by
the final draft metadata and summary request prompt. That creates a draft with
11 `## USER` blocks and 11 `## ASSISTANT` blocks when the final summary is
submitted and captured.

The finalized Markdown appends a final noncanonical `## USER` metadata block
that uses the Grand Chronology `gpt-oss:20b` Ollama Autorunner incomplete-draft
finalization template: bracketed draft title, `ASSISTANT`, `DEVELOPER`, `USER`,
draft status, local runtime metadata, run configuration, notes, timestamp, and
the exact summary request phrase. The template does not include an
`AI-GENERATED TITLE` field. That prompt is submitted to local `gpt-oss:20b`
through Ollama, and the returned model summary is appended as the final
assistant response. If host-safety controls abort a run, finalization should
preserve the draft with the non-generative summary path rather than submitting
another full-context model call.

The model-facing pilot final prompt uses a stable incomplete-draft metadata
contract. Its `NOTES:` block is organized as `PILOT NOTE:`, `INTERRUPTION
NOTE:`, and optional `ADDITIONAL NOTE:` entries. Operational audit details such
as Verifier status, archive-boundary checks, finalization model-call status,
hashes, paths, and report locations are preserved in `draft_finalization.json`
rather than sent to the model.
For controlled pilot tests, `draft-34` and `resume-34` perform the same
model-summary finalization automatically after a deliberate pause. For the
post-incident restart pilot, follow `docs/PILOT_RESTART_PLAN.md`; it preserves
model-generated finalization as the normal controlled-pilot path and reserves
non-generative finalization for safety-aborted or failed finalization states.

Example:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py" draft-34 \
  --topic "the Big Bang" \
  --profile compact \
  --stop-after-prompt 3 \
  --cooldown-seconds 30 \
  --profile-history-note "compact for prompts 1-3" \
  --final-metadata-note "Commemorating the 250th anniversary of the United States of America." \
  --interruption-note "The run was stopped after a controlled safety pilot."
```

### Post-Incident Pilot Restart

The former nine-run American Revolutionary War pilot matrix is paused. Pilot 1
mechanically completed but caused a host-stability incident on a 16 GB Mac and
produced serious historical inaccuracies. Do not continue Pilot 2 or the rest
of the old matrix.

The current restart policy is documented in:

```text
GC APPS/GC AUTORUNNER/docs/PILOT_RESTART_PLAN.md
```

The restart plan accounts for all 15 active profile/reasoning-effort
combinations, but it does not approve all 15 for live use on the 16 GB Mac. The
initial control topic is `the Battles of Lexington and Concord`, because it
preserves comparability with Pilot 1. Broader American Revolutionary War topic
coverage is reserved for later production-style pilots after host stability and
historical reliability are demonstrated.

The 250th-anniversary metadata note is specific to the American Revolutionary
War pilot series. Generated artifacts and historical run records that already
contain the note should remain unchanged.

## External References

Relevant external documentation:

- OpenAI guide for running `gpt-oss` locally with Ollama:
  `https://developers.openai.com/cookbook/articles/gpt-oss/run-locally-ollama`
- OpenAI open models page:
  `https://openai.com/open-models/`
- Ollama API introduction:
  `https://docs.ollama.com/api/introduction`
- Ollama chat API:
  `https://docs.ollama.com/api/chat`

These links are references for the local-model runtime only. The Grand
Chronology protocol remains governed by `GC_GUIDELINES.md`.
