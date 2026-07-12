# Grand Chronology Autorunner Plans

Historical note: this plan is preserved with the archived ChatGPT desktop
Autorunner lineage. It is not the active plan for the current local
`gpt-oss:20b` Ollama Autorunner.

## Purpose

At the time of this archived plan, the Grand Chronology Autorunner was intended
to automate the Grand Chronology research process through supervised
desktop-target automation. That implementation used local CLI state management,
explicit operator confirmations, guarded macOS desktop actions, and read-only
advisory probes.
Computer Use is an explicitly phased feasibility layer, not the application
identity and not a Phase 5, Phase 6, or Phase 7 production dependency. Phase 8
defines a read-only Computer Use feasibility scope. Phase 9 adds the first
dedicated live read-only Computer Use feasibility observation command. Phase
10 adds the dedicated authorized Computer Use adapter session test before any
broader automation claim. The project owner has authorized agentic full
automation as a future-phase objective, but that authorization does not waive
the existing safety gates or enable current production automation. The project
should compare Chrome ChatGPT web sessions with the native ChatGPT macOS
application only within explicitly authorized safety boundaries.
Phase 14 adds a read-only official Codex Chrome Extension backend feasibility
scaffold so the official extension can be evaluated as a distinct future
execution layer rather than as an extension of Phase 13.
Phase 15 adds a local Autorunner-specific MCP control-plane scaffold for
read-only and non-submitting status, validation, provider-status, Phase 14
scaffold, and archive immutability checks.

This project is not a replacement for the manual Grand Chronology Runner and is
not an API-based transcript generator. Its purpose is to investigate and, if
feasible, implement supervised desktop automation for ChatGPT sessions while
preserving the canonical Grand Chronology protocol.

## Relationship to Existing Tools

The Grand Chronology application stack currently includes four separate
workflow categories:

1. Manual Runner:
   `GC APPS/GC RUNNER/gc_runner.py`
   - Primary manual prompt-by-prompt Grand Chronology session runner.
   - Uses the user's normal ChatGPT workflow.
   - Does not attempt to automate ChatGPT itself.

2. API Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`
   - Programmatic model interaction through API calls.
   - Does not create native ChatGPT app or ChatGPT web conversations.
   - Best suited to direct automated transcript generation outside the
     ChatGPT graphical interface.

3. Active Autorunner:
   `GC APPS/GC AUTORUNNER`
   - Intended to automate prompt submission through a supervised desktop
     automation layer.
   - Should evaluate Chrome ChatGPT web sessions and the native ChatGPT macOS
     application.
   - Should keep the local protocol/state core independent from any replaceable
     automation layer.
   - Should treat Computer Use as an explicitly phased feasibility layer:
     Phase 8 defines scope, Phase 9 implements live read-only observation, and
     Phase 10 is authorized for adapter session testing.
   - Should remain supervised, stateful, and interruption-aware.

4. Assisted Workflow Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`
   - Previous assisted-copy implementation.
   - Preserved for reference and optional auxiliary use.

## Design Principle

The Grand Chronology Autorunner should automate only the parts of the workflow
that can be performed reliably through a visible, supervised target while
preserving user control over authentication, uncertain UI states, Prompt #35,
export, and archival decisions.

The intended model is supervised automation, not unattended browser or account
control.

## Adaptive Execution-Layer Policy

The Grand Chronology Autorunner should preserve a stable protocol, state,
safety, and reporting core while allowing execution-layer candidates to change
through documented development phases.

Stable core responsibilities include canonical prompt generation, prompt-state
tracking, manual completion rules, readiness gates, Prompt #35 exclusion by
default, reporting, diagnostics, and verification.

Replaceable execution-layer candidates may include ChatGPT.app, Chrome ChatGPT
web, macOS clipboard/System Events, macOS Accessibility inspection, future
Computer Use, the official Codex Chrome Extension under the Phase 14 boundary,
or other explicitly authorized methods.

A method may be added, retired, or re-evaluated only through a documented,
testable, explicitly authorized phase. No execution layer may bypass the
canonical prompt protocol, state model, readiness gates, credential
restrictions, manual Prompt #35 boundary, or pause-on-uncertainty rule.

## Scope

The Grand Chronology Autorunner may automate:

1. Generating canonical Grand Chronology prompts 1-34.
2. Activating Chrome or the native ChatGPT macOS application.
3. Opening or focusing the ChatGPT input area when feasible.
4. Copying a prompt to the clipboard.
5. Pasting a prompt into the selected ChatGPT target.
6. Submitting a prompt through a normal keyboard action.
7. Tracking prompt submission and completion state.
8. Pausing when response completion cannot be detected reliably.
9. Resuming from saved local state after interruption.
10. Stopping after Prompt #34 so Prompt #35 can remain manual by default.

The Grand Chronology Autorunner must not:

1. Store passwords, API keys, access tokens, browser cookies, session cookies,
   Chrome profiles, browser profiles, or ChatGPT authentication material.
2. Bypass login, account selection, human verification, system permissions, or
   ChatGPT security controls.
3. Use Playwright, Selenium, browser debugging protocols, or ChatGPT web DOM
   automation, except for the official Codex Chrome Extension Playwright
   subset when it is used inside an explicitly documented Phase 14
   Codex-session bridge or dedicated Phase 14 command.
4. Use the API implementation as a hidden submission path.
5. Modify official historical transcripts.
6. Automatically move, rename, or rewrite archived research files.
7. Treat uncertain UI state as successful completion.
8. Record a Phase 12 paste-capable action as `copied` or `submitted` unless a
   bounded post-paste verification summary confirms that the current prompt is
   present in the intended ChatGPT input.

## Phase 14 Official Codex Chrome Extension Plan

Phase 14 is the official Codex Chrome Extension feasibility phase. The static
feasibility command is read-only:

```text
--phase14-official-codex-chrome-extension-feasibility-report
```

This command documents the allowed surface, prohibited actions, pause
conditions, and verification commands for a future official Chrome-extension
backend. It must not open Chrome, claim tabs, invoke the extension, inspect
browser data, mutate state, paste, type, submit prompts, mark prompts
complete, advance the queue, or automate Prompt #35.

The first live read-only observation command is:

```text
--phase14-live-readonly-codex-chrome-extension-observation
```

This command may call only an explicitly configured
`GC_AUTORUNNER_PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE` bridge and
may classify only bounded, non-sensitive observation summaries. It must not
submit prompts, mark prompts complete, advance the queue, store raw browser
contents, inspect private browser data, approve production automation, or
automate Prompt #35.

The non-submitting prompt-presence verification command is:

```text
--phase14-nonsubmitting-prompt-presence-verification
```

This command may call only an explicitly configured
`GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE` bridge. It verifies whether the
current canonical prompt is present in a disposable ChatGPT input. It may
classify prompt placement or typing only as non-submitting Stage 2 evidence;
it must refuse prompt submission, completion marking, queue advancement,
Prompt #35 involvement, private browser inspection, screenshot storage, raw
page storage, raw DOM snapshot storage, and automatic advancement.
Stage 2B adds a normalized `prompt_entry_method` field for bounded evidence
about how a non-submitting prompt-presence attempt placed text into the input.
The method label is audit metadata only and does not approve submission or
completion handling.
Standalone Stage 2B feasibility checks default to Prompt #1 and may specify
`--phase14-test-prompt-index` for prompts 1-34. This Phase 14-only override
does not mutate the saved current prompt index. Prompt #35 and the general
`--prompt-index` option are excluded from this command.
Stage 2C hardens composer readiness by recording only allowlisted selector
metadata and bounded selector/visible counts. If a summary claims a visible
composer or current-prompt presence without visibility evidence, the result
must remain unknown or ambiguous.
Stage 2D hardens typed-entry attempts by recording bounded initial-method,
fallback-method, fallback-attempt, and entry-error metadata. It remains
non-submitting and must not mark completion, advance state, or involve Prompt
#35.
Stage 2E hardens prompt-entry focus verification by recording bounded
focus-state metadata: `prompt_input_focus_verified`,
`prompt_input_focus_method`, `prompt_input_focus_error_classification`,
`prompt_input_active_selector`, and
`prompt_input_active_matches_expected`. It also recognizes `focus_and_type`
as a non-submitting fallback metadata label. Stage 2E remains evidence and
classification support only; contradictory focus evidence, failed focus,
failed typing, or missing bounded readback must remain unknown, ambiguous, or
missing rather than verified.
The development-only Stage 2E bridge scaffold is
`GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py`. It is
truthful by default and returns unavailable unless an explicit
`GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER` callable is supplied
to perform the official-extension observation and return bounded metadata.
The named observer adapter is
`GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py`.
It remains unavailable unless a future runtime supplies
`GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER`; that provider is
the only component that may actually use the official extension.
The provider contract is specified in
`GC APPS/GC AUTORUNNER/docs/PHASE14_STAGE2E_PROVIDER_SPEC.md`.

