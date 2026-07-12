# Grand Chronology Autorunner

## Historical Status

This implementation is preserved solely for historical reference under
`docs/GC HISTORICAL IMPLEMENTATIONS`. It is not the active `gpt-oss:20b`
Ollama Autorunner, should not be used for official Grand Chronology transcript
generation, and should not be pointed at `GC TEXT FILES`.

Historical supervised autorunner project for Grand Chronology sessions. This
preserved implementation uses a local Python CLI, explicit operator
confirmations, local state management, guarded macOS desktop actions, and
read-only advisory probes.
Computer Use is a feasibility layer, not the application identity. It was not
used during the Phase 3 or Phase 4 smoke tests and is not part of Phase 5,
Phase 6, or Phase 7. Phase 8 adds a read-only feasibility scope scaffold.
Phase 9 adds the first dedicated live read-only Computer Use feasibility
observation path. Phase 10 adds the dedicated authorized Computer Use adapter
session test path. Phase 11 adds the dedicated development-only /
Codex-session-only bridge validation path. Phase 12 adds the dedicated
development-only / Codex-session-only supervised automation action test path.
Phase 13 adds the dedicated development-only / Codex-session-only full
automation test path for prompts 1-34 with ordered fallback before
submission and explicit completion evidence.
Phase 14 adds a read-only official Codex Chrome Extension backend feasibility
scaffold. It is separate from Phase 13 and does not by itself approve
production automation, automatic advancement, Chrome readiness, or Prompt #35
automation.
Phase 14 also adds a separately named live read-only observation boundary for
bounded Codex Chrome Extension summaries.
It also adds a non-submitting prompt-presence verification boundary for
checking that the current canonical prompt is present in a disposable ChatGPT
input without submitting it.
Phase 14 Stage 2B records the bounded prompt-entry method, such as
`click_type`, so failed and successful live prompt-presence checks remain
auditable without storing raw browser contents.
Phase 14 Stage 2C records bounded composer-readiness metadata, including an
allowlisted prompt input selector label and selector/visible counts, and
treats contradictory prompt-input visibility evidence as unknown rather than
successful readiness.
Phase 14 Stage 2D records bounded typed-entry fallback metadata, such as
initial and fallback entry methods and normalized entry-error categories, while
remaining non-submitting.
Phase 14 Stage 2E records bounded prompt-input focus verification metadata,
such as the focus method, active selector label, and whether the active element
matched the expected prompt input. Contradictory focus evidence is classified
as unknown or ambiguous rather than successful prompt presence.
Phase 15 adds a local Autorunner-specific MCP control-plane scaffold under
`GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp`. It is not registered by
default and exposes only read-only or non-submitting status, validation,
provider-configuration, Stage 2E scaffold, and archive immutability tools.
The project owner has authorized use of the `Computer Use` plugin for later
Grand Chronology development phases and has authorized agentic full automation
as a development objective. These authorizations do not by themselves approve
production automation, automatic advancement, Chrome, ChatGPT.app, or Prompt
#35 automation.

## Current Status

Phase 14 is implemented as Official Codex Chrome Extension Backend
Feasibility. It adds
`--phase14-official-codex-chrome-extension-feasibility-report` as a read-only
reporting path for evaluating the official Codex Chrome Extension as a future
execution layer. The report does not open Chrome, claim tabs, inspect browser
data, invoke the extension, paste, type, submit prompts, mark prompts
complete, advance the queue, or automate Prompt #35.

Phase 14 also adds
`--phase14-live-readonly-codex-chrome-extension-observation` as the only local
CLI path that may call an explicitly configured Phase 14 observation bridge.
The bridge must return only a bounded, non-sensitive summary, such as whether
a disposable ChatGPT tab exposed a visible prompt input and send button. This
observation path does not approve prompt submission, completion marking, queue
advancement, production automation, or Prompt #35 automation.

Phase 14 Stage 2 adds
`--phase14-nonsubmitting-prompt-presence-verification` as the only local CLI
path that may call an explicitly configured Phase 14 prompt-presence bridge.
The bridge receives the current canonical prompt text and must return only a
bounded, non-sensitive summary of whether that prompt is present in the
ChatGPT input. Prompt placement or typing may be reported only by this Stage 2
command, and prompt submission, completion marking, queue advancement,
Prompt #35 involvement, private browser inspection, screenshots, and raw page
storage remain prohibited.
Stage 2B extends this boundary by reporting a normalized `prompt_entry_method`
for non-submitting input attempts. This method label is metadata only; it does
not approve prompt submission, completion marking, queue advancement, or
production automation.
For standalone Phase 14 feasibility testing, this command defaults to Prompt
#1 and may be given `--phase14-test-prompt-index` for prompts 1-34. This
Phase 14-only test prompt index does not mutate the saved current prompt
index. The general `--prompt-index` option is intentionally not accepted for
this command, and Prompt #35 remains excluded.
Stage 2C further requires prompt-presence summaries to avoid contradictory
composer-readiness claims. A summary may report only bounded selector metadata,
such as `prompt_input_selector`, `prompt_input_selector_count`, and
`prompt_input_visible_count`; raw DOM snapshots, raw page contents, and
screenshots remain prohibited.
Stage 2D allows a prompt-presence bridge to report bounded fallback-entry
metadata, such as `prompt_entry_initial_method`,
`prompt_entry_fallback_method`, `prompt_entry_fallback_attempted`, and
`prompt_entry_error_classification`. This metadata may describe a failed
non-submitting typed-entry method and a non-submitting fallback such as
`dom_cua_type`; it does not authorize submission, completion marking, queue
advancement, or Prompt #35 automation.
Stage 2E adds bounded focus-state verification metadata:
`prompt_input_focus_verified`, `prompt_input_focus_method`,
`prompt_input_focus_error_classification`, `prompt_input_active_selector`, and
`prompt_input_active_matches_expected`. It also recognizes `focus_and_type` as
a non-submitting fallback metadata label. These fields support local
classification of whether the intended composer was focused before typed
entry; they do not create production automation, submission authority, state
advancement, or Prompt #35 handling. A verified prompt-presence result still
requires bounded current-prompt readback evidence, and contradictory focus or
visibility evidence remains unknown or ambiguous.
The development-only Stage 2E bridge scaffold is available at
`GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py`. It is
truthful by default: ordinary local Python cannot access the official Codex
Chrome Extension, so it returns unavailable unless an explicit
`GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER` callable is supplied.
The observer must use only the official Phase 14 extension boundary and return
bounded metadata; the bridge preserves prohibited signals such as
`prompt_submitted` so the core classifier can refuse them.
The named observer adapter is
`GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py`.
It is also truthful by default and returns unavailable unless a future Codex
runtime supplies an explicit
`GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER` callable. That
provider is the only layer that may actually use the official extension. The
observer adapter strips raw-content-like fields and converts their presence
into refusal flags rather than storing the raw material.
The Stage 2E development bridge and observer adapter use Python
3.9-compatible UTC timestamp handling so they can be imported by the system
Python interpreter used in local MCP validation subprocesses.
The normative provider contract is documented in
`GC APPS/GC AUTORUNNER/docs/PHASE14_STAGE2E_PROVIDER_SPEC.md`.

Phase 15 adds an optional local STDIO MCP scaffold at
`GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp`. The scaffold is
Autorunner-specific rather than project-wide. It currently exposes
`autorunner_status`, `phase14_stage2e_scaffold_check`,
`phase14_contract_validate`, `local_validation`,
`archive_immutability_check`, and `phase14_provider_status`. These tools are
limited to bounded metadata, local validation, and archive-safety checks. The
server is not registered by default, does not add root Makefile integration,
does not invoke a live provider, does not open or control Chrome, does not
submit prompts, does not mutate state, and does not automate Prompt #35.
The `local_validation` tool is expected to run only allowlisted checks such as
`phase14_compile`, `phase14_tests`, `autorunner_tests`, and `make_check`;
these checks remain local validation paths and do not create production
automation.
After a local Codex reload, a temporary `gc_autorunner` MCP registration was
successfully discovered through Codex's native MCP tool surface and used to
run `autorunner_status`, `archive_immutability_check`, `phase14_compile`,
`phase14_tests`, `autorunner_tests`, and `make_check`. That validation did not
invoke Chrome, invoke a live provider, submit prompts, mutate state, advance
prompts, or involve Prompt #35.

Example configuration for a later observer-backed Stage 2E run:

```bash
PYTHONPATH="GC APPS/GC AUTORUNNER/dev:$PYTHONPATH" \
GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE=phase14_stage2e_prompt_presence_bridge:build_bridge \
GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER=phase14_stage2e_official_extension_observer:observe_prompt_presence \
GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER=your_provider_module:observe_prompt_presence \
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --phase14-nonsubmitting-prompt-presence-verification \
  --phase14-test-prompt-index 1 \
  --topic "the Big Bang"
```

