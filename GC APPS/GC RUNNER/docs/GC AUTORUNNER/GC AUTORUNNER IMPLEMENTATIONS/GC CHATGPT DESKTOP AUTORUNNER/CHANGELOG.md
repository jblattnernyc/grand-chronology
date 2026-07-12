# Grand Chronology Autorunner Changelog

## [Unreleased] - 2026-06-23
### Added
- Added Phase 14 Stage 2E prompt-input focus verification metadata for
  non-submitting prompt-presence summaries:
  `prompt_input_focus_verified`, `prompt_input_focus_method`,
  `prompt_input_focus_error_classification`,
  `prompt_input_active_selector`, and
  `prompt_input_active_matches_expected`.
- Added `focus_and_type` as a bounded non-submitting fallback metadata label
  for Stage 2E prompt-entry classification.
- Added Phase 14 Stage 2E tests for focus-verified prompt presence, verified
  focus with failed readback, contradictory focus evidence, and non-submitting
  focus-and-type fallback metadata.
- Added the development-only Stage 2E prompt-presence bridge scaffold
  `GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py`,
  which returns unavailable unless an explicit official-extension observer
  callable is configured.
- Added the named Stage 2E official-extension observer adapter
  `GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py`,
  which returns unavailable unless a future runtime supplies an explicit
  official-extension provider callable.
- Added the formal Phase 14 Stage 2E provider specification
  `GC APPS/GC AUTORUNNER/docs/PHASE14_STAGE2E_PROVIDER_SPEC.md`.
- Added a Phase 15 Autorunner MCP control-plane feasibility section to
  `PLANS.md`, limited to read-only and non-submitting MCP tooling.
- Added the local Phase 15 Autorunner MCP scaffold under
  `GC APPS/GC AUTORUNNER/dev/gc_autorunner_mcp`, with read-only and
  non-submitting status, validation, Stage 2E scaffold, provider-status, and
  archive immutability tools.
- Added Phase 15 MCP policy and server tests in
  `GC APPS/GC AUTORUNNER/test_gc_desktop_phase15.py`.

### Fixed
- Updated the development-only Phase 14 Stage 2E prompt-presence bridge and
  official-extension observer adapter to use Python 3.9-compatible UTC
  timestamp handling, preserving compatibility with the system Python
  interpreter used by the Phase 15 MCP validation subprocess.

### Validation
- Confirmed the Phase 15 MCP `local_validation` tool can run the Phase 14
  compile check, focused Phase 14 unit tests, full Autorunner unit suite, and
  root `make check` without registering the MCP server, invoking Chrome,
  submitting prompts, mutating state, advancing prompts, or involving Prompt
  #35.
- Confirmed that, after Codex reload, the temporary local `gc_autorunner` MCP
  registration is discoverable through Codex's native MCP tool surface and can
  run `autorunner_status`, `archive_immutability_check`, `phase14_compile`,
  `phase14_tests`, `autorunner_tests`, and `make_check` while preserving the
  same read-only and non-submitting safety boundary.

### Preserved
- Stage 2E does not submit prompts, press Enter, click Send, mark completion,
  advance state, mutate saved Phase 14 prompt-presence testing state, or
  involve Prompt #35.
- Phase 15 MCP scaffolding is not registered by default and does not submit
  prompts, invoke a live provider, mutate state, automate Prompt #35, change
  the root Makefile integration policy, or edit archived transcript files.
- Contradictory focus evidence, failed focus, failed typing, and missing
  bounded readback remain unknown, ambiguous, or missing rather than verified.
- The Stage 2E bridge scaffold does not claim ordinary local Python access to
  the official Codex Chrome Extension and does not store raw browser contents
  or private browser material.
- The Stage 2E observer adapter strips raw-content-like provider fields and
  represents them only as refusal flags for the core classifier.

## [0.15.0] - 2026-06-21
### Added
- Added Phase 14: Official Codex Chrome Extension Backend Feasibility.
- Added the read-only
  `--phase14-official-codex-chrome-extension-feasibility-report` command.
- Added the bridge-gated live read-only
  `--phase14-live-readonly-codex-chrome-extension-observation` command.
- Added the bridge-gated non-submitting
  `--phase14-nonsubmitting-prompt-presence-verification` command for Phase 14
  Stage 2 prompt-presence verification.
- Added the development-only Phase 14 observation bridge fixture
  `GC APPS/GC AUTORUNNER/dev/phase14_codex_chrome_extension_observation_bridge.py`.
- Added the `GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE` bridge boundary and
  Stage 2 support for `GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_SUMMARY_JSON`.
- Added the Phase 14-only `--phase14-test-prompt-index` option for
  non-submitting prompt-presence testing, defaulting to Prompt #1 while
  preserving the saved current prompt index.
- Reserved the `codex-chrome-extension` backend identifier for Phase 14
  planning and future official Chrome-extension bridge work.
- Added Phase 14 tests covering command isolation, read-only behavior, and
  backend normalization.
- Added Phase 14 tests covering unavailable bridge behavior, bounded prompt
  surface classification, and refusal of prohibited bridge summaries.
- Added Phase 14 tests covering non-submitting current-prompt verification,
  prompt handoff to the bridge, and refusal of prompt-submission signals.
- Added Phase 14 Stage 2B prompt-entry method metadata for non-submitting
  prompt-presence verification reports.
- Added Phase 14 Stage 2C composer-readiness metadata for allowlisted prompt
  input selectors, selector counts, and visible counts.
- Added Phase 14 Stage 2C safeguards that classify contradictory
  prompt-input visibility summaries as unknown rather than successful
  readiness or prompt-presence verification.
- Added Phase 14 Stage 2D typed-entry fallback metadata for bounded reporting
  of initial methods, fallback methods, fallback attempts, and normalized
  entry-error categories.

### Changed
- Updated the shared current-status label to
  `Current Status: Phase 14 Official Chrome Extension Feasibility and Read-Only Observation Boundary`.
- Documented the narrow Phase 14 exception for the official Codex Chrome
  Extension Playwright subset while preserving the general prohibition on the
  archived Playwright Autorunner, Selenium, browser debugging protocols, and
  hidden API prompt submission.
- Updated Prompt #35 helper guidance to match the current timestamp contract:
  Eastern local time, RFC 2822, UTC ISO 8601 at second-level precision, and
  UNIX timestamp.

### Preserved
- Phase 14 does not invoke Chrome, claim tabs, inspect browser data, mutate
  state, submit prompts, mark prompts complete, advance the queue, approve
  automatic advancement, or automate Prompt #35.
- Phase 14 live observation may be classified only from a bounded,
  non-sensitive bridge summary and does not approve production automation.
- Phase 14 prompt-presence verification may verify that the current canonical
  prompt is present in an input, but it does not approve prompt submission,
  completion marking, queue advancement, automatic advancement, or Prompt #35
  automation.
- Phase 14 Stage 2B records only normalized prompt-entry method metadata; it
  still does not store raw page contents, raw DOM snapshots, screenshots, or
  private browser material.
- Phase 14 Stage 2C records only bounded selector/count metadata and still
  prohibits raw DOM snapshots, raw page contents, screenshots, private browser
  inspection, prompt submission, completion marking, and queue advancement.
- Phase 14 Stage 2D records only bounded fallback-entry metadata and still
  prohibits prompt submission, completion marking, queue advancement, Prompt
  #35 automation, private browser inspection, screenshots, raw DOM snapshots,
  and raw page storage.
- Phase 14 prompt-presence testing excludes Prompt #35 and does not accept the
  general `--prompt-index` option for this feasibility command.