Phase 14 implementation should proceed in these stages:

1. Read-only connection and tab-state feasibility through the official Codex
   Chrome Extension. Implemented as the live read-only observation command.
2. Controlled prompt-input detection and non-submitting prompt-presence
   verification in a disposable ChatGPT conversation. Implemented as the
   non-submitting prompt-presence verification command, with Stage 2B method
   metadata, Stage 2C composer-readiness safeguards, and Stage 2D typed-entry
   fallback metadata, and Stage 2E focus-verification metadata.
3. Supervised single-prompt submission with explicit confirmation and safe
   refusal on ambiguity. Not yet implemented.
4. Bounded prompts 1-34 automation only after reliable live completion
   evidence is repeatedly demonstrated. Not yet implemented.

The backend identifier `codex-chrome-extension` is reserved for this phase.
The official extension's Playwright subset is permitted only as a narrow
Phase 14 exception inside a Codex-session bridge or later dedicated Phase 14
command. This exception does not reactivate the archived Playwright
Autorunner, arbitrary Selenium, browser debugging protocols, unsupported
browser-control tools, or hidden API prompt submission.

## Phase 15 Autorunner MCP Control-Plane Feasibility Plan

Phase 15 evaluates whether a custom MCP server is an appropriate control plane
for the Grand Chronology Autorunner. Phase 15 is not Stage 3, does not
implement prompt submission, and does not authorize unattended official-session
automation.

The first MCP server should be Autorunner-specific rather than project-wide.
This keeps the risk boundary narrow while the active Autorunner's long-term
location and executable status remain unsettled. A later project-wide Grand
Chronology MCP server may be considered only after the Autorunner-specific
control plane proves stable, testable, and safe.

The first local Phase 15 scaffold is:

```text
GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp
```

It is a local STDIO MCP server scaffold and is not registered by default. It
does not add root Makefile integration and does not create a project-wide Grand
Chronology MCP server.

Initial Phase 15 tools are read-only or non-submitting only. Appropriate first
tools include:

1. Autorunner status inspection without state mutation.
2. Phase 14 Stage 2E scaffold-status checks without a live provider.
3. Phase 14 evidence-contract validation.
4. Local compile and unit-test validation.
5. Root `make check` execution without adding permanent Autorunner Makefile
   dependencies.
6. Archive immutability checks for `GC TEXT FILES`.
7. Provider-configuration status reporting without invoking Chrome.

Phase 15 must not:

1. Submit prompts.
2. Press Enter or Return.
3. Click Send.
4. Mark prompts complete.
5. Advance Autorunner state.
6. Mutate saved Phase 14 prompt-presence testing state.
7. Automate or involve Prompt #35.
8. Edit, move, rename, overwrite, or delete archived transcript files under
   `GC TEXT FILES`.
9. Inspect browser history, cookies, local storage, session storage, profiles,
   passwords, credentials, access tokens, OAuth material, API keys, ChatGPT
   authentication material, or other private browser material.
10. Store screenshots, raw page contents, raw DOM snapshots, raw Accessibility
    text, raw browser contents, or raw prompt readback contents.
11. Use the MCP layer as a hidden API prompt-submission path or as a bypass
    around Phase 14's official-extension boundary.

Any MCP tool that would invoke a live official-extension provider, perform
prompt entry in ChatGPT, submit a prompt, detect response completion, mark
completion, advance prompts, or automate Prompt #35 must be separately named,
separately authorized, separately tested, and separately documented in a later
phase.

## Prompt #35 Policy

Prompt #35 should remain manual by default because the established Grand
Chronology workflow uses manual metadata handling and timestamp insertion.

The default production behavior should be:

1. Automate prompts 1-34 if feasible.
2. Stop after Prompt #34.
3. Preserve state indicating that Prompt #35 remains pending.
4. Display a clear instruction that Prompt #35 must be completed manually.

Any future automatic Prompt #35 mode must be explicitly optional and must not
replace the manual default.

## State Policy

The Grand Chronology Autorunner should use its own state file:

```text
~/.grand_chronology_desktop_autorunner_state.json
```

State may include:

1. Topic.
2. Prompt list.
3. Current prompt index.
4. Per-prompt status.
5. Submission timestamps.
6. Last known automation phase.
7. Error or pause reason.
8. User-selected automation settings.

State must not include credentials, cookies, access tokens, browser sessions,
API keys, or other authentication material.

Recommended per-prompt statuses:

1. `pending`
2. `copied`
3. `submitted`
4. `response_waiting`
5. `response_detected`
6. `completed`
7. `manual_intervention_required`
8. `failed`

The state model should distinguish between a prompt that was submitted and a
prompt whose response was confirmed complete.

## Automation Strategy

The preferred automation sequence is:

1. Generate the current prompt locally.
2. If ordered fallback before submission is intended for the dedicated Phase
   13 command, initialize the saved run with `--target both` so Chrome is
   attempted first and ChatGPT.app second.
3. Activate the selected target, either Chrome or ChatGPT.app, if the intended
   ChatGPT window is not already frontmost.
4. For a ready Phase 13 prompt attempt, activate the selected target before
   the bounded foreground-ready arming step begins.
5. Confirm that the intended ChatGPT input area is focused before any guarded
   paste or submit action.
6. After that focus confirmation, do not reactivate Chrome or ChatGPT.app
   during the current guarded action.
7. Before each guarded Phase 12 paste or submit step, require a bounded
   foreground-ready arming loop that verifies the selected target becomes and
   remains frontmost long enough to begin the guarded action.
8. Copy the prompt to the macOS clipboard.
9. Paste the prompt.
10. For any Phase 12 paste-capable action, require a bounded post-paste
   verification summary confirming that the current prompt is present in the
   intended ChatGPT input.
11. Treat Chrome omnibox capture, blank ChatGPT input, wrong-input-surface
   outcomes, or unavailable post-paste verification as safe failure or pause
   conditions rather than successful execution.
12. Prefer the live Phase 12 smoke-test sequence `paste_current`, visual
    confirmation in the real ChatGPT input, and then `submit_current` as a
    second guarded command, rather than `paste_and_submit_current`.
13. Submit with Return only after that post-paste verification or human visual
    confirmation succeeds.
14. Save state immediately after verified submission.
15. Detect response completion if feasible.
16. Pause for manual confirmation if completion cannot be detected with
   sufficient confidence.

Potential implementation mechanisms:

1. Explicitly confirmed local macOS desktop actions for the current supervised
   implementation.
2. AppleScript or JavaScript for Automation for application activation and
   keystrokes in a future standalone backend.
3. macOS Accessibility APIs for UI inspection and response-completion signals.
4. Python subprocess calls to `osascript` for early standalone feasibility
   testing.
5. Optional PyObjC integration only if direct Accessibility inspection becomes
   necessary.
6. Computer Use only through the explicitly phased boundaries documented for
   Phase 8, Phase 9, Phase 10, or later owner-authorized phases.

Screen scraping and OCR should be avoided unless Accessibility inspection is
insufficient and the limitation is documented.

## Response Completion Strategy

Response completion is the main technical risk.

The project should evaluate response completion in this order for both Chrome
and ChatGPT.app:

1. Detect whether the target exposes useful Computer Use or Accessibility
   elements for response generation state.
2. Detect whether a stop-generation control appears and disappears.
3. Detect whether the send control becomes available again.
4. Detect response text stabilization through accessible text, if available.
5. Fall back to manual confirmation if no reliable signal exists.

The first production version may require manual confirmation after each
response. Full automatic progression should be enabled only after completion
detection is proven reliable.

The current truthful live Phase 13 completion-observation bridge does not by
itself prove that reliability. Its default observation path is intentionally
limited to high-level foreground-target observation, so it reports
`response_completion_unavailable` at the completion-observation stage unless
a separate reliable high-level live completion observer is explicitly supplied
and verified.

## Proposed File Structure

Initial implementation should use a small, testable structure:

```text
GC APPS/GC AUTORUNNER/
  AGENTS.md
  README.md
  PLANS.md
  CHANGELOG.md
  gc_desktop_autorunner.py
  gc_desktop_autorunner_core.py
  gc_desktop_control.py
  gc_desktop_state.py
  test_gc_desktop_phase1.py
```

Responsibilities:

1. `gc_desktop_autorunner.py`
   - CLI or GUI entry point.
   - Coordinates prompt generation, target selection, automation planning, and
     state persistence.

2. `gc_desktop_autorunner_core.py`
   - Canonical Grand Chronology prompt generation.
   - Topic substitution.
   - Prompt numbering.
   - Protocol validation.

3. `gc_desktop_control.py`
   - Computer Use planning abstractions.
   - Chrome and ChatGPT.app target descriptions.
   - Clipboard, paste, submit, and focus action planning.
   - Accessibility or application-state probes when available.

4. `gc_desktop_state.py`
   - State dataclasses.
   - State load, save, normalization, and recovery.