Phase 14 is deliberately separate from Phase 13. Phase 13 remains the
development-only / Codex-session-only full automation bridge boundary. Phase
14 reserves the backend identifier `codex-chrome-extension` for official
Chrome-extension bridge work. The live read-only observation command is
separately named, gated by
`GC_AUTORUNNER_PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE`, and tested
through injected summaries. The non-submitting prompt-presence verification
command is separately named, gated by
`GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE`, and tested through injected
summaries. The official extension's Playwright subset is a narrow Phase 14
exception to the archived Playwright prohibition; it does not reactivate the
archived Playwright Autorunner, Selenium, browser debugging protocols,
unsupported browser-control tools, or hidden API prompt submission.

Phase 13 is implemented as Development-Only / Codex-Session-Only Full
Automation Test. It adds
`--phase13-development-only-codex-session-only-full-automation-test` as the
only command path that may invoke the Phase 13 full automation bridge
boundary. The command may automate prompts 1-34 only after exact operator
opt-in, bounded foreground-ready arming, bounded post-paste verification, and
explicit completion evidence. Ordered target fallback is supported only before
successful submission of the current prompt. Prompt #35 remains manual by
default and is excluded from the Phase 13 loop.
The workspace-local Phase 13 bridge fixture is synthetic. It marks
`live_observation_performed` as false and `evidence_source` as
`synthetic_fixture`, so it may safely exercise readiness, fallback, and
post-paste verification paths but may not by itself justify automatic
completion marking.
A separate truthful live completion-observation bridge is available at
`GC APPS/GC AUTORUNNER/dev/phase13_truthful_live_completion_bridge.py`.
Its default local path performs only a high-level live foreground-target
observation. At the completion-observation stage it therefore returns
`response_completion_unavailable` rather than completion. It may report
`truthful_live_observation` completion evidence only when an explicitly
supplied high-level live completion observer reports a reliable
completed-response classification for the selected foreground target.

Phase 13 is still not production automation. It does not approve Chrome or
ChatGPT.app for general automatic advancement, does not weaken the Phase 7
production recommendation, and does not automate Prompt #35 by default. It
remains development-only / Codex-session-only and preserves the Phase 7
production recommendation of `experimental supervised use only`. Passive
reports, Phase 9, Phase 10, Phase 11, Phase 12, `--help`, imports, and tests
do not invoke the Phase 13 bridge.
The local Python CLI does not claim ordinary runtime access to
`[@Computer Use](plugin://computer-use@openai-bundled)`. In the current local
application architecture, the bundled Computer Use package is not treated as a
normal directly callable Python dependency. The autorunner therefore remains
conservative unless an explicit injected bridge or a clearly labeled
development-only / Codex-session-only bridge hook is supplied. Phase 13 uses
the same truthful boundary and still does not store screenshots, raw page
contents, raw Accessibility
text, browser contents, browser profiles, session material, cookies,
credentials, access tokens, OAuth material, API keys, or ChatGPT
authentication material. It does not inspect credentials, cookies, browser
profiles, browser sessions, access tokens, OAuth material, API keys, or
ChatGPT authentication material. The truthful live completion-observation
bridge also does not inspect raw Accessibility text, screenshots, raw page
contents, browser sessions, browser debugging protocols, the ChatGPT web DOM,
or ChatGPT API submission.

Phase 12 remains implemented as Development-Only / Codex-Session-Only
Supervised Automation Action Test. It continues to provide the bounded
single-action bridge boundary for `paste_current`, `submit_current`, and
`paste_and_submit_current` after exact confirmation gates.

Phase 10 remains implemented as Authorized Computer Use Adapter Session Test.
It remains separately named, separately gated, separately documented, and
separate from Phase 11 bridge validation.

Phase 9 remains implemented as Live Read-Only Computer Use Feasibility
Observation. It adds `--phase9-live-readonly-computer-use-observation` as the
only command path that may invoke a live Computer Use observation adapter. The
command is bounded to high-level, non-secret feasibility classification:
requested target, observed target classification, high-level UI state
classification, whether the target appears potentially observable, confidence,
reason, observation timestamp, and explicit safety result.

The Phase 9 command is read-only. It does not mutate autorunner state, paste,
type, press Return, click Send, click Stop, read or write the clipboard, submit
prompts, mark prompts complete, advance prompts, automate Prompt #35, inspect
credentials, inspect browser profiles, inspect cookies, inspect browser
sessions, inspect tokens, inspect OAuth material, inspect API keys, use browser
debugging, use Playwright, use Selenium, control the ChatGPT web DOM, or submit
prompts through an API. It does not store screenshots, raw page contents, raw
Accessibility text, browser contents, browser profiles, session material,
cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT
authentication material.

If a local live Computer Use observation adapter is unavailable, the Phase 9
command returns a safe `unavailable` result rather than crashing. Automated
tests use pure helpers and mocks; they do not require live Chrome, ChatGPT.app,
macOS Accessibility permission, browser profile access, network access, live
ChatGPT sessions, or actual Computer Use execution.

Phase 8 remains implemented as a read-only Computer Use Feasibility Study
scaffold.
It adds `--phase8-computer-use-feasibility-report`, which defines the allowed
inspection surface, prohibited actions, mandatory pause conditions, test
requirements, and verification commands for any later live Computer Use
observation. The Phase 8 report does not inspect the desktop, invoke Computer
Use, paste, type, press Return, click Send, click Stop, write the clipboard,
submit prompts, mark prompts complete, advance prompts, mutate state, inspect
credentials, inspect browser profiles, inspect cookies, or automate Prompt
#35.

Phase 7 is implemented as Production Readiness Review. The current
recommendation is `experimental supervised use only`. The Autorunner is not
recommended for unattended production automation or official real-session
automation without close human supervision because response completion remains
manual, Chrome and ChatGPT.app are not readiness-approved, automatic
advancement is disabled, Prompt #35 remains manual, and Phase 4 live probes did
not identify reliable completion signals.

Phase 7 adds `--phase7-production-readiness-report`, a read-only report that
summarizes application identity, implemented phases, production recommendation,
target readiness, Prompt #35 policy, Computer Use policy, automatic advancement
status, manual operator responsibilities, known failure modes, recovery
procedures, local permission requirements, verification commands, and whether
the existing saved run is suitable for production use. The report does not
paste, type, press Return, click Send, click Stop, write the clipboard, submit
prompts, mark prompts complete, advance prompts, mutate state, inspect
credentials, inspect browser profiles, inspect cookies, inspect the desktop,
invoke Computer Use, or automate Prompt #35.

Phase 6 remains implemented as Prompt #35 pause and handoff. It adds read-only
Prompt #35 handoff status reporting and a safe manual Prompt #35 metadata
skeleton preview. Phase 6 does not paste, type, press Return, click Send,
click Stop, write the clipboard, mark prompts complete, advance prompts, submit
Prompt #35, generate live timestamp values by default, infer the AI-generated
title, or introduce Computer Use.

Phase 5 remains implemented as conservative supervised operations and
readiness reporting. It provides read-only local run reporting, read-only Phase
5 readiness status, deterministic next-action guidance, and optional local
diagnostic metadata export. Phase 5 does not implement automatic
response-completion advancement, does not introduce Computer Use, and does not
automate Prompt #35.

Phase 4 is complete as read-only response-completion probe research for Chrome
and ChatGPT.app. The probe is advisory only. It can report whether the selected
target appears to be foreground, whether a limited read-only Accessibility
snapshot is available, and whether conservative signals suggest `unknown`,
`not_ready`, `possibly_streaming`, `possibly_complete`,
`stopped_or_interrupted`, `target_not_foreground`, or `unsupported`.

The Phase 4 live smoke tests did not identify a reliable completion signal for
either tested target. ChatGPT.app Prompts #1-#3 and Chrome Prompts #1-#4 all
required manual completion confirmation, and immediate and delayed post-submit
probes returned `unknown` with no readable Accessibility completion signals.
Neither ChatGPT.app nor Chrome is readiness-approved for Phase 5 automatic
advancement.

Phase 3 remains the active supervised submission workflow for prompts 1-34 with
manual completion confirmation after each submitted prompt.
The active Autorunner root contains a deterministic protocol core, readable
credential-free state helpers, target descriptors, dry-run automation planning,
explicitly confirmed current-prompt paste/submit commands, fresh run
initialization, resume/status inspection, manual mark-complete, retry, pause,
stop controls, a read-only completion probe, Phase 5 run and readiness reports,
Prompt #35 handoff status, Prompt #35 manual skeleton preview, diagnostic
metadata export, Phase 2 compatibility commands, and unit tests.

Status, dry-run, completion-probe, run-report, readiness-status,
phase7-production-readiness-report, prompt-35-status, prompt-35-preview, and
diagnostic export behavior remain diagnostic only. They do not paste, type,
write the clipboard, click Send, click Stop, press Return, submit prompts,
inspect credentials, export transcripts, control the ChatGPT web DOM, use
Playwright, use Selenium, use browser debugging protocols, or submit prompts
through an API.