- Phase 13 remains the development-only / Codex-session-only full automation
  bridge boundary and is not redefined by Phase 14.

## [0.14.3] - 2026-04-24
### Added
- Added the distinct Phase 13 truthful live completion-observation bridge
  `GC APPS/GC AUTORUNNER/dev/phase13_truthful_live_completion_bridge.py`.
- The new bridge performs only high-level live foreground-target observation
  by default and returns non-advancing completion-unavailable evidence unless
  a reliable high-level live completion observer explicitly reports completion.

### Fixed
- Hardened the existing synthetic Phase 13 bridge fixture so static JSON cannot
  reclassify it as truthful live completion evidence.

### Tests
- Added Phase 13 regressions for the new live-completion bridge, static
  evidence refusal, trusted live completion evidence, safe unavailable
  completion observation, target mismatch, Prompt #35 exclusion, and
  environment-variable bridge resolution.

### Documentation
- Updated `README.md`, `AGENTS.md`, and `PLANS.md` to document that the new
  bridge is safely unavailable for full automatic completion in the default
  local runtime configuration and does not make a full automatic Prompt
  #1-#34 run ready by itself.

## [0.14.2] - 2026-04-23
### Fixed
- Corrected the Phase 13 completion classifier so synthetic fixture summaries
  no longer qualify as truthful live completion evidence for automatic prompt
  advancement.
- Corrected the dedicated Phase 13 full automation loop so automatic
  completion now requires both trusted live completion evidence and either a
  prior waiting observation or a minimum bounded dwell after submission.
- Corrected the workspace-local Phase 13 development-only / Codex-session-only
  bridge fixture so it now truthfully defaults `live_observation_performed`
  to `false` and `evidence_source` to `synthetic_fixture`.

### Tests
- Added Phase 13 regressions proving that synthetic completion summaries pause
  safely instead of auto-advancing and that immediate completion cannot
  auto-advance without a prior waiting observation or bounded dwell.
- Updated the full-loop and fallback Phase 13 regressions to use truthful live
  completion-observation fixtures rather than immediate synthetic completion.

### Documentation
- Updated `README.md` so the Phase 13 example no longer presents a static
  positive completion fixture as a valid live automation pattern.
- Updated `AGENTS.md` and `PLANS.md` to document that target-specific fixture
  summaries remain valid for readiness and post-paste verification, while
  completion still requires truthful live observation plus the bounded
  wait-or-dwell guard.

## [0.14.1] - 2026-04-22
### Fixed
- Corrected `--new-run` so it now accepts `--target both` and initializes a
  fresh Phase 3 state with the ordered fallback path required by the dedicated
  Phase 13 full automation test.
- Corrected the Phase 13 full automation loop so a ready target is explicitly
  activated before the bounded foreground-ready arming check runs, while
  preserving the existing guarded-action safety boundary and ordered fallback
  before successful submission.
- Corrected the workspace-local Phase 13 development-only / Codex-session-only
  bridge fixture so it now supports target-specific stage summaries in
  addition to shared and prompt-specific summaries, allowing lawful fallback
  from Chrome to ChatGPT.app before current-prompt submission.

### Tests
- Added a Phase 3 regression test proving that `--new-run --target both`
  succeeds and persists the ordered fallback metadata.
- Added Phase 13 regressions proving that target activation occurs before the
  first arming check, that the workspace-local Phase 13 bridge fixture
  resolves target-specific summaries correctly, and that lawful pre-submission
  fallback can switch from Chrome to ChatGPT.app within the same run.

### Documentation
- Updated the README Phase 13 workflow to show `--new-run --target both` for
  ordered-fallback runs and to document the target-specific Phase 13 bridge
  summary payload shape.
- Synchronized `AGENTS.md` and `PLANS.md` with the corrected `--new-run
  --target both` behavior, the explicit Phase 13 activation-before-arming
  step, and the target-specific Phase 13 bridge-fixture contract.

## [0.14.0] - 2026-04-22
### Added
- Implemented Phase 13: Development-Only / Codex-Session-Only Full
  Automation Test.
- Added
  `--phase13-development-only-codex-session-only-full-automation-test`
  as the only CLI path that may invoke the Phase 13 full automation bridge
  boundary.
- Added the explicit development-only / Codex-session-only automation bridge
  variable `GC_AUTORUNNER_PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE` for the
  dedicated Phase 13 command path only.
- Added `gc_phase13_backend.py` to normalize backend identifiers and ordered
  target fallback selection separately from the protocol core.
- Added the reusable workspace-local development-only / Codex-session-only
  Phase 13 bridge fixture
  `GC APPS/GC AUTORUNNER/dev/phase13_codex_session_bridge.py`, driven by the
  bounded summary variable `GC_AUTORUNNER_PHASE13_CODEX_SESSION_SUMMARY_JSON`.
- Added `test_gc_desktop_phase13.py` for dedicated-command isolation,
  unavailable-path non-mutation, full-loop completion to Prompt #35 handoff,
  ordered fallback before submission, and safe pause on ambiguous completion.

### Changed
- Extended the saved local state schema to version 4 and added Phase 13
  runtime metadata including automation mode, selected backend, target
  fallback order, attempt history, and last completion evidence.
- Updated `gc_desktop_autorunner.py` to record the new Phase 13 state
  metadata, expose a dedicated report for the full automation test boundary,
  and keep Prompt #35 manual by default.
- Updated the shared current-status label to
  `Current Status: Phase 13 Implemented; Experimental Full Automation Testing Only`.
- Allowed Phase 3 run validity to include `selected_target=both` so a saved
  run can support ordered target fallback under the dedicated Phase 13 path.

### Preserved
- Phase 12 remains separately named, separately tested, and behaviorally
  unchanged as the bounded single-action supervised automation boundary.
- Phase 13 still does not constitute production approval for Chrome,
  ChatGPT.app, automatic advancement outside the explicit Phase 13 command, or
  Prompt #35 automation.

### Documentation
- Updated `README.md`, `AGENTS.md`, and `PLANS.md` to describe Phase 13 as
  implemented, document the new bridge fixture and command example, and record
  the new backend/fallback state model.

## [0.13.3] - 2026-04-22
### Changed
- Added a Phase 12 foreground-ready arming loop before each guarded paste or
  submit step so the selected target must become and remain the frontmost
  application for a bounded dwell period before the guarded action begins.
- Applied the new arming loop to `paste_current`, `submit_current`, and both
  guarded stages of `paste_and_submit_current`.
- Added explicit Phase 12 CLI controls for the bounded arming loop:
  `--phase12-arming-timeout-seconds` and
  `--phase12-arming-stable-seconds`.
- Corrected Phase 12 failure reporting so a pre-action refusal now reports the
  clipboard and desktop-action fields accurately instead of implying that a
  paste-capable action already ran.
- Corrected Phase 12 submit-stage refusal reporting so a verified paste
  followed by a second arming-loop refusal still reports the paste and
  clipboard state truthfully while refusing the later submit step safely.

### Documentation
- Updated the README Phase 12 examples and smoke-test procedure to recommend
  `paste_current`, live visual confirmation of the intended ChatGPT input, and
  then `submit_current` as a second guarded command.
- Clarified that `paste_and_submit_current` remains available but is not the
  preferred live smoke-test path.
- Synchronized `AGENTS.md` and `PLANS.md` with the new Phase 12 arming-loop
  requirement and the preferred split live smoke-test procedure.

### Tests
- Added direct tests for the Phase 12 foreground-ready arming loop, including
  stable-match success and bounded timeout behavior.