5. `test_gc_desktop_phase1.py`
   - Non-GUI tests for prompt generation, state normalization, target
     descriptors, dry-run planning, and non-submission safety.

## Implementation Phases

### Phase 0: Structural Reorganization - Implemented 2026-04-16

Phase 0 reclassified the previous assisted-copy Autorunner as an archived
auxiliary implementation and promoted the desktop automation direction into the
active `GC AUTORUNNER` root.

Implemented outcomes:

1. Moved the assisted-copy implementation to
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`.
2. Preserved the archived Playwright implementation under
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`.
3. Preserved the API implementation under
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`.
4. Promoted Grand Chronology Autorunner planning and agent instructions into
   the active `GC APPS/GC AUTORUNNER` root.
5. Added active root README and changelog documentation for the new project
   identity.

Phase 0 did not implement prompt submission, app activation, API submission,
Computer Use automation, or browser automation.

### Phase 1: Computer Use Feasibility Probe - Implemented 2026-04-16

Goal: determine whether Computer Use can control Chrome or ChatGPT.app
consistently enough to justify further implementation.

Tasks:

1. Create the project scaffold and documentation.
2. Implement canonical prompt generation for prompts 1-34.
3. Implement a non-destructive `--status` command.
4. Implement target descriptors for Chrome and ChatGPT.app.
5. Implement non-submitting Computer Use feasibility planning for both targets.
6. Implement a dry-run mode that reports the intended automation steps.
7. Document whether Chrome remains preferred because it preserves the Time
   Stamper extension workflow.
8. Document whether ChatGPT.app exposes more reliable app-level state.
9. Document required Computer Use and macOS permissions.

Definition of done:

1. The tool can report planned checks for Chrome and ChatGPT.app.
2. No prompt is submitted during default status or dry-run checks.
3. The project has clear safety boundaries and state policy.
4. The implementation does not require Computer Use for protocol or state tests.

Implemented outcomes:

1. Added `gc_desktop_autorunner.py` with `--status`, `--dry-run`, `--topic`,
   and `--target chrome|chatgpt-app|both`.
2. Added `gc_desktop_autorunner_core.py` for deterministic prompt generation,
   topic substitution, prompt numbering, protocol fingerprints, and validation
   for prompts 1-34.
3. Added `gc_desktop_state.py` with a readable JSON state model at
   `~/.grand_chronology_desktop_autorunner_state.json`, safe defaults,
   normalization, recovery from corrupt state, and forbidden credential-like
   key detection.
4. Added `gc_desktop_control.py` with non-submitting target descriptors for
   Chrome and ChatGPT.app plus dry-run planning for target activation,
   foreground confirmation, input-area checks, prompt-text preparation, future
   submission gating, and future response-completion detection.
5. Added tests for canonical prompt generation, prompt count, topic
   substitution, state defaults, state serialization and normalization, target
   descriptors, dry-run planning, and non-submission safety.
6. Documented that Chrome remains the candidate that preserves the Time
   Stamper Chrome extension workflow.
7. Documented that ChatGPT.app may expose different app-level state, but Phase
   1 does not verify installation, login state, foreground state, input focus,
   or response-completion signals.
8. Documented that no automated Phase 1 command requires Computer Use, Chrome,
   ChatGPT.app, or macOS Accessibility permission.

Phase 1 did not perform live Computer Use inspection and did not activate
Chrome or ChatGPT.app. It did not paste, type, click Send, press Return, submit
prompts, export transcripts, inspect credentials, control the ChatGPT web DOM,
use Playwright, use Selenium, use browser debugging protocols, or submit
prompts through an API.

### Phase 2: Single-Prompt Submission Prototype - Implemented 2026-04-17

Goal: prove that the tool can submit one prompt through the selected desktop
target under user supervision.

Tasks:

1. Add a command to copy Prompt #1.
2. Add a command to activate the selected target and paste Prompt #1.
3. Add an explicit submission command that presses Return only after user
   confirmation.
4. Save state immediately after submission.
5. Record whether the prompt was submitted, not whether the response was
   complete.

Definition of done:

1. One prompt can be submitted through the selected target in a controlled test.
2. The state file records the submitted prompt.
3. The tool does not proceed to Prompt #2 automatically.

Implemented outcomes:

1. Added `--copy-prompt-1` to copy Prompt #1 to the clipboard and
   record local state as `copied`.
2. Added `--paste-prompt-1`, gated by `--confirm-input-focused` and the exact
   confirmation text `PASTE PROMPT 1`, to copy Prompt #1, activate a
   single selected target, and issue Command-V through macOS System Events.
3. Added `--submit-prompt-1`, gated by `--confirm-input-focused` and the exact
   confirmation text `SUBMIT PROMPT 1`, to activate the selected target and
   press Return through macOS System Events.
4. Kept `--target both` invalid for Phase 2 desktop actions because paste and
   submission must address one selected target.
5. Saved state immediately after successful Prompt #1 submission, recording
   Prompt #1 as `submitted`, leaving `completed_at_utc` unset, keeping
   `current_prompt_index` at 1, and pausing for manual response review.
6. Added tests for Phase 2 command construction, confirmation gates, state
   transition behavior, and non-use of clipboard/desktop automation during
   automated tests.

Phase 2 does not detect response completion, proceed to Prompt #2, automate
Prompt #35, inspect credentials, control the ChatGPT web DOM, use Playwright,
use Selenium, use browser debugging protocols, or submit prompts through an
API. The local prototype uses macOS clipboard and System Events commands for
explicitly confirmed paste and submit actions; Computer Use remains a
replaceable future backend rather than a dependency of the local protocol or
state core.

Prompt numbering support remains available in the protocol core for reporting
and validation, but the default submitted prompt text is unnumbered. For topic
`the Big Bang`, Prompt #1 is `What is the Big Bang?`.

Live smoke-test result:

1. A controlled ChatGPT.app smoke test was completed on 2026-04-17 with topic
   `the Big Bang`.
2. The submitted Prompt #1 text was unnumbered: `What is the Big Bang?`.
3. The selected model shown in the native app was ChatGPT GPT-5.4 Thinking.
4. No Extended Thinking option was observed in the native ChatGPT macOS
   application during this test, unlike the browser ChatGPT interface.
5. ChatGPT.app activation succeeded.
6. The initial Return keystroke failed until macOS System Events permissions
   were updated.
7. After the permission update, the guarded submit command issued Return
   successfully.
8. The ChatGPT.app response finished by manual observation.
9. The response content was reviewed as smoke-test output only, not archived as
   an official Grand Chronology transcript.
10. Local state recorded Prompt #1 as `submitted`, not `completed`.
11. The tool did not proceed to Prompt #2.
12. Response completion remains a manual observation and is not automatically
   detected in Phase 2.
13. A minor post-test metadata and summary prompt was later added manually to
   the original smoke-test conversation. It was contextual test housekeeping,
   not part of the automated Phase 2 protocol.
14. Future macOS ChatGPT smoke tests should use a fresh ChatGPT session when
   practical.

### Phase 3: Supervised Sequential Submission - Implemented 2026-04-17

Goal: support prompts 1-34 with manual completion confirmation.

Tasks:

1. Implement prompt queue state for prompts 1-34.
2. Add resume support from the last incomplete prompt.
3. Add manual controls for mark-complete, retry, pause, and stop.
4. Add conservative logging of submitted prompt numbers and timestamps.
5. Stop before Prompt #35 by default.

Definition of done:

1. The user can run through prompts 1-34 with one confirmation step per prompt.
2. An interrupted run can resume without losing track of submitted prompts.
3. Prompt #35 remains manual by default.

Implemented outcomes:

1. Added `--new-run` to initialize a fresh Phase 3 run state for one topic and
   one selected target without submitting anything.
2. Kept existing Phase 2 smoke-test state from being treated as a Phase 3 run;
   Phase 3 queue actions require a fresh `phase-3` run state.
3. Added `--status` and `--resume` inspection output showing topic, target,
   run status, current prompt index, per-prompt state summary, last action,
   pause/failure reason, and whether the next desktop submission is allowed.
4. Added `--paste-current`, gated by `--confirm-input-focused` and the exact
   confirmation text `PASTE CURRENT PROMPT`, to copy and paste the current
   unnumbered prompt into a single selected target.
5. Added `--submit-current`, gated by `--confirm-input-focused` and the exact
   confirmation text `SUBMIT CURRENT PROMPT`, to press Return in a single
   selected target.
6. Preserved `--target chrome` and `--target chatgpt-app` for desktop actions
   and kept `--target both` invalid for paste and submit actions.
7. Added `--mark-complete` to record `completed_at_utc` only after the user
   manually confirms response completion, then advance to the next prompt.
8. Added `--retry-current`, `--pause`, and `--stop` state controls that do not
   paste, type, press Return, click Send, or submit prompts.
9. Saved state immediately after successful submission, recording the current
   prompt as `submitted`, leaving `completed_at_utc` unset, and pausing for
   manual completion confirmation.
10. Added a hard stop after Prompt #34 is marked complete, advancing state to
    the manual Prompt #35 handoff without generating or submitting Prompt #35.
11. Added Phase 3 tests for new-run state initialization, current prompt
    selection, unnumbered prompt text, manual mark-complete advancement,
    submitted-not-completed pause behavior, Prompt #35 stopping, target
    rejection, confirmation gates, non-submission safety, state
    serialization/normalization, and lack of Computer Use, Chrome, ChatGPT.app,
    or macOS Accessibility requirements for automated tests.

Phase 3 does not detect response completion, proceed automatically after
submission, automate Prompt #35, inspect credentials, control the ChatGPT web
DOM, use Playwright, use Selenium, use browser debugging protocols, or submit
prompts through an API. Response-completion detection remains Phase 4 research.

Live smoke-test result:

1. A controlled ChatGPT.app Phase 3 smoke test was completed on 2026-04-17
   with topic `the Big Bang`.
2. Prompt #1 was pasted and submitted through the guarded `--paste-current` and
   `--submit-current` commands after the required manual confirmation gates.
3. The first submitted Prompt #1 attempt displayed `Stopped reasoning` in
   ChatGPT.app, so the tool correctly did not mark the prompt complete or
   advance to Prompt #2.
4. A clean retry restarted from `INPUT FOCUSED`, pasted and submitted Prompt
   #1, and advanced only after the user manually confirmed response completion
   and ran `--mark-complete`.
5. Prompt #2 was pasted, submitted, manually confirmed complete, and marked
   complete through the same Phase 3 workflow.
6. Final status showed Prompts #1-#2 as `completed`, Prompt #3 as `pending`,
   and the run as `active`.
7. The smoke test used no automatic response-completion detection and did not
   generate or submit Prompt #35.
8. The previous Phase 3 smoke-test conversation was later archived at
   `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-4-17 11-24-1-Big_Bang_Explanation.md`.
9. The corresponding local autorunner state was stopped on 2026-04-17. Future
   smoke tests must begin with `--new-run` and must not resume the archived Big
   Bang smoke-test state.

### Phase 4: Read-Only Response Completion Probe Research - Implemented 2026-04-17

Goal: determine whether Chrome or ChatGPT.app exposes completion signals that
could eventually support reliable automatic advancement.

Tasks:

1. Inspect or report Chrome and ChatGPT.app state during idle, streaming, and
   completed response states.
2. Identify possible completion signals, if any.
3. Implement a read-only completion probe.
4. Preserve pause-on-uncertainty behavior.
5. Test probe classification without requiring Chrome, ChatGPT.app, Computer
   Use, macOS Accessibility permission, or a live ChatGPT session.

Definition of done:

1. Completion detection is documented as advisory only and not yet reliable
   enough for supervised automatic advancement.
2. The tool never advances automatically based on Phase 4 probe output.

Implemented outcomes:

1. Added `--probe-completion` as a read-only advisory diagnostic command for a
   single selected target, `chrome` or `chatgpt-app`.
2. Added `CompletionProbeResult` and probe normalization in
   `gc_desktop_control.py` with these conservative states:
   `unknown`, `not_ready`, `possibly_streaming`, `possibly_complete`,
   `stopped_or_interrupted`, `target_not_foreground`, and `unsupported`.
3. Added read-only foreground application inspection through `osascript`.
4. Added a bounded read-only Accessibility snapshot attempt for visible UI
   labels or text when the selected target is foreground.
5. Added conservative classification for possible stop-generation, send,
   input, and stopped/interrupted signals.
6. Added saved-target consistency handling: if the saved Phase 3 target and
   requested probe target disagree, the command reports ambiguity and does not
   inspect the desktop.
7. Kept probe output advisory only. It does not paste, type, press Return,
   click Send, click Stop, write the clipboard, save state, mark prompts
   complete, advance prompts, submit prompts, or automate Prompt #35.
8. Added `--phase4-smoke-test` to initialize a fresh local smoke-test run state
   and print the manual live-observation checklist without executing desktop
   actions.
9. Added `test_gc_desktop_phase4.py` for result normalization, target-not-
   foreground behavior, unsupported environment behavior, read-only CLI
   behavior, state non-mutation, no auto-mark-complete, no auto-advance, fresh
   smoke-test initialization, and injected signal classification.

Phase 4 does not implement automatic advancement, automatic mark-complete,
automatic prompt submission, automatic Prompt #35 handling, Computer Use
integration, Playwright, Selenium, browser debugging, direct ChatGPT web DOM
automation, API prompt submission, credential inspection, cookie inspection,
profile inspection, token storage, or raw Accessibility text persistence.

Closeout result:

1. ChatGPT.app live smoke testing completed on 2026-04-17 with topic `the Big
   Bang`. Prompts #1-#3 required manual completion confirmation, and immediate
   and delayed post-submit probes returned `unknown` with no readable
   Accessibility completion signals.
2. Chrome live smoke testing completed on 2026-04-17 with topic `the Big Bang`.
   Prompts #1-#4 required manual completion confirmation, and immediate and
   delayed post-submit probes returned `unknown` with no readable Accessibility
   completion signals.
3. Neither ChatGPT.app nor Chrome is readiness-approved for Phase 5 automatic
   advancement.
4. Phase 5 must remain gated unless a future target-specific probe demonstrates
   reliable completion detection under documented live conditions.

### Phase 4.5: Phase 5 Readiness Gate - Implemented 2026-04-17

Goal: prevent Phase 5 from converting advisory probe output into automatic
advancement before a target has documented live reliability evidence.

Implemented outcomes:

1. Added a non-mutating Phase 5 readiness-gate helper in
   `gc_desktop_autorunner.py`.
2. Kept the default readiness-approved target list empty. Neither Chrome nor
   ChatGPT.app is approved for automatic advancement by default.
3. Required future Phase 5 automation to reject `unknown`, `not_ready`,
   `possibly_streaming`, `stopped_or_interrupted`, `target_not_foreground`, and
   `unsupported` probe results.
4. Required `possibly_complete` to remain insufficient unless the selected
   target has passed the documented readiness gate and the local run state is
   narrowly valid.
5. Required target consistency, an active non-paused run, no recorded failure,
   current prompt range 1-34, and local prompt status `submitted`,
   `response_waiting`, or `response_detected`.
6. Preserved Prompt #35 as excluded from Phase 5 automation.
7. Added `test_gc_desktop_phase5_readiness.py` to prove unsafe probe states,
   target mismatch, pending prompts, Prompt #35 handoff, paused/stopped/failed
   runs, low confidence, and unapproved targets cannot pass the gate.

Readiness standard:

Phase 5 automatic advancement may be enabled for a target only after repeated
live probe tests show that the probe does not report `possibly_complete` during
streaming, stopped, interrupted, login, modal, verification, subscription,
account-selection, wrong-target, target-not-foreground, pending-prompt, Prompt
#35 handoff, or ambiguous UI states.

Readiness evidence must be target-specific. ChatGPT.app and Chrome must not be
treated as equivalent. If only one target proves reliable, Phase 5 must be
limited to that target. If neither target proves reliable, Phase 5 automatic
advancement must not be enabled.

Live probe evidence currently recorded:

1. 2026-04-17, `--probe-completion --target chatgpt-app`: returned
   `target_not_foreground` with confidence `1.00` because the frontmost
   application was Codex, not ChatGPT. This validates the foreground guard but
   does not validate streaming or completion detection.
2. 2026-04-17, fresh Phase 4 smoke-test run for topic `the Big Bang`,
   `--probe-completion --target chatgpt-app` with ChatGPT.app foreground and
   Prompt #1 still pending: returned `not_ready` with confidence `0.95`
   because the local prompt status was `pending`. This validates that pending
   local prompt state is not treated as completion but does not validate
   streaming or completion detection.
3. 2026-04-17, same fresh Phase 4 smoke-test run after Prompt #1 was submitted:
   immediate `--probe-completion --target chatgpt-app` returned `unknown` with
   confidence `0.00`. ChatGPT.app was foreground and Accessibility inspection
   was available, but it returned no readable completion signals.
4. 2026-04-17, same run after a short delay following Prompt #1 submission:
   `--probe-completion --target chatgpt-app` again returned `unknown` with
   confidence `0.00`, with no detected advisory signals. This evidence does not
   support ChatGPT.app readiness for Phase 5 automatic advancement.
5. 2026-04-17, same run: the Prompt #1 response was manually observed complete
   and recorded with `--mark-complete`, advancing the state to Prompt #2. Manual
   confirmation remained necessary because Phase 4 probes did not produce a
   completion signal.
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
   confirmation remained necessary because Phase 4 probes again did not produce
   a completion signal.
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

### Phase 5: Conservative Supervised Operations and Readiness Reporting - Implemented 2026-04-19

Goal: improve the Grand Chronology Autorunner's supervised workflow, reporting,
next-action guidance, diagnostic auditability, and readiness visibility without
enabling automatic advancement or introducing Computer Use.

Tasks:

1. Add read-only run reporting for local state, prompt-state counts, current
   prompt status, selected target, last action, pause or stop reason, and
   Prompt #35 exclusion.
2. Add read-only Phase 5 readiness-status reporting for Chrome and ChatGPT.app.
3. Report that the readiness-approved target list remains empty.
4. Explain that the Phase 4 smoke tests did not identify reliable completion
   signals for either tested target.
5. Add concise next-action guidance for active, paused, stopped, failed,
   pending, submitted, completed, and Prompt #35 handoff states.
6. Optionally add structured diagnostic export if it can be implemented as
   local metadata only and without prohibited material.
7. Preserve the existing Phase 5 readiness gate and keep Chrome and ChatGPT.app
   unapproved for automatic advancement.
8. Keep Phase 5 testable without Computer Use, Chrome, ChatGPT.app, macOS
   Accessibility permission, browser profiles, network access, or a live
   ChatGPT session.

Definition of done:

1. Read-only run reporting is implemented.
2. Read-only readiness-status reporting is implemented.
3. Next-action guidance is clear and deterministic.
4. Diagnostic export is implemented if it fits the architecture cleanly;
   otherwise the omission is documented.
5. Chrome and ChatGPT.app remain unapproved for automatic advancement.
6. Phase 5 commands do not paste, type, press Return, click Send, click Stop,
   write the clipboard, mark prompts complete, advance prompts, submit prompts,
   or automate Prompt #35.
7. Phase 5 tests prove reporting commands are read-only and require no
   Computer Use, Chrome, ChatGPT.app, macOS Accessibility permission, browser
   profiles, network access, or live ChatGPT session.
8. Local state remains recoverable after interruption.

Implemented outcomes:

1. Added `--run-report` as a read-only local state report covering run id, run
   phase, run status, selected target, topic, current prompt index, current
   prompt status, prompt-state counts and ranges, last action, pause or stop
   reason, failure reason, desktop-submission eligibility, Prompt #35
   exclusion, Phase 5 readiness-approved targets, the Phase 4 advisory
   conclusion, and the next required manual action.
2. Added `--phase5-readiness-status` as a read-only readiness report for
   Chrome and ChatGPT.app.
3. Kept the readiness-approved target list empty. Chrome and ChatGPT.app remain
   unapproved for automatic advancement.
4. Reported that current Phase 4 evidence does not support automatic
   advancement because ChatGPT.app Prompts #1-#3 and Chrome Prompts #1-#4
   required manual completion confirmation and post-submit probes returned
   `unknown` with no readable Accessibility completion signals.
5. Preserved the rule that `possibly_complete` is insufficient unless the
   selected target is explicitly readiness-approved and all Phase 5 gate
   conditions pass.
6. Added deterministic next-action guidance for no-run, pending, submitted,
   stopped, failed, paused, and Prompt #35 handoff states. `--status` now
   includes this guidance.
7. Added `--export-diagnostics PATH` for local diagnostic metadata JSON export.
   The export excludes assistant response content, official transcripts,
   credentials, cookies, browser sessions, browser profiles, API keys, OAuth
   material, access tokens, raw Accessibility text, ChatGPT page contents, and
   Prompt #35 metadata contents beyond noting that Prompt #35 remains manual.
8. Added `test_gc_desktop_phase5_reporting.py` to prove Phase 5 reporting
   commands are read-only, do not call desktop action or state-mutation paths,
   leave saved run state unchanged, report Chrome and ChatGPT.app as
   unapproved, keep the approved-target list empty, reject `possibly_complete`
   for unapproved targets, and provide correct next-action guidance.
9. Documented a Phase 5 read-only smoke check in README using `--run-report`,
   `--phase5-readiness-status`, and `--export-diagnostics PATH`, with expected
   results confirming no state mutation, no desktop action, no Computer Use,
   empty readiness-approved targets, Chrome and ChatGPT.app unapproved,
   disabled automatic advancement, and manual Prompt #35 exclusion.

Phase 5 does not implement automatic response-completion advancement, automatic
mark-complete, automatic prompt submission, Prompt #35 automation, Computer Use
integration, Playwright, Selenium, browser debugging, direct ChatGPT web DOM
automation, API prompt submission, credential inspection, cookie inspection,
profile inspection, token storage, raw Accessibility text storage, or ChatGPT
page-content storage.

### Phase 6: Prompt #35 Pause and Handoff - Implemented 2026-04-19

Goal: integrate the established manual Prompt #35 workflow.

Tasks:

1. Stop automatically after Prompt #34.
2. Display Prompt #35 manual instructions.
3. Add a read-only Prompt #35 status command.
4. Add a read-only Prompt #35 metadata skeleton preview.
5. Preserve the default manual timestamp and AI-generated-title workflow.
6. Preserve Phase 5 readiness gates and the empty readiness-approved target
   list.

Definition of done:

1. The tool does not override the manual timestamp workflow.
2. Prompt #35 completion remains manual.
3. Prompt #35 status and preview commands do not paste, type, press Return,
   click Send, click Stop, write the clipboard, mark prompts complete, advance
   prompts, submit prompts, or mutate state.
4. The preview contains required metadata fields, required timestamp-format
   placeholders, and the closing summary request phrase.
5. The preview does not infer or fabricate the AI-generated title and does not
   include live timestamp values by default.

Implemented outcomes:

1. Added `--prompt-35-status` as a read-only handoff report covering whether a
   Phase 3 run exists, run id, topic, selected target, current prompt index,
   run status, Prompts #1-#34 completion, Prompt #35 handoff readiness, manual
   policy, required metadata fields, required timestamp formats, and next
   required manual action.
2. Added `--prompt-35-preview` as a read-only manual metadata skeleton preview.
   The preview is labeled as manual preview only, uses placeholders, includes
   the canonical summary request phrase, does not include live timestamp values
   by default, and does not infer or fabricate the AI-generated title.
3. Improved `--status` and `--run-report` with Prompt #35 handoff status and
   preview availability guidance.
4. Did not implement optional `--copy-prompt-35-preview`; Phase 6 intentionally
   remains read-only and avoids clipboard writes.
5. Added `test_gc_desktop_phase6.py` to prove Prompt #35 status and preview
   behavior is read-only, covers no-run, incomplete, stopped, failed, and
   handoff-ready states, preserves the Phase 5 empty readiness-approved target
   list, and requires no Chrome, ChatGPT.app, Computer Use, macOS Accessibility
   permission, browser profiles, network access, or live ChatGPT session.

Phase 6 does not implement automatic Prompt #35 submission, Prompt #35
completion marking, automatic advancement, Computer Use integration,
Playwright, Selenium, browser debugging, direct ChatGPT web DOM automation, API
prompt submission, credential inspection, cookie inspection, profile
inspection, token storage, raw Accessibility text storage, ChatGPT page-content
storage, clipboard writes, or live timestamp generation by default.

### Phase 7: Production Readiness Review - Implemented 2026-04-20

Goal: decide whether the Grand Chronology Autorunner is usable for real Grand
Chronology sessions.

Tasks:

1. Run regression tests for core and state logic.
2. Run manual supervised smoke tests with Chrome and ChatGPT.app where feasible.
3. Document required macOS permissions and any later explicitly authorized
   Computer Use permissions, if applicable.
4. Document known failure modes.
5. Document recovery procedures.
6. Decide whether the tool is experimental, supervised-production, or not
   recommended.

Definition of done:

1. The README states the production recommendation clearly.
2. The changelog records the implementation status.
3. The tool's limits are explicit.

Implemented outcomes:

1. Added `--phase7-production-readiness-report` as a read-only production
   readiness report.
2. The report summarizes the canonical application identity, implemented
   phases, current production recommendation, readiness-approved targets,
   Chrome readiness status, ChatGPT.app readiness status, Prompt #35 policy,
   Computer Use policy, automatic advancement status, manual operator
   responsibilities, known failure modes, recovery procedures, local
   permission requirements, verification commands, and saved-run suitability.
3. The deterministic production recommendation is `experimental supervised use
   only`, with recommendation category `experimental only`.
4. The report states that the implementation is not recommended for unattended
   production automation or official real-session automation without close
   human supervision.
5. The readiness-approved target list remains empty. Chrome and ChatGPT.app
   remain unapproved for automatic advancement.
6. Automatic advancement remains disabled. A `possibly_complete` probe result
   remains insufficient for unapproved targets.
7. Prompt #35 remains manual by default. Phase 7 does not submit Prompt #35,
   write the clipboard, generate live timestamp values by default, infer the
   AI-generated title, mark Prompt #35 complete, or advance from Prompt #35
   report output.
8. Computer Use remains deferred to a later explicitly authorized feasibility
   phase and is not imported or invoked by Phase 7.
9. The Phase 7 report is testable without Chrome, ChatGPT.app, macOS
   Accessibility permission, browser profiles, network access, or a live
   ChatGPT session.
10. Existing saved Big Bang smoke-test runs are identified as unsuitable for
    production use and must not be treated as official Grand Chronology
    sessions.
11. Added `test_gc_desktop_phase7.py` to prove the Phase 7 report is read-only,
    does not mutate state, does not call desktop action paths, does not write
    the clipboard, preserves the empty readiness-approved target list, keeps
    Chrome and ChatGPT.app unapproved, keeps automatic advancement disabled,
    keeps Prompt #35 manual, does not import or invoke Computer Use, requires
    no live target or network session, and includes known failure modes,
    recovery procedures, local permission requirements, verification commands,
    saved-run suitability, and the conservative production recommendation.

Phase 7 does not implement automatic response-completion advancement,
automatic mark-complete, automatic prompt submission, Prompt #35 automation,
Computer Use integration, Playwright, Selenium, browser debugging, direct
ChatGPT web DOM automation, API prompt submission, credential inspection,
cookie inspection, profile inspection, token storage, raw Accessibility text
storage, ChatGPT page-content storage, clipboard writes, live timestamp
generation by default, or AI-generated-title inference.

### Phase 8: Read-Only Computer Use Feasibility Study Scope - Implemented 2026-04-20

Computer Use is deferred until after Phase 5 reporting, Phase 6 Prompt #35
handoff, and Phase 7 production readiness review. Phase 8 begins the Computer
Use feasibility study as a read-only scope scaffold. It does not import,
invoke, or perform live Computer Use observation. Any future live Computer Use
phase must begin as a separately authorized read-only feasibility observation.
It must not paste, submit, click, mark prompts complete, advance prompts, or
automate Prompt #35.

Goal: determine whether Computer Use can safely observe Chrome or ChatGPT.app
state under documented live conditions without inspecting credentials, cookies,
browser profiles, tokens, OAuth material, browser sessions, or authentication
material.

Tasks:

1. Define the exact read-only Computer Use inspection surface before any live
   test.
2. Compare Computer Use observations with manual operator observations.
3. Record target-specific evidence separately for Chrome and ChatGPT.app.
4. Pause or report `unknown` when target focus, input focus, response state, or
   application context is ambiguous.
5. Preserve all Phase 5 reporting and readiness gates.

Definition of done:

1. Computer Use feasibility results are documented as read-only evidence.
2. No prompt is pasted, submitted, marked complete, or advanced through
   Computer Use.
3. No target is readiness-approved unless separate documented evidence proves
   reliability under the existing readiness standard.

Implemented outcomes:

1. Added `--phase8-computer-use-feasibility-report` as a read-only scope report.
2. The report defines the exact allowed future Computer Use inspection surface:
   high-level active target candidate, obvious Chrome or ChatGPT.app context,
   non-secret visible UI state needed for feasibility classification, manual
   observation comparison, and summarized non-sensitive feasibility results.
3. The report prohibits paste, typing, Return, Send, Stop, clipboard reads or
   writes, prompt submission, prompt completion marking, queue advancement,
   Prompt #35 automation, credential inspection, cookie inspection, browser
   profile inspection, browser session inspection, token inspection, OAuth
   material inspection, API key inspection, Playwright, Selenium, browser
   debugging protocols, direct ChatGPT web DOM automation, and API prompt
   submission.
4. The report defines mandatory pause conditions for login screens, account
   selection, subscription prompts, human verification, security prompts,
   credential or profile screens, ambiguous target focus, ambiguous input
   focus, ambiguous response-completion state, and any situation requiring
   sensitive account or browser material.
5. The report preserves the Phase 7 production recommendation:
   `experimental supervised use only`.
6. The readiness-approved target list remains empty. Chrome and ChatGPT.app
   remain unapproved for automatic advancement.
7. Automatic advancement remains disabled. Prompt #35 remains manual by
   default.
8. Added `test_gc_desktop_phase8.py` to prove the scaffold is read-only, does
   not mutate state, does not call desktop action paths, does not write the
   clipboard, does not import or invoke Computer Use, requires no live Chrome,
   ChatGPT.app, macOS Accessibility permission, browser profile, network
   access, or live ChatGPT session, and preserves Phase 5, Phase 6, and Phase 7
   safety boundaries.

Phase 8 does not implement live Computer Use observation, automatic
response-completion advancement, automatic mark-complete, automatic prompt
submission, Prompt #35 automation, Playwright, Selenium, browser debugging,
direct ChatGPT web DOM automation, API prompt submission, credential
inspection, cookie inspection, profile inspection, token storage, raw
Accessibility text storage, ChatGPT page-content storage, clipboard writes,
live timestamp generation by default, or AI-generated-title inference.

### Phase 9: Live Read-Only Computer Use Feasibility Observation - Implemented 2026-04-20

Phase 9 is implemented after the Phase 8 scope scaffold. It uses a dedicated
explicit command, remains read-only, and follows the allowed inspection
surface, prohibited actions, and pause conditions defined in Phase 8.

Goal: compare live read-only Computer Use observations with manual operator
observations for Chrome and ChatGPT.app without inspecting credentials,
cookies, browser profiles, tokens, OAuth material, browser sessions, or
authentication material.

Tasks:

1. Add a dedicated live-observation command for Phase 9; do not run Computer
   Use from `--status`, `--run-report`, `--phase7-production-readiness-report`,
   `--phase8-computer-use-feasibility-report`, imports, tests, or passive
   reports.
2. Keep the live observation bounded to high-level target and UI-state
   feasibility evidence.
3. Record only non-sensitive summary classifications, confidence, target,
   timestamp, and reason.
4. Pause or return `unknown` for login, account-selection, subscription,
   verification, security, credential, profile, cookie, token, OAuth, browser
   session, ambiguous target, ambiguous input focus, or ambiguous response
   state.
5. Preserve all Phase 5 readiness gates and the Phase 7 production
   recommendation.

Definition of done:

1. Live observations are target-specific and documented separately for Chrome
   and ChatGPT.app.
2. No prompt is pasted, submitted, marked complete, advanced, or automated
   through Computer Use.
3. No target is readiness-approved unless separate repeated evidence satisfies
   the existing Phase 5 readiness standard.
4. Phase 9 tests prove that no clipboard read or write, prompt submission,
   prompt completion marking, queue advancement, Prompt #35 automation,
   credential inspection, cookie inspection, browser profile inspection,
   browser session inspection, token inspection, OAuth inspection, browser
   debugging, direct ChatGPT web DOM control, or API prompt submission occurs.
5. `--phase8-computer-use-feasibility-report` remains a scope report only and
   does not perform live Computer Use observation.

Implemented outcomes:

1. Added `--phase9-live-readonly-computer-use-observation` as the dedicated
   Phase 9 command. It is the only CLI path allowed to call the live
   read-only Computer Use observation adapter.
2. Added pure Phase 9 observation classification helpers that report only
   requested target, observed target classification, high-level UI state
   classification, whether the target appears potentially observable,
   confidence, reason, observation timestamp, and explicit safety result.
3. Added a bounded live observation adapter boundary. The local CLI does not
   import a Computer Use package by default; if no local live observation
   adapter is available, the command returns a safe `unavailable` result
   without desktop inspection.
4. Sensitive or ambiguous observation summaries produce conservative
   non-success results such as `unknown`, `paused`, or `unavailable`.
5. The Phase 9 report does not mutate state, read or write the clipboard,
   paste, type, press Return, click Send, click Stop, submit prompts, mark
   prompts complete, advance prompts, or automate Prompt #35.
6. The Phase 9 report states that screenshots, raw page contents, raw
   Accessibility text, browser contents, browser profiles, session material,
   cookies, credentials, access tokens, OAuth material, API keys, and ChatGPT
   authentication material are not stored.
7. The Phase 7 production recommendation remains `experimental supervised use
   only`.
8. The readiness-approved target list remains empty. Chrome and ChatGPT.app
   remain unapproved for automatic advancement.
9. Automatic advancement remains disabled. Prompt #35 remains manual by
   default.
10. Added `test_gc_desktop_phase9.py` to prove the dedicated command path,
    passive-report isolation, state non-mutation, no desktop action calls, no
    clipboard reads or writes, no prompt submission, no prompt completion
    marking, no queue advancement, no Prompt #35 automation, conservative
    sensitive/ambiguous classification, and no live Chrome, ChatGPT.app, macOS
    Accessibility permission, browser profile, network access, live ChatGPT
    session, or actual Computer Use requirement for tests.

Phase 9 does not implement automatic response-completion advancement,
automatic mark-complete, automatic prompt submission, Prompt #35 automation,
readiness approval, Playwright, Selenium, browser debugging, direct ChatGPT web
DOM automation, API prompt submission, credential inspection, cookie
inspection, profile inspection, token storage, raw Accessibility text storage,
ChatGPT page-content storage, clipboard reads or writes, live timestamp
generation by default, or AI-generated-title inference.

### Phase 10: Authorized Computer Use Adapter Session Test - Implemented 2026-04-21

Phase 10 is implemented as the dedicated explicit command
`--phase10-authorized-computer-use-adapter-session-test`. The implementation
accepts an injected Phase 10 adapter boundary and defaults to a safe
`unavailable` result when no live adapter is supplied. It does not by itself
enable automatic advancement, approve Chrome or ChatGPT.app, automate Prompt
#35, or convert the Autorunner into unattended production automation.
The evaluated local Python CLI architecture does not claim ordinary direct
runtime invocation of the bundled `Computer Use` plugin. Phase 10 therefore
uses only the dedicated adapter boundary and, when explicitly configured, a
clearly named development-only / Codex-session-only bridge hook. Without that
explicit bridge, the dedicated command remains conservatively `unavailable`.

Goal: test whether a dedicated Computer Use adapter can support a supervised
Grand Chronology session workflow while preserving the canonical prompt
protocol, state recovery, credential restrictions, and pause-on-uncertainty
rules.

Implemented work:

1. Added the dedicated Phase 10 command boundary before any Phase 10 adapter is
   invoked.
2. Kept passive reports, Phase 9 observation, imports, tests, and help output
   free of Phase 10 adapter invocation.
3. Added dependency injection so tests can pass mocked Phase 10 adapter
   summaries without live Computer Use execution.
4. Documented that the local Python CLI does not represent the bundled plugin
   as an ordinary directly callable runtime dependency and added only an
   explicitly named development-only / Codex-session-only bridge point.
5. Began conservatively with adapter-boundary classification only. No prompt
   submission path, completion path, queue advancement path, Prompt #35 path,
   or automatic advancement path was enabled.
6. Preserved credential, cookie, token, OAuth, browser-profile,
   browser-session, API-key, and ChatGPT authentication exclusions.
7. Added conservative classification for login, verification, subscription,
   account-selection, security, ambiguous target, ambiguous input focus,
   ambiguous response-completion, target mismatch, and prohibited action
   signals.
8. Kept target-readiness evidence separate for Chrome and ChatGPT.app and left
   the readiness-approved target list empty.
9. Added exact safety-report output and regression tests for the dedicated
   Phase 10 boundary.

Definition of done:

1. Computer Use is invoked only by the dedicated Phase 10 path.
2. Tests prove passive reports still do not invoke Computer Use.
3. Tests prove state is not mutated by the Phase 10 adapter session test.
4. Prompt submission, completion marking, queue advancement, and Prompt #35
   handling remain disabled until separately implemented and verified under a
   later explicit action-class phase.
5. Chrome and ChatGPT.app remain unapproved for automatic advancement.
6. Automatic advancement remains disabled, Prompt #35 remains manual, and the
   Phase 7 production recommendation remains conservative.

### Phase 11: Development-Only / Codex-Session-Only Bridge Validation - Implemented 2026-04-21

Phase 11 is implemented as the dedicated explicit command
`--phase11-development-only-codex-session-only-bridge-validation`. It is
separate from Phase 10 and must not be described as ordinary local Python
runtime integration, production automation, target approval, automatic
advancement, or Prompt #35 automation.
Phase 10 established the truthful boundary that the local Python CLI does not
claim ordinary direct runtime invocation of the bundled `Computer Use`
plugin. Phase 11 preserves that boundary and evaluates only whether an
explicitly labeled development-only / Codex-session-only bridge can produce
bounded, conservative session evidence under its own dedicated explicit
command.

Goal: validate whether an explicitly labeled development-only /
Codex-session-only bridge can provide high-level, non-sensitive session
classification for supervised Grand Chronology experimentation without
weakening the canonical prompt protocol, state safety, credential
restrictions, Prompt #35 manual handoff, or pause-on-uncertainty rules.

Implemented work:

1. Added a separately named dedicated Phase 11 command and kept Phase 10
   behavior separate and unchanged.
2. Kept `--status`, `--run-report`, `--phase5-readiness-status`,
   `--prompt-35-status`, `--prompt-35-preview`,
   `--phase7-production-readiness-report`,
   `--phase8-computer-use-feasibility-report`,
   `--phase9-live-readonly-computer-use-observation`,
   `--phase10-authorized-computer-use-adapter-session-test`, `--help`,
   imports, and tests free of Phase 11 bridge invocation.
3. Added explicit dependency injection plus a separately named optional
   development-only / Codex-session-only bridge hook for the dedicated Phase 11
   command only.
4. Restricted Phase 11 output to high-level, non-sensitive bridge-validation
   evidence and explicit safety classifications.
5. Preserved the prohibitions on paste, typing, Return key, Send click, Stop
   click, prompt submission, prompt completion marking, queue advancement,
   Prompt #35 automation, clipboard reads or writes, and local state mutation.
6. Preserved the prohibitions on credential, cookie, browser-profile,
   browser-session, token, OAuth, API-key, ChatGPT authentication, screenshot,
   raw page-content, and raw Accessibility-text inspection or storage.
7. Added conservative `paused`, `refused`, `unknown`, and `unavailable`
   classification for protected, ambiguous, modal, or action-requiring
   contexts.
8. Kept the readiness-approved target list empty, kept Chrome and ChatGPT.app
   unapproved for automatic advancement, kept automatic advancement disabled,
   and kept the Phase 7 production recommendation as
   `experimental supervised use only`.
9. Added dedicated tests proving that the bridge remains Phase 11-command-
   only, passive commands remain bridge-free, Phase 10 remains separate, and
   no live Chrome, ChatGPT.app, macOS Accessibility permission, browser
   profile, network access, live ChatGPT session, or actual Computer Use
   execution is required for tests.

Definition of done:

1. The Codex-session-only bridge is reachable only through the dedicated Phase
   11 command.
2. Passive reports, help output, imports, tests, and Phase 10 do not invoke
   the Phase 11 bridge.
3. Phase 11 documentation and report output identify the bridge as
   development-only / Codex-session-only rather than ordinary runtime
   integration.
4. Prompt submission, completion marking, queue advancement, clipboard use,
   and Prompt #35 automation remain disabled unless a later separately named
   action-class phase authorizes them.
5. Chrome and ChatGPT.app remain unapproved for automatic advancement.
6. Automatic advancement remains disabled, Prompt #35 remains manual, and the
   Phase 7 production recommendation remains conservative.

### Phase 12: Development-Only / Codex-Session-Only Supervised Automation Action Test - Implemented 2026-04-21

Phase 12 is implemented as the dedicated explicit command
`--phase12-development-only-codex-session-only-supervised-automation-test`.
It is separate from Phase 10 and Phase 11 and must not be described as
ordinary local Python runtime integration, production automation, target
approval, automatic advancement, or Prompt #35 automation.

Goal: allow a development-only / Codex-session-only bridge to validate a
bounded high-level target summary and, only after exact operator
confirmations, execute one explicitly requested supervised action class
(`paste_current`, `submit_current`, or `paste_and_submit_current`) without
weakening the canonical protocol, state safety, Prompt #35 manual handoff, or
pause-on-uncertainty rules.

Implemented work:

1. Added a separately named dedicated Phase 12 command and kept Phase 10 and
   Phase 11 behavior separate and unchanged.
2. Added a separately named optional development-only / Codex-session-only
   automation bridge hook for the dedicated Phase 12 command only.
3. Restricted Phase 12 execution to exactly one explicitly requested action
   class per invocation.
4. Required exact confirmation gates for the Phase 12 command plus the
   existing paste and submit confirmations where applicable.
5. Preserved the prohibitions on Prompt #35 automation, completion marking,
   implicit queue advancement, automatic advancement, credential inspection,
   browser/session inspection, screenshot storage, raw page-content storage,
   raw Accessibility-text storage, and hidden boundary expansion.
6. Kept the readiness-approved target list empty, kept Chrome and ChatGPT.app
   unapproved for automatic advancement, kept automatic advancement disabled,
   and kept the Phase 7 production recommendation as
   `experimental supervised use only`.
7. Added dedicated tests proving that the bridge remains Phase 12-command-
   only, passive commands remain bridge-free, and the dedicated command can
   execute a bounded requested action with mocked desktop actions and state
   mutation only through its own explicit path.
8. Added the reusable workspace-local development-only / Codex-session-only
   bridge fixture `GC APPS/GC AUTORUNNER/dev/phase12_codex_session_bridge.py`
   and documented that smoke tests importing it by module name must set
   `PYTHONPATH="GC APPS/GC AUTORUNNER/dev"` explicitly.
9. Required Phase 12 paste-capable actions to obtain a bounded post-paste
   verification summary confirming that the current prompt is present in the
   intended ChatGPT input before state may be recorded as `copied` or
   `submitted` or before Return may be issued for
   `paste_and_submit_current`.
10. Updated the guarded paste/submit path so that, after
    `--confirm-input-focused`, it does not reactivate Chrome or ChatGPT.app
    during the current action.
11. Added safe-failure handling and automated coverage for Chrome omnibox
    capture, blank ChatGPT input after paste, wrong-input-surface outcomes,
    and unavailable post-paste verification.

Definition of done:

1. The Codex-session-only automation bridge is reachable only through the
   dedicated Phase 12 command.
2. Passive reports, help output, imports, tests, Phase 9, Phase 10, and Phase
   11 do not invoke the Phase 12 bridge.
3. Phase 12 documentation and report output identify the bridge as
   development-only / Codex-session-only rather than ordinary runtime
   integration.
4. Only the explicitly requested action class may execute, and any
   paste-capable action requires bounded post-paste verification that the
   current prompt is present in the intended ChatGPT input before `copied` or
   `submitted` state is recorded or Return is issued for submission.
5. Chrome and ChatGPT.app remain unapproved for automatic advancement.
6. Automatic advancement remains disabled, Prompt #35 remains manual, and the
   Phase 7 production recommendation remains conservative.
7. The workspace-local Phase 12 bridge fixture path and required `PYTHONPATH`
   convention are recorded in the implementation documentation.
8. After `--confirm-input-focused`, the guarded Phase 12 paste/submit path
   does not reactivate Chrome or ChatGPT.app during the current action.
9. Chrome omnibox capture, blank ChatGPT input, wrong-input-surface outcomes,
   and unavailable post-paste verification are treated as safe failures rather
   than successful submission.

### Phase 13: Development-Only / Codex-Session-Only Full Automation Test - Implemented 2026-04-22

Phase 13 is implemented as the dedicated explicit command
`--phase13-development-only-codex-session-only-full-automation-test`.
It is separate from Phase 12 and must not be described as ordinary local
Python runtime integration, production automation, general target approval,
or Prompt #35 automation.

Goal: provide the first bounded full-automation test loop for prompts 1-34
without weakening the canonical protocol, state-recovery requirements, or
Prompt #35 manual handoff.

Implemented work:

1. Added a separately named dedicated Phase 13 command and kept Phase 12
   behavior separate and unchanged.
2. Added a separately named optional development-only / Codex-session-only
   full automation bridge hook for the dedicated Phase 13 command only.
3. Added a bounded prompt loop that may paste, verify, submit, observe
   completion, mark complete, and advance prompts 1-34 only inside the
   dedicated Phase 13 command.
4. Added explicit backend metadata, ordered target fallback metadata, attempt
   history, and last-completion-evidence fields to the saved local state.
5. Added ordered target fallback support before successful submission of the
   current prompt, with the default ordered fallback `chrome`,
   then `chatgpt-app`, when the selected target is `both`.
6. Corrected fresh Phase 3 run initialization so `--new-run --target both`
   is accepted for Phase 13-capable ordered-fallback runs.
7. Corrected the Phase 13 prompt loop so a ready target is activated before
   the bounded foreground-ready arming step begins.
8. Required explicit completion evidence from a truthful live-observation path
   before automatic completion marking and queue advancement.
9. Preserved Prompt #35 as manual by default and kept the hard stop at the
   Prompt #35 handoff after Prompt #34 completion.
10. Added the reusable workspace-local development-only / Codex-session-only
   Phase 13 bridge fixture
   `GC APPS/GC AUTORUNNER/dev/phase13_codex_session_bridge.py`.
11. Extended the workspace-local Phase 13 bridge fixture so it supports
    shared stage summaries, target-specific stage summaries, and prompt-
    specific stage summaries, while truthfully identifying its completion
    outputs as synthetic fixture evidence.
12. Added `gc_phase13_backend.py` to normalize backend selection and ordered
   target fallback metadata separately from the protocol core.
13. Added a distinct truthful live completion-observation bridge at
    `GC APPS/GC AUTORUNNER/dev/phase13_truthful_live_completion_bridge.py`.
    The shipped default path performs high-level live foreground-target
    observation only, avoids raw Accessibility text, screenshots, raw page
    contents, browser/session material, browser debugging, ChatGPT web DOM
    control, and API submission, and returns completion unavailable unless a
    reliable high-level live completion observer is explicitly supplied.
14. Added dedicated tests proving that the Phase 13 bridge remains dedicated-
    command-only, the full loop can complete prompts 1-34 and stop at Prompt
    #35, ordered fallback can occur before submission, target activation now
    occurs before arming, target-specific fixture summaries support fallback
    in the same run, synthetic completion summaries pause safely instead of
    auto-advancing, and immediate completion cannot auto-advance without a
    prior waiting observation or minimum dwell.

Definition of done:

1. The Phase 13 bridge is reachable only through the dedicated Phase 13
   command.
2. Passive reports, Phase 9, Phase 10, Phase 11, Phase 12, imports, help, and
   tests do not invoke the Phase 13 bridge.
3. Prompts 1-34 can be completed in a bounded automated loop only when
   explicit completion evidence is present and is labeled as truthful live
   observation rather than synthetic fixture output.
4. Ordered fallback occurs only before successful submission of the current
   prompt.
5. A ready Phase 13 prompt attempt activates the selected target before the
   bounded foreground-ready arming step.
6. The workspace-local Phase 13 bridge fixture can return target-specific
   readiness and post-paste summaries when the requested target changes during
   lawful pre-submission fallback, but synthetic completion summaries do not
   qualify as truthful live completion evidence.
7. The separate truthful live completion-observation bridge returns
   `truthful_live_observation` completion evidence only when a live completion
   observer explicitly reports reliable completion for the selected foreground
   target; otherwise it returns a non-advancing classification.
8. Prompt #35 remains excluded by default.
9. The saved state records backend choice, fallback order, attempt history,
   and last completion evidence without storing credentials or other
   prohibited material.
10. Automatic completion also requires either a prior waiting completion
   observation or a minimum bounded dwell after submission.

## Required Safety Behavior

The tool must pause and require user action when it encounters:

1. ChatGPT.app not installed or not running.
2. Chrome not installed or not running when Chrome is the selected target.
3. Required macOS Accessibility permission missing, or a later explicitly
   authorized Computer Use dependency missing.
4. ChatGPT login prompt.
5. Human verification or security prompt.
6. Account selection or subscription prompt.
7. Unexpected modal dialog.
8. Ambiguous input focus.
9. Response timeout.
10. Loss of selected target foreground focus during submission.
11. Prompt #35.

## Verification Requirements

Before any production recommendation, verify:

1. Exactly 34 automated topical prompts are generated.
2. Prompts 1-34 match the canonical Grand Chronology protocol.
3. State can be saved, reloaded, and resumed.
4. Target activation does not submit prompts during status or dry-run checks.
5. Submission requires either explicit command invocation or an intentional run
   mode.
6. Prompt #35 remains manual by default.
7. No credentials, cookies, browser sessions, tokens, or API keys are stored.
8. The tool does not use Playwright, Selenium, browser debugging, direct web-DOM
   control, or API prompt submission.

## Risk Register

### Risk: No Target Exposes Reliable Completion State

If response completion cannot be detected through approved read-only probes or
Accessibility signals, automatic advancement should not be enabled. The tool
should remain a supervised submission assistant with manual completion
confirmation. Computer Use must not be used as a workaround in Phase 5.

### Risk: Premature Full Automation

Full automation is now owner-authorized as a future-phase objective, but it is
not enabled by the current implementation. It belongs only to documented
future phases after reliable completion detection, state recovery, target
consistency, and pause-on-uncertainty protections are demonstrated. Mitigation:
keep current reporting commands read-only, keep Phase 10 adapter testing
behind dedicated explicit commands, preserve Prompt #35 manual handling until
separately implemented, and require tests before any agentic action can submit,
mark complete, or advance prompts.

### Risk: Desktop Focus Loss

Desktop automation can submit text into the wrong application if focus changes.
Mitigation: verify the selected target is foreground before paste and before
Return.

### Risk: Unintended Prompt Submission

Prompt submission must never occur during status checks, dry runs, imports, or
tests. Submission should require an explicit user action or explicit run mode.

### Risk: Prompt #35 Workflow Conflict

The existing research workflow handles Prompt #35 manually. Mitigation: stop
after Prompt #34 by default and require explicit opt-in for any automatic
Prompt #35 behavior.

### Risk: Application Update Drift

Chrome, ChatGPT web, and ChatGPT.app updates may alter UI behavior or
Accessibility labels. Mitigation: use conservative detection, expose
diagnostics, and pause on uncertainty.

## Definition of Done

The Grand Chronology Autorunner is complete only if it can:

1. Generate canonical prompts 1-34.
2. Activate the selected desktop target.
3. Submit prompts under explicit user-controlled run conditions.
4. Track state after each prompt.
5. Resume safely after interruption.
6. Pause on uncertainty.
7. Stop before Prompt #35 by default.
8. Avoid credential, cookie, token, browser-session, and API-key storage.
9. Avoid Playwright, Selenium, browser debugging, direct web-DOM control, and API
   prompt submission.
10. Document its limitations and production recommendation clearly.