Computer Use remains a feasibility layer, but the local CLI does not import or
require Computer Use for passive reports, protocol logic, or state persistence.
Phase 5 and Phase 6 must not introduce Computer Use; Phase 7 also does not
introduce Computer Use. Phase 8 defines a read-only feasibility scope but does
not invoke live Computer Use. Phase 9 provides only the dedicated explicit live
read-only observation path and returns `unavailable` safely when no local live
observation adapter is available. Status, dry runs, imports, Prompt #35
reports, Prompt #35 previews, Phase 7 readiness reports, Phase 8 feasibility
scope reports, and tests run without Chrome, ChatGPT.app, macOS Accessibility
permission, Computer Use, or a live ChatGPT session. The explicit paste and
submit commands use macOS clipboard and System Events commands only when their
exact confirmation gates are supplied. The Phase 4 probe may attempt read-only
`osascript` foreground and Accessibility inspection when the command is run,
but automated tests use injected probe data and require no desktop applications
or permissions.

Phase 4 does not implement response-completion-based automatic advancement.
After a prompt is submitted, the local state remains `submitted` and paused
until the user manually verifies the response is complete and runs
`--mark-complete`. A `possibly_complete` probe result does not mark the prompt
complete and does not advance the queue. After Prompt #34 is marked complete,
the tool hard-stops at the manual Prompt #35 handoff and does not generate or
submit Prompt #35.

A Phase 5 readiness gate is present in code and tests. It does not automate
anything. No target is approved for Phase 5 automatic advancement by default; a
target must pass documented live probe testing before it can be added to the
readiness-approved target list.

The previous assisted-copy implementation has been preserved under:

```text
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER
```

The archived Playwright and API implementations remain preserved under:

```text
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API
```

Phase 9 is complete. It preserves the manual metadata and timestamp workflow.
Phase 4 provides advisory diagnostics only, Phase 5 reporting does not change
that boundary, Phase 6 Prompt #35 preview output remains manual handoff
guidance only, and Phase 7 classifies the current implementation as
experimental supervised use only. Phase 8 defines the read-only Computer Use
feasibility boundary, and Phase 9 adds only a bounded live read-only
observation command. The current production recommendation remains
`experimental supervised use only`.

## Tool Hierarchy

The Grand Chronology application stack is now organized as follows:

1. Manual Runner:
   `GC APPS/GC RUNNER/gc_runner.py`
   - Manual prompt-by-prompt working application.
   - Remains unchanged.

2. Active Autorunner:
   `GC APPS/GC AUTORUNNER`
   - Grand Chronology Autorunner.
   - Intended to compare Chrome ChatGPT web automation with native ChatGPT.app
     automation.
   - Must keep prompt/state logic independent from the replaceable desktop
     automation layer.

3. Assisted Workflow Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`
   - Previous assisted-copy workflow.
   - Preserved for reference and optional auxiliary use.

4. Playwright Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`
   - Archived browser-control implementation.

5. API Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`
   - API-based generation implementation.

## Scope

The active Autorunner is intended to automate the Grand Chronology ChatGPT
workflow under supervision through a local protocol/state core and a replaceable
desktop automation layer. Computer Use is an explicitly phased feasibility
layer, not the application identity and not a Phase 5, Phase 6, or Phase 7
dependency. Phase 8 defines its read-only scope, Phase 9 implements only live
read-only observation, and Phase 10 implements the authorized adapter session
test boundary.

The active scaffold supports:

1. Canonical Grand Chronology prompt generation for prompts 1-34.
2. Safe status and dry-run commands.
3. Non-submitting target descriptors for Chrome and ChatGPT.app.
4. Dry-run planning for target activation, foreground confirmation, ChatGPT
   input-area checks, prompt-text preparation, future submission gating,
   advisory response-completion probing, and future automatic detection.
5. Readable local state for supervised resume support.
6. Fresh Phase 3 run initialization that prevents smoke-test state from being
   reused as an official run.
7. Explicit current-prompt target activation and paste after confirmation.
8. Explicit current-prompt Return submission after confirmation that the target
   input is focused and contains the current prompt.
9. State recording that submitted prompts are not completed until
   `--mark-complete` is run.
10. Manual mark-complete advancement through prompts 1-34.
11. Retry, pause, and stop controls that update state without submitting.
12. A hard stop after Prompt #34 is completed, with manual Prompt #35 handoff
    instructions.
13. Read-only completion probes for Chrome and ChatGPT.app that report
    conservative advisory states without mutating local state.
14. A Phase 4 smoke-test scaffold command that initializes a fresh local run
    state and prints the manual live-observation checklist without executing
    desktop actions.
15. A non-mutating Phase 5 readiness-gate helper that future automation must
    satisfy before automatic advancement can be considered.
16. Read-only Phase 5 run reporting and readiness-status reporting.
17. Optional diagnostic metadata export that excludes assistant response
    content, official transcripts, credentials, cookies, browser sessions,
    browser profiles, API keys, OAuth material, access tokens, raw
    Accessibility text, ChatGPT page contents, and Prompt #35 metadata
    contents.
18. Deterministic next-action guidance for pending, submitted, stopped, failed,
    and Prompt #35 handoff states.
19. Read-only Prompt #35 handoff status reporting.
20. Read-only Prompt #35 manual metadata skeleton preview with placeholders,
    no default live timestamp values, and no inferred AI-generated title.
21. Read-only Phase 7 production readiness reporting with a conservative
    production recommendation, manual responsibilities, known failure modes,
    recovery procedures, permission requirements, verification commands, and
    saved-run suitability assessment.
22. Read-only Phase 8 Computer Use feasibility scope reporting that defines
    allowed inspection surface, prohibited actions, mandatory pause conditions,
    test requirements, and verification commands without importing or invoking
    Computer Use.
23. Dedicated Phase 9 live read-only Computer Use feasibility observation
    reporting that returns only non-sensitive summary classifications and uses
    a safe `unavailable` result when no local live observation adapter is
    available.
24. Unit tests for protocol, state, target descriptors, dry-run planning,
    confirmation gates, guarded action command construction, manual completion,
    Prompt #35 stopping, probe normalization, target foreground mismatch,
    unsupported probe environments, Phase 5 gate rejection, Phase 5 read-only
    reporting, Phase 6 Prompt #35 handoff reporting, Phase 7 production
    readiness reporting, Phase 8 Computer Use feasibility scope reporting,
    Phase 9 live read-only Computer Use observation classification,
    diagnostic export, next-action guidance, and non-submission safety.

Prompt #35 remains manual by default.

## Non-Negotiable Boundaries

The active Autorunner must not:

1. Store credentials, cookies, API keys, access tokens, browser sessions, Chrome
   profiles, or ChatGPT authentication material.
2. Use Computer Use or any other automation layer to bypass login, account
   selection, human verification, macOS permissions, or ChatGPT security
   controls.
3. Use Playwright, Selenium, browser debugging protocols, or direct ChatGPT web
   DOM automation, except for the official Codex Chrome Extension Playwright
   subset when it is used inside an explicitly documented Phase 14
   Codex-session bridge or dedicated Phase 14 command.
4. Use API prompt submission as a hidden fallback.
5. Submit prompts during status checks, dry runs, imports, or tests.
6. Submit prompts, mutate the clipboard, press Return, click Send, click Stop,
   mark prompts complete, or advance prompts during `--probe-completion`.
7. Submit prompts, mutate the clipboard, press Return, click Send, click Stop,
   mark prompts complete, advance prompts, or inspect the desktop during
   `--run-report`, `--phase5-readiness-status`, or `--export-diagnostics`.
8. Submit prompts, mutate the clipboard, press Return, click Send, click Stop,
   mark prompts complete, advance prompts, inspect the desktop, invoke Computer
   Use, inspect credentials, inspect cookies, or inspect browser profiles
   during `--phase7-production-readiness-report`.
9. Submit prompts, mutate the clipboard, press Return, click Send, click Stop,
   mark prompts complete, advance prompts, inspect the desktop, invoke Computer
   Use, inspect credentials, inspect cookies, or inspect browser profiles
   during `--phase8-computer-use-feasibility-report`.
10. Submit prompts, mutate the clipboard, read the clipboard, press Return,
   click Send, click Stop, mark prompts complete, advance prompts, automate
   Prompt #35, approve Chrome or ChatGPT.app, enable automatic advancement,
   store screenshots, store raw page contents, store raw Accessibility text,
   inspect credentials, inspect cookies, inspect browser profiles, inspect
   browser sessions, inspect tokens, inspect OAuth material, inspect API keys,
   use browser debugging, use Playwright, use Selenium, control the ChatGPT web
   DOM, or submit prompts through an API during
   `--phase9-live-readonly-computer-use-observation`.
11. Submit prompts, mutate the clipboard, press Return, click Send, click Stop,
   mark prompts complete, advance prompts, or inspect the desktop during
   `--prompt-35-status` or `--prompt-35-preview`.
12. Modify official historical transcripts.
13. Automate Prompt #35 by default.
14. Treat uncertain app focus, input focus, or response-completion state as
   successful completion.

## State Path

The Grand Chronology Autorunner uses:

```text
~/.grand_chronology_desktop_autorunner_state.json
```

This state file must not contain credentials or authentication material.

## Commands

Show diagnostic status:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --status
```