- Expanded the Phase 12 command tests so the new arming loop is exercised by
  guarded action success, wrong-foreground refusal, and post-paste failure
  paths.
- Added a regression test for the submit-stage edge case where
  `paste_and_submit_current` verifies the pasted prompt successfully and then
  refuses the submit step because the second foreground-ready arming loop no
  longer matches the selected target.

## [0.13.2] - 2026-04-22
### Changed
- Tightened the guarded paste and submit helpers so they now perform a
  read-only frontmost-application match immediately before issuing
  `Command-V` or `Return`.
- Changed guarded desktop actions to refuse execution safely when focus has
  drifted away from the selected target, preventing wrong-target paste or
  submission into another foreground application such as Codex.

### Safety
- Preserved the no-reactivation rule after `--confirm-input-focused`; the new
  check reads the frontmost application only and does not reactivate Chrome
  or ChatGPT.app.
- Preserved the existing Phase 12 boundaries around no automatic
  advancement, no Prompt #35 automation, and no hidden browser or account
  inspection.

### Tests
- Expanded the guarded desktop-action tests to cover frontmost-target
  verification and safe refusal when the wrong application is foreground.
- Added a Phase 12 regression test covering safe failure when a frontmost-app
  mismatch is detected before paste.

## [0.13.1] - 2026-04-22
### Changed
- Added a documentation clarification that the active
  `GC APPS/GC AUTORUNNER` root now refers to the supervised desktop automation
  project for Chrome ChatGPT web sessions or the native ChatGPT macOS
  application, rather than a ChatGPT.app-only path.
- Synchronized the archived assisted-workflow references and preserved status
  wording with that active-root description.

### Preserved
- This was a documentation-only clarification. No active Phase 12 runtime
  behavior, bridge boundary, confirmation gate, state model, safety boundary,
  or test behavior changed.

## [0.13.0] - 2026-04-21
### Added
- Implemented Phase 12: Development-Only / Codex-Session-Only Supervised
  Automation Action Test.
- Added
  `--phase12-development-only-codex-session-only-supervised-automation-test`
  as the only CLI path that may invoke the Phase 12 automation bridge
  boundary.
- Added the explicit development-only / Codex-session-only automation bridge
  variable `GC_AUTORUNNER_PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE` for the
  dedicated Phase 12 command path only.
- Added Phase 12 classification helpers and report output covering requested
  action, executed action, bridge availability, bridge invocation, live
  observation, target classification, UI-state classification, confidence,
  safety result, state-mutation result, prohibited-material result, and
  production-readiness result.
- Added bounded Phase 12 execution support for the explicitly requested action
  classes `paste_current`, `submit_current`, and `paste_and_submit_current`
  under exact confirmation gates.
- Added the reusable workspace-local development-only / Codex-session-only
  Phase 12 bridge fixture
  `GC APPS/GC AUTORUNNER/dev/phase12_codex_session_bridge.py`, driven by the
  bounded summary variable `GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON`.
- Added `test_gc_desktop_phase12.py` for dedicated-command isolation,
  passive-command isolation, bridge classification, non-mutating unavailable
  behavior, and bounded requested-action execution with mocked desktop
  actions.

### Safety
- The local Python CLI still does not claim ordinary direct runtime access to
  the bundled `Computer Use` plugin.
- Phase 12 is not production automation.
- Phase 12 does not approve Chrome or ChatGPT.app for automatic advancement.
- Phase 12 does not enable automatic advancement.
- Phase 12 does not automate Prompt #35.
- Phase 12 preserves the Prompt #35 manual boundary and keeps manual
  `--mark-complete` for submitted prompts.
- Phase 12 preserves the prohibitions on credential inspection, cookie
  inspection, browser-profile inspection, browser-session inspection, token
  inspection, OAuth inspection, API-key inspection, ChatGPT authentication
  inspection, screenshot storage, raw page-content storage, and raw
  Accessibility-text storage.

### Documentation
- Updated README, PLANS, AGENTS, and status output to describe Phase 12 as the
  dedicated supervised automation action-test boundary.
- Expanded the README Phase 12 section into a runnable workflow with bridge
  prerequisites, the workspace-local bridge fixture, and a dedicated
  supervised smoke-test checklist.

### Changed
- Updated the shared current-status label to
  `Current Status: Phase 12 Implemented; Experimental Supervised Use Only`.
- Tightened the guarded paste and submit helpers so they no longer re-activate
  Chrome or ChatGPT.app after the explicit `--confirm-input-focused` gate.
- Tightened Phase 12 paste-capable actions so they require bounded post-paste
  verification that the current prompt is present in the intended ChatGPT
  input before local state can be marked `copied` or `submitted`.
- Updated the workspace-local Phase 12 bridge fixture to support separate
  `pre_action_summary` and `post_paste_summary` payloads through
  `GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON`.
- Expanded Phase 12 tests to cover the real failure modes where Chrome
  receives the prompt in the omnibox and ChatGPT.app remains blank after the
  paste attempt.

## [0.12.0] - 2026-04-21
### Added
- Implemented Phase 11: Development-Only / Codex-Session-Only Bridge
  Validation.
- Added `--phase11-development-only-codex-session-only-bridge-validation` as
  the only CLI path that may invoke the Phase 11 bridge boundary.
- Added the explicit development-only / Codex-session-only bridge variable
  `GC_AUTORUNNER_PHASE11_CODEX_SESSION_BRIDGE` for the dedicated Phase 11
  command path only.
- Added pure Phase 11 bridge-validation classification helpers covering
  command identity, requested target, bridge availability, whether the bridge
  was invoked, whether live observation occurred, observed target
  classification, high-level UI-state classification, confidence, reason,
  safety result, state-mutation result, prohibited-material result, and
  production-readiness result.
- Added an injected Phase 11 bridge boundary that returns a safe `unavailable`
  result when no live bridge is supplied.
- Added `test_gc_desktop_phase11.py` for dedicated-command isolation,
  passive-report and Phase 10 isolation, no-state-mutation behavior, no
  existing desktop action calls, no clipboard reads or writes, no prompt paste,
  typing, submission, completion marking, queue advancement, or Prompt #35
  involvement, conservative sensitive and ambiguous classification, and no
  live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile,
  network access, live ChatGPT session, or actual Computer Use requirement for
  tests.

### Safety
- The local Python CLI does not claim ordinary direct runtime access to the
  bundled `Computer Use` plugin.
- Phase 11 is not production automation.
- Phase 11 does not approve Chrome or ChatGPT.app for automatic advancement.
- Phase 11 does not enable automatic advancement.
- Phase 11 does not automate Prompt #35.
- Phase 11 does not mutate autorunner state.
- Phase 11 does not paste, type, press Return, click Send, click Stop, submit
  prompts, mark prompts complete, advance prompts, read or write the
  clipboard, inspect credentials, inspect cookies, inspect browser profiles,
  inspect browser sessions, inspect access tokens, inspect OAuth material,
  inspect API keys, or inspect ChatGPT authentication material.
- Phase 11 does not store screenshots, raw page contents, raw Accessibility
  text, browser contents, browser profiles, session material, cookies,
  credentials, access tokens, OAuth material, API keys, or ChatGPT
  authentication material.
- Passive reports, Phase 9 observation, Phase 10 adapter testing, imports,
  help output, and tests remain free of Phase 11 bridge invocation.
- The readiness-approved target list remains empty, and the Phase 7 production
  recommendation remains `experimental supervised use only`.

### Documentation
- Updated README, PLANS, AGENTS, and status output to describe Phase 11 as
  implemented, dedicated-command-only, development-only / Codex-session-only,
  non-production, and separate from Phase 10.

