# AGENTS.md

Historical note: this file is preserved with the archived ChatGPT desktop
Autorunner lineage. It is not active guidance for the current local
`gpt-oss:20b` Ollama Autorunner at `GC APPS/GC AUTORUNNER`.

## Project Identity

Project: Grand Chronology Autorunner  
Location: `GC APPS/GC AUTORUNNER`  
Purpose: Develop a supervised desktop automation tool for running Grand
Chronology prompt sessions through Chrome ChatGPT web sessions or the native
ChatGPT macOS application.

The canonical application name is Grand Chronology Autorunner. Do not refer to
the current project by any former Computer Use-based title. Computer Use is a
feasibility layer, not the application identity and not a Phase 5, Phase 6, or
Phase 7 production dependency. Phase 8 defines the read-only feasibility
scope, and Phase 9 authorizes live read-only Computer Use observation only
through its dedicated explicit command. Phase 10 is implemented as a dedicated
Computer Use adapter session test. Phase 11 is implemented as a dedicated
development-only / Codex-session-only bridge validation phase. Phase 12 is
implemented as a dedicated development-only / Codex-session-only supervised
automation action test phase. Phase 13 is implemented as a dedicated
development-only / Codex-session-only full automation test phase for prompts
1-34. Phase 14 is implemented as a read-only official Codex Chrome Extension
backend feasibility scaffold. Phase 15 is implemented as a local read-only /
non-submitting Autorunner MCP control-plane scaffold. These authorizations do
not enable current production automation, general automatic advancement
approval, Chrome or ChatGPT.app readiness approval, or Prompt #35 automation
by default.

At the time of this archived implementation, the Grand Chronology Autorunner
was devoted to supervised desktop-target automation using a local
protocol/state core and a replaceable automation layer. That desktop
automation line is now historical and must not be treated as the active
Autorunner.

## Authority Order

Agents working in this directory must follow the sources below in this order:

1. Repository-level Grand Chronology methodology:
   `GC_GUIDELINES.md`
2. Repository-level agent instructions:
   `AGENTS.md`
3. Grand Chronology Autorunner plan:
   `GC APPS/GC AUTORUNNER/PLANS.md`
4. Grand Chronology Autorunner README, if present:
   `GC APPS/GC AUTORUNNER/README.md`
5. Existing manual Runner reference:
   `GC APPS/GC RUNNER/gc_runner.py`
6. Existing API Autorunner reference:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`

If any local instruction conflicts with `GC_GUIDELINES.md`, the canonical
guidelines take precedence.

## Historical Implementation Target

The historical implementation target for this archived directory was the Grand
Chronology desktop Autorunner. It kept canonical prompt generation and state
persistence independent from the desktop automation backend.

Historical entry point:

`GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py`

Recommended supporting modules:

1. `gc_desktop_autorunner_core.py`
2. `gc_desktop_control.py`
3. `gc_desktop_state.py`

The exact file structure may evolve, but the implementation should preserve a
clear separation between protocol logic, desktop control, and state persistence.
Computer Use must remain behind explicitly phased command boundaries. Phase 8
defines scope, Phase 9 implements only live read-only observation, Phase 10
implements the dedicated adapter session test, Phase 11 implements the
dedicated development-only / Codex-session-only bridge validation boundary,
Phase 12 implements the dedicated development-only / Codex-session-only
supervised automation action-test boundary, Phase 13 implements the dedicated
development-only / Codex-session-only full automation test boundary, Phase 14
implements the read-only official Codex Chrome Extension feasibility scaffold,
Phase 15 implements a local read-only / non-submitting Autorunner MCP
control-plane scaffold, and any later expansion must remain separately
documented and tested.

## Adaptive Execution-Layer Rule

The Grand Chronology Autorunner has a stable core and replaceable execution
layers. Agents may evaluate new target applications or automation backends only
when explicitly authorized by the current phase. Future methods must be
documented, tested, and constrained by the same safety boundaries as existing
targets.

Stable core responsibilities include canonical prompt generation, prompt-state
tracking, manual completion rules, readiness gates, Prompt #35 exclusion by
default, reporting, diagnostics, and verification. No execution layer may
bypass the canonical prompt protocol, state model, readiness gates, credential
restrictions, manual Prompt #35 boundary, or pause-on-uncertainty rule.

## Relationship to Existing Implementations

Agents must keep the Grand Chronology automation approaches distinct:

1. Manual Runner:
   `GC APPS/GC RUNNER/gc_runner.py`
   - Primary manual prompt-by-prompt working application.
   - Must not be silently replaced or modified from this project.

2. API Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`
   - API-based generation path.
   - Must not be used as a hidden submission backend for this project.