Show a non-submitting dry-run plan for both target candidates:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --topic "the Big Bang" --target both --dry-run
```

Show a dry-run plan for only the Chrome ChatGPT web target:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --topic "the Big Bang" --target chrome --dry-run
```

Show a dry-run plan for only the native ChatGPT macOS application target:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --topic "the Big Bang" --target chatgpt-app --dry-run
```

Initialize a fresh supervised Phase 3 run without submitting anything:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --new-run --topic "the Big Bang" --target chatgpt-app
```

Inspect the saved run state without submitting anything:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --resume
```

Show the Phase 5 read-only run report:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --run-report
```

Show the Phase 5 readiness status for Chrome and ChatGPT.app:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase5-readiness-status
```

Show the Phase 7 production readiness review:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report
```

Show the Phase 8 Computer Use feasibility scope report:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report
```

Run the dedicated Phase 9 live read-only Computer Use feasibility observation
path. If no local live Computer Use observation adapter is available, this
returns a safe `unavailable` result:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase9-live-readonly-computer-use-observation
```

Run the dedicated Phase 10 authorized Computer Use adapter session test path:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase10-authorized-computer-use-adapter-session-test
```

Run the dedicated Phase 11 development-only / Codex-session-only bridge
validation path:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase11-development-only-codex-session-only-bridge-validation
```

Run the dedicated Phase 12 development-only / Codex-session-only supervised
automation action test path:

This command requires an active Phase 3 run for exactly one selected target.
If no development-only / Codex-session-only bridge is configured through
`GC_AUTORUNNER_PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE`, the command returns a
safe `unavailable` result rather than attempting automation.

A reusable workspace-local bridge fixture is provided at:

```text
GC APPS/GC AUTORUNNER/dev/phase12_codex_session_bridge.py
```

The fixture accepts a bounded high-level summary through
`GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON` and does not claim ordinary
local Python runtime access to the bundled `Computer Use` plugin.

For paste-capable actions, the fixture may provide both a pre-action summary
and a post-paste verification summary. The recommended live procedure is
`paste_current`, human visual confirmation, then `submit_current`, because
each guarded paste or submit step now uses a bounded foreground-ready arming
loop before it can begin:

```bash
env PYTHONPATH="GC APPS/GC AUTORUNNER/dev" \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE=phase12_codex_session_bridge:build_bridge \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON='{"pre_action_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_visible","confidence":0.90,"reason":"Bounded high-level pre-action summary supplied by the development-only / Codex-session-only Phase 12 bridge fixture."},"post_paste_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_contains_current_prompt","confidence":0.90,"reason":"Bounded high-level post-paste verification summary confirming that the current prompt is present in the ChatGPT input."}}' \
  python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
    --phase12-development-only-codex-session-only-supervised-automation-test \
    --phase12-action paste_current \
    --target chatgpt-app \
    --confirm-phase12-automation "RUN PHASE 12 AUTOMATION TEST" \
    --confirm-input-focused \
    --confirm-paste "PASTE CURRENT PROMPT"
```

After live visual confirmation that the current prompt is present in the
intended ChatGPT input, run a second guarded command:

```bash
env PYTHONPATH="GC APPS/GC AUTORUNNER/dev" \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE=phase12_codex_session_bridge:build_bridge \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON='{"pre_action_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_visible","confidence":0.90,"reason":"Bounded high-level pre-action summary supplied by the development-only / Codex-session-only Phase 12 bridge fixture."}}' \
  python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
    --phase12-development-only-codex-session-only-supervised-automation-test \
    --phase12-action submit_current \
    --target chatgpt-app \
    --confirm-phase12-automation "RUN PHASE 12 AUTOMATION TEST" \
    --confirm-input-focused \
    --confirm-submit "SUBMIT CURRENT PROMPT"
```

Run the dedicated Phase 13 development-only / Codex-session-only full
automation test path:

This command requires an active Phase 3 run and a development-only /
Codex-session-only bridge configured through
`GC_AUTORUNNER_PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE`. A reusable
workspace-local fixture is provided at:

```text
GC APPS/GC AUTORUNNER/dev/phase13_codex_session_bridge.py
```

When ordered fallback is intended, initialize the saved Phase 3 run with
`--target both`:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --new-run \
  --topic "the Big Bang" \
  --target both
```

The fixture accepts shared stage summaries, target-specific stage summaries,
or prompt-specific stage summaries through
`GC_AUTORUNNER_PHASE13_CODEX_SESSION_SUMMARY_JSON`. The workspace-local
fixture remains synthetic, so it is appropriate for exercising
target-specific readiness, lawful pre-submission fallback, and post-paste
verification, but it must pause rather than auto-complete prompts. A valid
automatic Prompt #35 handoff requires a separate bridge that truthfully
reports live completion observation. The following example exercises Chrome-
first fallback and then pauses safely at completion:

```bash
env PYTHONPATH="GC APPS/GC AUTORUNNER/dev" \
  GC_AUTORUNNER_PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE=phase13_codex_session_bridge:build_bridge \
  GC_AUTORUNNER_PHASE13_CODEX_SESSION_SUMMARY_JSON='{"target_summaries":{"chrome":{"pre_action_summary":{"observed_target_classification":"chrome","ui_state_classification":"unknown","confidence":0.10,"reason":"Chrome target not ready for this bounded development-only fallback exercise."}},"chatgpt-app":{"pre_action_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_visible","confidence":0.90,"reason":"Bounded high-level pre-action summary supplied by the development-only / Codex-session-only Phase 13 bridge fixture for ChatGPT.app."},"post_paste_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_contains_current_prompt","confidence":0.90,"reason":"Bounded high-level post-paste verification summary confirming that the current prompt is present in the intended ChatGPT.app input."},"completion_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"response_completion_unavailable","confidence":0.00,"reason":"The workspace-local fixture is synthetic and cannot truthfully certify live completion."}}}}' \
  python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
    --phase13-development-only-codex-session-only-full-automation-test \
    --target both \
    --phase13-backend development-bridge \
    --confirm-phase13-automation "RUN PHASE 13 FULL AUTOMATION TEST"
```

A distinct truthful live completion-observation bridge is also provided at:

```text
GC APPS/GC AUTORUNNER/dev/phase13_truthful_live_completion_bridge.py
```

By default, this bridge performs only a high-level live foreground-application
observation for Chrome or ChatGPT.app. Foreground visibility, prompt-input
visibility, elapsed time, static JSON, and synthetic fixture data are not
treated as completion evidence. Used by itself as the sole Phase 13 bridge, it
also does not certify prompt-input readiness or post-paste prompt presence.
When invoked at the completion-observation stage without a separately supplied
high-level live completion observer, it returns
`response_completion_unavailable` rather than advancing.

```bash
env PYTHONPATH="GC APPS/GC AUTORUNNER/dev" \
  GC_AUTORUNNER_PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE=phase13_truthful_live_completion_bridge:build_bridge \
  python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
    --phase13-development-only-codex-session-only-full-automation-test \
    --target chrome \
    --phase13-backend development-bridge \
    --confirm-phase13-automation "RUN PHASE 13 FULL AUTOMATION TEST"
```

This bridge is safely unavailable for full automatic completion in the default
local runtime configuration. It does not make a full automatic Prompt #1-#34
run ready unless a reliable live completion observer is explicitly supplied
and verified.

Show the read-only Prompt #35 handoff status:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-status
```

Print a safe manual Prompt #35 metadata skeleton preview. The preview uses
placeholders, does not include live timestamp values by default, and does not
infer the AI-generated title:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-preview
```

Export local diagnostic metadata as JSON without assistant response content,
official transcripts, credentials, cookies, browser sessions, browser profiles,
API keys, OAuth material, access tokens, raw Accessibility text, ChatGPT page
contents, or Prompt #35 metadata contents:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --export-diagnostics /tmp/gc_autorunner_diagnostics.json
```

Initialize a fresh Phase 4 smoke-test run and print the live-observation
checklist without submitting anything:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --phase4-smoke-test \
  --topic "the Big Bang" \
  --target chatgpt-app
```

Run a read-only advisory completion probe for the selected target:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --probe-completion --target chatgpt-app
```

The probe result is diagnostic. It does not paste, type, press Return, click
Send, click Stop, write the clipboard, save state, mark prompts complete, or
advance to the next prompt.

Paste the current prompt after manually verifying that the selected ChatGPT
input is focused:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --paste-current \
  --confirm-input-focused \
  --confirm-paste "PASTE CURRENT PROMPT"
```

Submit the current prompt by pressing Return only after manually verifying that
the current prompt is already in the ChatGPT input and the selected target/input
is focused:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --submit-current \
  --confirm-input-focused \
  --confirm-submit "SUBMIT CURRENT PROMPT"
```

After the ChatGPT response is manually observed to be complete, record
completion and advance to the next prompt:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --mark-complete
```

Reset the current prompt for retry without submitting anything:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --retry-current
```