### Changed
- Updated the shared current-status label to
  `Current Status: Phase 11 Implemented; Experimental Supervised Use Only`.

## [0.11.0] - 2026-04-21
### Added
- Implemented Phase 10: Authorized Computer Use Adapter Session Test.
- Added `--phase10-authorized-computer-use-adapter-session-test` as the only
  CLI path that may invoke the Phase 10 Computer Use adapter boundary.
- Added the explicit development-only / Codex-session-only bridge variable
  `GC_AUTORUNNER_PHASE10_CODEX_SESSION_ADAPTER` for the dedicated Phase 10
  command path only.
- Added pure Phase 10 adapter-session classification helpers covering command
  identity, requested target, adapter availability, whether Computer Use was
  invoked, whether live observation occurred, whether any agentic action was
  attempted, prompt-action flags, Prompt #35 involvement, target
  classification, UI-state classification, confidence, reason, safety result,
  state-mutation result, prohibited-material result, and
  production-readiness result.
- Added an injected Phase 10 adapter boundary that returns a safe
  `unavailable` result when no live adapter is supplied.
- Added `test_gc_desktop_phase10.py` for dedicated-command isolation,
  passive-report isolation, no-state-mutation behavior, no existing desktop
  action calls, no clipboard reads or writes, no prompt submission, no prompt
  completion marking, no queue advancement, no Prompt #35 involvement,
  conservative sensitive and ambiguous classification, and no live Chrome,
  ChatGPT.app, macOS Accessibility permission, browser profile, network
  access, live ChatGPT session, or actual Computer Use requirement for tests.
- Added focused tests proving that passive reports do not resolve the Phase 10
  bridge and that the dedicated Phase 10 command can consume a clearly labeled
  development-only bridge without claiming ordinary runtime plugin support.

### Safety
- The local Python CLI does not claim ordinary direct runtime access to the
  bundled `Computer Use` plugin.
- Phase 10 is not production automation.
- Phase 10 does not approve Chrome or ChatGPT.app for automatic advancement.
- Phase 10 does not enable automatic advancement.
- Phase 10 does not automate Prompt #35.
- Phase 10 does not mutate autorunner state.
- Phase 10 does not paste, type, press Return, click Send, click Stop, submit
  prompts, mark prompts complete, advance prompts, read or write the
  clipboard, inspect credentials, inspect cookies, inspect browser profiles,
  inspect browser sessions, inspect access tokens, inspect OAuth material,
  inspect API keys, or inspect ChatGPT authentication material.
- Phase 10 does not store screenshots, raw page contents, raw Accessibility
  text, browser contents, browser profiles, session material, cookies,
  credentials, access tokens, OAuth material, API keys, or ChatGPT
  authentication material.
- Passive reports, Phase 9 observation, imports, help output, and tests remain
  free of Phase 10 adapter invocation.
- The readiness-approved target list remains empty, and the Phase 7 production
  recommendation remains `experimental supervised use only`.

### Documentation
- Updated README, PLANS, AGENTS, and status output to describe Phase 10 as
  implemented, dedicated-command-only, non-production, and separate from
  future full-automation phases.

### Changed
- Updated the shared current-status label to
  `Current Status: Phase 10 Implemented; Experimental Supervised Use Only`.
- Updated existing tests and status messaging that previously described Phase
  10 as authorized but not yet implemented.

## [0.10.2] - 2026-04-20
### Documentation
- Recorded project-owner authorization for Phase 10 testing of the
  `Computer Use` plugin as a dedicated Grand Chronology session adapter
  feasibility layer.
- Recorded project-owner authorization for agentic full automation as a
  future-phase objective.
- Updated README, PLANS, and AGENTS to distinguish development authorization
  from current runtime permission.

### Safety
- No runtime behavior changed.
- Phase 10 Computer Use testing remains planned, dedicated-command-only, and
  not implemented by passive reports.
- Full automation remains disabled until a later phase defines command
  boundaries, target-specific readiness evidence, state recovery tests, and
  pause-on-uncertainty protections.
- Chrome and ChatGPT.app remain unapproved for automatic advancement.
- Automatic advancement remains disabled, and Prompt #35 remains manual by
  default.

### Changed
- Updated `--status` output to state that Phase 10 Computer Use adapter
  session testing is authorized for a future dedicated command path but is not
  implemented or enabled by current passive commands.

### Tests
- Added coverage confirming that `--status` reports the Phase 10 authorization
  without enabling Phase 10 behavior.

## [0.10.1] - 2026-04-20
### Changed
- Replaced the shared CLI report header formerly labeled
  `Phase 7: Production Readiness Review` with a neutral current-status label
  for general status, run, readiness, Prompt #35, dry-run, action, completion
  probe, and diagnostics output.
- Kept the dedicated Phase 7 production readiness report explicitly labeled
  `Phase 7: Production Readiness Review`.
- Preserved backward compatibility for diagnostics export by keeping the
  top-level `phase` key as an alias of the new top-level `status` key.

### Safety
- No behavior changes to prompt submission, state mutation, Computer Use,
  automatic advancement, Prompt #35 handling, target readiness, or report
  read-only boundaries.

## [0.10.0] - 2026-04-20
### Added
- Implemented Phase 9: Live Read-Only Computer Use Feasibility Observation.
- Added `--phase9-live-readonly-computer-use-observation` as the dedicated
  explicit command for Phase 9 live read-only Computer Use feasibility
  observation.
- Added pure Phase 9 observation result classification helpers for requested
  target, observed target classification, high-level UI state classification,
  potentially observable status, confidence, reason, observation timestamp, and
  explicit safety result.
- Added a bounded live observation adapter boundary. If no local live Computer
  Use observation adapter is available, the command returns a safe
  `unavailable` result rather than crashing.
- Added `test_gc_desktop_phase9.py` for the dedicated command path,
  passive-report isolation, no-state-mutation behavior, no desktop action
  calls, no clipboard reads or writes, no prompt submission, no prompt
  completion marking, no queue advancement, no Prompt #35 automation,
  conservative handling of sensitive or ambiguous observation summaries, and
  no live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile,
  network access, live ChatGPT session, or actual Computer Use requirement for
  tests.

### Safety
- Phase 9 does not mutate autorunner state.
- Phase 9 does not paste, type, press Return, click Send, click Stop, read or
  write the clipboard, submit prompts, mark prompts complete, advance prompts,
  automate Prompt #35, inspect credentials, inspect cookies, inspect browser
  profiles, inspect browser sessions, inspect tokens, inspect OAuth material,
  inspect API keys, use browser debugging protocols, use Playwright, use
  Selenium, control the ChatGPT web DOM, or submit prompts through an API.
- Phase 9 does not store screenshots, raw page contents, raw Accessibility
  text, browser contents, browser profiles, session material, cookies,
  credentials, access tokens, OAuth material, API keys, or ChatGPT
  authentication material.
- Existing passive reports continue not to import, invoke, or require Computer
  Use.
- The Phase 7 recommendation remains `experimental supervised use only`.
- Readiness-approved targets remain empty; Chrome and ChatGPT.app remain
  unapproved for automatic advancement.
- Automatic advancement remains disabled, and Prompt #35 remains manual by
  default.

### Documentation
- Updated README, PLANS, and AGENTS to mark Phase 9 implemented and document
  the dedicated command, read-only boundary, prohibited actions, mandatory
  conservative results, and unchanged production readiness recommendation.

## [0.9.1] - 2026-04-20
### Documentation
- Recorded that Phase 8 is complete as the read-only Computer Use feasibility
  scope scaffold.