3. Grand Chronology Autorunner:
   `GC APPS/GC AUTORUNNER`
   - Active supervised desktop automation path.
   - May evaluate Chrome, ChatGPT.app, macOS Accessibility inspection, and
     clipboard/keyboard control where appropriate.
   - Must not introduce Computer Use in Phase 5.

4. Assisted Workflow Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`
   - Previous active assisted-copy workflow.
   - Preserved for reference and optional auxiliary use.

This project must not reactivate archived browser-control implementations,
must not duplicate the API application's purpose, and must not silently move
the assisted workflow back into the active root.

## Non-Negotiable Boundaries

The Grand Chronology Autorunner must not:

1. Store passwords, access tokens, API keys, browser cookies, session cookies,
   OAuth credentials, Chrome profiles, browser profiles, or ChatGPT
   authentication material.
2. Attempt to bypass login, account selection, subscription prompts, human
   verification, macOS permission prompts, or ChatGPT security controls.
3. Use Playwright, Selenium, browser debugging protocols, or direct ChatGPT web
   DOM automation, except for the official Codex Chrome Extension Playwright
   subset when it is used inside an explicitly documented Phase 14 Codex-session
   bridge or dedicated Phase 14 command.
4. Use API prompt submission as a hidden fallback.
5. Modify official historical transcripts.
6. Silently move, rename, rewrite, or delete archival files.
7. Treat uncertain UI state as successful prompt completion.
8. Record a Phase 12 paste-capable action as `copied` or `submitted` unless a
   bounded post-paste verification summary confirms that the current prompt is
   present in the intended ChatGPT input.
9. Submit prompts during imports, tests, status commands, dry runs, or passive
   diagnostics.
10. Continue automation when application focus, input focus, or response
   completion status is ambiguous.
11. Automate Prompt #35 by default.

The correct behavior on uncertainty is to pause and require user action.

## Phase 14 Official Codex Chrome Extension Boundary

Phase 14 is the first official Codex Chrome Extension feasibility phase. Its
static feasibility command,
`--phase14-official-codex-chrome-extension-feasibility-report`, is read-only:
it must not open Chrome, claim tabs, invoke the extension, inspect browser
data, mutate state, paste, type, submit prompts, mark prompts complete,
advance the queue, or automate Prompt #35.

The separate live read-only observation command,
`--phase14-live-readonly-codex-chrome-extension-observation`, is the only local
CLI path that may call a configured Phase 14 Codex Chrome Extension
observation bridge. The bridge must be explicitly configured through
`GC_AUTORUNNER_PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE` and must
return only bounded, non-sensitive summaries. It must not paste, type, submit
prompts, mark prompts complete, advance state, inspect user tabs, inspect
browser history, inspect cookies or storage, store screenshots, store raw page
contents, or automate Prompt #35.

The separate non-submitting prompt-presence verification command,
`--phase14-nonsubmitting-prompt-presence-verification`, is the only local CLI
path that may call a configured Phase 14 prompt-presence bridge. The bridge
must be explicitly configured through
`GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE`. It may report that the current
canonical prompt was placed, typed, detected, or verified in a disposable
ChatGPT input, but it must not submit the prompt, mark completion, advance
state, involve Prompt #35, inspect user tabs, inspect browser history, inspect
cookies or storage, store screenshots, store raw page contents, or store raw
DOM snapshots.
For Stage 2B, the bridge may also report a normalized `prompt_entry_method`,
such as `click_type`, as bounded metadata for prompt-presence auditing. This
metadata does not change the prohibition on submission, completion marking,
state advancement, private browser inspection, screenshots, or raw page
storage.
Standalone Phase 14 prompt-presence testing must use the Phase 14-only
`--phase14-test-prompt-index` option, defaulting to Prompt #1. The accepted
range is prompts 1-34; Prompt #35 is excluded. This override must not mutate
the saved current prompt index, and the general `--prompt-index` option must
not be used for this Phase 14 command.
For Stage 2C, prompt-presence summaries may include only bounded
composer-readiness metadata: an allowlisted `prompt_input_selector`,
`prompt_input_selector_count`, and `prompt_input_visible_count`. Contradictory
visibility evidence must be classified as unknown or ambiguous, not as
successful prompt readiness or current-prompt presence.
For Stage 2D, prompt-presence summaries may include bounded typed-entry
fallback metadata: `prompt_entry_attempted`, `prompt_entry_initial_method`,
`prompt_entry_fallback_method`, `prompt_entry_fallback_attempted`, and
`prompt_entry_error_classification`. These fields may describe a failed
non-submitting entry method and a non-submitting fallback, but they must not be
used to submit prompts, mark completion, advance state, inspect private
browser material, store screenshots, or store raw page contents.
For Stage 2E, prompt-presence summaries may include bounded prompt-input
focus verification metadata: `prompt_input_focus_verified`,
`prompt_input_focus_method`, `prompt_input_focus_error_classification`,
`prompt_input_active_selector`, and
`prompt_input_active_matches_expected`. They may also use `focus_and_type` as
a non-submitting fallback metadata label. Focus metadata is classification
evidence only; contradictory focus evidence, failed focus, failed typing, or
missing bounded readback must not be treated as verified prompt presence.
The development-only Stage 2E bridge scaffold is
`GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py`. It must
return a truthful unavailable result unless an explicit
`GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER` callable is supplied.
That observer must use only the official Phase 14 Codex Chrome Extension
boundary and must return bounded metadata rather than raw browser contents or
private browser material.
The named observer adapter is
`GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py`.
It must also return truthful unavailable metadata unless a future runtime
supplies `GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER`. The
provider is the only layer that may actually use the official extension; raw
browser-content-like fields must be stripped and represented only as refusal
flags.
Provider implementations must follow the specification at
`GC APPS/GC AUTORUNNER/docs/PHASE14_STAGE2E_PROVIDER_SPEC.md`.

The backend identifier `codex-chrome-extension` is reserved for Phase 14
planning and future bridge work. It must not be treated as a normal local
Python dependency. A live Phase 14 bridge may use the official Codex Chrome
Extension only from a Codex browser session where the extension connection is
available. It must not inspect or store cookies, local storage, session
storage, browser profiles, browser sessions, passwords, credentials, tokens,
OAuth material, API keys, ChatGPT authentication material, screenshots, raw
page contents, raw DOM snapshots, raw Accessibility text, or browser history.

The Phase 14 exception for the official extension's Playwright subset does not
reactivate the archived Playwright Autorunner, arbitrary Selenium, browser
debugging protocols, unsupported browser-control tools, or hidden API prompt
submission. Any later live Phase 14 action path beyond non-submitting
prompt-presence verification must be separately named, separately gated,
separately tested, and separately documented.

## Phase 15 Autorunner MCP Control-Plane Boundary

Phase 15 is an Autorunner-specific MCP control-plane feasibility scaffold. The
first local server is
`GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp/server.py`. It is not registered
by default and must not be treated as project-wide Grand Chronology tooling.

Phase 15 tools may expose only read-only or non-submitting status,
validation, provider-configuration, Phase 14 scaffold, and archive
immutability checks. They must not submit prompts, press Enter or Return,
click Send, mark prompts complete, advance state, mutate saved Phase 14
prompt-presence testing state, automate or involve Prompt #35, inspect
private browser material, store screenshots, store raw page contents, store
raw DOM snapshots, store raw Accessibility text, or edit files under
`GC TEXT FILES`.

The Phase 15 MCP layer must not be used as a hidden API prompt-submission path
or as a bypass around the Phase 14 official-extension boundary. Any later MCP
tool that would invoke a live provider, perform prompt entry in ChatGPT,
submit a prompt, detect response completion, mark completion, advance prompts,
or automate Prompt #35 must be separately named, separately authorized,
separately tested, and separately documented.

## Phase 5 Computer Use Deferral

Phase 5 must not invoke Computer Use. Computer Use is deferred until a later
explicitly authorized feasibility phase. Phase 5 reporting commands must remain
local, read-only, and testable without Computer Use, Chrome, ChatGPT.app, macOS
Accessibility permission, browser profiles, network access, or a live ChatGPT
session.

## Canonical Protocol Requirements

The tool must preserve the fixed Grand Chronology protocol.

Implementation must ensure:

1. Prompts 1-34 match the canonical sequence after substituting the topic for
   `x`.
2. Prompt generation is deterministic and testable without opening Chrome or
   ChatGPT.app.
3. The default automated run stops after Prompt #34.
4. Prompt #35 remains manual by default.
5. Any future optional Prompt #35 automation must preserve the metadata
   contract defined in `GC_GUIDELINES.md`.

## Intended User Workflow

The intended supervised workflow is:

1. User enters topic and run settings.
2. Tool generates prompts 1-34.
3. User starts a supervised run.
4. If ordered fallback before submission is intended for the dedicated Phase
   13 command, the supervised run may be initialized with `--target both`,
   meaning Chrome is attempted first and ChatGPT.app second.
5. For a ready Phase 13 prompt attempt, the tool activates the selected
   target before the bounded foreground-ready arming step begins.
6. User confirms that the intended ChatGPT input is focused before any guarded
   paste or submit action.
7. After that focus confirmation, the guarded paste/submit path must not
   reactivate Chrome or ChatGPT.app during the current action.
8. Tool pastes the current prompt when the requested action class includes
   paste.
9. For any Phase 12 paste-capable action, the tool requires a bounded
   post-paste verification summary confirming that the current prompt is
   present in the intended ChatGPT input before it records local state as
   `copied` or `submitted` or issues Return for submission.
10. Chrome omnibox capture, blank ChatGPT input, wrong-input-surface outcomes,
   or unavailable post-paste verification are treated as safe failures rather
   than successful submission.
11. Tool saves local state immediately after verified submission.
12. Tool waits for a reliable completion signal or pauses for manual
    confirmation.
13. Tool advances only after completion is confirmed.
14. Tool repeats through Prompt #34.
15. Tool stops and instructs the user to complete Prompt #35 manually.

The tool should reduce repetitive prompt submission while preserving user
control over uncertain app states and final archival decisions.

## State Policy

Recommended state path:

`~/.grand_chronology_desktop_autorunner_state.json`

State may include:

1. Topic.
2. Current prompt index.
3. Prompt list or prompt hash.
4. Per-prompt status.
5. Submission timestamps.
6. Last automation action.
7. Last pause or failure reason.
8. User-selected run mode.
9. Automation settings such as timeout values.
10. Selected backend identifier.
11. Ordered target fallback metadata.
12. Attempt history and last completion evidence.

State must not include credentials, cookies, tokens, browser-session data, API
keys, or authentication artifacts.

State should distinguish at least:

1. Prompt pending.
2. Prompt copied.
3. Prompt submitted.
4. Response waiting.
5. Response detected.
6. Prompt completed.
7. Manual intervention required.
8. Prompt failed.

A prompt that has been submitted must not be treated as complete unless
completion is explicitly confirmed or reliably detected.

## Computer Use Policy

Computer Use must not be used in Phase 5. Phase 9 is the first authorized live
Computer Use phase and remains read-only. Phase 10 is implemented only through
its dedicated explicit adapter session test command. Phase 10 does not approve
Chrome or ChatGPT.app, does not enable automatic advancement, does not
automate Prompt #35, and does not authorize hidden agentic action classes.
Phase 11 is implemented only through its dedicated explicit development-only /
Codex-session-only bridge validation command. Phase 11 also does not approve
Chrome or ChatGPT.app, does not enable automatic advancement, and does not
automate Prompt #35. Phase 12 is implemented only through its dedicated
explicit development-only / Codex-session-only supervised automation command.
Phase 12 may execute only the explicitly requested action class under its
exact confirmation gates, does not approve Chrome or ChatGPT.app for automatic
advancement, does not enable automatic advancement, and does not automate
Prompt #35. Phase 13 is implemented only through its dedicated explicit
development-only / Codex-session-only full automation command. Phase 13 may
automate prompts 1-34 only with explicit completion evidence, ordered target
fallback before successful submission, recorded backend metadata, and a manual
Prompt #35 handoff by default. Phase 13-capable fresh state initialization may
use `--new-run --target both`. During a ready Phase 13 prompt attempt, the
tool may activate the selected target before the bounded foreground-ready
arming step, but fallback remains limited to the pre-submission boundary and
the workspace-local bridge fixture may provide target-specific readiness or
post-paste summaries when the requested target changes. Synthetic fixture
completion summaries are not truthful live completion evidence and must not
drive automatic advancement. Any automatic completion path must rely on
truthful live observation and still respect the bounded wait-or-dwell guard
after submission. Any later Computer Use phase must document the exact allowed
inspection or control surface before interacting with Chrome or ChatGPT.app.
A distinct truthful live completion-observation bridge may be used only as an
explicit Phase 13 bridge module. The shipped bridge at
`GC APPS/GC AUTORUNNER/dev/phase13_truthful_live_completion_bridge.py`
performs only high-level foreground-target observation by default and must
return a non-advancing completion-unavailable classification unless a reliable
high-level live completion observer is explicitly supplied. It must not
inspect or store credentials, cookies, browser sessions, tokens, OAuth
material, API keys, ChatGPT authentication material, screenshots, raw page
contents, raw Accessibility text, browser debugging protocols, the ChatGPT web
DOM, or ChatGPT API submission output.
For Phase 12 paste-capable actions, a bounded post-paste verification summary
confirming that the current prompt is present in the intended ChatGPT input is
required before local state may be recorded as `copied` or `submitted` or
before Return may be issued for `paste_and_submit_current`. After
`--confirm-input-focused`, guarded Phase 12 paste/submit helpers must not
reactivate Chrome or ChatGPT.app during the current action, because doing so
can invalidate the operator's focus confirmation. Each guarded Phase 12 paste
or submit step must instead use a bounded foreground-ready arming loop and
must refuse safely unless the selected target remains frontmost long enough to
begin the guarded action. The preferred live Phase 12 smoke-test procedure is
`paste_current`, human visual confirmation that the prompt is present in the
intended ChatGPT input, and then `submit_current` as a separate guarded
command. `paste_and_submit_current` remains available for explicitly requested
bounded supervised cases, but it is not the preferred live smoke-test path.
Chrome omnibox capture, blank ChatGPT input, wrong-input-surface outcomes, and
unavailable post-paste verification are safe failures, not successful
execution.

Computer Use must not be used to bypass login, human verification, account
selection, subscription prompts, macOS permission prompts, or ChatGPT security
controls. It must not store credentials, cookies, browser sessions, tokens,
API keys, browser profiles, or authentication material. It must not submit
prompts during status checks, dry runs, imports, tests, or passive probes. It
must pause when focus, input state, or response completion is uncertain.
Agents must not claim that the local Python CLI can ordinarily invoke the
bundled `Computer Use` plugin at runtime unless a direct supported runtime
bridge is actually present and verified. Any temporary bridge used for Phase
10, Phase 11, or Phase 12 must be labeled explicitly as development-only or
Codex-session-only rather than normal application runtime integration.
Workspace-local development-only bridge fixtures should be placed under
`GC APPS/GC AUTORUNNER/dev`. When a documented smoke test imports one of these
fixtures by module name, the required `PYTHONPATH` entry for that directory
must be shown explicitly in the command example.

The local Autorunner should not depend on Computer Use for canonical prompt
generation or state persistence. Computer Use should be treated as a replaceable
desktop automation backend, not as the application identity.

Owner authorization for agentic full automation is now implemented through the
dedicated explicit Phase 13 command boundary. It remains development
authorization, not general runtime permission. Any later expansion must still
preserve explicit command boundaries, target-specific readiness evidence,
state recovery tests, pause-on-uncertainty protections, and documentation for
each action class.

## Phase 8 Computer Use Feasibility Scope

Phase 8 authorizes only a read-only feasibility scope scaffold. It may document
the allowed Computer Use inspection surface, prohibited actions, mandatory pause
conditions, testing requirements, and verification commands. The Phase 8
scaffold must not import, invoke, or perform live Computer Use observation
unless a later phase explicitly authorizes that live observation.

Any later live Computer Use feasibility observation must be explicitly invoked
by a dedicated command and must remain read-only. It may observe only
high-level, non-secret target state needed for feasibility assessment, such as
whether Chrome or ChatGPT.app appears to be the active target candidate,
whether the target context is ambiguous, and whether obvious visible UI state
suggests pending, streaming, stopped, completed, modal, login, verification, or
unknown conditions.

Computer Use must pause immediately, record no sensitive material, and avoid
further inspection if login screens, account selectors, subscription prompts,
human verification, security prompts, credential fields, cookie or profile
screens, browser sessions, tokens, OAuth material, ChatGPT authentication
material, or ambiguous sensitive UI appears.

Computer Use must not paste, type, press Return, click Send, click Stop, read
or write the clipboard, submit prompts, mark prompts complete, advance the
queue, automate Prompt #35, inspect credentials, inspect cookies, inspect
browser profiles, inspect browser sessions, inspect tokens, inspect OAuth
material, bypass security controls, use Playwright, use Selenium, use browser
debugging protocols, control the ChatGPT web DOM, or submit prompts through an
API.

Phase 8 does not approve Chrome or ChatGPT.app for automatic advancement.
Target readiness remains governed by the Phase 5 readiness gate and requires
separate, repeated, target-specific evidence.

## Phase 9 Live Read-Only Computer Use Feasibility Observation

Phase 9 implements the first live Computer Use feasibility observation boundary.
The only authorized command path is
`--phase9-live-readonly-computer-use-observation`. It may perform a bounded
live read-only observation only through that dedicated explicit command. It
must not invoke Computer Use from `--status`, `--run-report`,
`--phase7-production-readiness-report`,
`--phase8-computer-use-feasibility-report`, `--help`, imports, tests, or
passive reports.

Phase 9 must follow the Phase 8 allowed inspection surface, prohibited actions,
and mandatory pause conditions. It may record only non-sensitive summary
classifications, confidence, target, timestamp, and reason. It must not store
screenshots, raw page contents, raw Accessibility text, credentials, cookies,
browser profiles, browser sessions, tokens, OAuth material, API keys, ChatGPT
authentication material, or account material.

Phase 9 must not paste, type, press Return, click Send, click Stop, read or
write the clipboard, submit prompts, mark prompts complete, advance the queue,
automate Prompt #35, inspect credentials, inspect cookies, inspect browser
profiles, inspect browser sessions, inspect tokens, inspect OAuth material,
use browser debugging protocols, control the ChatGPT web DOM, use API prompt
submission, or treat uncertain app focus, input focus, or response-completion
state as success.

Phase 9 must pause, refuse, return `unknown`, or return `unavailable` for login
screens, account selectors, subscription prompts, human verification, security
prompts, credential or profile screens, sensitive browser material, ambiguous
target focus, ambiguous input focus, ambiguous response-completion state, a
missing local Computer Use observation adapter, or any observation requiring
sensitive account or browser data.

Phase 9 does not approve Chrome or ChatGPT.app for automatic advancement.
Target readiness remains governed by the Phase 5 readiness gate and requires
separate, repeated, target-specific evidence.

## Desktop Automation Standards

Preferred automation surfaces, in order:

1. Safe dry-run diagnostics that submit nothing.
2. Read-only local state reporting.
3. Application activation and foreground checks.
4. Clipboard paste and normal keyboard submission under explicit confirmation.
5. macOS Accessibility inspection for focused controls and response state.
6. Conservative manual confirmation when application state is insufficient.
7. Computer Use only through the explicitly authorized Phase 9 live read-only
   feasibility observation command or a later dedicated phase boundary such as
   the authorized Phase 10 adapter session test.

Screen scraping and OCR should be avoided unless there is no viable
Accessibility-based method and the limitation is documented.

Automation must verify that the selected target application is foreground before
paste and before Return. If foreground status cannot be verified, automation
must pause.

## Phase 4 Completion Probe Policy

Completion probes are read-only advisory diagnostics. A probe may inspect the
frontmost application and bounded visible Accessibility state when safely
available, but it must not paste, type, press Return, click Send, click Stop,
write the clipboard, submit prompts, save state, mark prompts complete, advance
prompts, automate Prompt #35, or store raw Accessibility text.

Probe states such as `possibly_complete` must not be used as automatic
completion proof in Phase 4. The user must still record completion explicitly
with `--mark-complete`.

## Phase 5 Readiness Gate Policy

Automatic advancement must remain disabled unless a target has passed a
documented, target-specific live probe readiness gate. Chrome and ChatGPT.app
must not be treated as equivalent.

Before any future Phase 5 code may mark prompts complete or advance the queue,
tests and implementation must reject automatic advancement for `unknown`,
`not_ready`, `possibly_streaming`, `stopped_or_interrupted`,
`target_not_foreground`, and `unsupported` probe results. A `possibly_complete`
result is insufficient unless the target is readiness-approved, the saved run
target matches the probe target, the current prompt is within prompts 1-34, the
local prompt status is awaiting completion detection, the run is active and not
paused or failed, and Prompt #35 is not involved.

## Prompt Submission Rules

Prompt submission is a high-impact action. Agents must preserve these rules:

1. No prompt submission in `--status`, `--dry-run`, imports, tests, or passive
   probes.
2. Submission requires an explicit command, explicit run mode, or explicit user
   confirmation.
3. State must be saved immediately after submission.
4. Failed or uncertain submission must be recorded with a pause reason.
5. The tool must provide a way to resume, retry, or manually mark prompt state.
6. Phase 2 paste and submit commands must require exact confirmation gates and
   must target either Chrome or ChatGPT.app, not both.

## Prompt #35 Policy

Prompt #35 remains manual by default.

The tool should stop after Prompt #34 and display clear handoff instructions.
This preserves the established workflow in which Prompt #35 metadata and
timestamp handling are completed manually.

Any future Prompt #35 automation must be:

1. Explicitly optional.
2. Clearly documented.
3. Covered by tests.
4. Compatible with the canonical Prompt #35 metadata contract.

## Implementation Standards

Agents should implement conservatively and keep code easy to verify.

Preferred practices:

1. Keep prompt-generation logic independent from desktop automation code.
2. Keep state persistence independent from GUI or CLI code.
3. Use readable JSON for state.
4. Add tests for protocol, state, and non-destructive control planning.
5. Keep destructive or high-impact actions behind explicit commands.
6. Prefer dry-run and diagnostic commands before submission commands.
7. Document any Computer Use or macOS permissions required by the implementation.
8. Keep implementation phases aligned with `PLANS.md`.

## Testing Requirements

Tests should not require Chrome or ChatGPT.app to be installed, should not
submit prompts, and should not require Computer Use or macOS Accessibility
permission unless explicitly marked as manual or integration tests.

Automated tests should cover:

1. Canonical prompt generation.
2. Topic substitution.
3. Prompt count and prompt order.
4. State normalization.
5. State save/load behavior.
6. Resume behavior.
7. Dry-run action planning.
8. Prompt #35 stop policy.
9. Unknown or invalid state recovery.

Manual smoke tests may cover:

1. ChatGPT.app availability detection.
2. Chrome availability detection.
3. App activation.
4. Input focus detection.
5. Single-prompt paste.
6. Single-prompt explicit submission.
7. Response-completion detection, if implemented.

Manual smoke tests must be documented in README or test notes.

Archived smoke-test runs must not be resumed. If a smoke-test conversation has
been archived, the corresponding local autorunner state should be stopped, and
any later smoke test must begin with `--new-run`.

Phase 4 probe smoke tests may use `--phase4-smoke-test` to initialize a fresh
local smoke-test run and print the manual observation checklist. The command
must not activate applications, probe the desktop, paste, submit, mark prompts
complete, advance prompts, or approve a Phase 5 target.

## Documentation Requirements

When implementation behavior changes, update:

1. `README.md` for user-facing behavior.
2. `PLANS.md` when phases, scope, or recommendations change.
3. `CHANGELOG.md` for meaningful implementation changes.
4. `AGENTS.md` when project operating rules change.

Documentation must clearly distinguish:

1. Manual Runner.
2. API Autorunner.
3. Grand Chronology Autorunner.
4. Preserved Assisted Workflow Autorunner archive.
5. Archived browser-control implementations.

Documentation must state whether the tool is experimental, supervised
production, or not recommended for production use.

## Change Control

Agents must not modify the manual Runner, API Autorunner, official transcripts,
or archived implementations from this directory unless explicitly instructed.

Substantive workflow changes must be documented with:

1. Rationale.
2. Affected behavior.
3. Verification performed.
4. Known limitations.

## Definition of Done

A change to this project is complete only when:

1. Canonical prompt behavior is preserved.
2. Prompt submission remains explicit and supervised.
3. Prompt #35 remains manual by default.
4. State persistence is safe and does not store credentials or authentication
   material.
5. The implementation pauses on uncertainty.
6. Relevant tests or smoke checks pass.
7. Documentation reflects the current behavior.
8. Existing manual Runner and API Autorunner workflows remain unaffected.