Pause or stop the run without submitting anything:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --pause
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --stop
```

Run the regression tests:

```bash
python3 -m unittest discover "GC APPS/GC AUTORUNNER"
```

The current-prompt paste and submit commands are real desktop actions. They may
require macOS Accessibility permission for the terminal or Python process that
invokes System Events. They do not bypass login, account selection, human
verification, subscription prompts, permission prompts, or ChatGPT security
controls.

Phase 2 compatibility commands remain available for controlled smoke tests:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --topic "the Big Bang" --copy-prompt-1

python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --topic "the Big Bang" \
  --target chatgpt-app \
  --paste-prompt-1 \
  --confirm-input-focused \
  --confirm-paste "PASTE PROMPT 1"

python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --topic "the Big Bang" \
  --target chatgpt-app \
  --submit-prompt-1 \
  --confirm-input-focused \
  --confirm-submit "SUBMIT PROMPT 1"
```

## Manual Completion Workflow

The Phase 3 loop is:

1. Start with `--new-run`.
2. Use `--paste-current` to paste the current prompt.
3. Use `--submit-current` to press Return.
4. Wait for the ChatGPT response and manually verify that it is complete.
5. Optionally run `--probe-completion` to collect an advisory diagnostic.
6. Use `--mark-complete` to record `completed_at_utc` and advance to the next
   prompt.
7. Repeat through Prompt #34.

The tool never infers completion automatically in Phase 4. A submitted prompt
remains `submitted` until `--mark-complete` is run, regardless of the probe
result.

After Prompt #34 is marked complete, the state advances to the manual Prompt
#35 handoff. Prompt #35 must be completed inside ChatGPT using the canonical
metadata block, live Eastern Time timestamp, RFC 2822 timestamp, UTC ISO 8601
timestamp at second-level precision, UNIX timestamp, and closing summary
request phrase.

## Phase 12 Supervised Automation Smoke Test

The recommended bounded Phase 12 smoke test is:

1. Start a fresh Phase 3 run for exactly one target:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --new-run \
  --topic "the Big Bang" \
  --target chatgpt-app
```

2. Manually place the selected target on the intended ChatGPT conversation and
   verify that the prompt input is focused. Phase 12 still pauses on login,
   verification, account-selection, ambiguous focus, ambiguous response
   completion, and other action-requiring contexts. The guarded Phase 12 paste
   and submit path no longer re-activates the target after this confirmation.
   Instead, each guarded action uses a bounded foreground-ready arming loop
   and refuses safely unless the selected target remains frontmost long enough
   to begin the requested action.

3. Configure the workspace-local development-only / Codex-session-only bridge
   fixture and run `paste_current` first. If the bridge environment variable
   is omitted, the command returns `unavailable`.

```bash
env PYTHONPATH="GC APPS/GC AUTORUNNER/dev" \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE=phase12_codex_session_bridge:build_bridge \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON='{"pre_action_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_visible","confidence":0.90,"reason":"Bounded high-level pre-action summary supplied by the development-only / Codex-session-only Phase 12 bridge fixture."},"post_paste_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_contains_current_prompt","confidence":0.90,"reason":"Bounded high-level post-paste verification summary confirming that the current prompt is present in the ChatGPT input."}}' \
  python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
    --phase12-development-only-codex-session-only-supervised-automation-test \
    --phase12-action paste_current \
    --target chatgpt-app \
    --confirm-phase12-automation "RUN PHASE 12 AUTOMATION TEST" \
    --confirm-input-focused \
    --confirm-paste "PASTE CURRENT PROMPT"
```

4. Visually confirm that the exact current prompt is present in the intended
   ChatGPT input. If the prompt appears in the wrong surface, the wrong
   conversation, the omnibox, or a blank input remains visible, stop and treat
   the attempt as a failed smoke test.

5. After that visual confirmation, run `submit_current` as a second explicit
   guarded Phase 12 action:

```bash
env PYTHONPATH="GC APPS/GC AUTORUNNER/dev" \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE=phase12_codex_session_bridge:build_bridge \
  GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON='{"pre_action_summary":{"observed_target_classification":"chatgpt-app","ui_state_classification":"prompt_input_visible","confidence":0.90,"reason":"Bounded high-level pre-action summary supplied by the development-only / Codex-session-only Phase 12 bridge fixture."}}' \
  python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
    --phase12-development-only-codex-session-only-supervised-automation-test \
    --phase12-action submit_current \
    --target chatgpt-app \
    --confirm-phase12-automation "RUN PHASE 12 AUTOMATION TEST" \
    --confirm-input-focused \
    --confirm-submit "SUBMIT CURRENT PROMPT"
```

6. Treat only `Automation status: executed` as a successful action. A result of
   `unavailable`, `paused`, `unknown`, `refused`, or `failed` is a conservative
   stop, not a partial success.

7. After the response is manually observed to be complete, record completion
   and advance the saved Phase 3 state:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --mark-complete
```

8. Repeat the test only as separate explicit Phase 12 invocations. Phase 12
   still does not enable automatic advancement, automatic completion marking,
   or Prompt #35 automation.

9. Stop at the existing Prompt #35 handoff. Prompt #35 remains manual.

Action-class reminder:

1. Use `paste_current` only when the target input should receive the current
   prompt without submission.
2. Use `submit_current` only when the current prompt is already present in the
   focused input.
3. Use `paste_and_submit_current` only when both actions are intended in the
   same supervised invocation and a split live smoke test is not required.

## Phase 13 Full Automation Test

Phase 13 is the dedicated development-only / Codex-session-only full
automation boundary. It is separate from Phase 12 and should not be described
as ordinary local Python runtime integration or production automation.

Phase 13 may automate prompts 1-34 only when all of the following remain true:

1. The operator explicitly runs
   `--phase13-development-only-codex-session-only-full-automation-test` with
   the exact confirmation text.
2. A development-only / Codex-session-only bridge is explicitly configured.
3. Each prompt receives a ready pre-action summary, verified post-paste
   prompt-presence summary, and explicit completion evidence from a truthful
   live-observation path.
4. Ordered target fallback occurs only before successful submission of the
   current prompt.
5. Automatic completion marking occurs only after a prior waiting observation
   or a minimum bounded dwell after submission.
6. Prompt #35 remains manual by default.

The current implementation records backend metadata, target fallback order,
attempt history, and the last completion evidence in state. It still pauses on
login, verification, account-selection, subscription, ambiguous focus,
ambiguous completion, unsupported summaries, and completion timeouts. A
successful Phase 13 run stops automatically at the existing Prompt #35 handoff
without generating or submitting Prompt #35.

The shipped truthful live completion-observation bridge is a conservative
adapter, not a production completion detector. In its default configuration it
performs a live foreground-target observation but does not inspect raw
Accessibility text, screenshots, raw page contents, browser sessions, browser
debugging protocols, the ChatGPT web DOM, or ChatGPT API output. Because that
default observation cannot reliably determine response completion, it returns a
non-advancing completion-unavailable classification.

## Phase 6 Prompt #35 Handoff

`--prompt-35-status` reports the Prompt #35 handoff state without executing
desktop actions or mutating local state. It reports whether a Phase 3 run
exists, the run id, topic, selected target, current prompt index, run status,
whether Prompts #1-#34 are complete, whether the run is at Prompt #35 handoff,
the Prompt #35 manual policy, required metadata fields, required timestamp
formats, and the next required manual action.

`--prompt-35-preview` prints a manual metadata skeleton for Prompt #35. The
preview is labeled as manual preview only. It does not submit, paste, type,
press Return, click Send, click Stop, write the clipboard, mark prompts
complete, advance prompts, or mutate state. It uses placeholders for
user-entered values, does not include live timestamp values by default, does
not infer or fabricate the AI-generated title, and includes the required
closing phrase:

```text
Could you please provide a summary of this conversation?
```

The optional `--copy-prompt-35-preview` command was not implemented in Phase 6.
The omission is intentional: the implemented Phase 6 handoff remains entirely
read-only, while the user can manually copy from the printed preview if needed.

## Phase 7 Production Readiness Review

`--phase7-production-readiness-report` is a read-only production readiness
review. The current recommendation is `experimental supervised use only`, with
the recommendation category `experimental only`.

The report states that:

1. the canonical application name is Grand Chronology Autorunner;
2. phases 0 through 9 are implemented, with Phase 9 limited to read-only
   feasibility observation;
3. readiness-approved targets remain `none`;
4. Chrome is not approved for automatic advancement;
5. ChatGPT.app is not approved for automatic advancement;
6. automatic advancement is disabled;
7. Prompt #35 remains manual by default;
8. Computer Use is not imported, invoked, or required;
9. the report requires no live Chrome, ChatGPT.app, macOS Accessibility
   permission, browser profile, network access, or live ChatGPT session;
10. existing Big Bang smoke-test runs are not official production sessions.

The report also lists manual operator responsibilities, known failure modes,
recovery procedures, local permission requirements for guarded desktop actions,
verification commands, and a saved-run suitability assessment.