- Established the next phase name as `Phase 9: Live Read-Only Computer Use
  Feasibility Observation`.
- Updated README, PLANS, and AGENTS to distinguish Phase 8 scope definition
  from Phase 9 live observation.

### Safety
- Reaffirmed that Phase 9 may invoke Computer Use only through a dedicated
  explicit command.
- Reaffirmed that Phase 9 must not run Computer Use from `--status`,
  `--run-report`, `--phase7-production-readiness-report`,
  `--phase8-computer-use-feasibility-report`, imports, tests, or passive
  reports.
- Reaffirmed that Phase 9 must not paste, type, press Return, click Send,
  click Stop, read or write the clipboard, submit prompts, mark prompts
  complete, advance prompts, automate Prompt #35, inspect credentials, inspect
  cookies, inspect browser profiles, inspect browser sessions, inspect tokens,
  inspect OAuth material, use browser debugging protocols, control the ChatGPT
  web DOM, or submit prompts through an API.
- Reaffirmed that Chrome and ChatGPT.app remain unapproved for automatic
  advancement and that the Phase 7 recommendation remains `experimental
  supervised use only`.

## [0.9.0] - 2026-04-20
### Added
- Implemented the Phase 8 read-only Computer Use Feasibility Study scaffold.
- Added `--phase8-computer-use-feasibility-report` as a read-only scope report
  covering the allowed future Computer Use inspection surface, prohibited
  actions, mandatory pause conditions, testing requirements, saved-state
  context, and verification commands.
- Added `test_gc_desktop_phase8.py` to prove the Phase 8 scaffold is read-only,
  does not mutate state, does not call desktop action paths, does not write the
  clipboard, does not import or invoke Computer Use, requires no live Chrome,
  ChatGPT.app, macOS Accessibility permission, browser profile, network access,
  or live ChatGPT session, and preserves Phase 5, Phase 6, and Phase 7 safety
  boundaries.

### Safety
- Phase 8 does not perform live Computer Use observation.
- Computer Use remains unimported and uninvoked by the local CLI.
- The Phase 7 recommendation remains `experimental supervised use only`.
- Readiness-approved targets remain empty; Chrome and ChatGPT.app remain
  unapproved for automatic advancement.
- Automatic advancement remains disabled, and Prompt #35 remains manual by
  default.
- The Phase 8 scope explicitly prohibits paste, typing, Return, Send, Stop,
  clipboard reads or writes, prompt submission, prompt completion marking,
  queue advancement, Prompt #35 automation, credential inspection, cookie
  inspection, browser profile inspection, browser session inspection, token
  inspection, OAuth material inspection, browser debugging, direct ChatGPT web
  DOM automation, and API prompt submission.

### Documentation
- Updated README and PLANS with the Phase 8 scope report command, read-only
  smoke check, allowed inspection surface, prohibited actions, mandatory pause
  conditions, and future live-observation boundary.
- Updated AGENTS with a concrete Phase 8 Computer Use feasibility operating
  rule.

## [0.8.0] - 2026-04-20
### Added
- Implemented Phase 7: Production Readiness Review.
- Added `--phase7-production-readiness-report` as a read-only report covering
  application identity, implemented phases, current production recommendation,
  readiness-approved targets, Chrome readiness status, ChatGPT.app readiness
  status, Prompt #35 policy, Computer Use policy, automatic advancement status,
  manual operator responsibilities, known failure modes, recovery procedures,
  local permission requirements, verification commands, and saved-run
  suitability.
- Added deterministic production recommendation logic. The current
  recommendation is `experimental supervised use only`, with recommendation
  category `experimental only`.
- Added `test_gc_desktop_phase7.py` for Phase 7 read-only behavior,
  no-state-mutation behavior, no desktop action calls, no clipboard writes,
  target-readiness boundaries, disabled automatic advancement, manual Prompt
  #35 policy, Computer Use non-use, no live target requirements, known failure
  modes, recovery procedures, and conservative recommendation output.

### Safety
- Kept the readiness-approved target list empty.
- Kept Chrome and ChatGPT.app unapproved for automatic advancement.
- Kept automatic advancement disabled.
- Kept Prompt #35 manual by default.
- Did not introduce or invoke Computer Use.
- Confirmed the Phase 7 report does not paste, type, press Return, click Send,
  click Stop, write the clipboard, submit prompts, mark prompts complete,
  advance prompts, mutate state, inspect credentials, inspect browser profiles,
  inspect cookies, inspect the desktop, invoke Computer Use, or automate Prompt
  #35.
- Confirmed existing Big Bang smoke-test runs are not treated as official Grand
  Chronology transcripts or production-ready sessions.

### Documentation
- Updated README and PLANS to mark Phase 7 implemented, document the production
  recommendation, add the Phase 7 report command, and add the Phase 7
  read-only smoke check.
- AGENTS was not changed because Phase 7 reinforces existing safety boundaries
  rather than creating a concrete new operating rule.

## [0.7.1] - 2026-04-20
### Verification
- Ran the Phase 6 read-only smoke check with `--prompt-35-status` and
  `--prompt-35-preview`.
- Confirmed no state mutation, no desktop action, no clipboard write, no
  prompt submission, no prompt advancement, and no Prompt #35 automation.
- Confirmed the saved run is stopped before Prompt #35 and is not
  handoff-ready.
- Confirmed the Prompt #35 preview uses placeholders, does not include live
  timestamp values by default, and does not infer or fabricate the
  AI-generated title.

## [0.7.0] - 2026-04-19
### Added
- Implemented Phase 6: Prompt #35 Pause and Handoff.
- Added `--prompt-35-status` for read-only Prompt #35 handoff reporting,
  including Phase 3 run existence, run id, topic, selected target, current
  prompt index, run status, Prompts #1-#34 completion, Prompt #35 handoff
  readiness, manual policy, required metadata fields, required timestamp
  formats, and next required manual action.
- Added `--prompt-35-preview` for a safe manual Prompt #35 metadata skeleton.
  The preview uses placeholders, includes the canonical closing summary request
  phrase, does not include live timestamp values by default, and does not infer
  or fabricate the AI-generated title.
- Added Prompt #35 handoff status and preview-availability guidance to
  `--status` and `--run-report`.
- Added `test_gc_desktop_phase6.py` for Phase 6 read-only behavior, preview
  contract checks, no-run, incomplete, stopped, failed, and handoff-ready
  Prompt #35 status states, and preservation of the empty Phase 5
  readiness-approved target list.

### Safety
- Confirmed that `--prompt-35-status` and `--prompt-35-preview` do not paste,
  type, press Return, click Send, click Stop, write the clipboard, mark prompts
  complete, advance prompts, submit prompts, mutate local state, inspect the
  desktop, invoke Computer Use, generate live timestamp values by default, or
  automate Prompt #35.
- Kept Chrome and ChatGPT.app unapproved for automatic advancement.
- Did not implement optional `--copy-prompt-35-preview`; Phase 6 intentionally
  remains read-only and avoids clipboard writes.

### Documentation
- Updated README and PLANS to mark Phase 6 implemented, document the new
  Prompt #35 handoff commands, add a Phase 6 read-only smoke check, and
  identify Phase 7 production readiness review as the next phase.
- AGENTS was not changed because Phase 6 reinforces the existing manual Prompt
  #35 boundary rather than creating a new operating rule.

## [0.6.1] - 2026-04-19
### Documentation
- Added a README section for the Phase 5 read-only smoke check.
- Documented the smoke-check command sequence:
  `--run-report`, `--phase5-readiness-status`, and
  `--export-diagnostics PATH`.