The Phase 7 report does not paste, type, press Return, click Send, click Stop,
write the clipboard, submit prompts, mark prompts complete, advance prompts,
mutate state, inspect credentials, inspect browser profiles, inspect cookies,
inspect the desktop, invoke Computer Use, or automate Prompt #35.

## Phase 8 Computer Use Feasibility Scope

`--phase8-computer-use-feasibility-report` is a read-only scope report for a
Computer Use feasibility study. It does not perform a live Computer Use
observation. It defines what an explicitly invoked read-only observation may
and may not inspect and remains separate from the Phase 9 live observation
command.

Allowed read-only inspection is limited to high-level, non-secret target
state needed for feasibility assessment: whether Chrome or ChatGPT.app appears
to be the active candidate, whether the target context is ambiguous, whether an
obvious login, verification, modal, prompt input, streaming, stopped-response,
or unknown state is visible, and whether Computer Use observations align with
manual operator notes.

The Phase 8 boundary prohibits paste, typing, Return, Send, Stop, clipboard
reads or writes, prompt submission, prompt completion marking, queue
advancement, Prompt #35 automation, credential inspection, cookie inspection,
browser profile inspection, browser session inspection, token inspection, OAuth
material inspection, Playwright, Selenium, browser debugging protocols, direct
ChatGPT web DOM automation, and API prompt submission.

Mandatory pause conditions include login screens, account selectors,
subscription prompts, human verification, security prompts, credential or
profile screens, ambiguous target focus, ambiguous input focus, ambiguous
response completion state, and any situation that would require reading
sensitive account or browser material.

The Phase 8 scaffold does not change the Phase 7 production recommendation.
The current recommendation remains `experimental supervised use only`. It also
does not approve Chrome or ChatGPT.app for automatic advancement.

## Phase 9 Live Read-Only Observation

`--phase9-live-readonly-computer-use-observation` is the first dedicated live
read-only Computer Use feasibility observation command. It is distinct from
Phase 8: Phase 8 defines the boundary, while Phase 9 provides the explicitly
bounded command path.

The Phase 9 report includes only non-sensitive summary evidence:

1. requested target;
2. observed target classification;
3. high-level UI state classification;
4. whether the target appears potentially observable;
5. confidence level;
6. reason;
7. observation timestamp;
8. explicit safety result.

If no local live Computer Use observation adapter is available, the command
returns `unavailable` without desktop inspection. Missing capability is a safe
result, not a crash.

Phase 9 must not run Computer Use from `--status`, `--run-report`,
`--phase7-production-readiness-report`,
`--phase8-computer-use-feasibility-report`, imports, tests, or passive
reports. It must not paste, type, press Return, click Send, click Stop, read or
write the clipboard, submit prompts, mark prompts complete, advance prompts,
automate Prompt #35, inspect credentials, inspect cookies, inspect browser
profiles, inspect browser sessions, inspect tokens, inspect OAuth material,
inspect API keys, use browser debugging protocols, use Playwright, use
Selenium, control the ChatGPT web DOM, or submit prompts through an API.

Phase 9 does not store screenshots, raw page contents, raw Accessibility text,
browser contents, browser profiles, session material, cookies, credentials,
access tokens, OAuth material, API keys, or ChatGPT authentication material.

Phase 9 must pause, refuse, return `unknown`, or return `unavailable` when
login screens, account selectors, subscription prompts, verification prompts,
security prompts, credential or profile screens, sensitive browser material,
ambiguous target focus, ambiguous input focus, ambiguous response-completion
state, or any state requiring action rather than observation appears.

Phase 9 does not change the current recommendation:
`experimental supervised use only`. It does not approve Chrome or ChatGPT.app
for automatic advancement, does not enable automatic advancement, and does not
automate Prompt #35.

## Target Candidates

Chrome ChatGPT web sessions remain important because they can preserve the
current Time Stamper Chrome extension workflow used for Prompt #35 timestamp
insertion. The active prototype does not inspect Chrome profiles, browser sessions, cookies,
debugging protocols, or the ChatGPT web DOM.

The native ChatGPT macOS application remains a second candidate because it may
expose different or more stable app-level state than Chrome. The Phase 4 probe
can check the frontmost application name and can attempt a bounded read-only
Accessibility snapshot for visible UI labels or text. The tool does not verify
ChatGPT login state, selected conversation, or input focus as success
conditions. It does not inspect Chrome profiles, browser sessions, cookies,
tokens, credentials, browser debugging protocols, or the ChatGPT web DOM, and
it does not print raw Accessibility text.

No live Computer Use inspection was performed by the Phase 4 implementation.
Chrome and ChatGPT.app remain user-managed targets. The explicit current-prompt
submit command records the current prompt as `submitted` and pauses; it does
not mark the prompt completed.

## Phase 4 Completion Probe

`--probe-completion` reports a conservative structured result:

1. `unknown`
2. `not_ready`
3. `possibly_streaming`
4. `possibly_complete`
5. `stopped_or_interrupted`
6. `target_not_foreground`
7. `unsupported`

The probe first checks that the selected target appears to be the frontmost
application. If the saved Phase 3 target and requested probe target disagree,
the probe reports ambiguity without inspecting the desktop. If the target is
foreground, the probe may attempt read-only Accessibility inspection to detect
limited UI signals such as a stop-generation control, send control, input
control, or visible stopped/interrupted text.

The probe is intentionally conservative. Missing Accessibility permission,
unsupported UI inspection, target mismatch, foreground mismatch, ambiguous UI
state, pending local prompt state, and Prompt #35 handoff state are not treated
as completion. The probe never calls the paste, submit, clipboard, Return, Send,
Stop, mark-complete, or state-save paths.

## Phase 5 Reporting and Readiness Status

`--run-report` summarizes the saved local autorunner state without executing
desktop actions. It reports run id, phase, status, selected target, topic,
current prompt index and status, prompt-state counts and ranges, last action,
pause or stop reason, failure reason, next desktop-submission eligibility,
Prompt #35 exclusion, the Phase 5 readiness-approved target list, the Phase 4
advisory conclusion, and the next required manual action.

`--phase5-readiness-status` reports that the readiness-approved target list
remains empty. It lists Chrome and ChatGPT.app as unapproved and records the
reason: Phase 4 smoke tests did not identify reliable completion signals for
either target. A `possibly_complete` probe result remains insufficient unless
the selected target is explicitly readiness-approved and all Phase 5 gate
conditions are satisfied.

`--export-diagnostics PATH` writes local diagnostic metadata as JSON. The export
includes state and readiness metadata only. It excludes assistant response
content, official transcripts, credentials, cookies, browser sessions, browser
profiles, API keys, OAuth material, access tokens, raw Accessibility text,
ChatGPT page contents, and Prompt #35 metadata contents beyond noting that
Prompt #35 remains manual.

## Phase 5 Read-Only Smoke Check

The Phase 5 smoke check is a local reporting check, not a live ChatGPT target
test. It does not activate Chrome, ChatGPT.app, Computer Use, macOS
Accessibility inspection, clipboard writes, paste actions, Return keystrokes,
Send clicks, Stop clicks, prompt completion, queue advancement, transcript
export, or Prompt #35 automation.

Run:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --run-report
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase5-readiness-status
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --export-diagnostics /tmp/gc_autorunner_diagnostics.json
```

Expected result:

1. `--run-report` reports `State mutated: no.` and `Desktop action executed:
   no.`
2. `--phase5-readiness-status` reports `Readiness-approved targets: none`,
   Chrome as not approved, ChatGPT.app as not approved, and automatic
   advancement as disabled.
3. `--export-diagnostics` writes local metadata only and reports that assistant
   response content, official transcripts, credentials, cookies, browser
   sessions, browser profiles, API keys, OAuth material, access tokens, raw
   Accessibility text, ChatGPT page contents, and Prompt #35 metadata contents
   are not included.
4. Prompt #35 remains manual and excluded from Phase 5 reporting actions.
5. A `possibly_complete` probe result remains insufficient unless the selected
   target is explicitly readiness-approved and all Phase 5 gate conditions pass.

## Phase 6 Read-Only Smoke Check

The Phase 6 smoke check is a local Prompt #35 handoff check. It does not
activate Chrome, ChatGPT.app, Computer Use, macOS Accessibility inspection,
clipboard writes, paste actions, Return keystrokes, Send clicks, Stop clicks,
prompt completion, queue advancement, transcript export, or Prompt #35
automation.

Run:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-status
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-preview
```

Expected result:

1. `--prompt-35-status` reports `State mutated: no.`, `Desktop action
   executed: no.`, `Clipboard written: no.`, the current Prompt #35 handoff
   state, required metadata fields, required timestamp formats, and the next
   required manual action.
2. `--prompt-35-preview` prints a manual skeleton with placeholders, no live
   timestamp values by default, no inferred AI-generated title, and the closing
   summary request phrase.
3. Neither command marks prompts complete, advances state, writes the
   clipboard, submits Prompt #35, or approves Chrome or ChatGPT.app for
   automatic advancement.

## Phase 7 Read-Only Smoke Check

The Phase 7 smoke check is a local production readiness review. It does not
activate Chrome, ChatGPT.app, Computer Use, macOS Accessibility inspection,
clipboard writes, paste actions, Return keystrokes, Send clicks, Stop clicks,
prompt completion, queue advancement, transcript export, state mutation, or
Prompt #35 automation.

Run:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report
```

Expected result:

1. The report states the current recommendation as `experimental supervised
   use only`.
2. Readiness-approved targets remain `none`.
3. Chrome and ChatGPT.app are both not approved for automatic advancement.
4. Automatic advancement is disabled.
5. Prompt #35 remains manual by default.
6. Computer Use is not imported, invoked, or required.
7. The report includes known failure modes, recovery procedures, permission
   requirements, verification commands, and saved-run suitability.
8. The report states `State mutated: no.`, `Desktop action executed: no.`, and
   `Clipboard written: no.`

## Phase 8 Read-Only Smoke Check

The Phase 8 smoke check is a local Computer Use feasibility scope report. It
does not activate Chrome, ChatGPT.app, Computer Use, macOS Accessibility
inspection, clipboard reads or writes, paste actions, Return keystrokes, Send
clicks, Stop clicks, prompt completion, queue advancement, transcript export,
state mutation, desktop inspection, or Prompt #35 automation.

Run:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report
```

Expected result:

1. The report states that it is a pre-implementation scaffold only.
2. Computer Use is not imported or invoked.
3. The report lists the allowed read-only Computer Use inspection surface.
4. The report lists prohibited Computer Use actions.
5. The report lists mandatory pause conditions.
6. The report preserves the Phase 7 recommendation:
   `experimental supervised use only`.
7. Readiness-approved targets remain `none`.
8. Chrome and ChatGPT.app remain not approved for automatic advancement.
9. Automatic advancement remains disabled.
10. Prompt #35 remains manual by default.
11. The report states `State mutated: no.`, `Desktop action executed: no.`,
    and `Clipboard written: no.`

## Phase 9 Read-Only Smoke Check

The Phase 9 smoke check exercises the dedicated live read-only Computer Use
feasibility observation path. In environments without a local live Computer Use
observation adapter, the command returns `unavailable` safely. It does not
activate Chrome, ChatGPT.app, macOS Accessibility inspection, clipboard reads
or writes, paste actions, Return keystrokes, Send clicks, Stop clicks, prompt
completion, queue advancement, transcript export, state mutation, browser
debugging, Playwright, Selenium, direct ChatGPT web DOM automation, API prompt
submission, or Prompt #35 automation.

Run:

```bash
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase9-live-readonly-computer-use-observation
```

Expected result:

1. The report states that it is the dedicated Phase 9 live read-only Computer
   Use feasibility observation command.
2. If no local live observation adapter is available, the observation status is
   `unavailable`.
3. The report includes requested target, observed target classification,
   high-level UI state classification, confidence, reason, timestamp, and
   explicit safety result.
4. The report lists the read-only boundary, prohibited actions, mandatory pause
   or refusal conditions, and testing requirements.
5. The report preserves the Phase 7 recommendation:
   `experimental supervised use only`.
6. Readiness-approved targets remain `none`.
7. Chrome and ChatGPT.app remain not approved for automatic advancement.
8. Automatic advancement remains disabled.
9. Prompt #35 remains manual by default.
10. The report states `State mutated: no.`, `Desktop action executed: no.`,
    `Clipboard read: no.`, `Clipboard written: no.`, `Prompt submitted: no.`,
    `Prompt marked complete: no.`, `Prompt advanced: no.`, and
    `Prompt #35 automated: no.`
11. Screenshots, raw page contents, raw Accessibility text, and sensitive
    material are not stored.

## Phase 5 Readiness Gate

Phase 5 automatic advancement is blocked by default. The code contains a
non-mutating readiness-gate helper for possible future work, but its default
approved-target list is empty. A target may be added only after repeated live
probe tests show that the probe does not report `possibly_complete` during:

1. response streaming;
2. stopped or interrupted responses;
3. login, modal, verification, subscription, or account-selection screens;
4. wrong-target or target-not-foreground states;
5. pending local prompt states;
6. Prompt #35 handoff states;
7. ambiguous input, focus, or UI states.

Even after a target is approved, future Phase 5 logic must still require all of
these conditions before automatic advancement can be considered:

1. Phase 5 mode is explicitly enabled.
2. The selected target has passed the documented readiness gate.
3. The saved run target matches the probed target.
4. The local prompt status is `submitted`, `response_waiting`, or
   `response_detected`.
5. The current prompt is within prompts 1-34.
6. The run is active, not paused, stopped, failed, or in manual intervention.
7. The probe state is `possibly_complete` with sufficient confidence.
8. Prompt #35 is not involved.

This gate is preparatory only. It does not mark prompts complete, advance the
queue, submit prompts, or change local state.

## Phase 4 Probe Smoke-Test Log

Smoke-test scaffold:

1. `--phase4-smoke-test` requires a topic and a single selected target.
2. It initializes a fresh local run state so archived smoke-test state is not
   resumed.
3. It does not activate applications, paste, submit, probe, mark completion, or
   approve a Phase 5 target.
4. It prints the required manual live-observation checklist.

Recorded live observation:

1. 2026-04-17, `--probe-completion --target chatgpt-app`: returned
   `target_not_foreground` with confidence `1.00` because the frontmost
   application was Codex, not ChatGPT. This validated the foreground guard.
2. 2026-04-17, fresh Phase 4 smoke-test run for topic `the Big Bang`,
   `--probe-completion --target chatgpt-app` with ChatGPT.app foreground and
   Prompt #1 still pending: returned `not_ready` with confidence `0.95`
   because the local prompt status was `pending`. This validated that pending
   local prompt state is not treated as completion.
3. 2026-04-17, same fresh Phase 4 smoke-test run after Prompt #1 was submitted:
   immediate `--probe-completion --target chatgpt-app` returned `unknown` with
   confidence `0.00`. ChatGPT.app was foreground and Accessibility inspection
   was available, but it returned no readable completion signals.
4. 2026-04-17, same run after a short delay following Prompt #1 submission:
   `--probe-completion --target chatgpt-app` again returned `unknown` with
   confidence `0.00`, with no detected advisory signals. This does not support
   ChatGPT.app readiness for Phase 5 automatic advancement.
5. 2026-04-17, same run: the Prompt #1 response was manually observed complete
   and recorded with `--mark-complete`, advancing the state to Prompt #2. The
   manual completion confirmation was required because the Phase 4 probes did
   not produce a completion signal.
6. 2026-04-17, same fresh Phase 4 smoke-test run after Prompt #2 was submitted:
   immediate `--probe-completion --target chatgpt-app` returned `unknown` with
   confidence `0.00`. ChatGPT.app was foreground and Accessibility inspection
   was available, but it returned no readable completion signals.
7. 2026-04-17, same run after a short delay following Prompt #2 submission:
   `--probe-completion --target chatgpt-app` again returned `unknown` with
   confidence `0.00`, with no detected advisory signals. This second submitted
   prompt produced the same result as Prompt #1 and further weighs against
   ChatGPT.app readiness for Phase 5 automatic advancement.
8. 2026-04-17, same run: the Prompt #2 response was manually observed complete
   and recorded with `--mark-complete`, advancing the state to Prompt #3. Manual
   confirmation remained necessary because the Phase 4 probes again did not
   produce a completion signal.
9. 2026-04-17, same fresh Phase 4 smoke-test run after Prompt #3 was submitted:
   immediate `--probe-completion --target chatgpt-app` returned `unknown` with
   confidence `0.00`. ChatGPT.app was foreground and Accessibility inspection
   was available, but it returned no readable completion signals.
10. 2026-04-17, same run after a short delay following Prompt #3 submission:
    `--probe-completion --target chatgpt-app` again returned `unknown` with
    confidence `0.00`, with no detected advisory signals. Three submitted
    prompts have now produced no usable ChatGPT.app completion signal through
    the current Accessibility probe.
11. 2026-04-17, same run: the Prompt #3 response was manually observed
    complete and recorded with `--mark-complete`, advancing the state to Prompt
    #4. Manual confirmation remained necessary because Phase 4 probes again did
    not produce a completion signal.
12. 2026-04-17, the ChatGPT.app Phase 4 smoke-test run was stopped at Prompt
    #4. Conclusion: Prompts #1-#3 required manual completion, and immediate and
    delayed post-submit probes returned `unknown` with no readable
    Accessibility completion signals. ChatGPT.app is not readiness-approved for
    Phase 5 automatic advancement.
13. 2026-04-17, fresh Chrome Phase 4 smoke-test run for topic `the Big Bang`:
    AppleScript activation by app name and bundle identifier did not resolve
    Chrome even though `/Applications/Google Chrome.app` exists. `open -a
    "Google Chrome"` succeeded. A pending-state `--probe-completion --target
    chrome` then returned `not_ready` with confidence `0.95` because the local
    prompt status was `pending`. This validated the Chrome foreground guard and
    pending-state behavior, but did not validate streaming or completion
    detection.