- Recorded the expected smoke-check results: no state mutation, no desktop
  action, no Computer Use invocation, empty readiness-approved targets, Chrome
  and ChatGPT.app unapproved, automatic advancement disabled, and Prompt #35
  remaining manual.
- Updated PLANS to record that the Phase 5 smoke check is now documented.

## [0.6.0] - 2026-04-19
### Added
- Implemented Phase 5: Conservative Supervised Operations and Readiness
  Reporting.
- Added `--run-report` for read-only local run reporting, including run id,
  run phase, run status, target, topic, current prompt index and status,
  prompt-state counts and ranges, last action, pause or stop reason, failure
  reason, desktop-submission eligibility, Prompt #35 exclusion, Phase 5
  readiness-approved targets, Phase 4 advisory conclusion, and next required
  manual action.
- Added `--phase5-readiness-status` for read-only target readiness reporting.
- Added deterministic next-action guidance for no-run, pending, submitted,
  stopped, failed, paused, and Prompt #35 handoff states; `--status` now
  includes this guidance.
- Added `--export-diagnostics PATH` for local diagnostic metadata JSON export.
- Added `test_gc_desktop_phase5_reporting.py` for Phase 5 reporting,
  readiness, diagnostic export, read-only behavior, and next-action guidance.

### Safety
- Kept the Phase 5 readiness-approved target list empty. Chrome and
  ChatGPT.app remain unapproved for automatic advancement.
- Preserved the rule that `possibly_complete` remains insufficient for
  unapproved targets and cannot mark prompts complete or advance the queue.
- Confirmed that Phase 5 reporting commands do not paste, type, press Return,
  click Send, click Stop, write the clipboard, mark prompts complete, advance
  prompts, submit prompts, inspect the desktop, invoke Computer Use, or
  automate Prompt #35.
- Diagnostic export excludes assistant response content, official transcripts,
  credentials, cookies, browser sessions, browser profiles, API keys, OAuth
  material, access tokens, raw Accessibility text, ChatGPT page contents, and
  Prompt #35 metadata contents beyond noting that Prompt #35 remains manual.

### Documentation
- Updated README and PLANS to mark Phase 5 implemented and identify Phase 6
  Prompt #35 pause and handoff as the next phase.
- AGENTS was not changed because Phase 5 did not introduce a new operating rule
  beyond the existing reporting, diagnostics, readiness-gate, and Computer Use
  deferral policies.

## [0.5.15] - 2026-04-18
### Documentation
- Added an adaptive execution-layer policy for the Grand Chronology Autorunner.
- Clarified that the protocol, state, safety, reporting, and readiness-gate
  core must remain stable while target applications and automation backends may
  be evaluated through documented future phases.
- Added a local AGENTS operating rule for stable-core and replaceable
  execution-layer development.

### Safety
- Reaffirmed that no execution layer may bypass the canonical protocol,
  credential restrictions, readiness gates, manual Prompt #35 boundary, or
  pause-on-uncertainty rule.

## [0.5.14] - 2026-04-18
### Changed
- Updated active CLI user-facing naming from Grand Chronology Desktop
  Autorunner to Grand Chronology Autorunner.
- Removed the former Computer Use-based title from the local AGENTS rule while
  preserving the naming prohibition.

### Safety
- Preserved the Phase 5 boundary that Computer Use is not introduced or
  invoked.

## [0.5.13] - 2026-04-17
### Documentation
- Clarified the post-Phase 7 roadmap in PLANS.
- Added future-phase guidance for a later read-only Computer Use feasibility
  study.
- Added future-phase guidance for full automation readiness evaluation.
- Recorded that full automation is not a Phase 5, Phase 6, or Phase 7
  objective.

### Safety
- Reaffirmed that Computer Use must not be used as a Phase 5 workaround.
- Reaffirmed that full automation requires later explicit authorization and
  reliable target-specific completion evidence.

## [0.5.12] - 2026-04-17
### Documentation
- Clarified that the canonical application name is Grand Chronology Autorunner.
- Clarified that Computer Use is a possible future feasibility layer, not the
  application identity and not a Phase 5 dependency.
- Revised the Phase 5 plan as conservative supervised operations and readiness
  reporting rather than semi-automatic advancement.
- Added a local AGENTS operating rule deferring Computer Use until a later
  explicitly authorized feasibility phase.

### Safety
- Confirmed that Phase 5 must not introduce Computer Use, automatic completion,
  automatic advancement, automatic submission, or Prompt #35 automation.

## [0.5.11] - 2026-04-17
### Documentation
- Added the final Phase 4 closeout note to README and PLANS.
- Recorded that both ChatGPT.app and Chrome live smoke tests failed to produce
  reliable read-only completion signals.
- Clarified that Phase 4 is complete and that its probe output remains advisory
  diagnostic evidence only.

### Safety
- Confirmed that neither ChatGPT.app nor Chrome is readiness-approved for Phase
  5 automatic advancement.
- Preserved the Phase 5 gate: future automatic advancement remains blocked
  unless a target-specific probe demonstrates reliable completion detection
  under documented live conditions.

## [0.5.10] - 2026-04-17
### Documentation
- Recorded that the Chrome Phase 4 smoke-test run was stopped at Prompt #5
  pending after Prompts #1-#4 required manual completion.
- Recorded the Chrome Phase 4 conclusion: immediate and delayed post-submit
  probes returned `unknown` with no readable Accessibility completion signals.

### Safety
- Chrome remains unapproved for Phase 5 automatic advancement; manual
  completion confirmation remains required for submitted prompts.

## [0.5.9] - 2026-04-17
### Documentation
- Recorded that Chrome Prompt #4 immediate and delayed post-submit probes
  returned `unknown` with confidence `0.00` and no detected advisory signals.
- Recorded that four submitted Chrome prompts have not produced a usable
  completion signal for Phase 5 automatic advancement.

### Safety
- Chrome remains unapproved for Phase 5 automatic advancement; manual
  completion confirmation remains required for submitted prompts.

## [0.5.8] - 2026-04-17
### Documentation
- Recorded that Chrome Prompt #3 immediate and delayed post-submit probes
  returned `unknown` with confidence `0.00` and no detected advisory signals.
- Recorded that three submitted Chrome prompts have not produced a usable
  completion signal for Phase 5 automatic advancement.

### Safety
- Chrome remains unapproved for Phase 5 automatic advancement; manual
  completion confirmation remains required for submitted prompts.

## [0.5.7] - 2026-04-17
### Documentation
- Recorded that Chrome Prompt #2 immediate and delayed post-submit probes
  returned `unknown` with confidence `0.00` and no detected advisory signals.

### Safety
- Chrome remains unapproved for Phase 5 automatic advancement; manual
  completion confirmation remains required for submitted prompts.

## [0.5.6] - 2026-04-17
### Added
- Added an `open -a` activation fallback for guarded desktop target activation
  when AppleScript `tell application ... to activate` cannot resolve the target
  application.
- Added a unit test for Chrome activation fallback behavior.

### Documentation
- Recorded the initial Chrome Phase 4 smoke-test observation: AppleScript
  activation did not resolve Chrome, `open -a "Google Chrome"` succeeded, and
  the Chrome pending-state probe returned `not_ready` with confidence `0.95`.
- Recorded that Chrome Prompt #1 immediate and delayed post-submit probes
  returned `unknown` with confidence `0.00` and no detected advisory signals.

### Safety
- The activation fallback is used only inside guarded desktop action paths. It
  does not alter status, dry-run, probe, mark-complete, pause, stop, or Prompt
  #35 behavior.