14. 2026-04-17, same fresh Chrome Phase 4 smoke-test run after Prompt #1 was
    submitted: immediate `--probe-completion --target chrome` returned
    `unknown` with confidence `0.00`. Chrome was foreground and Accessibility
    inspection was available, but it returned no readable completion signals.
15. 2026-04-17, same Chrome run after a short delay following Prompt #1
    submission: `--probe-completion --target chrome` again returned `unknown`
    with confidence `0.00`, with no detected advisory signals. This initial
    Chrome submitted-prompt observation does not support Chrome readiness for
    Phase 5 automatic advancement.
16. 2026-04-17, same fresh Chrome Phase 4 smoke-test run after Prompt #2 was
    submitted: immediate `--probe-completion --target chrome` returned
    `unknown` with confidence `0.00`. Chrome was foreground and Accessibility
    inspection was available, but it returned no readable completion signals.
17. 2026-04-17, same Chrome run after a short delay following Prompt #2
    submission: `--probe-completion --target chrome` again returned `unknown`
    with confidence `0.00`, with no detected advisory signals. This repeated
    submitted-prompt observation still does not support Chrome readiness for
    Phase 5 automatic advancement.
18. 2026-04-17, same fresh Chrome Phase 4 smoke-test run after Prompt #3 was
    submitted: immediate `--probe-completion --target chrome` returned
    `unknown` with confidence `0.00`. Chrome was foreground and Accessibility
    inspection was available, but it returned no readable completion signals.
19. 2026-04-17, same Chrome run after a short delay following Prompt #3
    submission: `--probe-completion --target chrome` again returned `unknown`
    with confidence `0.00`, with no detected advisory signals. After three
    submitted Chrome prompts, Phase 4 has not found a usable Chrome completion
    signal for Phase 5 automatic advancement.
20. 2026-04-17, same fresh Chrome Phase 4 smoke-test run after Prompt #4 was
    submitted: immediate `--probe-completion --target chrome` returned
    `unknown` with confidence `0.00`. Chrome was foreground and Accessibility
    inspection was available, but it returned no readable completion signals.
21. 2026-04-17, same Chrome run after a short delay following Prompt #4
    submission: `--probe-completion --target chrome` again returned `unknown`
    with confidence `0.00`, with no detected advisory signals. After four
    submitted Chrome prompts, Phase 4 still has not found a usable Chrome
    completion signal for Phase 5 automatic advancement.
22. 2026-04-17, the Chrome Phase 4 smoke-test run was stopped at Prompt #5
    pending. Conclusion: Prompts #1-#4 required manual completion, and
    immediate and delayed post-submit probes returned `unknown` with no readable
    Accessibility completion signals. Chrome is not readiness-approved for
    Phase 5 automatic advancement.

Required live observations before Phase 5 approval:

1. ChatGPT.app foreground during manually verified response streaming, with
   visible-state notes.
2. ChatGPT.app foreground after a manually verified completed response, with
   visible-state notes.
3. ChatGPT.app foreground after `Stopped reasoning` or another interrupted
   response.
4. ChatGPT.app foreground with an unexpected modal, login prompt, verification
   screen, subscription prompt, or ambiguous UI state.
5. Chrome foreground with the same pending, streaming, completed, interrupted,
   and ambiguous states.

## Phase 2 Smoke Test

A controlled ChatGPT.app smoke test was completed on 2026-04-17 with topic `the
Big Bang`.

Observed result:

1. The prompt text submitted to ChatGPT.app was unnumbered:
   `What is the Big Bang?`
2. The selected model shown in the native app was ChatGPT GPT-5.4 Thinking.
3. No Extended Thinking option was observed in the native ChatGPT macOS
   application during this test, unlike the browser ChatGPT interface.
4. ChatGPT.app activation succeeded.
5. The initial Return keystroke failed until macOS System Events permissions
   were updated.
6. After the permission update, the guarded submit command issued Return
   successfully.
7. The ChatGPT.app response finished by manual observation.
8. The response content was reviewed as smoke-test output only, not archived as
   an official Grand Chronology transcript.
9. The local state recorded Prompt #1 as `submitted`, not `completed`.
10. The tool did not proceed to Prompt #2.
11. Response completion was not detected automatically and remains outside Phase
   2.
12. A minor post-test metadata and summary prompt was later added manually to
   the original smoke-test conversation. It was contextual test housekeeping,
   not part of the automated Phase 2 protocol.
13. Future macOS ChatGPT smoke tests should use a fresh ChatGPT session when
   practical.

## Phase 3 Smoke Test

A controlled ChatGPT.app Phase 3 smoke test was completed on 2026-04-17 with
topic `the Big Bang`.

Observed result:

1. The smoke test used the native ChatGPT macOS application target.
2. The run state began as a fresh Phase 3 run for topic `the Big Bang` with
   Prompt #1 pending.
3. Prompt #1 was pasted with `--paste-current` after the `INPUT FOCUSED`
   confirmation gate.
4. Prompt #1 was submitted with `--submit-current` after the `PROMPT READY`
   confirmation gate.
5. The first submitted Prompt #1 attempt displayed `Stopped reasoning` in
   ChatGPT.app and was not treated as complete.
6. The local state correctly kept Prompt #1 as `submitted`, left
   `completed_at_utc` unset, did not advance to Prompt #2, and recorded a pause.
7. A clean retry restarted from the required paste gate in a fresh ChatGPT.app
   input.
8. The clean retry successfully pasted and submitted Prompt #1:
   `What is the Big Bang?`.
9. The user manually confirmed that the Prompt #1 response was complete, and
    `--mark-complete` recorded completion and advanced the queue to Prompt #2.
10. Prompt #2 was then pasted and submitted through the same guarded current
    prompt commands.
11. The user manually confirmed that the Prompt #2 response was complete, and
    `--mark-complete` recorded completion and advanced the queue to Prompt #3.
12. Final smoke-test status showed Prompts #1-#2 as `completed`, Prompt #3 as
    `pending`, and the run as `active`.
13. No automatic response-completion detection was used.
14. Prompt #35 was not generated or submitted.

The Phase 3 smoke test confirmed guarded paste, guarded submit, submitted but
not completed state handling, pause-on-incomplete-response behavior, clean retry
behavior, manual completion recording, and sequential advancement.

The previous Phase 3 smoke-test conversation has been archived at:

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-4-17 11-24-1-Big_Bang_Explanation.md
```

The corresponding local autorunner state was stopped on 2026-04-17. Future
smoke tests must begin with `--new-run`; the archived Big Bang smoke-test state
must not be resumed.

## Later Phases And Future Objective

Phase 13 is complete as the dedicated development-only / Codex-session-only
full automation test boundary. It still does not change the Phase 7
production recommendation, which remains `experimental supervised use only`.
It does not approve Chrome or ChatGPT.app for general automatic advancement,
and it does not automate Prompt #35 by default.

Phase 12 remains complete as the dedicated development-only / Codex-session-
only supervised automation action-test boundary. Phase 13 does not replace,
expand silently, or repurpose that single-action command path.

Phase 11 remains complete as the dedicated development-only / Codex-session-
only bridge validation boundary. Phase 12 does not replace, expand, or
repurpose that Phase 11 command path. Phase 10 likewise remains complete as
the dedicated authorized Computer Use adapter session test boundary.

The project owner authorization for use of the `Computer Use` plugin in later
development phases remains implemented only through dedicated explicit command
paths. Neither the Phase 10 adapter session test command, the Phase 11 bridge
validation command, nor the Phase 12 supervised automation command
automatically enables Computer Use in passive reports, Phase 9, imports,
tests, or help output.
Neither command means that the local Python CLI has ordinary direct runtime
access to the bundled plugin. The current implementation exposes only explicit
Phase 10, Phase 11, and Phase 12 boundaries plus optional clearly named
development-only / Codex-session-only hooks; without those explicit hooks, the
commands return `unavailable` conservatively.

The project owner authorization for agentic full automation is now implemented
through the dedicated explicit Phase 13 command boundary. It remains
development authorization, not general runtime permission. Any later expansion
must still preserve explicit command boundaries, target-specific readiness
evidence, state recovery tests, and pause-on-uncertainty protections.

Phase 4 probe results remain advisory diagnostics, Phase 5 readiness reporting
remains read-only, Phase 6 Prompt #35 handoff remains manual, Phase 7
production readiness reporting remains read-only, Phase 8 feasibility scope
reporting remains read-only, and Phase 9 observation remains read-only. Phase
12 submitted prompts must still be completed with manual `--mark-complete`.
Phase 13 now provides the first bounded full-automation test loop for prompts
1-34, but it remains development-only / Codex-session-only and still requires
explicit completion evidence plus a manual Prompt #35 handoff.
The separate truthful live completion-observation bridge added after the
2026-04-24 synthetic-fixture validation is safe by default but does not yet
provide a reliable automatic completion signal in ordinary local runtime use.