## [0.5.5] - 2026-04-17
### Documentation
- Recorded live Phase 4 ChatGPT.app post-submit probe observations for the
  fresh Big Bang smoke-test run.
- Prompt #1 immediate and delayed post-submit probes returned `unknown` with
  confidence `0.00`: ChatGPT.app was foreground and Accessibility inspection
  was available, but no readable completion signals were detected.
- Prompt #2 immediate and delayed post-submit probes also returned `unknown`
  with confidence `0.00` and no detected advisory signals.
- Prompt #3 immediate and delayed post-submit probes also returned `unknown`
  with confidence `0.00` and no detected advisory signals.
- Recorded that this evidence does not support ChatGPT.app readiness for Phase
  5 automatic advancement.
- Recorded that Prompt #1 was manually observed complete and marked complete
  because Phase 4 probes did not produce a completion signal.
- Recorded that Prompt #2 was manually observed complete and marked complete
  for the same reason, advancing the smoke-test run to Prompt #3.
- Recorded that Prompt #3 was manually observed complete and marked complete
  for the same reason, advancing the smoke-test run to Prompt #4.
- Recorded that the ChatGPT.app Phase 4 smoke-test run was stopped at Prompt
  #4 and that ChatGPT.app is not readiness-approved for Phase 5 automatic
  advancement.

## [0.5.4] - 2026-04-17
### Documentation
- Recorded a live Phase 4 ChatGPT.app pending-state probe observation for a
  fresh Big Bang smoke-test run.
- The probe returned `not_ready` with confidence `0.95` while Prompt #1 was
  still pending, validating that pending local prompt state is not treated as
  completion.

## [0.5.3] - 2026-04-17
### Added
- Added `--phase4-smoke-test` to initialize a fresh local Phase 4 smoke-test
  run state and print the required manual live-observation checklist.
- Added tests proving the smoke-test scaffold requires a topic and single
  target, starts from a fresh run state, and does not call paste, submit,
  clipboard, or probe actions.

### Safety
- The smoke-test scaffold does not activate applications, probe the desktop,
  paste, submit, mark prompts complete, advance prompts, or approve a Phase 5
  target.
- Archived smoke-test state is not resumed; the scaffold creates a fresh run
  state for the selected topic and target.

### Documentation
- Updated README, PLANS, and AGENTS with the smoke-test scaffold command and
  manual observation boundary.

## [0.5.2] - 2026-04-17
### Documentation
- Recorded that the previous Phase 3 Big Bang smoke-test conversation was
  archived at `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-4-17 11-24-1-Big_Bang_Explanation.md`.
- Recorded that future smoke tests must begin with `--new-run` and must not
  resume the archived Big Bang smoke-test state.

### State
- Stopped the corresponding local autorunner state with an archival reason. No
  desktop action was executed.

## [0.5.1] - 2026-04-17
### Added
- Added a non-mutating Phase 5 readiness-gate helper for future automatic
  advancement work.
- Kept the default readiness-approved target list empty; neither Chrome nor
  ChatGPT.app is approved for automatic advancement by default.
- Added `test_gc_desktop_phase5_readiness.py` to verify that unsafe probe
  states, target mismatch, pending prompts, Prompt #35 handoff, paused/stopped
  or failed runs, low confidence, and unapproved targets cannot pass the future
  Phase 5 gate.

### Safety
- The readiness gate does not mark prompts complete, advance prompts, submit
  prompts, save state, paste, type, press Return, click Send, click Stop, or
  automate Prompt #35.
- `possibly_complete` remains insufficient unless a target has passed the
  documented readiness gate and the local run state is narrowly valid.

### Documentation
- Added Phase 5 readiness criteria and live probe evidence requirements to
  README and PLANS.
- Added a Phase 4 probe smoke-test log section with the current
  `target_not_foreground` live observation.
- Updated AGENTS with the Phase 5 readiness-gate operating rule.

## [0.5.0] - 2026-04-17
### Added
- Implemented Phase 4: Read-Only Response Completion Probe Research.
- Added `--probe-completion` as an advisory diagnostic command for a single
  selected target, `chrome` or `chatgpt-app`.
- Added conservative completion-probe result states: `unknown`, `not_ready`,
  `possibly_streaming`, `possibly_complete`, `stopped_or_interrupted`,
  `target_not_foreground`, and `unsupported`.
- Added read-only foreground application inspection through `osascript`.
- Added a bounded read-only Accessibility snapshot attempt for visible UI
  labels or text when the selected target is foreground.
- Added conservative signal classification for possible stop-generation, send,
  input, and stopped/interrupted response indicators.
- Added `test_gc_desktop_phase4.py` for probe result normalization, target
  foreground mismatch, unsupported inspection environments, read-only command
  behavior, state non-mutation, no auto-mark-complete, and no auto-advance.

### Safety
- `--probe-completion` does not paste, type, press Return, click Send, click
  Stop, write the clipboard, save state, mark prompts complete, advance prompts,
  submit prompts, or automate Prompt #35.
- A `possibly_complete` probe result remains advisory and still requires manual
  `--mark-complete`.
- Saved Phase 3 target mismatch is treated as ambiguous and stops before
  desktop inspection.
- Automated Phase 4 tests use injected foreground and Accessibility data and do
  not require Chrome, ChatGPT.app, Computer Use, macOS Accessibility permission,
  or a live ChatGPT session.

### Documentation
- Updated README with the Phase 4 probe command, advisory result states, safety
  boundaries, and manual-completion rule.
- Updated PLANS to mark Phase 4 implemented and keep Phase 5 gated on reliable
  completion signals.
- Updated AGENTS with the operating rule that Phase 4 completion probes are
  read-only advisory diagnostics.

## [0.4.1] - 2026-04-17
### Documentation
- Documented the controlled Phase 3 ChatGPT.app smoke test for topic `the Big
  Bang`.
- Recorded that guarded paste and submit worked for current prompts, that an
  initial `Stopped reasoning` response was correctly not marked complete, and
  that a clean retry successfully advanced Prompt #1 to Prompt #2.
- Recorded that Prompt #2 was pasted, submitted, manually confirmed complete,
  and marked complete, leaving Prompt #3 pending and the run active.
- Recorded that the smoke test used manual completion confirmation only and did
  not use automatic response-completion detection or automate Prompt #35.

## [0.4.0] - 2026-04-17
### Added
- Implemented Phase 3: Supervised Sequential Submission.
- Added `--new-run` to initialize a fresh Phase 3 run state for a topic and a
  single target without submitting anything.
- Added `--resume` and expanded `--status` to report topic, target, run status,
  current prompt index, per-prompt state summary, last action, pause/failure
  reason, and whether the next desktop submission is allowed.
- Added `--paste-current`, gated by `--confirm-input-focused` and exact
  confirmation text `PASTE CURRENT PROMPT`, to paste the current unnumbered
  prompt into one selected target.
- Added `--submit-current`, gated by `--confirm-input-focused` and exact
  confirmation text `SUBMIT CURRENT PROMPT`, to press Return in one selected
  target.
- Added `--mark-complete` to manually record `completed_at_utc` and advance
  only after the user confirms response completion.
- Added `--retry-current`, `--pause`, and `--stop` controls that update state
  without submitting anything.
- Added Phase 3 state fields for run identity, creation/update/stop timestamps,
  run status, and the Prompt #35 handoff marker.
- Added `test_gc_desktop_phase3.py` for the supervised queue, manual completion,
  hard stop before Prompt #35, confirmation gates, non-submission safety, and
  Phase 3 state serialization.

### Safety
- Phase 3 queue actions require a fresh `phase-3` run state, preventing
  existing Phase 2 smoke-test state from being reused as an official run.
- `--target both` remains invalid for desktop paste and submit actions.
- Submitted prompts remain `submitted` and paused until `--mark-complete` is
  explicitly run.
- Prompt #35 remains manual by default and is not generated or submitted by
  Phase 3.
- `--status`, `--resume`, `--dry-run`, `--new-run`, `--mark-complete`,
  `--retry-current`, `--pause`, and `--stop` do not paste, type, press Return,
  click Send, or submit prompts.
- Automated tests do not require Computer Use, Chrome, ChatGPT.app, macOS
  Accessibility permission, or a live ChatGPT session.

### Documentation
- Updated README with the Phase 3 workflow, commands, manual mark-complete
  loop, and Prompt #35 handoff.
- Updated PLANS to mark Phase 3 implemented and preserve Phase 4 as
  response-completion detection research.

## [0.3.2] - 2026-04-17
### Documentation
- Documented the controlled Phase 2 ChatGPT.app smoke test for topic `the Big
  Bang`.
- Recorded that the submitted Prompt #1 text was unnumbered, ChatGPT.app
  activation succeeded, macOS System Events permissions were required for the
  Return keystroke, the response finished by manual observation, and state
  remained `submitted` rather than `completed`.
- Recorded that the native app test used ChatGPT GPT-5.4 Thinking and that no
  Extended Thinking option was observed in ChatGPT.app during the smoke test.
- Recorded the later manually added metadata and summary prompt as minor
  smoke-test housekeeping rather than part of the automated Phase 2 protocol.
- Documented that future macOS ChatGPT smoke tests should use a fresh ChatGPT
  session when practical.

## [0.3.1] - 2026-04-17
### Changed
- Changed the Phase 2 Prompt #1 copy, paste, and dry-run display path to use
  unnumbered prompt text by default. For topic `the Big Bang`, the copied and
  pasted prompt is now `What is the Big Bang?`.
- Updated tests and documentation to distinguish prompt-index metadata from
  the text submitted to ChatGPT.

## [0.3.0] - 2026-04-17
### Added
- Implemented Phase 2: Single-Prompt Submission Prototype.
- Added `--copy-prompt-1` to copy Prompt #1 to the clipboard and
  record local state as `copied`.
- Added `--paste-prompt-1`, gated by `--confirm-input-focused` and the exact
  confirmation text `PASTE PROMPT 1`, to activate one selected target and paste
  Prompt #1 through macOS System Events.
- Added `--submit-prompt-1`, gated by `--confirm-input-focused` and the exact
  confirmation text `SUBMIT PROMPT 1`, to press Return in one selected target.
- Added Phase 2 state transitions so Prompt #1 is recorded as `submitted`,
  not completed, immediately after confirmed submission.
- Added `test_gc_desktop_phase2.py` for command construction, confirmation
  gates, target selection limits, and submitted-not-completed state behavior.

### Safety
- `--status`, `--dry-run`, imports, and automated tests remain non-submitting.
- Phase 2 desktop actions reject `--target both`; paste and submit must name
  either Chrome or ChatGPT.app.
- Phase 2 does not detect response completion, advance to Prompt #2, automate
  Prompt #35, inspect credentials, control the ChatGPT web DOM, use Playwright,
  use Selenium, use browser debugging protocols, or submit prompts through an
  API.
- The local prototype uses macOS clipboard and System Events commands only
  after explicit confirmation; Computer Use remains a replaceable future
  backend and is not required for tests, status, or dry-run behavior.

### Documentation
- Updated README and PLANS to mark Phase 2 implemented, document the new
  commands, and keep Phase 3 as the next planned phase.

## [0.2.0] - 2026-04-16
### Added
- Implemented Phase 1: Computer Use Feasibility Probe as a non-submitting
  diagnostic and dry-run scaffold.
- Added `gc_desktop_autorunner.py` with `--status`, `--dry-run`, `--topic`,
  and `--target chrome|chatgpt-app|both`.
- Added `gc_desktop_autorunner_core.py` for deterministic canonical prompt
  generation, topic substitution, prompt numbering, protocol validation, and
  prompt fingerprints for prompts 1-34.
- Added `gc_desktop_state.py` with a readable JSON state model at
  `~/.grand_chronology_desktop_autorunner_state.json`, safe defaults,
  normalization, recovery behavior, per-prompt status records, and forbidden
  credential-like key detection.
- Added `gc_desktop_control.py` with non-submitting target descriptors for
  Chrome and ChatGPT.app plus dry-run planning for target activation,
  foreground confirmation, input-area checks, prompt-text preparation, future
  submission gating, and future response-completion detection.
- Added `test_gc_desktop_phase1.py` covering prompt generation, state behavior,
  target descriptors, dry-run planning, and non-submission safety.

### Safety
- Phase 1 does not paste, type, click Send, press Return, submit prompts, write
  the clipboard, export transcripts, inspect credentials, control the ChatGPT
  web DOM, use Playwright, use Selenium, use browser debugging protocols, or
  submit prompts through an API.
- Phase 1 does not require Computer Use, Chrome, ChatGPT.app, or macOS
  Accessibility permission for imports, status, dry-run, or automated tests.
- Prompt #35 remains manual by default.

### Documentation
- Updated README and PLANS to mark Phase 1 implemented, document commands,
  describe Chrome and ChatGPT.app as target candidates, and keep Phase 2 as the
  first possible single-prompt submission prototype.

## [0.1.1] - 2026-04-16
### Changed
- Reframed the active Autorunner as a supervised Computer Use desktop
  automation feasibility project rather than a native ChatGPT.app-only project.
- Updated README, PLANS, and AGENTS documentation to compare Chrome ChatGPT web
  sessions with the native ChatGPT macOS application.
- Documented that the local prompt/state core should remain independent from
  Computer Use so future standalone desktop automation backends remain possible.
- Updated the planned active state path to
  `~/.grand_chronology_desktop_autorunner_state.json`.

### Safety
- Preserved the rule that status checks, dry runs, imports, tests, and passive
  probes must not submit prompts.
- Preserved the rule that Prompt #35 remains manual by default.
- Preserved prohibitions on credential, cookie, browser-session, token, API-key,
  browser-profile, and ChatGPT authentication storage.
- Preserved prohibitions on Playwright, Selenium, browser debugging, direct
  ChatGPT web-DOM automation, and hidden API prompt submission.

## [0.1.0] - 2026-04-16
### Changed
- Reorganized `GC APPS/GC AUTORUNNER` so the active Autorunner now refers to
  the supervised native ChatGPT macOS application automation project.
- Moved the previous assisted-copy Autorunner into
  `docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`.
- Promoted the macOS ChatGPT Autorunner planning and agent instructions into
  the active `GC AUTORUNNER` root.
- Added a new active README describing the updated tool hierarchy, safety
  boundaries, and Phase 1 feasibility-probe direction.

### Preserved
- The manual Grand Chronology Runner remains unchanged at
  `GC APPS/GC RUNNER/gc_runner.py`.
- The assisted-copy Autorunner remains preserved under
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`.
- The archived Playwright implementation remains preserved under
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`.
- The API implementation remains preserved under
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`.
- Official historical transcripts were not modified.

### Not Implemented
- No macOS ChatGPT.app automation code has been implemented yet.
- No prompts are submitted by the active root.
- At the time of the 0.1.0 entry, Phase 1 remained the next implementation
  phase.
