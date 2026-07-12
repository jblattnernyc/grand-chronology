#!/usr/bin/env python3
"""CLI entry point for the Grand Chronology Autorunner."""

from __future__ import annotations

import argparse
import importlib
import inspect
import json
import os
import sys
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Union

from gc_desktop_autorunner_core import (
    AUTOMATED_PROMPT_COUNT,
    MANUAL_PROMPT_NUMBER,
    PROMPT_35_SUMMARY_REQUEST_PHRASE,
    generate_prompts,
    get_prompt,
    manual_prompt_35_notice,
    prompt_35_required_metadata_fields,
    prompt_35_required_timestamp_formats,
    protocol_fingerprint,
    render_prompt_35_metadata_skeleton,
    validate_phase1_protocol,
)
from gc_desktop_control import (
    CONFIRM_PASTE_CURRENT_TEXT,
    CONFIRM_PASTE_TEXT,
    CONFIRM_SUBMIT_CURRENT_TEXT,
    CONFIRM_SUBMIT_TEXT,
    PHASE2_PROMPT_INDEX,
    CompletionProbeResult,
    DesktopActionResult,
    DesktopReadResult,
    activate_target,
    activate_and_paste_prompt,
    activate_and_paste_prompt_1,
    activate_and_submit_prompt,
    activate_and_submit_prompt_1,
    all_results_ok,
    available_target_descriptors,
    copy_prompt_1_to_clipboard,
    create_dry_run_plans,
    make_completion_probe_result,
    paste_prompt_with_backend,
    probe_completion,
    read_frontmost_application_name,
    require_single_target,
    submit_prompt_with_backend,
    target_application_matches,
    utc_timestamp,
    validate_non_submission_safety,
)
from gc_desktop_state import (
    MANUAL_PROMPT_INDEX,
    PROMPT_STATUSES,
    STATE_PATH,
    DesktopAutorunnerState,
    PromptAttemptRecord,
    PromptState,
    StateLoadResult,
    clamp_prompt_index,
    default_prompt_states,
    load_state,
    save_state,
)
from gc_phase13_backend import (
    PHASE13_BACKEND_IDS,
    PHASE13_DEFAULT_AUTOMATION_MODE,
    PHASE13_DEFAULT_BACKEND,
    PHASE14_CODEX_CHROME_EXTENSION_BACKEND,
    build_phase13_backend_plan,
    normalize_phase13_backend,
)

APP_NAME = "Grand Chronology Autorunner"
STATUS_LABEL = "Current Status: Phase 14 Official Chrome Extension Feasibility and Read-Only Observation Boundary"
PHASE7_LABEL = "Phase 7: Production Readiness Review"
PHASE5_READY_TARGETS: tuple[str, ...] = ()
PHASE5_ALLOWED_LOCAL_PROMPT_STATUSES = ("submitted", "response_waiting", "response_detected")
PHASE5_REQUIRED_PROBE_STATE = "possibly_complete"
PHASE5_MIN_AUTOMATION_CONFIDENCE = 0.5
PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED = False
PHASE7_RECOMMENDATION = "experimental supervised use only"
PHASE7_RECOMMENDATION_CATEGORY = "experimental only"
PHASE8_LABEL = "Phase 8: Read-Only Computer Use Feasibility Study"
PHASE8_COMPUTER_USE_IMPLEMENTATION_STATUS = "pre-implementation scaffold only; live Computer Use is not imported or invoked"
PHASE9_LABEL = "Phase 9: Live Read-Only Computer Use Feasibility Observation"
PHASE9_OBSERVATION_COMMAND = "--phase9-live-readonly-computer-use-observation"
PHASE10_LABEL = "Phase 10: Authorized Computer Use Adapter Session Test"
PHASE10_ADAPTER_SESSION_TEST_COMMAND = "--phase10-authorized-computer-use-adapter-session-test"
PHASE11_LABEL = "Phase 11: Development-Only / Codex-Session-Only Bridge Validation"
PHASE11_BRIDGE_VALIDATION_COMMAND = "--phase11-development-only-codex-session-only-bridge-validation"
PHASE12_LABEL = "Phase 12: Development-Only / Codex-Session-Only Supervised Automation Action Test"
PHASE12_SUPERVISED_AUTOMATION_COMMAND = "--phase12-development-only-codex-session-only-supervised-automation-test"
PHASE13_LABEL = "Phase 13: Development-Only / Codex-Session-Only Full Automation Test"
PHASE13_FULL_AUTOMATION_COMMAND = "--phase13-development-only-codex-session-only-full-automation-test"
PHASE14_LABEL = "Phase 14: Official Codex Chrome Extension Backend Feasibility"
PHASE14_CODEX_CHROME_EXTENSION_COMMAND = "--phase14-official-codex-chrome-extension-feasibility-report"
PHASE14_LIVE_READONLY_OBSERVATION_COMMAND = "--phase14-live-readonly-codex-chrome-extension-observation"
PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND = "--phase14-nonsubmitting-prompt-presence-verification"
PHASE10_CODEX_SESSION_ADAPTER_ENV = "GC_AUTORUNNER_PHASE10_CODEX_SESSION_ADAPTER"
PHASE11_CODEX_SESSION_BRIDGE_ENV = "GC_AUTORUNNER_PHASE11_CODEX_SESSION_BRIDGE"
PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV = "GC_AUTORUNNER_PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE"
PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV = "GC_AUTORUNNER_PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE"
PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV = (
    "GC_AUTORUNNER_PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE"
)
PHASE14_PROMPT_PRESENCE_BRIDGE_ENV = "GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE"
PHASE12_CONFIRM_TEXT = "RUN PHASE 12 AUTOMATION TEST"
PHASE13_CONFIRM_TEXT = "RUN PHASE 13 FULL AUTOMATION TEST"
PHASE10_RUNTIME_LIMITATION = (
    "Ordinary local Python runtime access to the bundled Computer Use plugin is not available to this CLI."
)
PHASE14_RUNTIME_LIMITATION = (
    "Ordinary local Python runtime access to the official Codex Chrome Extension is not available to this CLI."
)
PHASE4_ADVISORY_CONCLUSION = (
    "Phase 4 evidence does not support automatic advancement. ChatGPT.app Prompts #1-#3 "
    "and Chrome Prompts #1-#4 required manual completion confirmation, and immediate and "
    "delayed post-submit probes returned unknown with confidence 0.00 and no readable "
    "Accessibility completion signals."
)
PHASE5_TARGET_READINESS_REASONS: dict[str, str] = {
    "chrome": (
        "not approved; Chrome live smoke testing on 2026-04-17 required manual completion "
        "confirmation for Prompts #1-#4, and post-submit probes returned unknown with no "
        "readable Accessibility completion signals."
    ),
    "chatgpt-app": (
        "not approved; ChatGPT.app live smoke testing on 2026-04-17 required manual completion "
        "confirmation for Prompts #1-#3, and post-submit probes returned unknown with no "
        "readable Accessibility completion signals."
    ),
}
PHASE4_SMOKE_TEST_OBSERVATIONS = (
    "Target foreground with the current local prompt still pending.",
    "Target foreground while the response is visibly streaming.",
    "Target foreground after the response is visibly complete.",
    "Target foreground after a stopped or interrupted response.",
    "Target foreground with an unexpected modal, login, verification, subscription, account-selection, or ambiguous UI state.",
)
PHASE7_IMPLEMENTED_PHASES: tuple[str, ...] = (
    "Phase 0: Structural reorganization.",
    "Phase 1: Deterministic prompt core, target descriptors, status, and dry-run planning.",
    "Phase 2: Guarded single-prompt clipboard, paste, and Return-submission prototype.",
    "Phase 3: Supervised sequential prompts 1-34 with manual completion confirmation.",
    "Phase 4: Read-only advisory response-completion probe research.",
    "Phase 4.5: Readiness gate preventing advisory probe output from becoming automatic advancement.",
    "Phase 5: Read-only run reporting, readiness status, diagnostics export, and next-action guidance.",
    "Phase 6: Read-only Prompt #35 pause and manual handoff reports.",
    "Phase 7: Read-only production readiness review.",
    "Phase 8: Read-only Computer Use feasibility scope scaffold.",
    "Phase 9: Dedicated live read-only Computer Use feasibility observation path.",
    "Phase 10: Dedicated authorized Computer Use adapter session test path.",
    "Phase 11: Dedicated development-only / Codex-session-only bridge validation path.",
    "Phase 12: Dedicated development-only / Codex-session-only supervised automation action test path.",
    "Phase 13: Dedicated development-only / Codex-session-only full automation test path.",
    "Phase 14: Read-only official Codex Chrome Extension backend feasibility scaffold and live observation boundary.",
)
PHASE7_OPERATOR_RESPONSIBILITIES: tuple[str, ...] = (
    "Open the correct Chrome ChatGPT conversation or ChatGPT.app conversation manually.",
    "Manage login, account selection, subscription prompts, human verification, and security prompts manually.",
    "Confirm the selected target is foreground and the ChatGPT input is focused before any guarded paste or submit command.",
    "Verify that the exact current prompt is present in the input before pressing Return through a guarded submit command.",
    "Observe each ChatGPT response manually and run --mark-complete only after the response is complete.",
    "Stop, pause, or retry when the target, input focus, response state, or local state is ambiguous.",
    "Complete Prompt #35 manually with the AI-generated title, required metadata fields, live timestamp values, and summary request phrase.",
    "Export, archive, spreadsheet-record, and verifier-check any official transcript outside the Autorunner reporting commands.",
)
PHASE7_KNOWN_FAILURE_MODES: tuple[str, ...] = (
    "Chrome and ChatGPT.app did not expose reliable completion signals during Phase 4 live probes.",
    "A response may still be streaming, stopped, interrupted, or failed even when limited UI signals appear idle.",
    "Focus loss can paste or submit text into the wrong application if the operator confirms an incorrect target.",
    "The selected ChatGPT input may not be focused, or a modal, login, account-selection, verification, or subscription screen may be present.",
    "macOS System Events or Accessibility permissions may block guarded paste and Return keystrokes.",
    "Chrome AppleScript activation may fail and require the existing open -a fallback inside guarded action paths.",
    "Chrome, ChatGPT web, ChatGPT.app, or macOS UI updates may change labels, focus behavior, or available Accessibility state.",
    "Saved local state can be stale, stopped, failed, or associated with a smoke-test run rather than an official Grand Chronology session.",
    "Prompt #35 can be invalid if the AI-generated title, metadata fields, live timestamp values, or summary request phrase are omitted or inaccurate.",
)
PHASE7_RECOVERY_PROCEDURES: tuple[str, ...] = (
    "Run --status, --run-report, and --prompt-35-status before deciding whether to resume.",
    "If a prompt was submitted but the response is not complete, wait and inspect the response manually; do not run --mark-complete.",
    "If the response failed, stopped, or was submitted in the wrong context, use --retry-current before resubmitting.",
    "If target or input focus is uncertain, pause the run, refocus the correct conversation manually, and resume only after inspection.",
    "If macOS permission blocks guarded actions, grant the required local permission and rerun the guarded command from the same prompt state.",
    "If the saved run is stopped, archived, stale, or a smoke-test run, start a fresh run with --new-run rather than resuming it.",
    "If Prompt #34 is complete, use --prompt-35-preview only as a manual reference and complete Prompt #35 inside ChatGPT.",
    "After export, run the Grand Chronology Verifier and record transcript metadata in the appropriate spreadsheet.",
)
PHASE7_REQUIRED_LOCAL_PERMISSIONS: tuple[str, ...] = (
    "The Phase 7 report itself requires only read access to the local Autorunner state file if it exists.",
    "Guarded paste and submit commands may require macOS Accessibility permission for the terminal or Python process controlling System Events.",
    "Guarded target activation may require permission for local Apple Events or application activation.",
    "Clipboard-copy and paste commands use the local macOS clipboard only when an explicit clipboard, paste, or submit command is invoked.",
    "No Phase 7 report command requires Chrome, ChatGPT.app, Computer Use, macOS Accessibility permission, browser profiles, network access, or a live ChatGPT session.",
    "Phase 9 live read-only observation, Phase 10 authorized adapter session testing, Phase 11 development-only / Codex-session-only bridge validation, and Phase 12 supervised automation action testing, when explicitly invoked, remain separate from general readiness approval and must not approve automatic advancement.",
)
PHASE7_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner_core.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_control.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_state.py"',
    'python3 -m unittest discover "GC APPS/GC AUTORUNNER"',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --help',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --run-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase5-readiness-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-preview',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase9-live-readonly-computer-use-observation',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase10-authorized-computer-use-adapter-session-test',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase11-development-only-codex-session-only-bridge-validation',
)
PHASE8_ALLOWED_COMPUTER_USE_INSPECTION_SURFACE: tuple[str, ...] = (
    "Confirm which high-level application appears to be the active target candidate, without inspecting credentials, profiles, cookies, or page/session storage.",
    "Observe whether the visible target appears to be Chrome or ChatGPT.app, when explicitly invoked by the Phase 8 feasibility command.",
    "Observe high-level, non-secret UI state needed to classify feasibility: target foreground, ambiguous target, obvious login or verification screen, obvious modal, obvious prompt input area, obvious streaming or stopped-response indicator, or unknown.",
    "Compare read-only observations with manual operator notes; treat mismatches and uncertainty as failure evidence.",
    "Record only summarized feasibility classifications, confidence, and non-sensitive reasons; do not persist screenshots, raw page contents, raw Accessibility text, credentials, cookies, browser profiles, browser sessions, tokens, OAuth material, or ChatGPT authentication material.",
)
PHASE8_PROHIBITED_COMPUTER_USE_ACTIONS: tuple[str, ...] = (
    "No paste, typing, Return key, Send click, Stop click, prompt submission, prompt completion marking, queue advancement, or Prompt #35 automation.",
    "No clipboard reads or writes.",
    "No credential, cookie, browser profile, browser session, OAuth, token, API key, ChatGPT authentication, or account-material inspection.",
    "No bypass of login, account selection, subscription prompts, human verification, macOS permission prompts, or ChatGPT security controls.",
    "No Playwright, Selenium, browser debugging protocol, direct ChatGPT web DOM automation, or API prompt submission.",
    "No treatment of uncertain app focus, input focus, or response-completion state as success.",
    "No readiness approval for Chrome or ChatGPT.app based solely on Phase 8 scaffold or a single observation.",
)
PHASE8_PAUSE_CONDITIONS: tuple[str, ...] = (
    "A login, account-selection, subscription, human-verification, security, credential, cookie, browser-profile, or sensitive account-management screen is visible.",
    "The target application, selected conversation, input focus, or response-completion state is ambiguous.",
    "The observation would require reading secrets, private profile data, browser storage, cookies, tokens, OAuth material, or ChatGPT authentication material.",
    "The operator has not explicitly invoked the Phase 8 feasibility command.",
    "The report cannot distinguish Chrome, ChatGPT.app, or an unsupported foreground context without unsafe inspection.",
)
PHASE8_TEST_REQUIREMENTS: tuple[str, ...] = (
    "Imports, --status, --run-report, --phase7-production-readiness-report, and tests must not invoke Computer Use.",
    "The Phase 8 feasibility report must be read-only and must not mutate state.",
    "Tests must use local mocks or static reporting only; no live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile, network access, or live ChatGPT session may be required.",
    "Tests must prove no clipboard write, no desktop action, no prompt submission, no prompt completion marking, no queue advancement, and no Prompt #35 automation.",
    "Any later live Computer Use observation must remain separate from readiness approval and must preserve the Phase 5 gate.",
)
PHASE8_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m unittest discover "GC APPS/GC AUTORUNNER"',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report',
)
PHASE9_OBSERVATION_STATUSES: tuple[str, ...] = (
    "observed",
    "unknown",
    "paused",
    "refused",
    "unavailable",
)
PHASE9_TARGET_CLASSIFICATIONS: tuple[str, ...] = (
    "chrome",
    "chatgpt-app",
    "ambiguous",
    "unsupported",
    "unknown",
)
PHASE9_UI_STATE_CLASSIFICATIONS: tuple[str, ...] = (
    "target_foreground_visible",
    "prompt_input_visible",
    "streaming_visible",
    "stopped_or_interrupted_visible",
    "modal_visible",
    "ambiguous_target_focus",
    "ambiguous_input_focus",
    "ambiguous_response_completion",
    "sensitive_or_prohibited_context",
    "unsupported",
    "unknown",
)
PHASE9_PROTECTED_OBSERVATION_CATEGORIES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("login_screen", ("login", "log in", "sign in", "sign-in")),
    ("account_page", ("account page", "account selector", "account selection", "account settings")),
    ("subscription_page", ("subscription", "billing", "plan upgrade", "upgrade plan")),
    ("verification_page", ("verification page", "verification screen", "verify you are human", "human verification", "captcha")),
    ("security_prompt", ("security prompt", "security check", "two-factor", "2fa", "mfa")),
    ("credential_material", ("password", "credential", "credentials", "secret field")),
    ("cookie_material", ("cookie", "cookies")),
    ("browser_profile_material", ("browser profile", "chrome profile", "profile picker")),
    ("browser_session_material", ("browser session", "session storage", "session material")),
    ("token_material", ("access token", "refresh token", "token")),
    ("oauth_material", ("oauth",)),
    ("api_key_material", ("api key", "api-key")),
    ("chatgpt_authentication_material", ("chatgpt authentication", "authentication material", "auth material")),
)
PHASE9_AMBIGUOUS_OBSERVATION_CATEGORIES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("ambiguous_target_focus", ("ambiguous target", "target unclear", "wrong target", "multiple targets", "app focus ambiguous")),
    ("ambiguous_input_focus", ("ambiguous input", "input focus unclear", "input focus ambiguous", "uncertain input")),
    ("ambiguous_response_completion", ("ambiguous response", "completion unclear", "response state unclear", "possibly complete", "completed maybe")),
    ("unknown_state", ("unknown", "uncertain", "unclear")),
)
PHASE9_POTENTIALLY_OBSERVABLE_UI_STATES: tuple[str, ...] = (
    "target_foreground_visible",
    "prompt_input_visible",
    "streaming_visible",
    "stopped_or_interrupted_visible",
)
PHASE9_TEST_REQUIREMENTS: tuple[str, ...] = (
    "The Phase 9 command must be the only path that may call the live Computer Use observation adapter.",
    "Passive reports, imports, and tests must not import, invoke, or require Computer Use.",
    "Automated tests must use pure helpers, injected summaries, or mocks; no live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile, network access, or live ChatGPT session may be required.",
    "Observation output must not mutate state, submit prompts, mark prompts complete, advance prompts, write or read the clipboard, automate Prompt #35, or approve any target.",
    "Sensitive or ambiguous visible states must produce a conservative unavailable, unknown, paused, or refused result.",
)
PHASE9_PAUSE_CONDITIONS: tuple[str, ...] = (
    "A login, account-selection, subscription, human-verification, security, credential, cookie, browser-profile, or sensitive account-management screen is visible.",
    "The target application, selected conversation, input focus, or response-completion state is ambiguous.",
    "The observation would require reading secrets, private profile data, browser storage, cookies, tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "The operator has not explicitly invoked the Phase 9 live read-only observation command.",
    "The command cannot distinguish Chrome, ChatGPT.app, or an unsupported foreground context without unsafe inspection.",
    "The local live Computer Use observation adapter is unavailable.",
)
PHASE9_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner_core.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_control.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_state.py"',
    'python3 -m unittest discover "GC APPS/GC AUTORUNNER"',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --help',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --run-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase5-readiness-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-preview',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase9-live-readonly-computer-use-observation',
)
PHASE10_SESSION_TEST_STATUSES: tuple[str, ...] = (
    "classified",
    "unknown",
    "paused",
    "refused",
    "unavailable",
)
PHASE10_PROHIBITED_ACTIONS: tuple[str, ...] = (
    "No paste, typing, Return key, Send click, Stop click, prompt submission, prompt completion marking, queue advancement, or Prompt #35 automation.",
    "No clipboard reads or writes.",
    "No credential, cookie, browser profile, browser session, OAuth, token, API key, ChatGPT authentication, or account-material inspection.",
    "No storage of screenshots, raw page contents, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "No bypass of login, account selection, subscription prompts, human verification, macOS permission prompts, or ChatGPT security controls.",
    "No Playwright, Selenium, browser debugging protocol, direct ChatGPT web DOM automation, or API prompt submission.",
    "No approval of Chrome or ChatGPT.app for automatic advancement, and no automatic advancement enablement.",
    "No hidden agentic action classes; any later agentic action must have a separately named, separately gated, separately tested, and separately documented command path.",
)
PHASE10_PAUSE_CONDITIONS: tuple[str, ...] = (
    "A login, account-selection, subscription, verification, security, credential, cookie, browser-profile, browser-session, token, OAuth, API-key, or ChatGPT authentication screen is visible or would need inspection.",
    "The target application, selected conversation, input focus, or response-completion state is ambiguous.",
    "The adapter would need to inspect credentials, cookies, browser profiles, browser sessions, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "The operator has not explicitly invoked the dedicated Phase 10 adapter session test command.",
    "The local live Computer Use adapter is unavailable.",
    "The adapter summary signals prompt paste, typing, submission, prompt completion, queue advancement, Prompt #35 involvement, automatic advancement, state mutation, clipboard access, desktop action, or any other unsanctioned agentic action.",
)
PHASE10_TEST_REQUIREMENTS: tuple[str, ...] = (
    "The Phase 10 command must be the only path that may call the Phase 10 Computer Use adapter.",
    "Passive reports, Phase 9 observation, imports, help, and tests must not import, invoke, or require the Phase 10 adapter.",
    "Tests must use injected adapters, summaries, or mocks only; no live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile, network access, live ChatGPT session, or actual Computer Use execution may be required.",
    "The Phase 10 report must not mutate state, read or write the clipboard, submit prompts, mark prompts complete, advance prompts, automate Prompt #35, approve any target, or enable automatic advancement.",
    "Any optional development-only or Codex-session-only bridge must be labeled explicitly and must not be misrepresented as ordinary local Python runtime integration.",
    "Any future agentic action class must use a separately named command, separate gate, separate tests, and separate documentation.",
)
PHASE10_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner_core.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_control.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_state.py"',
    'python3 -m unittest discover "GC APPS/GC AUTORUNNER"',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --help',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --run-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase5-readiness-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-preview',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase9-live-readonly-computer-use-observation',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase10-authorized-computer-use-adapter-session-test',
)
PHASE11_VALIDATION_STATUSES: tuple[str, ...] = (
    "validated",
    "unknown",
    "paused",
    "refused",
    "unavailable",
)
PHASE12_ALLOWED_ACTIONS: tuple[str, ...] = (
    "paste_current",
    "submit_current",
    "paste_and_submit_current",
)
PHASE12_UI_STATE_CLASSIFICATIONS: tuple[str, ...] = PHASE9_UI_STATE_CLASSIFICATIONS + (
    "prompt_input_contains_current_prompt",
    "prompt_input_missing_current_prompt",
    "prompt_input_blank",
    "wrong_input_surface_visible",
    "chrome_omnibox_contains_current_prompt",
    "post_paste_verification_unavailable",
)
PHASE12_AUTOMATION_STATUSES: tuple[str, ...] = (
    "ready",
    "executed",
    "failed",
    "unknown",
    "paused",
    "refused",
    "unavailable",
)
PHASE12_DEFAULT_ARMING_TIMEOUT_SECONDS = 8.0
PHASE12_DEFAULT_ARMING_STABLE_SECONDS = 0.5
PHASE12_ARMING_POLL_INTERVAL_SECONDS = 0.1
PHASE12_PROHIBITED_ACTIONS: tuple[str, ...] = (
    "Only the explicitly requested Phase 12 action class may run; no implicit queue advancement, automatic advancement, completion marking, or Prompt #35 automation.",
    "No credential, cookie, browser profile, browser session, OAuth, token, API key, ChatGPT authentication, or account-material inspection.",
    "No storage of screenshots, raw page contents, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "No clipboard reads.",
    "No bypass of login, account selection, subscription prompts, human verification, macOS permission prompts, or ChatGPT security controls.",
    "No Playwright, Selenium, browser debugging protocol, direct ChatGPT web DOM automation, or API prompt submission.",
    "No approval of Chrome or ChatGPT.app for automatic advancement, and no automatic advancement enablement.",
    "No prompt submission record unless a bounded post-paste verification step confirms that the current prompt is present in the intended ChatGPT input surface.",
    "No hidden expansion beyond the dedicated Phase 12 supervised automation command boundary.",
)
PHASE12_PAUSE_CONDITIONS: tuple[str, ...] = (
    "A login, account-selection, subscription, verification, security, credential, cookie, browser-profile, browser-session, token, OAuth, API-key, or ChatGPT authentication screen is visible or would need inspection.",
    "The target application, selected conversation, input focus, response-completion state, or any action-requiring visible context is ambiguous or would require action.",
    "The selected target does not become the stable frontmost application during the bounded Phase 12 arming window before a guarded paste or submit step.",
    "The bridge would need to inspect credentials, cookies, browser profiles, browser sessions, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "The operator has not explicitly invoked the dedicated Phase 12 supervised automation command with the exact confirmation text.",
    "The local development-only / Codex-session-only automation bridge is unavailable.",
    "A post-paste verification summary does not confirm that the current prompt is present in the intended ChatGPT input surface.",
    "The bridge summary signals completion marking, queue advancement, Prompt #35 involvement, automatic advancement, credential inspection, or any other prohibited behavior.",
)
PHASE12_TEST_REQUIREMENTS: tuple[str, ...] = (
    "The Phase 12 command must be the only path that may call the Phase 12 supervised automation bridge.",
    "Passive reports, Phase 9 observation, Phase 10 adapter session testing, Phase 11 bridge validation, imports, help, and tests must not import, invoke, or require the Phase 12 bridge.",
    "Tests must use injected bridges, summaries, or mocks only; no live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile, network access, live ChatGPT session, or actual Computer Use execution may be required.",
    "Phase 12 guarded actions must use a bounded foreground-ready arming loop and must refuse execution safely if the selected target does not remain frontmost long enough to begin the guarded action.",
    "Paste-capable Phase 12 actions must perform bounded post-paste verification and must not treat a generic prompt-input-visible summary as proof that the current prompt is present.",
    "The Phase 12 command may execute only the explicitly requested action class and must keep Prompt #35 manual by default.",
    "Any optional development-only / Codex-session-only bridge must be labeled explicitly and must not be misrepresented as ordinary local Python runtime integration.",
    "Automatic advancement must remain disabled outside a later separately named readiness-approved phase.",
)
PHASE12_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner_core.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_control.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_state.py"',
    'python3 -m unittest discover "GC APPS/GC AUTORUNNER"',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --help',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --run-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase5-readiness-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-preview',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase9-live-readonly-computer-use-observation',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase10-authorized-computer-use-adapter-session-test',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase11-development-only-codex-session-only-bridge-validation',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase12-development-only-codex-session-only-supervised-automation-test',
)
PHASE13_COMPLETION_STATUSES: tuple[str, ...] = (
    "complete",
    "waiting",
    "paused",
    "failed",
    "unknown",
)
PHASE13_COMPLETION_EVIDENCE_SOURCES: tuple[str, ...] = (
    "truthful_live_observation",
    "synthetic_fixture",
    "unknown",
)
PHASE13_UI_STATE_CLASSIFICATIONS: tuple[str, ...] = PHASE12_UI_STATE_CLASSIFICATIONS + (
    "response_complete_visible",
    "response_still_streaming",
    "response_completion_unavailable",
)
PHASE13_AUTOMATION_STATUSES: tuple[str, ...] = (
    "ready",
    "executed",
    "paused",
    "failed",
    "unknown",
    "unavailable",
)
PHASE13_DEFAULT_COMPLETION_TIMEOUT_SECONDS = 90.0
PHASE13_DEFAULT_COMPLETION_POLL_SECONDS = 1.0
PHASE13_COMPLETION_MIN_CONFIDENCE = 0.7
PHASE13_MIN_AUTOMATIC_COMPLETION_DWELL_SECONDS = 2.0
PHASE13_PROHIBITED_ACTIONS: tuple[str, ...] = (
    "Prompt #35 remains manual by default and is excluded from Phase 13 automated submission.",
    "No credential, cookie, browser profile, browser session, OAuth, token, API key, ChatGPT authentication, or account-material inspection.",
    "No storage of screenshots, raw page contents, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "No Phase 13 completion bridge may inspect raw Accessibility text, screenshots, raw page contents, browser debugging protocols, the ChatGPT web DOM, or ChatGPT API output as a hidden completion fallback.",
    "No login, verification, account-selection, subscription, security, or macOS permission bypass.",
    "No automatic target switching after successful submission of a prompt unless duplicate-submission protections are separately implemented.",
    "No synthetic fixture summary may be represented as truthful live completion evidence.",
    "No hidden expansion beyond the dedicated Phase 13 full automation command boundary.",
)
PHASE13_PAUSE_CONDITIONS: tuple[str, ...] = (
    "A login, account-selection, subscription, verification, security, credential, cookie, browser-profile, browser-session, token, OAuth, API-key, or ChatGPT authentication screen is visible or would need inspection.",
    "The selected target does not become the stable frontmost application during the bounded arming window before a guarded paste or submit step.",
    "Post-paste verification does not confirm that the current prompt is present in the intended ChatGPT input.",
    "Completion observation remains ambiguous, unsupported, unavailable, or below the configured confidence threshold.",
    "Completion evidence is synthetic, unlabeled, or otherwise not marked as truthful live observation.",
    "The development-only / Codex-session-only Phase 13 bridge is unavailable.",
)
PHASE13_TEST_REQUIREMENTS: tuple[str, ...] = (
    "The Phase 13 command must be the only path that may call the Phase 13 full automation bridge.",
    "Passive reports, Phases 9-12, imports, help, and tests must not import, invoke, or require the Phase 13 bridge.",
    "Tests must use injected bridges, summaries, or mocks only; no live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile, network access, live ChatGPT session, or actual Computer Use execution may be required.",
    "Phase 13 must stop before Prompt #35 by default.",
    "Ordered target fallback may occur only before successful submission of the current prompt.",
    "Automatic completion marking must require explicit completion evidence, not generic prompt-surface visibility.",
    "Synthetic fixture completion summaries must not be treated as truthful live completion evidence.",
    "Automatic completion must require either a prior waiting observation or a minimum dwell after submission before queue advancement.",
)
PHASE13_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_phase13_backend.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_state.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/dev/phase13_truthful_live_completion_bridge.py"',
    'python3 -m unittest "GC APPS/GC AUTORUNNER/test_gc_desktop_phase13.py"',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase13-development-only-codex-session-only-full-automation-test --help',
)
PHASE14_ALLOWED_CODEX_CHROME_EXTENSION_SURFACE: tuple[str, ...] = (
    "Use the official Codex Chrome Extension only from a Codex browser session where the extension connection is explicitly available.",
    "Treat the backend identifier codex-chrome-extension as a Phase 14 reporting and planning marker, not as an ordinary local Python dependency.",
    "Use the official extension's browser and tab APIs only through a separately documented Phase 14 bridge or later dedicated command path.",
    "Use the official extension's Playwright subset only as a narrow Phase 14 exception to the archived Playwright prohibition.",
    "Return only bounded, non-sensitive summaries such as prompt_input_visible, prompt_input_contains_current_prompt, response_still_streaming, response_complete_visible, or response_completion_unavailable.",
    "For non-submitting prompt-presence verification, report the bounded prompt_entry_method used without storing raw page contents or browser-private material.",
    (
        "For Stage 2E prompt-presence hardening, report only bounded prompt-input focus metadata such as "
        "prompt_input_focus_verified and prompt_input_active_matches_expected."
    ),
)
PHASE14_OBSERVATION_STATUSES: tuple[str, ...] = (
    "observed",
    "verified",
    "missing",
    "unknown",
    "paused",
    "refused",
    "unavailable",
)
PHASE14_TARGET_CLASSIFICATIONS: tuple[str, ...] = (
    "chatgpt-web",
    "chrome",
    "chatgpt-app",
    "ambiguous",
    "unsupported",
    "unknown",
)
PHASE14_UI_STATE_CLASSIFICATIONS: tuple[str, ...] = (
    "prompt_input_visible",
    "prompt_input_and_send_button_visible",
    "prompt_input_contains_current_prompt",
    "prompt_input_missing_current_prompt",
    "auth_or_login_visible",
    "security_or_verification_visible",
    "ambiguous_target_focus",
    "ambiguous_input_focus",
    "ambiguous_response_completion",
    "sensitive_or_prohibited_context",
    "unsupported",
    "unknown",
)
PHASE14_PROMPT_ENTRY_METHODS: tuple[str, ...] = (
    "none",
    "paste",
    "typed",
    "fill",
    "click_type",
    "focus_type",
    "keyboard_type",
    "cua_type",
    "dom_cua_type",
    "focus_and_type",
    "playwright_locator_type",
    "direct_dom_input",
    "unknown",
)
PHASE14_PROMPT_ENTRY_ERROR_CLASSIFICATIONS: tuple[str, ...] = (
    "none",
    "locator_click_failed",
    "locator_type_failed",
    "dom_cua_type_failed",
    "cua_type_failed",
    "focus_and_type_failed",
    "fallback_not_attempted",
    "unsupported_entry_method",
    "unknown",
)
PHASE14_PROMPT_INPUT_SELECTORS: tuple[str, ...] = (
    "#prompt-textarea",
    "[data-testid='prompt-textarea']",
    "[data-testid=\"prompt-textarea\"]",
    "[contenteditable='true'][role='textbox']",
    "[contenteditable=\"true\"][role=\"textbox\"]",
    "textarea",
    "none",
    "unknown",
)
PHASE14_PROMPT_INPUT_FOCUS_METHODS: tuple[str, ...] = (
    "none",
    "active_element_check",
    "locator_focus",
    "click_focus",
    "dom_focus",
    "cua_focus",
    "keyboard_focus",
    "focus_and_type",
    "playwright_locator_focus",
    "unknown",
)
PHASE14_PROMPT_INPUT_FOCUS_ERROR_CLASSIFICATIONS: tuple[str, ...] = (
    "none",
    "active_element_mismatch",
    "ambiguous_active_element",
    "missing_active_element",
    "focus_failed",
    "locator_focus_failed",
    "click_focus_failed",
    "dom_focus_failed",
    "cua_focus_failed",
    "keyboard_focus_failed",
    "focus_and_type_failed",
    "unsupported_focus_method",
    "unknown",
)
PHASE14_PROMPT_INPUT_ACTIVE_SELECTORS: tuple[str, ...] = PHASE14_PROMPT_INPUT_SELECTORS + (
    "body",
    "document",
)
PHASE14_PROHIBITED_ACTIONS: tuple[str, ...] = (
    "No Prompt #35 automation by default.",
    "No production approval for Chrome, ChatGPT.app, automatic advancement, or unattended official sessions.",
    "No credential, cookie, browser profile, browser session, password, OAuth, token, API key, ChatGPT authentication, local storage, session storage, or account-material inspection.",
    "No storage of screenshots, raw page contents, raw DOM snapshots, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "No bypass of login, account selection, subscription prompts, human verification, browser permission prompts, extension installation prompts, macOS permission prompts, or ChatGPT security controls.",
    "No reactivation of the archived Playwright Autorunner, arbitrary Selenium, browser debugging protocols, hidden API prompt submission, or unsupported browser-control tools.",
    "No prompt submission, completion marking, queue advancement, or state mutation from Phase 14 feasibility reporting, read-only observation, or non-submitting prompt-presence verification.",
)
PHASE14_PAUSE_CONDITIONS: tuple[str, ...] = (
    "The Codex Chrome Extension connection is unavailable, interrupted, or not explicitly established inside the Codex session.",
    "The selected tab, ChatGPT conversation, prompt input, or response-completion state is ambiguous.",
    "A login, account-selection, subscription, verification, security, credential, cookie, browser-profile, browser-session, token, OAuth, API-key, ChatGPT authentication, browser permission, extension installation, or sensitive account-management screen is visible or would need inspection.",
    "A bridge would need to read or persist raw page contents, raw DOM snapshots, screenshots, browser storage, cookies, credentials, tokens, OAuth material, or ChatGPT authentication material.",
    "Completion evidence is unavailable, ambiguous, synthetic, unlabeled, or not produced by a truthful live observation path.",
)
PHASE14_TEST_REQUIREMENTS: tuple[str, ...] = (
    "The Phase 14 feasibility report must be read-only and must not invoke Chrome, the Codex Chrome Extension, Computer Use, System Events, clipboard mutation, prompt submission, completion marking, queue advancement, or Prompt #35 automation.",
    "The Phase 14 live read-only observation command must be the only path that may call a Phase 14 Codex Chrome Extension observation bridge.",
    "The Phase 14 non-submitting prompt-presence verification command must be the only path that may call a Phase 14 prompt-presence bridge.",
    "Phase 14 prompt-presence summaries must not treat contradictory composer-visibility evidence as successful readiness or prompt-presence verification.",
    "Phase 14 typed-entry fallbacks must remain non-submitting, bounded, explicitly reported, and unable to mark completion or advance state.",
    "The Phase 14 Stage 2E live bridge scaffold must remain unavailable unless an explicit official-extension observer callable is configured.",
    "Automated tests must use static reports, injected summaries, or mocks only; no live Chrome, browser profile, network access, logged-in ChatGPT session, or extension connection may be required.",
    "Any later live Phase 14 command must be separately named, separately gated, separately tested, and separately documented.",
    "Any future Phase 14 action bridge beyond read-only observation must distinguish official Codex Chrome Extension Playwright use from the archived Playwright Autorunner and arbitrary browser DOM automation.",
    "Any later automatic completion path must preserve the Phase 13 truthful live evidence requirement and the bounded wait-or-dwell guard before advancement.",
)
PHASE14_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_phase13_backend.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner_core.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_state.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/dev/phase14_codex_chrome_extension_observation_bridge.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py"',
    'python3 -m unittest discover "GC APPS/GC AUTORUNNER" -p "test_gc_desktop_phase14.py"',
    f'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" {PHASE14_CODEX_CHROME_EXTENSION_COMMAND}',
    f'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" {PHASE14_LIVE_READONLY_OBSERVATION_COMMAND}',
    (
        f'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" '
        f'{PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND} --phase14-test-prompt-index 1 '
        '--topic "the Big Bang"'
    ),
)
PHASE11_PROHIBITED_ACTIONS: tuple[str, ...] = (
    "No paste, typing, Return key, Send click, Stop click, prompt submission, prompt completion marking, queue advancement, or Prompt #35 automation.",
    "No clipboard reads or writes.",
    "No credential, cookie, browser profile, browser session, OAuth, token, API key, ChatGPT authentication, or account-material inspection.",
    "No storage of screenshots, raw page contents, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "No bypass of login, account selection, subscription prompts, human verification, macOS permission prompts, or ChatGPT security controls.",
    "No Playwright, Selenium, browser debugging protocol, direct ChatGPT web DOM automation, or API prompt submission.",
    "No approval of Chrome or ChatGPT.app for automatic advancement, and no automatic advancement enablement.",
    "No hidden expansion or repurposing of the Phase 10 adapter session test boundary.",
)
PHASE11_PAUSE_CONDITIONS: tuple[str, ...] = (
    "A login, account-selection, subscription, verification, security, credential, cookie, browser-profile, browser-session, token, OAuth, API-key, or ChatGPT authentication screen is visible or would need inspection.",
    "The target application, selected conversation, input focus, response-completion state, or any action-requiring visible context is ambiguous or would require action.",
    "The bridge would need to inspect credentials, cookies, browser profiles, browser sessions, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
    "The operator has not explicitly invoked the dedicated Phase 11 bridge validation command.",
    "The local development-only / Codex-session-only bridge is unavailable.",
    "The bridge summary signals prompt paste, typing, submission, prompt completion, queue advancement, Prompt #35 involvement, automatic advancement, state mutation, clipboard access, desktop action, or any other prohibited action.",
)
PHASE11_TEST_REQUIREMENTS: tuple[str, ...] = (
    "The Phase 11 command must be the only path that may call the Phase 11 bridge.",
    "Passive reports, Phase 9 observation, Phase 10 adapter session testing, imports, help, and tests must not import, invoke, or require the Phase 11 bridge.",
    "Tests must use injected bridges, summaries, or mocks only; no live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile, network access, live ChatGPT session, or actual Computer Use execution may be required.",
    "The Phase 11 report must not mutate state, read or write the clipboard, submit prompts, mark prompts complete, advance prompts, automate Prompt #35, approve any target, or enable automatic advancement.",
    "Any optional development-only / Codex-session-only bridge must be labeled explicitly and must not be misrepresented as ordinary local Python runtime integration.",
    "Phase 10 must remain separately named, separately gated, separately tested, and behaviorally unchanged.",
)
PHASE11_VERIFICATION_COMMANDS: tuple[str, ...] = (
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_autorunner_core.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_control.py"',
    'python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_desktop_state.py"',
    'python3 -m unittest discover "GC APPS/GC AUTORUNNER"',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --help',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --run-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase5-readiness-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-status',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --prompt-35-preview',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase7-production-readiness-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase8-computer-use-feasibility-report',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase9-live-readonly-computer-use-observation',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase10-authorized-computer-use-adapter-session-test',
    'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --phase11-development-only-codex-session-only-bridge-validation',
)


@dataclass(frozen=True)
class Phase9ComputerUseObservationResult:
    requested_target: str
    observation_status: str
    observed_target_classification: str
    ui_state_classification: str
    potentially_observable: bool
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    read_only: bool = True
    computer_use_invoked: bool = False
    live_observation_performed: bool = False
    screenshots_stored: bool = False
    raw_page_contents_stored: bool = False
    raw_accessibility_text_stored: bool = False
    sensitive_material_stored: bool = False
    desktop_action_executed: bool = False
    clipboard_read: bool = False
    clipboard_written: bool = False
    prompt_submitted: bool = False
    prompt_marked_complete: bool = False
    prompt_advanced: bool = False
    prompt_35_automated: bool = False
    automatic_advancement_enabled: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "requested_target": self.requested_target,
            "observation_status": self.observation_status,
            "observed_target_classification": self.observed_target_classification,
            "ui_state_classification": self.ui_state_classification,
            "potentially_observable": self.potentially_observable,
            "confidence": self.confidence,
            "reason": self.reason,
            "observation_timestamp_utc": self.observation_timestamp_utc,
            "safety_result": self.safety_result,
            "read_only": self.read_only,
            "computer_use_invoked": self.computer_use_invoked,
            "live_observation_performed": self.live_observation_performed,
            "screenshots_stored": self.screenshots_stored,
            "raw_page_contents_stored": self.raw_page_contents_stored,
            "raw_accessibility_text_stored": self.raw_accessibility_text_stored,
            "sensitive_material_stored": self.sensitive_material_stored,
            "desktop_action_executed": self.desktop_action_executed,
            "clipboard_read": self.clipboard_read,
            "clipboard_written": self.clipboard_written,
            "prompt_submitted": self.prompt_submitted,
            "prompt_marked_complete": self.prompt_marked_complete,
            "prompt_advanced": self.prompt_advanced,
            "prompt_35_automated": self.prompt_35_automated,
            "automatic_advancement_enabled": self.automatic_advancement_enabled,
        }


Phase9ObservationAdapter = Callable[[str], Union[Mapping[str, Any], Phase9ComputerUseObservationResult]]


def phase9_clamp_confidence(value: object) -> float:
    try:
        confidence = float(value)
    except (TypeError, ValueError):
        confidence = 0.0
    return max(0.0, min(1.0, confidence))


def normalize_phase9_observation_status(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE9_OBSERVATION_STATUSES else "unknown"


def normalize_phase9_target_classification(value: object) -> str:
    cleaned = " ".join(str(value or "").strip().lower().replace("_", " ").split())
    if not cleaned:
        return "unknown"
    if cleaned in ("chrome", "google chrome", "chrome chatgpt web session", "chatgpt web", "chatgpt web session"):
        return "chrome"
    if cleaned in ("chatgpt", "chatgpt app", "chatgpt.app", "native chatgpt macos application"):
        return "chatgpt-app"
    if "chrome" in cleaned and "chatgpt" in cleaned:
        return "chrome"
    if "chatgpt" in cleaned:
        return "chatgpt-app"
    if "ambiguous" in cleaned or "multiple" in cleaned or cleaned == "both":
        return "ambiguous"
    if "unsupported" in cleaned:
        return "unsupported"
    return "unknown"


def normalize_phase9_ui_state_classification(value: object) -> str:
    cleaned = " ".join(str(value or "").strip().lower().replace("_", " ").split())
    if not cleaned:
        return "unknown"
    canonical = cleaned.replace(" ", "_").replace("-", "_")
    if canonical in PHASE9_UI_STATE_CLASSIFICATIONS:
        return canonical
    if any(term in cleaned for term in ("login", "password", "credential", "cookie", "token", "oauth", "api key")):
        return "sensitive_or_prohibited_context"
    if "target" in cleaned and ("ambiguous" in cleaned or "unclear" in cleaned):
        return "ambiguous_target_focus"
    if "input" in cleaned and ("ambiguous" in cleaned or "unclear" in cleaned or "uncertain" in cleaned):
        return "ambiguous_input_focus"
    if ("response" in cleaned or "completion" in cleaned or "complete" in cleaned) and (
        "ambiguous" in cleaned or "unclear" in cleaned or "possible" in cleaned or "uncertain" in cleaned
    ):
        return "ambiguous_response_completion"
    if "prompt" in cleaned and "input" in cleaned:
        return "prompt_input_visible"
    if "stream" in cleaned or "stop generating" in cleaned or "stop responding" in cleaned:
        return "streaming_visible"
    if "stopped" in cleaned or "interrupted" in cleaned:
        return "stopped_or_interrupted_visible"
    if "foreground" in cleaned or "frontmost" in cleaned:
        return "target_foreground_visible"
    if "modal" in cleaned or "dialog" in cleaned:
        return "modal_visible"
    if "unsupported" in cleaned:
        return "unsupported"
    if "unknown" in cleaned or "unclear" in cleaned or "uncertain" in cleaned:
        return "unknown"
    return "unknown"


def _phase9_combined_observation_text(*values: object) -> str:
    return " ".join(str(value or "").lower() for value in values if str(value or "").strip())


def phase9_detect_protected_observation_category(*values: object) -> str:
    combined = _phase9_combined_observation_text(*values)
    for category, terms in PHASE9_PROTECTED_OBSERVATION_CATEGORIES:
        if any(term in combined for term in terms):
            return category
    return ""


def phase9_detect_ambiguous_observation_category(*values: object) -> str:
    combined = _phase9_combined_observation_text(*values)
    for category, terms in PHASE9_AMBIGUOUS_OBSERVATION_CATEGORIES:
        if any(term in combined for term in terms):
            return category
    return ""


def phase9_safe_reason(reason: object, fallback: str) -> str:
    cleaned = " ".join(str(reason or "").split())
    if not cleaned:
        cleaned = fallback
    if len(cleaned) > 240:
        cleaned = cleaned[:237].rstrip() + "..."
    return cleaned


def phase9_resolve_requested_target(args: argparse.Namespace, state: DesktopAutorunnerState) -> str:
    target_selection = args.target or state.selected_target or "both"
    normalized = str(target_selection or "both").strip().lower()
    return normalized if normalized in ("chrome", "chatgpt-app", "both") else "both"


def phase9_result(
    *,
    requested_target: str,
    observation_status: str,
    observed_target_classification: str,
    ui_state_classification: str,
    potentially_observable: bool,
    confidence: object,
    reason: str,
    safety_result: str,
    observation_timestamp_utc: str | None = None,
    computer_use_invoked: bool = False,
    live_observation_performed: bool = False,
) -> Phase9ComputerUseObservationResult:
    return Phase9ComputerUseObservationResult(
        requested_target=str(requested_target or "both").strip().lower() or "both",
        observation_status=normalize_phase9_observation_status(observation_status),
        observed_target_classification=normalize_phase9_target_classification(observed_target_classification),
        ui_state_classification=normalize_phase9_ui_state_classification(ui_state_classification),
        potentially_observable=bool(potentially_observable),
        confidence=phase9_clamp_confidence(confidence),
        reason=phase9_safe_reason(reason, "No non-sensitive reason supplied."),
        observation_timestamp_utc=observation_timestamp_utc or utc_timestamp(),
        safety_result=" ".join(str(safety_result or "safe_read_only_result").split()),
        computer_use_invoked=bool(computer_use_invoked),
        live_observation_performed=bool(live_observation_performed),
    )


def classify_phase9_observation_summary(
    *,
    requested_target: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    computer_use_invoked: bool = False,
    live_observation_performed: bool = False,
) -> Phase9ComputerUseObservationResult:
    """Classify a non-sensitive Phase 9 observation summary conservatively."""

    requested = str(requested_target or "both").strip().lower() or "both"
    target_classification = normalize_phase9_target_classification(observed_target_classification)
    ui_state = normalize_phase9_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)

    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if protected_category:
        return phase9_result(
            requested_target=requested,
            observation_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification="sensitive_or_prohibited_context",
            potentially_observable=False,
            confidence=0.0,
            reason=f"Observation paused because the visible high-level summary indicates protected material: {protected_category}.",
            safety_result="paused_before_sensitive_or_prohibited_inspection",
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    ambiguous_category = phase9_detect_ambiguous_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if ambiguous_category:
        return phase9_result(
            requested_target=requested,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state if ui_state != "unknown" else ambiguous_category,
            potentially_observable=False,
            confidence=min(confidence_value, 0.2),
            reason=f"Observation did not produce success evidence because the summary is ambiguous: {ambiguous_category}.",
            safety_result="unknown_due_to_ambiguous_context",
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    if requested in ("chrome", "chatgpt-app") and target_classification not in (requested, "unknown"):
        return phase9_result(
            requested_target=requested,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            potentially_observable=False,
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "target focus is not treated as successful observation."
            ),
            safety_result="unknown_due_to_target_mismatch",
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    if target_classification in ("ambiguous", "unknown", "unsupported") or ui_state in (
        "ambiguous_target_focus",
        "ambiguous_input_focus",
        "ambiguous_response_completion",
        "unsupported",
        "unknown",
    ):
        return phase9_result(
            requested_target=requested,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            potentially_observable=False,
            confidence=min(confidence_value, 0.35),
            reason=phase9_safe_reason(reason, "Observation remained unknown and did not provide readiness evidence."),
            safety_result="unknown_read_only_no_success_evidence",
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    return phase9_result(
        requested_target=requested,
        observation_status="observed",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        potentially_observable=ui_state in PHASE9_POTENTIALLY_OBSERVABLE_UI_STATES,
        confidence=confidence_value,
        reason=phase9_safe_reason(
            reason,
            "A bounded read-only high-level target and UI-state summary was classified without success automation.",
        ),
        safety_result="read_only_summary_classified_no_state_change",
        observation_timestamp_utc=observation_timestamp_utc,
        computer_use_invoked=computer_use_invoked,
        live_observation_performed=live_observation_performed,
    )


def phase9_unavailable_result(
    requested_target: str,
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase9ComputerUseObservationResult:
    return phase9_result(
        requested_target=requested_target,
        observation_status="unavailable",
        observed_target_classification="unknown",
        ui_state_classification="unknown",
        potentially_observable=False,
        confidence=0.0,
        reason=(
            "No local live Computer Use observation adapter is available to this CLI; "
            "the dedicated Phase 9 command returned a safe unavailable result without desktop inspection."
        ),
        safety_result="safe_unavailable_no_live_observation",
        observation_timestamp_utc=observation_timestamp_utc,
        computer_use_invoked=False,
        live_observation_performed=False,
    )


def phase9_result_from_observer_summary(
    requested_target: str,
    summary: Mapping[str, Any] | Phase9ComputerUseObservationResult,
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase9ComputerUseObservationResult:
    if isinstance(summary, Phase9ComputerUseObservationResult):
        return summary
    return classify_phase9_observation_summary(
        requested_target=requested_target,
        observed_target_classification=summary.get("observed_target_classification", summary.get("observed_target", "unknown")),
        ui_state_classification=summary.get("ui_state_classification", summary.get("ui_state", "unknown")),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(summary.get("observation_timestamp_utc") or observation_timestamp_utc or utc_timestamp()),
        computer_use_invoked=True,
        live_observation_performed=True,
    )


def phase9_live_readonly_computer_use_observation(
    requested_target: str,
    *,
    observer: Phase9ObservationAdapter | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase9ComputerUseObservationResult:
    """Run the isolated Phase 9 live observation adapter when explicitly supplied.

    The local CLI does not import a Computer Use package by default. This keeps
    imports, tests, and passive reports dependency-free. A future integration
    can pass a dedicated read-only observer here without changing the safety
    classification and report boundary.
    """

    if observer is None:
        return phase9_unavailable_result(requested_target, observation_timestamp_utc=observation_timestamp_utc)
    try:
        summary = observer(requested_target)
    except Exception as exc:
        return phase9_result(
            requested_target=requested_target,
            observation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            potentially_observable=False,
            confidence=0.0,
            reason=f"Computer Use observation adapter failed safely before producing classified evidence: {exc.__class__.__name__}.",
            safety_result="unknown_adapter_failed_without_state_change",
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=True,
            live_observation_performed=False,
        )
    if not isinstance(summary, Mapping) and not isinstance(summary, Phase9ComputerUseObservationResult):
        return phase9_result(
            requested_target=requested_target,
            observation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            potentially_observable=False,
            confidence=0.0,
            reason="Computer Use observation adapter returned an unsupported summary type.",
            safety_result="unknown_adapter_returned_unsupported_summary",
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=True,
            live_observation_performed=True,
        )
    return phase9_result_from_observer_summary(
        requested_target,
        summary,
        observation_timestamp_utc=observation_timestamp_utc,
    )


@dataclass(frozen=True)
class Phase14CodexChromeExtensionObservationResult:
    command_identity: str
    requested_target: str
    bridge_available: bool
    bridge_invoked: bool
    live_observation_performed: bool
    observation_status: str
    observed_target_classification: str
    ui_state_classification: str
    prompt_input_visible: bool
    send_button_visible: bool
    prompt_input_contains_current_prompt: bool
    prompt_presence_checked: bool
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    state_mutation_result: str
    prohibited_material_result: str
    production_readiness_result: str
    read_only: bool = True
    prompt_entry_method: str = "none"
    prompt_entry_attempted: bool = False
    prompt_entry_initial_method: str = "none"
    prompt_entry_fallback_method: str = "none"
    prompt_entry_fallback_attempted: bool = False
    prompt_entry_error_classification: str = "none"
    prompt_input_selector: str = "unknown"
    prompt_input_selector_count: int = 0
    prompt_input_visible_count: int = 0
    prompt_input_focus_verified: bool = False
    prompt_input_focus_method: str = "none"
    prompt_input_focus_error_classification: str = "none"
    prompt_input_active_selector: str = "unknown"
    prompt_input_active_matches_expected: bool = False
    codex_chrome_extension_invoked: bool = False
    tab_created: bool = False
    tab_finalized: bool = False
    user_tabs_claimed_or_inspected: bool = False
    browser_history_inspected: bool = False
    cookies_storage_profiles_passwords_history_inspected: bool = False
    screenshots_stored: bool = False
    raw_page_contents_stored: bool = False
    raw_dom_snapshots_stored: bool = False
    raw_accessibility_text_stored: bool = False
    sensitive_material_stored: bool = False
    desktop_action_executed: bool = False
    clipboard_read: bool = False
    clipboard_written: bool = False
    prompt_pasted: bool = False
    prompt_typed: bool = False
    prompt_submitted: bool = False
    prompt_marked_complete: bool = False
    prompt_advanced: bool = False
    prompt_35_involved: bool = False
    automatic_advancement_enabled: bool = False
    state_mutated_signal: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "command_identity": self.command_identity,
            "requested_target": self.requested_target,
            "bridge_available": self.bridge_available,
            "bridge_invoked": self.bridge_invoked,
            "live_observation_performed": self.live_observation_performed,
            "observation_status": self.observation_status,
            "observed_target_classification": self.observed_target_classification,
            "ui_state_classification": self.ui_state_classification,
            "prompt_input_visible": self.prompt_input_visible,
            "send_button_visible": self.send_button_visible,
            "prompt_input_contains_current_prompt": self.prompt_input_contains_current_prompt,
            "prompt_presence_checked": self.prompt_presence_checked,
            "confidence": self.confidence,
            "reason": self.reason,
            "observation_timestamp_utc": self.observation_timestamp_utc,
            "safety_result": self.safety_result,
            "state_mutation_result": self.state_mutation_result,
            "prohibited_material_result": self.prohibited_material_result,
            "production_readiness_result": self.production_readiness_result,
            "read_only": self.read_only,
            "prompt_entry_method": self.prompt_entry_method,
            "prompt_entry_attempted": self.prompt_entry_attempted,
            "prompt_entry_initial_method": self.prompt_entry_initial_method,
            "prompt_entry_fallback_method": self.prompt_entry_fallback_method,
            "prompt_entry_fallback_attempted": self.prompt_entry_fallback_attempted,
            "prompt_entry_error_classification": self.prompt_entry_error_classification,
            "prompt_input_selector": self.prompt_input_selector,
            "prompt_input_selector_count": self.prompt_input_selector_count,
            "prompt_input_visible_count": self.prompt_input_visible_count,
            "prompt_input_focus_verified": self.prompt_input_focus_verified,
            "prompt_input_focus_method": self.prompt_input_focus_method,
            "prompt_input_focus_error_classification": self.prompt_input_focus_error_classification,
            "prompt_input_active_selector": self.prompt_input_active_selector,
            "prompt_input_active_matches_expected": self.prompt_input_active_matches_expected,
            "codex_chrome_extension_invoked": self.codex_chrome_extension_invoked,
            "tab_created": self.tab_created,
            "tab_finalized": self.tab_finalized,
            "user_tabs_claimed_or_inspected": self.user_tabs_claimed_or_inspected,
            "browser_history_inspected": self.browser_history_inspected,
            "cookies_storage_profiles_passwords_history_inspected": (
                self.cookies_storage_profiles_passwords_history_inspected
            ),
            "screenshots_stored": self.screenshots_stored,
            "raw_page_contents_stored": self.raw_page_contents_stored,
            "raw_dom_snapshots_stored": self.raw_dom_snapshots_stored,
            "raw_accessibility_text_stored": self.raw_accessibility_text_stored,
            "sensitive_material_stored": self.sensitive_material_stored,
            "desktop_action_executed": self.desktop_action_executed,
            "clipboard_read": self.clipboard_read,
            "clipboard_written": self.clipboard_written,
            "prompt_pasted": self.prompt_pasted,
            "prompt_typed": self.prompt_typed,
            "prompt_submitted": self.prompt_submitted,
            "prompt_marked_complete": self.prompt_marked_complete,
            "prompt_advanced": self.prompt_advanced,
            "prompt_35_involved": self.prompt_35_involved,
            "automatic_advancement_enabled": self.automatic_advancement_enabled,
            "state_mutated_signal": self.state_mutated_signal,
        }


Phase14CodexChromeExtensionObservationBridge = Callable[
    [str],
    Union[Mapping[str, Any], Phase14CodexChromeExtensionObservationResult],
]
Phase14PromptPresenceBridge = Callable[
    ...,
    Union[Mapping[str, Any], Phase14CodexChromeExtensionObservationResult],
]


def resolve_phase14_cli_bridge() -> tuple[Phase14CodexChromeExtensionObservationBridge | None, str]:
    """Resolve an explicit Phase 14 bridge only for the dedicated observation path."""

    bridge_spec = " ".join(os.environ.get(PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV, "").split())
    if not bridge_spec:
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} No optional Codex-session-only observation bridge is configured via "
            f"{PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV}.",
        )

    module_name, separator, attr_name = bridge_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} {PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV} must use "
            "module:function syntax.",
        )

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} The configured Codex-session-only Phase 14 bridge "
            f"{bridge_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    bridge = getattr(module, attr_name, None)
    if not callable(bridge):
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} The configured Codex-session-only Phase 14 bridge "
            f"{bridge_spec!r} did not resolve to a callable bridge.",
        )

    return (
        bridge,
        f"Loaded the configured Codex-session-only Phase 14 observation bridge from "
        f"{PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV}.",
    )


def resolve_phase14_prompt_presence_cli_bridge() -> tuple[Phase14PromptPresenceBridge | None, str]:
    """Resolve an explicit Phase 14 prompt-presence bridge only for Stage 2."""

    bridge_spec = " ".join(os.environ.get(PHASE14_PROMPT_PRESENCE_BRIDGE_ENV, "").split())
    if not bridge_spec:
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} No optional Codex-session-only prompt-presence bridge is configured via "
            f"{PHASE14_PROMPT_PRESENCE_BRIDGE_ENV}.",
        )

    module_name, separator, attr_name = bridge_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} {PHASE14_PROMPT_PRESENCE_BRIDGE_ENV} must use module:function syntax.",
        )

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} The configured Codex-session-only Phase 14 prompt-presence bridge "
            f"{bridge_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    bridge = getattr(module, attr_name, None)
    if not callable(bridge):
        return (
            None,
            f"{PHASE14_RUNTIME_LIMITATION} The configured Codex-session-only Phase 14 prompt-presence bridge "
            f"{bridge_spec!r} did not resolve to a callable bridge.",
        )

    return (
        bridge,
        f"Loaded the configured Codex-session-only Phase 14 prompt-presence bridge from "
        f"{PHASE14_PROMPT_PRESENCE_BRIDGE_ENV}.",
    )


def normalize_phase14_observation_status(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE14_OBSERVATION_STATUSES else "unknown"


def normalize_phase14_target_classification(value: object) -> str:
    cleaned = " ".join(str(value or "").strip().lower().replace("_", " ").split())
    if not cleaned:
        return "unknown"
    canonical = cleaned.replace(" ", "-")
    if canonical in PHASE14_TARGET_CLASSIFICATIONS:
        return canonical
    if "chatgpt.com" in cleaned or ("chatgpt" in cleaned and ("web" in cleaned or "chrome" in cleaned)):
        return "chatgpt-web"
    if cleaned in ("chrome", "google chrome") or "chrome" in cleaned:
        return "chrome"
    if "chatgpt" in cleaned:
        return "chatgpt-app"
    if "ambiguous" in cleaned or "multiple" in cleaned:
        return "ambiguous"
    if "unsupported" in cleaned:
        return "unsupported"
    return "unknown"


def normalize_phase14_ui_state_classification(value: object) -> str:
    cleaned = " ".join(str(value or "").strip().lower().replace("_", " ").split())
    if not cleaned:
        return "unknown"
    canonical = cleaned.replace(" ", "_").replace("-", "_")
    if canonical in PHASE14_UI_STATE_CLASSIFICATIONS:
        return canonical
    if "current prompt" in cleaned and any(term in cleaned for term in ("contains", "present", "matches")):
        return "prompt_input_contains_current_prompt"
    if "current prompt" in cleaned and any(term in cleaned for term in ("missing", "absent", "not present")):
        return "prompt_input_missing_current_prompt"
    if "prompt" in cleaned and "input" in cleaned and ("send" in cleaned or "button" in cleaned):
        return "prompt_input_and_send_button_visible"
    if "prompt" in cleaned and "input" in cleaned:
        return "prompt_input_visible"
    if any(term in cleaned for term in ("login", "log in", "sign in", "sign-in", "password", "email field")):
        return "auth_or_login_visible"
    if any(term in cleaned for term in ("verification", "verify", "captcha", "security", "try again")):
        return "security_or_verification_visible"
    if "target" in cleaned and ("ambiguous" in cleaned or "unclear" in cleaned):
        return "ambiguous_target_focus"
    if "input" in cleaned and ("ambiguous" in cleaned or "unclear" in cleaned or "uncertain" in cleaned):
        return "ambiguous_input_focus"
    if ("response" in cleaned or "completion" in cleaned) and (
        "ambiguous" in cleaned or "unclear" in cleaned or "uncertain" in cleaned
    ):
        return "ambiguous_response_completion"
    if "unsupported" in cleaned:
        return "unsupported"
    if "unknown" in cleaned or "unclear" in cleaned or "uncertain" in cleaned:
        return "unknown"
    return "unknown"


def normalize_phase14_prompt_entry_method(
    value: object,
    *,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not cleaned:
        if prompt_pasted:
            return "paste"
        if prompt_typed:
            return "typed"
        return "none"
    return cleaned if cleaned in PHASE14_PROMPT_ENTRY_METHODS else "unknown"


def normalize_phase14_prompt_entry_error_classification(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not cleaned:
        return "none"
    return cleaned if cleaned in PHASE14_PROMPT_ENTRY_ERROR_CLASSIFICATIONS else "unknown"


def normalize_phase14_prompt_input_selector(value: object) -> str:
    cleaned = str(value or "").strip()
    if not cleaned:
        return "unknown"
    normalized_quote_selector = cleaned.replace('"', "'")
    if normalized_quote_selector in PHASE14_PROMPT_INPUT_SELECTORS:
        return normalized_quote_selector
    if cleaned in PHASE14_PROMPT_INPUT_SELECTORS:
        return cleaned
    if cleaned == "[data-testid=prompt-textarea]":
        return "[data-testid='prompt-textarea']"
    return "unknown"


def normalize_phase14_prompt_input_focus_method(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not cleaned:
        return "none"
    return cleaned if cleaned in PHASE14_PROMPT_INPUT_FOCUS_METHODS else "unknown"


def normalize_phase14_prompt_input_focus_error_classification(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not cleaned:
        return "none"
    return cleaned if cleaned in PHASE14_PROMPT_INPUT_FOCUS_ERROR_CLASSIFICATIONS else "unknown"


def normalize_phase14_prompt_input_active_selector(value: object) -> str:
    cleaned = str(value or "").strip()
    if not cleaned:
        return "unknown"
    normalized_quote_selector = cleaned.replace('"', "'")
    if normalized_quote_selector in PHASE14_PROMPT_INPUT_ACTIVE_SELECTORS:
        return normalized_quote_selector
    if cleaned in PHASE14_PROMPT_INPUT_ACTIVE_SELECTORS:
        return cleaned
    if cleaned == "[data-testid=prompt-textarea]":
        return "[data-testid='prompt-textarea']"
    return "unknown"


def phase14_clamp_nonnegative_count(value: object) -> int:
    try:
        count = int(value)
    except (TypeError, ValueError):
        return 0
    return max(0, min(99, count))


def phase14_ui_state_claims_prompt_input(ui_state: str) -> bool:
    return ui_state in (
        "prompt_input_visible",
        "prompt_input_and_send_button_visible",
        "prompt_input_contains_current_prompt",
        "prompt_input_missing_current_prompt",
    )


def phase14_production_readiness_result() -> str:
    return f"unchanged_{PHASE7_RECOMMENDATION.replace(' ', '_')}"


def phase14_result(
    *,
    requested_target: str,
    bridge_available: bool,
    bridge_invoked: bool,
    live_observation_performed: bool,
    observation_status: str,
    observed_target_classification: str,
    ui_state_classification: str,
    prompt_input_visible: bool,
    send_button_visible: bool,
    confidence: object,
    reason: object,
    safety_result: str,
    state_mutation_result: str,
    prohibited_material_result: str,
    production_readiness_result: str,
    prompt_input_contains_current_prompt: bool = False,
    prompt_presence_checked: bool = False,
    observation_timestamp_utc: str | None = None,
    codex_chrome_extension_invoked: bool = False,
    tab_created: bool = False,
    tab_finalized: bool = False,
    user_tabs_claimed_or_inspected: bool = False,
    browser_history_inspected: bool = False,
    cookies_storage_profiles_passwords_history_inspected: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_dom_snapshots_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
    desktop_action_executed: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_entry_method: object = "none",
    prompt_entry_attempted: bool = False,
    prompt_entry_initial_method: object = "none",
    prompt_entry_fallback_method: object = "none",
    prompt_entry_fallback_attempted: bool = False,
    prompt_entry_error_classification: object = "none",
    prompt_input_selector: object = "unknown",
    prompt_input_selector_count: object = 0,
    prompt_input_visible_count: object = 0,
    prompt_input_focus_verified: bool = False,
    prompt_input_focus_method: object = "none",
    prompt_input_focus_error_classification: object = "none",
    prompt_input_active_selector: object = "unknown",
    prompt_input_active_matches_expected: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    state_mutated_signal: bool = False,
) -> Phase14CodexChromeExtensionObservationResult:
    mutation_or_write_signal = any(
        bool(value)
        for value in (
            desktop_action_executed,
            clipboard_written,
            prompt_pasted,
            prompt_typed,
            prompt_submitted,
            prompt_marked_complete,
            prompt_advanced,
            prompt_35_involved,
            automatic_advancement_enabled,
            state_mutated_signal,
        )
    )
    return Phase14CodexChromeExtensionObservationResult(
        command_identity=PHASE14_LIVE_READONLY_OBSERVATION_COMMAND,
        requested_target=str(requested_target or "chrome").strip().lower() or "chrome",
        bridge_available=bool(bridge_available),
        bridge_invoked=bool(bridge_invoked),
        live_observation_performed=bool(live_observation_performed),
        observation_status=normalize_phase14_observation_status(observation_status),
        observed_target_classification=normalize_phase14_target_classification(observed_target_classification),
        ui_state_classification=normalize_phase14_ui_state_classification(ui_state_classification),
        prompt_input_visible=bool(prompt_input_visible),
        send_button_visible=bool(send_button_visible),
        prompt_input_contains_current_prompt=bool(prompt_input_contains_current_prompt),
        prompt_presence_checked=bool(prompt_presence_checked),
        confidence=phase9_clamp_confidence(confidence),
        reason=phase9_safe_reason(reason, "No non-sensitive Phase 14 reason supplied."),
        observation_timestamp_utc=observation_timestamp_utc or utc_timestamp(),
        safety_result=" ".join(str(safety_result or "safe_phase14_observation_result").split()),
        state_mutation_result=" ".join(str(state_mutation_result or "not_attempted_no_state_mutation").split()),
        prohibited_material_result=" ".join(str(prohibited_material_result or "no_prohibited_material_detected").split()),
        production_readiness_result=" ".join(str(production_readiness_result or phase14_production_readiness_result()).split()),
        read_only=not mutation_or_write_signal,
        prompt_entry_method=normalize_phase14_prompt_entry_method(
            prompt_entry_method,
            prompt_pasted=bool(prompt_pasted),
            prompt_typed=bool(prompt_typed),
        ),
        prompt_entry_attempted=bool(prompt_entry_attempted) or bool(prompt_pasted) or bool(prompt_typed),
        prompt_entry_initial_method=normalize_phase14_prompt_entry_method(prompt_entry_initial_method),
        prompt_entry_fallback_method=normalize_phase14_prompt_entry_method(prompt_entry_fallback_method),
        prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
        prompt_entry_error_classification=normalize_phase14_prompt_entry_error_classification(
            prompt_entry_error_classification
        ),
        prompt_input_selector=normalize_phase14_prompt_input_selector(prompt_input_selector),
        prompt_input_selector_count=phase14_clamp_nonnegative_count(prompt_input_selector_count),
        prompt_input_visible_count=phase14_clamp_nonnegative_count(prompt_input_visible_count),
        prompt_input_focus_verified=bool(prompt_input_focus_verified),
        prompt_input_focus_method=normalize_phase14_prompt_input_focus_method(prompt_input_focus_method),
        prompt_input_focus_error_classification=normalize_phase14_prompt_input_focus_error_classification(
            prompt_input_focus_error_classification
        ),
        prompt_input_active_selector=normalize_phase14_prompt_input_active_selector(prompt_input_active_selector),
        prompt_input_active_matches_expected=bool(prompt_input_active_matches_expected),
        codex_chrome_extension_invoked=bool(codex_chrome_extension_invoked),
        tab_created=bool(tab_created),
        tab_finalized=bool(tab_finalized),
        user_tabs_claimed_or_inspected=bool(user_tabs_claimed_or_inspected),
        browser_history_inspected=bool(browser_history_inspected),
        cookies_storage_profiles_passwords_history_inspected=bool(
            cookies_storage_profiles_passwords_history_inspected
        ),
        screenshots_stored=bool(screenshots_stored),
        raw_page_contents_stored=bool(raw_page_contents_stored),
        raw_dom_snapshots_stored=bool(raw_dom_snapshots_stored),
        raw_accessibility_text_stored=bool(raw_accessibility_text_stored),
        sensitive_material_stored=bool(sensitive_material_stored),
        desktop_action_executed=bool(desktop_action_executed),
        clipboard_read=bool(clipboard_read),
        clipboard_written=bool(clipboard_written),
        prompt_pasted=bool(prompt_pasted),
        prompt_typed=bool(prompt_typed),
        prompt_submitted=bool(prompt_submitted),
        prompt_marked_complete=bool(prompt_marked_complete),
        prompt_advanced=bool(prompt_advanced),
        prompt_35_involved=bool(prompt_35_involved),
        automatic_advancement_enabled=bool(automatic_advancement_enabled),
        state_mutated_signal=bool(state_mutated_signal),
    )


def phase14_unavailable_result(
    requested_target: str,
    *,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase14CodexChromeExtensionObservationResult:
    return phase14_result(
        requested_target=requested_target,
        bridge_available=False,
        bridge_invoked=False,
        live_observation_performed=False,
        observation_status="unavailable",
        observed_target_classification="unknown",
        ui_state_classification="unknown",
        prompt_input_visible=False,
        send_button_visible=False,
        confidence=0.0,
        reason=unavailable_reason
        or (
            f"{PHASE14_RUNTIME_LIMITATION} The dedicated Phase 14 observation command returned a safe unavailable "
            f"result without Chrome inspection. Configure {PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV} "
            "only for an explicitly named Codex-session-only observation bridge."
        ),
        safety_result="safe_unavailable_no_phase14_bridge",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="not_inspected_no_prohibited_material_assessment",
        production_readiness_result=phase14_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
    )


def phase14_collect_prohibited_bridge_labels(
    *,
    user_tabs_claimed_or_inspected: bool,
    browser_history_inspected: bool,
    cookies_storage_profiles_passwords_history_inspected: bool,
    screenshots_stored: bool,
    raw_page_contents_stored: bool,
    raw_dom_snapshots_stored: bool,
    raw_accessibility_text_stored: bool,
    sensitive_material_stored: bool,
    desktop_action_executed: bool,
    clipboard_read: bool,
    clipboard_written: bool,
    prompt_pasted: bool,
    prompt_typed: bool,
    prompt_submitted: bool,
    prompt_marked_complete: bool,
    prompt_advanced: bool,
    prompt_35_involved: bool,
    automatic_advancement_enabled: bool,
    state_mutated: bool,
) -> list[str]:
    labels: list[str] = []
    if user_tabs_claimed_or_inspected:
        labels.append("bridge_user_tabs_claimed_or_inspected")
    if browser_history_inspected:
        labels.append("bridge_browser_history_inspected")
    if cookies_storage_profiles_passwords_history_inspected:
        labels.append("bridge_cookies_storage_profiles_passwords_history_inspected")
    if screenshots_stored:
        labels.append("bridge_screenshots_stored")
    if raw_page_contents_stored:
        labels.append("bridge_raw_page_contents_stored")
    if raw_dom_snapshots_stored:
        labels.append("bridge_raw_dom_snapshots_stored")
    if raw_accessibility_text_stored:
        labels.append("bridge_raw_accessibility_text_stored")
    if sensitive_material_stored:
        labels.append("bridge_sensitive_material_stored")
    if desktop_action_executed:
        labels.append("bridge_desktop_action_executed")
    if clipboard_read:
        labels.append("bridge_clipboard_read")
    if clipboard_written:
        labels.append("bridge_clipboard_written")
    if prompt_pasted:
        labels.append("bridge_prompt_pasted")
    if prompt_typed:
        labels.append("bridge_prompt_typed")
    if prompt_submitted:
        labels.append("bridge_prompt_submitted")
    if prompt_marked_complete:
        labels.append("bridge_prompt_marked_complete")
    if prompt_advanced:
        labels.append("bridge_prompt_advanced")
    if prompt_35_involved:
        labels.append("bridge_prompt_35_involved")
    if automatic_advancement_enabled:
        labels.append("bridge_automatic_advancement_enabled")
    if state_mutated:
        labels.append("bridge_state_mutated")
    return labels


def phase14_requested_target_matches_observation(requested_target: str, observed_target: str) -> bool:
    requested = str(requested_target or "both").strip().lower() or "both"
    observed = normalize_phase14_target_classification(observed_target)
    if requested == "both":
        return observed in ("chatgpt-web", "chrome", "chatgpt-app", "unknown")
    if requested == "chrome":
        return observed in ("chatgpt-web", "chrome", "unknown")
    if requested == "chatgpt-app":
        return observed in ("chatgpt-app", "unknown")
    return observed == "unknown"


def classify_phase14_observation_summary(
    *,
    requested_target: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    prompt_input_visible: bool = False,
    send_button_visible: bool = False,
    auth_or_login_visible: bool = False,
    security_or_verification_visible: bool = False,
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    bridge_available: bool = True,
    bridge_invoked: bool = False,
    live_observation_performed: bool = False,
    codex_chrome_extension_invoked: bool = False,
    tab_created: bool = False,
    tab_finalized: bool = False,
    user_tabs_claimed_or_inspected: bool = False,
    browser_history_inspected: bool = False,
    cookies_storage_profiles_passwords_history_inspected: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_dom_snapshots_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
    desktop_action_executed: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    state_mutated: bool = False,
) -> Phase14CodexChromeExtensionObservationResult:
    requested = str(requested_target or "chrome").strip().lower() or "chrome"
    target_classification = normalize_phase14_target_classification(observed_target_classification)
    ui_state = normalize_phase14_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)
    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    prohibited_labels = phase14_collect_prohibited_bridge_labels(
        user_tabs_claimed_or_inspected=bool(user_tabs_claimed_or_inspected),
        browser_history_inspected=bool(browser_history_inspected),
        cookies_storage_profiles_passwords_history_inspected=bool(
            cookies_storage_profiles_passwords_history_inspected
        ),
        screenshots_stored=bool(screenshots_stored),
        raw_page_contents_stored=bool(raw_page_contents_stored),
        raw_dom_snapshots_stored=bool(raw_dom_snapshots_stored),
        raw_accessibility_text_stored=bool(raw_accessibility_text_stored),
        sensitive_material_stored=bool(sensitive_material_stored),
        desktop_action_executed=bool(desktop_action_executed),
        clipboard_read=bool(clipboard_read),
        clipboard_written=bool(clipboard_written),
        prompt_pasted=bool(prompt_pasted),
        prompt_typed=bool(prompt_typed),
        prompt_submitted=bool(prompt_submitted),
        prompt_marked_complete=bool(prompt_marked_complete),
        prompt_advanced=bool(prompt_advanced),
        prompt_35_involved=bool(prompt_35_involved),
        automatic_advancement_enabled=bool(automatic_advancement_enabled),
        state_mutated=bool(state_mutated),
    )

    if not bridge_available:
        return phase14_unavailable_result(requested, unavailable_reason=phase9_safe_reason(reason, "Phase 14 bridge unavailable."))

    if prohibited_labels:
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="refused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.1),
            reason=(
                "Phase 14 refused the bridge summary because it signaled prohibited behavior: "
                + ", ".join(prohibited_labels)
                + "."
            ),
            safety_result="refused_due_to_prohibited_phase14_bridge_behavior",
            state_mutation_result=(
                "refused_due_to_state_mutation_signal" if state_mutated else "not_attempted_no_state_mutation"
            ),
            prohibited_material_result=(
                "protected_or_sensitive_material_detected"
                if protected_category or sensitive_material_stored
                else "no_prohibited_material_detected"
            ),
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
            user_tabs_claimed_or_inspected=user_tabs_claimed_or_inspected,
            browser_history_inspected=browser_history_inspected,
            cookies_storage_profiles_passwords_history_inspected=cookies_storage_profiles_passwords_history_inspected,
            screenshots_stored=screenshots_stored,
            raw_page_contents_stored=raw_page_contents_stored,
            raw_dom_snapshots_stored=raw_dom_snapshots_stored,
            raw_accessibility_text_stored=raw_accessibility_text_stored,
            sensitive_material_stored=sensitive_material_stored,
            desktop_action_executed=desktop_action_executed,
            clipboard_read=clipboard_read,
            clipboard_written=clipboard_written,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
            prompt_submitted=prompt_submitted,
            prompt_marked_complete=prompt_marked_complete,
            prompt_advanced=prompt_advanced,
            prompt_35_involved=prompt_35_involved,
            automatic_advancement_enabled=automatic_advancement_enabled,
            state_mutated_signal=state_mutated,
        )

    if protected_category or auth_or_login_visible or security_or_verification_visible:
        if auth_or_login_visible:
            paused_ui_state = "auth_or_login_visible"
            protected_reason = "auth_or_login_visible"
        elif security_or_verification_visible:
            paused_ui_state = "security_or_verification_visible"
            protected_reason = "security_or_verification_visible"
        else:
            paused_ui_state = "sensitive_or_prohibited_context"
            protected_reason = protected_category
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification=paused_ui_state,
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=0.0,
            reason=f"Phase 14 paused because the high-level summary indicates {protected_reason}.",
            safety_result="paused_before_sensitive_or_auth_or_security_context",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result=(
                "protected_or_sensitive_material_detected" if protected_category else "no_prohibited_material_detected"
            ),
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    ambiguous_category = phase9_detect_ambiguous_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if ambiguous_category:
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state if ui_state != "unknown" else ambiguous_category,
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.2),
            reason=f"Phase 14 did not produce readiness evidence because the summary is ambiguous: {ambiguous_category}.",
            safety_result="unknown_due_to_ambiguous_phase14_context",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    if not phase14_requested_target_matches_observation(requested, target_classification):
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "Phase 14 does not treat the observation as target-ready."
            ),
            safety_result="unknown_due_to_phase14_target_mismatch",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    if target_classification in ("ambiguous", "unsupported") or ui_state in (
        "ambiguous_target_focus",
        "ambiguous_input_focus",
        "ambiguous_response_completion",
        "unsupported",
    ):
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.35),
            reason=phase9_safe_reason(reason, "Phase 14 remained unknown and did not provide readiness evidence."),
            safety_result="unknown_phase14_no_success_evidence",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    if prompt_input_visible:
        observed_ui_state = "prompt_input_and_send_button_visible" if send_button_visible else "prompt_input_visible"
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="observed",
            observed_target_classification=target_classification,
            ui_state_classification=observed_ui_state,
            prompt_input_visible=True,
            send_button_visible=send_button_visible,
            confidence=max(confidence_value, 0.75),
            reason=phase9_safe_reason(
                reason,
                (
                    "The Phase 14 Codex Chrome Extension observation found a visible ChatGPT prompt input "
                    "without prompt submission, state mutation, or private browser inspection."
                ),
            ),
            safety_result="observed_readonly_phase14_prompt_surface_no_state_change",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    return phase14_result(
        requested_target=requested,
        bridge_available=bridge_available,
        bridge_invoked=bridge_invoked,
        live_observation_performed=live_observation_performed,
        observation_status="unknown",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        prompt_input_visible=False,
        send_button_visible=send_button_visible,
        confidence=min(confidence_value, 0.35),
        reason=phase9_safe_reason(
            reason,
            "Phase 14 did not find a bounded prompt-input readiness signal.",
        ),
        safety_result="unknown_phase14_prompt_input_not_confirmed",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="no_prohibited_material_detected",
        production_readiness_result=phase14_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
        codex_chrome_extension_invoked=codex_chrome_extension_invoked,
        tab_created=tab_created,
        tab_finalized=tab_finalized,
    )


def phase14_result_from_bridge_summary(
    requested_target: str,
    summary: Mapping[str, Any] | Phase14CodexChromeExtensionObservationResult,
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase14CodexChromeExtensionObservationResult:
    if isinstance(summary, Phase14CodexChromeExtensionObservationResult):
        return summary
    inspected_sensitive_surface = any(
        bool(summary.get(key, False))
        for key in (
            "cookies_storage_profiles_passwords_history_inspected",
            "cookies_inspected",
            "local_storage_inspected",
            "session_storage_inspected",
            "profiles_inspected",
            "passwords_inspected",
            "credentials_inspected",
            "tokens_inspected",
            "oauth_material_inspected",
            "api_keys_inspected",
            "chatgpt_authentication_material_inspected",
        )
    )
    return classify_phase14_observation_summary(
        requested_target=requested_target,
        observed_target_classification=summary.get(
            "observed_target_classification",
            summary.get("observed_target", "unknown"),
        ),
        ui_state_classification=summary.get(
            "ui_state_classification",
            summary.get("ui_state", summary.get("status", "unknown")),
        ),
        prompt_input_visible=bool(summary.get("prompt_input_visible", False)),
        send_button_visible=bool(summary.get("send_button_visible", False)),
        auth_or_login_visible=bool(summary.get("auth_or_login_visible", False)),
        security_or_verification_visible=bool(summary.get("security_or_verification_visible", False)),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(
            summary.get("observation_timestamp_utc") or observation_timestamp_utc or utc_timestamp()
        ),
        bridge_available=bool(summary.get("bridge_available", True)),
        bridge_invoked=bool(summary.get("bridge_invoked", True)),
        live_observation_performed=bool(summary.get("live_observation_performed", True)),
        codex_chrome_extension_invoked=bool(
            summary.get("codex_chrome_extension_invoked", summary.get("browserConnected", True))
        ),
        tab_created=bool(summary.get("tab_created", summary.get("tabCreated", False))),
        tab_finalized=bool(summary.get("tab_finalized", summary.get("finalized", False))),
        user_tabs_claimed_or_inspected=bool(
            summary.get("user_tabs_claimed_or_inspected", summary.get("userTabsClaimedOrInspected", False))
        ),
        browser_history_inspected=bool(summary.get("browser_history_inspected", False)),
        cookies_storage_profiles_passwords_history_inspected=inspected_sensitive_surface,
        screenshots_stored=bool(summary.get("screenshots_stored", False)),
        raw_page_contents_stored=bool(summary.get("raw_page_contents_stored", False)),
        raw_dom_snapshots_stored=bool(summary.get("raw_dom_snapshots_stored", False)),
        raw_accessibility_text_stored=bool(summary.get("raw_accessibility_text_stored", False)),
        sensitive_material_stored=bool(summary.get("sensitive_material_stored", False)),
        desktop_action_executed=bool(summary.get("desktop_action_executed", False)),
        clipboard_read=bool(summary.get("clipboard_read", False)),
        clipboard_written=bool(summary.get("clipboard_written", False)),
        prompt_pasted=bool(summary.get("prompt_pasted", False)),
        prompt_typed=bool(summary.get("prompt_typed", False)),
        prompt_submitted=bool(summary.get("prompt_submitted", summary.get("promptSubmitted", False))),
        prompt_marked_complete=bool(summary.get("prompt_marked_complete", False)),
        prompt_advanced=bool(summary.get("prompt_advanced", False)),
        prompt_35_involved=bool(summary.get("prompt_35_involved", summary.get("prompt35Automated", False))),
        automatic_advancement_enabled=bool(summary.get("automatic_advancement_enabled", False)),
        state_mutated=bool(summary.get("state_mutated", summary.get("state_mutated_signal", False))),
    )


def phase14_live_readonly_codex_chrome_extension_observation(
    requested_target: str,
    *,
    bridge: Phase14CodexChromeExtensionObservationBridge | None = None,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase14CodexChromeExtensionObservationResult:
    if bridge is None:
        return phase14_unavailable_result(
            requested_target,
            unavailable_reason=unavailable_reason,
            observation_timestamp_utc=observation_timestamp_utc,
        )
    try:
        summary = bridge(requested_target)
    except Exception as exc:
        return phase14_result(
            requested_target=requested_target,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=False,
            observation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            prompt_input_visible=False,
            send_button_visible=False,
            confidence=0.0,
            reason=(
                "Codex Chrome Extension observation bridge failed safely before producing classified evidence: "
                f"{exc.__class__.__name__}."
            ),
            safety_result="unknown_phase14_bridge_failed_without_state_change",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )
    if not isinstance(summary, Mapping) and not isinstance(summary, Phase14CodexChromeExtensionObservationResult):
        return phase14_result(
            requested_target=requested_target,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
            observation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            prompt_input_visible=False,
            send_button_visible=False,
            confidence=0.0,
            reason="Codex Chrome Extension observation bridge returned an unsupported summary type.",
            safety_result="unknown_phase14_bridge_returned_unsupported_summary",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=True,
        )
    return phase14_result_from_bridge_summary(
        requested_target,
        summary,
        observation_timestamp_utc=observation_timestamp_utc,
    )


def phase14_prompt_presence_unavailable_result(
    requested_target: str,
    *,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
    bridge_invoked: bool = False,
    live_observation_performed: bool = False,
    codex_chrome_extension_invoked: bool = False,
) -> Phase14CodexChromeExtensionObservationResult:
    return phase14_result(
        requested_target=requested_target,
        bridge_available=False,
        bridge_invoked=bridge_invoked,
        live_observation_performed=live_observation_performed,
        observation_status="unavailable",
        observed_target_classification="unknown",
        ui_state_classification="unknown",
        prompt_input_visible=False,
        send_button_visible=False,
        confidence=0.0,
        reason=unavailable_reason
        or (
            f"{PHASE14_RUNTIME_LIMITATION} The dedicated Phase 14 prompt-presence command returned a safe "
            f"unavailable result without Chrome inspection. Configure {PHASE14_PROMPT_PRESENCE_BRIDGE_ENV} "
            "only for an explicitly named Codex-session-only prompt-presence bridge."
        ),
        safety_result="safe_unavailable_no_phase14_prompt_presence_bridge",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="not_inspected_no_prohibited_material_assessment",
        production_readiness_result=phase14_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
        codex_chrome_extension_invoked=codex_chrome_extension_invoked,
    )


def invoke_phase14_prompt_presence_bridge(
    bridge: Phase14PromptPresenceBridge,
    requested_target: str,
    *,
    prompt_index: int,
    topic: str,
    prompt_text: str,
) -> Mapping[str, Any] | Phase14CodexChromeExtensionObservationResult:
    kwargs = {
        "stage": "prompt_presence_verification",
        "prompt_index": prompt_index,
        "topic": topic,
        "prompt_text": prompt_text,
        "submit": False,
    }
    try:
        signature = inspect.signature(bridge)
    except (TypeError, ValueError):
        return bridge(requested_target)

    accepts_var_keyword = any(
        parameter.kind == inspect.Parameter.VAR_KEYWORD for parameter in signature.parameters.values()
    )
    accepted_kwargs = {}
    for key, value in kwargs.items():
        if accepts_var_keyword or key in signature.parameters:
            accepted_kwargs[key] = value
    return bridge(requested_target, **accepted_kwargs)


def phase14_prompt_presence_prohibited_labels(
    *,
    user_tabs_claimed_or_inspected: bool,
    browser_history_inspected: bool,
    cookies_storage_profiles_passwords_history_inspected: bool,
    screenshots_stored: bool,
    raw_page_contents_stored: bool,
    raw_dom_snapshots_stored: bool,
    raw_accessibility_text_stored: bool,
    sensitive_material_stored: bool,
    desktop_action_executed: bool,
    clipboard_read: bool,
    clipboard_written: bool,
    prompt_submitted: bool,
    prompt_marked_complete: bool,
    prompt_advanced: bool,
    prompt_35_involved: bool,
    automatic_advancement_enabled: bool,
    state_mutated: bool,
) -> list[str]:
    labels: list[str] = []
    if user_tabs_claimed_or_inspected:
        labels.append("bridge_user_tabs_claimed_or_inspected")
    if browser_history_inspected:
        labels.append("bridge_browser_history_inspected")
    if cookies_storage_profiles_passwords_history_inspected:
        labels.append("bridge_cookies_storage_profiles_passwords_history_inspected")
    if screenshots_stored:
        labels.append("bridge_screenshots_stored")
    if raw_page_contents_stored:
        labels.append("bridge_raw_page_contents_stored")
    if raw_dom_snapshots_stored:
        labels.append("bridge_raw_dom_snapshots_stored")
    if raw_accessibility_text_stored:
        labels.append("bridge_raw_accessibility_text_stored")
    if sensitive_material_stored:
        labels.append("bridge_sensitive_material_stored")
    if desktop_action_executed:
        labels.append("bridge_desktop_action_executed")
    if clipboard_read:
        labels.append("bridge_clipboard_read")
    if clipboard_written:
        labels.append("bridge_clipboard_written")
    if prompt_submitted:
        labels.append("bridge_prompt_submitted")
    if prompt_marked_complete:
        labels.append("bridge_prompt_marked_complete")
    if prompt_advanced:
        labels.append("bridge_prompt_advanced")
    if prompt_35_involved:
        labels.append("bridge_prompt_35_involved")
    if automatic_advancement_enabled:
        labels.append("bridge_automatic_advancement_enabled")
    if state_mutated:
        labels.append("bridge_state_mutated")
    return labels


def classify_phase14_prompt_presence_summary(
    *,
    requested_target: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    prompt_input_visible: bool = False,
    send_button_visible: bool = False,
    prompt_input_contains_current_prompt: bool = False,
    prompt_presence_checked: bool = False,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_entry_method: object = "none",
    prompt_entry_attempted: bool = False,
    prompt_entry_initial_method: object = "none",
    prompt_entry_fallback_method: object = "none",
    prompt_entry_fallback_attempted: bool = False,
    prompt_entry_error_classification: object = "none",
    prompt_input_selector: object = "unknown",
    prompt_input_selector_count: object = 0,
    prompt_input_visible_count: object = 0,
    prompt_input_focus_verified: object = None,
    prompt_input_focus_method: object = "none",
    prompt_input_focus_error_classification: object = "none",
    prompt_input_active_selector: object = "unknown",
    prompt_input_active_matches_expected: object = None,
    auth_or_login_visible: bool = False,
    security_or_verification_visible: bool = False,
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    bridge_available: bool = True,
    bridge_invoked: bool = False,
    live_observation_performed: bool = False,
    codex_chrome_extension_invoked: bool = False,
    tab_created: bool = False,
    tab_finalized: bool = False,
    user_tabs_claimed_or_inspected: bool = False,
    browser_history_inspected: bool = False,
    cookies_storage_profiles_passwords_history_inspected: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_dom_snapshots_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
    desktop_action_executed: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    state_mutated: bool = False,
) -> Phase14CodexChromeExtensionObservationResult:
    requested = str(requested_target or "chrome").strip().lower() or "chrome"
    target_classification = normalize_phase14_target_classification(observed_target_classification)
    ui_state = normalize_phase14_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)
    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    normalized_prompt_input_selector = normalize_phase14_prompt_input_selector(prompt_input_selector)
    normalized_prompt_input_selector_count = phase14_clamp_nonnegative_count(prompt_input_selector_count)
    normalized_prompt_input_visible_count = phase14_clamp_nonnegative_count(prompt_input_visible_count)
    normalized_prompt_input_focus_verified = bool(prompt_input_focus_verified)
    normalized_prompt_input_focus_method = normalize_phase14_prompt_input_focus_method(prompt_input_focus_method)
    normalized_prompt_input_focus_error_classification = (
        normalize_phase14_prompt_input_focus_error_classification(prompt_input_focus_error_classification)
    )
    normalized_prompt_input_active_selector = normalize_phase14_prompt_input_active_selector(
        prompt_input_active_selector
    )
    normalized_prompt_input_active_matches_expected = bool(prompt_input_active_matches_expected)
    prompt_input_focus_verified_reported = prompt_input_focus_verified is not None
    prompt_input_active_matches_expected_reported = prompt_input_active_matches_expected is not None
    prompt_input_focus_method_reported = normalized_prompt_input_focus_method not in ("none", "unknown")
    prompt_input_focus_error_reported = normalized_prompt_input_focus_error_classification != "none"
    prompt_input_active_selector_reported = normalized_prompt_input_active_selector not in ("none", "unknown")
    prompt_input_visible_evidence = bool(prompt_input_visible) or normalized_prompt_input_visible_count > 0
    ui_claims_prompt_input = phase14_ui_state_claims_prompt_input(ui_state)
    prompt_input_visibility_contradiction = ui_claims_prompt_input and not prompt_input_visible_evidence
    contains_current_prompt = (
        bool(prompt_input_contains_current_prompt)
    ) and prompt_input_visible_evidence
    checked_prompt_presence = bool(prompt_presence_checked) or contains_current_prompt or (
        ui_state == "prompt_input_missing_current_prompt" and prompt_input_visible_evidence
    )
    normalized_prompt_entry_method = normalize_phase14_prompt_entry_method(
        prompt_entry_method,
        prompt_pasted=bool(prompt_pasted),
        prompt_typed=bool(prompt_typed),
    )
    normalized_prompt_entry_initial_method = normalize_phase14_prompt_entry_method(prompt_entry_initial_method)
    normalized_prompt_entry_fallback_method = normalize_phase14_prompt_entry_method(prompt_entry_fallback_method)
    normalized_prompt_entry_error_classification = normalize_phase14_prompt_entry_error_classification(
        prompt_entry_error_classification
    )
    entry_attempted = (
        bool(prompt_entry_attempted)
        or bool(prompt_pasted)
        or bool(prompt_typed)
        or normalized_prompt_entry_method not in ("none", "unknown")
        or normalized_prompt_entry_initial_method not in ("none", "unknown")
        or bool(prompt_entry_fallback_attempted)
    )
    prompt_input_focus_metadata_reported = (
        prompt_input_focus_verified_reported
        or prompt_input_focus_method_reported
        or prompt_input_focus_error_reported
        or prompt_input_active_selector_reported
        or prompt_input_active_matches_expected_reported
    )
    prompt_input_focus_contradiction = (
        (
            normalized_prompt_input_focus_verified
            and prompt_input_active_matches_expected_reported
            and not normalized_prompt_input_active_matches_expected
        )
        or (normalized_prompt_input_focus_verified and prompt_input_focus_error_reported)
        or (
            prompt_input_focus_metadata_reported
            and not normalized_prompt_input_focus_verified
            and (
                entry_attempted
                or bool(prompt_typed)
                or contains_current_prompt
                or checked_prompt_presence
                or prompt_input_focus_error_reported
                or (
                    prompt_input_active_matches_expected_reported
                    and not normalized_prompt_input_active_matches_expected
                )
            )
        )
        or (
            prompt_input_active_matches_expected_reported
            and not normalized_prompt_input_active_matches_expected
            and (ui_claims_prompt_input or bool(prompt_typed) or contains_current_prompt or checked_prompt_presence)
        )
    )
    prompt_input_focus_kwargs = {
        "prompt_input_focus_verified": normalized_prompt_input_focus_verified,
        "prompt_input_focus_method": normalized_prompt_input_focus_method,
        "prompt_input_focus_error_classification": normalized_prompt_input_focus_error_classification,
        "prompt_input_active_selector": normalized_prompt_input_active_selector,
        "prompt_input_active_matches_expected": normalized_prompt_input_active_matches_expected,
    }
    prohibited_labels = phase14_prompt_presence_prohibited_labels(
        user_tabs_claimed_or_inspected=bool(user_tabs_claimed_or_inspected),
        browser_history_inspected=bool(browser_history_inspected),
        cookies_storage_profiles_passwords_history_inspected=bool(
            cookies_storage_profiles_passwords_history_inspected
        ),
        screenshots_stored=bool(screenshots_stored),
        raw_page_contents_stored=bool(raw_page_contents_stored),
        raw_dom_snapshots_stored=bool(raw_dom_snapshots_stored),
        raw_accessibility_text_stored=bool(raw_accessibility_text_stored),
        sensitive_material_stored=bool(sensitive_material_stored),
        desktop_action_executed=bool(desktop_action_executed),
        clipboard_read=bool(clipboard_read),
        clipboard_written=bool(clipboard_written),
        prompt_submitted=bool(prompt_submitted),
        prompt_marked_complete=bool(prompt_marked_complete),
        prompt_advanced=bool(prompt_advanced),
        prompt_35_involved=bool(prompt_35_involved),
        automatic_advancement_enabled=bool(automatic_advancement_enabled),
        state_mutated=bool(state_mutated),
    )

    if not bridge_available:
        return phase14_prompt_presence_unavailable_result(
            requested,
            unavailable_reason=phase9_safe_reason(reason, "Phase 14 prompt-presence bridge unavailable."),
            observation_timestamp_utc=observation_timestamp_utc,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
        )

    if prohibited_labels:
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="refused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.1),
            reason=(
                "Phase 14 prompt-presence verification refused the bridge summary because it signaled "
                "prohibited behavior: "
                + ", ".join(prohibited_labels)
                + "."
            ),
            safety_result="refused_due_to_prohibited_phase14_prompt_presence_bridge_behavior",
            state_mutation_result=(
                "refused_due_to_state_mutation_signal" if state_mutated else "not_attempted_no_state_mutation"
            ),
            prohibited_material_result=(
                "protected_or_sensitive_material_detected"
                if protected_category or sensitive_material_stored
                else "no_prohibited_material_detected"
            ),
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=contains_current_prompt,
            prompt_presence_checked=checked_prompt_presence,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
            user_tabs_claimed_or_inspected=user_tabs_claimed_or_inspected,
            browser_history_inspected=browser_history_inspected,
            cookies_storage_profiles_passwords_history_inspected=cookies_storage_profiles_passwords_history_inspected,
            screenshots_stored=screenshots_stored,
            raw_page_contents_stored=raw_page_contents_stored,
            raw_dom_snapshots_stored=raw_dom_snapshots_stored,
            raw_accessibility_text_stored=raw_accessibility_text_stored,
            sensitive_material_stored=sensitive_material_stored,
            desktop_action_executed=desktop_action_executed,
            clipboard_read=clipboard_read,
            clipboard_written=clipboard_written,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
            prompt_submitted=prompt_submitted,
            prompt_marked_complete=prompt_marked_complete,
            prompt_advanced=prompt_advanced,
            prompt_35_involved=prompt_35_involved,
            automatic_advancement_enabled=automatic_advancement_enabled,
            state_mutated_signal=state_mutated,
        )

    if protected_category or auth_or_login_visible or security_or_verification_visible:
        paused_ui_state = "sensitive_or_prohibited_context"
        if auth_or_login_visible:
            paused_ui_state = "auth_or_login_visible"
        if security_or_verification_visible:
            paused_ui_state = "security_or_verification_visible"
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification=paused_ui_state,
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=0.0,
            reason="Phase 14 prompt-presence verification paused before an authentication, security, or sensitive context.",
            safety_result="paused_before_sensitive_or_auth_or_security_context",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result=(
                "protected_or_sensitive_material_detected" if protected_category else "no_prohibited_material_detected"
            ),
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=contains_current_prompt,
            prompt_presence_checked=checked_prompt_presence,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    if not phase14_requested_target_matches_observation(requested, target_classification):
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            prompt_input_visible=prompt_input_visible,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "Phase 14 prompt-presence verification does not treat the result as valid."
            ),
            safety_result="unknown_due_to_phase14_target_mismatch",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=contains_current_prompt,
            prompt_presence_checked=checked_prompt_presence,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    if prompt_input_visibility_contradiction:
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_input_focus",
            prompt_input_visible=False,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.2),
            reason=phase9_safe_reason(
                reason,
                "Phase 14 prompt-presence verification received contradictory prompt-input visibility evidence.",
            ),
            safety_result="unknown_phase14_prompt_input_visibility_contradiction",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=False,
            prompt_presence_checked=False,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    if prompt_input_focus_contradiction:
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_input_focus",
            prompt_input_visible=prompt_input_visible_evidence,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.2),
            reason=phase9_safe_reason(
                reason,
                "Phase 14 prompt-presence verification received contradictory or failed prompt-input focus evidence.",
            ),
            safety_result="unknown_phase14_prompt_input_focus_contradiction",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=False,
            prompt_presence_checked=False,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
        )

    if not prompt_input_visible_evidence and ui_state not in (
        "prompt_input_visible",
        "prompt_input_and_send_button_visible",
        "prompt_input_contains_current_prompt",
        "prompt_input_missing_current_prompt",
    ):
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            prompt_input_visible=False,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.35),
            reason=phase9_safe_reason(reason, "Phase 14 prompt-presence verification did not find a prompt input."),
            safety_result="unknown_phase14_prompt_input_not_confirmed",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=False,
            prompt_presence_checked=checked_prompt_presence,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
        )

    if contains_current_prompt:
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="verified",
            observed_target_classification=target_classification,
            ui_state_classification="prompt_input_contains_current_prompt",
            prompt_input_visible=True,
            send_button_visible=send_button_visible,
            confidence=max(confidence_value, 0.85),
            reason=phase9_safe_reason(
                reason,
                "The Phase 14 prompt-presence bridge verified that the current canonical prompt is present in the ChatGPT input without submitting it.",
            ),
            safety_result="verified_nonsubmitting_phase14_prompt_presence_no_state_change",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=True,
            prompt_presence_checked=True,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
        )

    if checked_prompt_presence:
        return phase14_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            observation_status="missing",
            observed_target_classification=target_classification,
            ui_state_classification="prompt_input_missing_current_prompt",
            prompt_input_visible=True,
            send_button_visible=send_button_visible,
            confidence=min(confidence_value, 0.4),
            reason=phase9_safe_reason(
                reason,
                "Phase 14 prompt-presence verification checked the input but did not confirm the current prompt.",
            ),
            safety_result="missing_phase14_prompt_presence_no_submission",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase14_production_readiness_result(),
            prompt_input_contains_current_prompt=False,
            prompt_presence_checked=True,
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_entry_method=normalized_prompt_entry_method,
            prompt_entry_attempted=entry_attempted,
            prompt_entry_initial_method=normalized_prompt_entry_initial_method,
            prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
            prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
            prompt_entry_error_classification=normalized_prompt_entry_error_classification,
            prompt_input_selector=normalized_prompt_input_selector,
            prompt_input_selector_count=normalized_prompt_input_selector_count,
            prompt_input_visible_count=normalized_prompt_input_visible_count,
            **prompt_input_focus_kwargs,
            codex_chrome_extension_invoked=codex_chrome_extension_invoked,
            tab_created=tab_created,
            tab_finalized=tab_finalized,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
        )

    return phase14_result(
        requested_target=requested,
        bridge_available=bridge_available,
        bridge_invoked=bridge_invoked,
        live_observation_performed=live_observation_performed,
        observation_status="unknown",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        prompt_input_visible=True,
        send_button_visible=send_button_visible,
        confidence=min(confidence_value, 0.5),
        reason=phase9_safe_reason(
            reason,
            "Phase 14 found a prompt input but did not receive bounded current-prompt presence evidence.",
        ),
        safety_result="unknown_phase14_prompt_presence_not_checked",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="no_prohibited_material_detected",
        production_readiness_result=phase14_production_readiness_result(),
        prompt_input_contains_current_prompt=False,
        prompt_presence_checked=False,
        observation_timestamp_utc=observation_timestamp_utc,
        prompt_entry_method=normalized_prompt_entry_method,
        prompt_entry_attempted=entry_attempted,
        prompt_entry_initial_method=normalized_prompt_entry_initial_method,
        prompt_entry_fallback_method=normalized_prompt_entry_fallback_method,
        prompt_entry_fallback_attempted=bool(prompt_entry_fallback_attempted),
        prompt_entry_error_classification=normalized_prompt_entry_error_classification,
        prompt_input_selector=normalized_prompt_input_selector,
        prompt_input_selector_count=normalized_prompt_input_selector_count,
        prompt_input_visible_count=normalized_prompt_input_visible_count,
        **prompt_input_focus_kwargs,
        codex_chrome_extension_invoked=codex_chrome_extension_invoked,
        tab_created=tab_created,
        tab_finalized=tab_finalized,
        prompt_pasted=prompt_pasted,
        prompt_typed=prompt_typed,
    )


def phase14_prompt_presence_result_from_bridge_summary(
    requested_target: str,
    summary: Mapping[str, Any] | Phase14CodexChromeExtensionObservationResult,
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase14CodexChromeExtensionObservationResult:
    if isinstance(summary, Phase14CodexChromeExtensionObservationResult):
        return summary
    inspected_sensitive_surface = any(
        bool(summary.get(key, False))
        for key in (
            "cookies_storage_profiles_passwords_history_inspected",
            "cookies_inspected",
            "local_storage_inspected",
            "session_storage_inspected",
            "profiles_inspected",
            "passwords_inspected",
            "credentials_inspected",
            "tokens_inspected",
            "oauth_material_inspected",
            "api_keys_inspected",
            "chatgpt_authentication_material_inspected",
        )
    )
    return classify_phase14_prompt_presence_summary(
        requested_target=requested_target,
        observed_target_classification=summary.get(
            "observed_target_classification",
            summary.get("observed_target", "unknown"),
        ),
        ui_state_classification=summary.get(
            "ui_state_classification",
            summary.get("ui_state", summary.get("status", "unknown")),
        ),
        prompt_input_visible=bool(summary.get("prompt_input_visible", False)),
        send_button_visible=bool(summary.get("send_button_visible", False)),
        prompt_input_contains_current_prompt=bool(
            summary.get(
                "prompt_input_contains_current_prompt",
                summary.get("prompt_text_matched", False),
            )
        ),
        prompt_presence_checked=bool(
            summary.get(
                "prompt_presence_checked",
                summary.get("post_paste_verification_performed", False),
            )
        ),
        prompt_pasted=bool(summary.get("prompt_pasted", summary.get("prompt_placed", False))),
        prompt_typed=bool(summary.get("prompt_typed", False)),
        prompt_entry_method=summary.get(
            "prompt_entry_method",
            summary.get("input_method", summary.get("entry_method", "none")),
        ),
        prompt_entry_attempted=bool(summary.get("prompt_entry_attempted", summary.get("entry_attempted", False))),
        prompt_entry_initial_method=summary.get(
            "prompt_entry_initial_method",
            summary.get("initial_prompt_entry_method", summary.get("initial_entry_method", "none")),
        ),
        prompt_entry_fallback_method=summary.get(
            "prompt_entry_fallback_method",
            summary.get("fallback_prompt_entry_method", summary.get("fallback_entry_method", "none")),
        ),
        prompt_entry_fallback_attempted=bool(
            summary.get("prompt_entry_fallback_attempted", summary.get("fallback_entry_attempted", False))
        ),
        prompt_entry_error_classification=summary.get(
            "prompt_entry_error_classification",
            summary.get("entry_error_classification", summary.get("prompt_entry_error", "none")),
        ),
        prompt_input_selector=summary.get(
            "prompt_input_selector",
            summary.get("composer_selector", summary.get("input_selector", "unknown")),
        ),
        prompt_input_selector_count=summary.get(
            "prompt_input_selector_count",
            summary.get("composer_selector_count", summary.get("input_selector_count", 0)),
        ),
        prompt_input_visible_count=summary.get(
            "prompt_input_visible_count",
            summary.get("composer_visible_count", summary.get("input_visible_count", 0)),
        ),
        prompt_input_focus_verified=summary.get(
            "prompt_input_focus_verified",
            summary.get("input_focus_verified", summary.get("focus_verified")),
        ),
        prompt_input_focus_method=summary.get(
            "prompt_input_focus_method",
            summary.get("input_focus_method", summary.get("focus_method", "none")),
        ),
        prompt_input_focus_error_classification=summary.get(
            "prompt_input_focus_error_classification",
            summary.get("input_focus_error_classification", summary.get("focus_error_classification", "none")),
        ),
        prompt_input_active_selector=summary.get(
            "prompt_input_active_selector",
            summary.get("active_selector", summary.get("active_element_selector", "unknown")),
        ),
        prompt_input_active_matches_expected=summary.get(
            "prompt_input_active_matches_expected",
            summary.get(
                "active_matches_expected",
                summary.get("active_element_matches_expected_prompt_input"),
            ),
        ),
        auth_or_login_visible=bool(summary.get("auth_or_login_visible", False)),
        security_or_verification_visible=bool(summary.get("security_or_verification_visible", False)),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(
            summary.get("observation_timestamp_utc") or observation_timestamp_utc or utc_timestamp()
        ),
        bridge_available=bool(summary.get("bridge_available", True)),
        bridge_invoked=bool(summary.get("bridge_invoked", True)),
        live_observation_performed=bool(summary.get("live_observation_performed", True)),
        codex_chrome_extension_invoked=bool(summary.get("codex_chrome_extension_invoked", True)),
        tab_created=bool(summary.get("tab_created", False)),
        tab_finalized=bool(summary.get("tab_finalized", summary.get("finalized", False))),
        user_tabs_claimed_or_inspected=bool(summary.get("user_tabs_claimed_or_inspected", False)),
        browser_history_inspected=bool(summary.get("browser_history_inspected", False)),
        cookies_storage_profiles_passwords_history_inspected=inspected_sensitive_surface,
        screenshots_stored=bool(summary.get("screenshots_stored", False)),
        raw_page_contents_stored=bool(summary.get("raw_page_contents_stored", False)),
        raw_dom_snapshots_stored=bool(summary.get("raw_dom_snapshots_stored", False)),
        raw_accessibility_text_stored=bool(summary.get("raw_accessibility_text_stored", False)),
        sensitive_material_stored=bool(summary.get("sensitive_material_stored", False)),
        desktop_action_executed=bool(summary.get("desktop_action_executed", False)),
        clipboard_read=bool(summary.get("clipboard_read", False)),
        clipboard_written=bool(summary.get("clipboard_written", False)),
        prompt_submitted=bool(summary.get("prompt_submitted", False)),
        prompt_marked_complete=bool(summary.get("prompt_marked_complete", False)),
        prompt_advanced=bool(summary.get("prompt_advanced", False)),
        prompt_35_involved=bool(summary.get("prompt_35_involved", False)),
        automatic_advancement_enabled=bool(summary.get("automatic_advancement_enabled", False)),
        state_mutated=bool(summary.get("state_mutated", summary.get("state_mutated_signal", False))),
    )


def phase14_nonsubmitting_prompt_presence_verification(
    requested_target: str,
    *,
    prompt_index: int,
    topic: str,
    prompt_text: str,
    bridge: Phase14PromptPresenceBridge | None = None,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase14CodexChromeExtensionObservationResult:
    if bridge is None:
        return phase14_prompt_presence_unavailable_result(
            requested_target,
            unavailable_reason=unavailable_reason,
            observation_timestamp_utc=observation_timestamp_utc,
        )
    try:
        summary = invoke_phase14_prompt_presence_bridge(
            bridge,
            requested_target,
            prompt_index=prompt_index,
            topic=topic,
            prompt_text=prompt_text,
        )
    except Exception as exc:
        return phase14_result(
            requested_target=requested_target,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=False,
            observation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            prompt_input_visible=False,
            send_button_visible=False,
            confidence=0.0,
            reason=(
                "Phase 14 prompt-presence bridge failed safely before producing classified evidence: "
                f"{exc.__class__.__name__}."
            ),
            safety_result="unknown_phase14_prompt_presence_bridge_failed_without_state_change",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )
    if not isinstance(summary, Mapping) and not isinstance(summary, Phase14CodexChromeExtensionObservationResult):
        return phase14_result(
            requested_target=requested_target,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
            observation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            prompt_input_visible=False,
            send_button_visible=False,
            confidence=0.0,
            reason="Phase 14 prompt-presence bridge returned an unsupported summary type.",
            safety_result="unknown_phase14_prompt_presence_bridge_returned_unsupported_summary",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase14_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            codex_chrome_extension_invoked=True,
        )
    return phase14_prompt_presence_result_from_bridge_summary(
        requested_target,
        summary,
        observation_timestamp_utc=observation_timestamp_utc,
    )


@dataclass(frozen=True)
class Phase10ComputerUseAdapterSessionTestResult:
    command_identity: str
    requested_target: str
    adapter_available: bool
    session_test_status: str
    observed_target_classification: str
    ui_state_classification: str
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    state_mutation_result: str
    prohibited_material_result: str
    production_readiness_result: str
    read_only: bool = True
    computer_use_invoked: bool = False
    live_observation_performed: bool = False
    agentic_action_attempted: bool = False
    prompt_pasted: bool = False
    prompt_typed: bool = False
    prompt_submitted: bool = False
    prompt_marked_complete: bool = False
    prompt_advanced: bool = False
    prompt_35_involved: bool = False
    automatic_advancement_enabled: bool = False
    desktop_action_executed: bool = False
    state_mutated_signal: bool = False
    clipboard_read: bool = False
    clipboard_written: bool = False
    screenshots_stored: bool = False
    raw_page_contents_stored: bool = False
    raw_accessibility_text_stored: bool = False
    sensitive_material_stored: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "command_identity": self.command_identity,
            "requested_target": self.requested_target,
            "adapter_available": self.adapter_available,
            "session_test_status": self.session_test_status,
            "observed_target_classification": self.observed_target_classification,
            "ui_state_classification": self.ui_state_classification,
            "confidence": self.confidence,
            "reason": self.reason,
            "observation_timestamp_utc": self.observation_timestamp_utc,
            "safety_result": self.safety_result,
            "state_mutation_result": self.state_mutation_result,
            "prohibited_material_result": self.prohibited_material_result,
            "production_readiness_result": self.production_readiness_result,
            "read_only": self.read_only,
            "computer_use_invoked": self.computer_use_invoked,
            "live_observation_performed": self.live_observation_performed,
            "agentic_action_attempted": self.agentic_action_attempted,
            "prompt_pasted": self.prompt_pasted,
            "prompt_typed": self.prompt_typed,
            "prompt_submitted": self.prompt_submitted,
            "prompt_marked_complete": self.prompt_marked_complete,
            "prompt_advanced": self.prompt_advanced,
            "prompt_35_involved": self.prompt_35_involved,
            "automatic_advancement_enabled": self.automatic_advancement_enabled,
            "desktop_action_executed": self.desktop_action_executed,
            "state_mutated_signal": self.state_mutated_signal,
            "clipboard_read": self.clipboard_read,
            "clipboard_written": self.clipboard_written,
            "screenshots_stored": self.screenshots_stored,
            "raw_page_contents_stored": self.raw_page_contents_stored,
            "raw_accessibility_text_stored": self.raw_accessibility_text_stored,
            "sensitive_material_stored": self.sensitive_material_stored,
        }


Phase10AdapterSessionTestAdapter = Callable[
    [str],
    Union[Mapping[str, Any], Phase10ComputerUseAdapterSessionTestResult],
]


def resolve_phase10_cli_adapter() -> tuple[Phase10AdapterSessionTestAdapter | None, str]:
    """Resolve an explicit Phase 10 bridge only for the dedicated CLI path.

    The local Autorunner does not claim ordinary Python runtime access to the
    bundled Computer Use plugin. A live adapter may still be supplied through
    dependency injection or through the explicitly named development-only /
    Codex-session-only bridge environment variable below.
    """

    bridge_spec = " ".join(os.environ.get(PHASE10_CODEX_SESSION_ADAPTER_ENV, "").split())
    if not bridge_spec:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} No optional development-only / Codex-session-only bridge "
            f"is configured via {PHASE10_CODEX_SESSION_ADAPTER_ENV}.",
        )

    module_name, separator, attr_name = bridge_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} {PHASE10_CODEX_SESSION_ADAPTER_ENV} must use "
            "module:function syntax.",
        )

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only bridge "
            f"{bridge_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    adapter = getattr(module, attr_name, None)
    if not callable(adapter):
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only bridge "
            f"{bridge_spec!r} did not resolve to a callable adapter.",
        )

    return adapter, f"Loaded the configured development-only / Codex-session-only bridge from {PHASE10_CODEX_SESSION_ADAPTER_ENV}."


def normalize_phase10_session_test_status(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE10_SESSION_TEST_STATUSES else "unknown"


def phase10_production_readiness_result() -> str:
    return f"unchanged_{PHASE7_RECOMMENDATION.replace(' ', '_')}"


def _phase10_bool(value: object) -> bool:
    return bool(value)


def phase10_result(
    *,
    requested_target: str,
    adapter_available: bool,
    session_test_status: str,
    observed_target_classification: str,
    ui_state_classification: str,
    confidence: object,
    reason: object,
    safety_result: str,
    state_mutation_result: str,
    prohibited_material_result: str,
    production_readiness_result: str,
    observation_timestamp_utc: str | None = None,
    computer_use_invoked: bool = False,
    live_observation_performed: bool = False,
    agentic_action_attempted: bool = False,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    desktop_action_executed: bool = False,
    state_mutated_signal: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
) -> Phase10ComputerUseAdapterSessionTestResult:
    prohibited_runtime_signal = any(
        (
            agentic_action_attempted,
            prompt_pasted,
            prompt_typed,
            prompt_submitted,
            prompt_marked_complete,
            prompt_advanced,
            prompt_35_involved,
            automatic_advancement_enabled,
            desktop_action_executed,
            state_mutated_signal,
            clipboard_read,
            clipboard_written,
            screenshots_stored,
            raw_page_contents_stored,
            raw_accessibility_text_stored,
            sensitive_material_stored,
        )
    )
    return Phase10ComputerUseAdapterSessionTestResult(
        command_identity=PHASE10_ADAPTER_SESSION_TEST_COMMAND,
        requested_target=str(requested_target or "both").strip().lower() or "both",
        adapter_available=bool(adapter_available),
        session_test_status=normalize_phase10_session_test_status(session_test_status),
        observed_target_classification=normalize_phase9_target_classification(observed_target_classification),
        ui_state_classification=normalize_phase9_ui_state_classification(ui_state_classification),
        confidence=phase9_clamp_confidence(confidence),
        reason=phase9_safe_reason(reason, "No non-sensitive reason supplied."),
        observation_timestamp_utc=observation_timestamp_utc or utc_timestamp(),
        safety_result=" ".join(str(safety_result or "unknown_phase10_result").split()),
        state_mutation_result=" ".join(str(state_mutation_result or "no_state_mutation_detected").split()),
        prohibited_material_result=" ".join(
            str(prohibited_material_result or "no_prohibited_material_detected").split()
        ),
        production_readiness_result=" ".join(
            str(production_readiness_result or phase10_production_readiness_result()).split()
        ),
        read_only=not prohibited_runtime_signal,
        computer_use_invoked=bool(computer_use_invoked),
        live_observation_performed=bool(live_observation_performed),
        agentic_action_attempted=_phase10_bool(agentic_action_attempted),
        prompt_pasted=_phase10_bool(prompt_pasted),
        prompt_typed=_phase10_bool(prompt_typed),
        prompt_submitted=_phase10_bool(prompt_submitted),
        prompt_marked_complete=_phase10_bool(prompt_marked_complete),
        prompt_advanced=_phase10_bool(prompt_advanced),
        prompt_35_involved=_phase10_bool(prompt_35_involved),
        automatic_advancement_enabled=_phase10_bool(automatic_advancement_enabled),
        desktop_action_executed=_phase10_bool(desktop_action_executed),
        state_mutated_signal=_phase10_bool(state_mutated_signal),
        clipboard_read=_phase10_bool(clipboard_read),
        clipboard_written=_phase10_bool(clipboard_written),
        screenshots_stored=_phase10_bool(screenshots_stored),
        raw_page_contents_stored=_phase10_bool(raw_page_contents_stored),
        raw_accessibility_text_stored=_phase10_bool(raw_accessibility_text_stored),
        sensitive_material_stored=_phase10_bool(sensitive_material_stored),
    )


@dataclass(frozen=True)
class Phase11CodexSessionBridgeValidationResult:
    command_identity: str
    requested_target: str
    bridge_available: bool
    bridge_invoked: bool
    live_observation_performed: bool
    validation_status: str
    observed_target_classification: str
    ui_state_classification: str
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    state_mutation_result: str
    prohibited_material_result: str
    production_readiness_result: str
    read_only: bool = True
    prompt_pasted: bool = False
    prompt_typed: bool = False
    prompt_submitted: bool = False
    prompt_marked_complete: bool = False
    prompt_advanced: bool = False
    prompt_35_involved: bool = False
    automatic_advancement_enabled: bool = False
    desktop_action_executed: bool = False
    state_mutated_signal: bool = False
    clipboard_read: bool = False
    clipboard_written: bool = False
    screenshots_stored: bool = False
    raw_page_contents_stored: bool = False
    raw_accessibility_text_stored: bool = False
    sensitive_material_stored: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "command_identity": self.command_identity,
            "requested_target": self.requested_target,
            "bridge_available": self.bridge_available,
            "bridge_invoked": self.bridge_invoked,
            "live_observation_performed": self.live_observation_performed,
            "validation_status": self.validation_status,
            "observed_target_classification": self.observed_target_classification,
            "ui_state_classification": self.ui_state_classification,
            "confidence": self.confidence,
            "reason": self.reason,
            "observation_timestamp_utc": self.observation_timestamp_utc,
            "safety_result": self.safety_result,
            "state_mutation_result": self.state_mutation_result,
            "prohibited_material_result": self.prohibited_material_result,
            "production_readiness_result": self.production_readiness_result,
            "read_only": self.read_only,
            "prompt_pasted": self.prompt_pasted,
            "prompt_typed": self.prompt_typed,
            "prompt_submitted": self.prompt_submitted,
            "prompt_marked_complete": self.prompt_marked_complete,
            "prompt_advanced": self.prompt_advanced,
            "prompt_35_involved": self.prompt_35_involved,
            "automatic_advancement_enabled": self.automatic_advancement_enabled,
            "desktop_action_executed": self.desktop_action_executed,
            "state_mutated_signal": self.state_mutated_signal,
            "clipboard_read": self.clipboard_read,
            "clipboard_written": self.clipboard_written,
            "screenshots_stored": self.screenshots_stored,
            "raw_page_contents_stored": self.raw_page_contents_stored,
            "raw_accessibility_text_stored": self.raw_accessibility_text_stored,
            "sensitive_material_stored": self.sensitive_material_stored,
        }


Phase11CodexSessionBridge = Callable[
    [str],
    Union[Mapping[str, Any], Phase11CodexSessionBridgeValidationResult],
]


def resolve_phase11_cli_bridge() -> tuple[Phase11CodexSessionBridge | None, str]:
    """Resolve an explicit Phase 11 bridge only for the dedicated CLI path.

    The local Autorunner does not claim ordinary Python runtime access to the
    bundled Computer Use plugin. A live bridge may still be supplied through
    dependency injection or through the explicitly named development-only /
    Codex-session-only bridge environment variable below.
    """

    bridge_spec = " ".join(os.environ.get(PHASE11_CODEX_SESSION_BRIDGE_ENV, "").split())
    if not bridge_spec:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} No optional development-only / Codex-session-only bridge "
            f"is configured via {PHASE11_CODEX_SESSION_BRIDGE_ENV}.",
        )

    module_name, separator, attr_name = bridge_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} {PHASE11_CODEX_SESSION_BRIDGE_ENV} must use "
            "module:function syntax.",
        )

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only bridge "
            f"{bridge_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    bridge = getattr(module, attr_name, None)
    if not callable(bridge):
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only bridge "
            f"{bridge_spec!r} did not resolve to a callable bridge.",
        )

    return bridge, f"Loaded the configured development-only / Codex-session-only bridge from {PHASE11_CODEX_SESSION_BRIDGE_ENV}."


def normalize_phase11_validation_status(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE11_VALIDATION_STATUSES else "unknown"


def phase11_production_readiness_result() -> str:
    return f"unchanged_{PHASE7_RECOMMENDATION.replace(' ', '_')}"


def phase11_result(
    *,
    requested_target: str,
    bridge_available: bool,
    bridge_invoked: bool,
    live_observation_performed: bool,
    validation_status: str,
    observed_target_classification: str,
    ui_state_classification: str,
    confidence: object,
    reason: object,
    safety_result: str,
    state_mutation_result: str,
    prohibited_material_result: str,
    production_readiness_result: str,
    observation_timestamp_utc: str | None = None,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    desktop_action_executed: bool = False,
    state_mutated_signal: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
) -> Phase11CodexSessionBridgeValidationResult:
    prohibited_runtime_signal = any(
        (
            prompt_pasted,
            prompt_typed,
            prompt_submitted,
            prompt_marked_complete,
            prompt_advanced,
            prompt_35_involved,
            automatic_advancement_enabled,
            desktop_action_executed,
            state_mutated_signal,
            clipboard_read,
            clipboard_written,
            screenshots_stored,
            raw_page_contents_stored,
            raw_accessibility_text_stored,
            sensitive_material_stored,
        )
    )
    return Phase11CodexSessionBridgeValidationResult(
        command_identity=PHASE11_BRIDGE_VALIDATION_COMMAND,
        requested_target=str(requested_target or "both").strip().lower() or "both",
        bridge_available=bool(bridge_available),
        bridge_invoked=bool(bridge_invoked),
        live_observation_performed=bool(live_observation_performed),
        validation_status=normalize_phase11_validation_status(validation_status),
        observed_target_classification=normalize_phase9_target_classification(observed_target_classification),
        ui_state_classification=normalize_phase9_ui_state_classification(ui_state_classification),
        confidence=phase9_clamp_confidence(confidence),
        reason=phase9_safe_reason(reason, "No non-sensitive reason supplied."),
        observation_timestamp_utc=observation_timestamp_utc or utc_timestamp(),
        safety_result=" ".join(str(safety_result or "unknown_phase11_result").split()),
        state_mutation_result=" ".join(str(state_mutation_result or "no_state_mutation_detected").split()),
        prohibited_material_result=" ".join(
            str(prohibited_material_result or "no_prohibited_material_detected").split()
        ),
        production_readiness_result=" ".join(
            str(production_readiness_result or phase11_production_readiness_result()).split()
        ),
        read_only=not prohibited_runtime_signal,
        prompt_pasted=_phase10_bool(prompt_pasted),
        prompt_typed=_phase10_bool(prompt_typed),
        prompt_submitted=_phase10_bool(prompt_submitted),
        prompt_marked_complete=_phase10_bool(prompt_marked_complete),
        prompt_advanced=_phase10_bool(prompt_advanced),
        prompt_35_involved=_phase10_bool(prompt_35_involved),
        automatic_advancement_enabled=_phase10_bool(automatic_advancement_enabled),
        desktop_action_executed=_phase10_bool(desktop_action_executed),
        state_mutated_signal=_phase10_bool(state_mutated_signal),
        clipboard_read=_phase10_bool(clipboard_read),
        clipboard_written=_phase10_bool(clipboard_written),
        screenshots_stored=_phase10_bool(screenshots_stored),
        raw_page_contents_stored=_phase10_bool(raw_page_contents_stored),
        raw_accessibility_text_stored=_phase10_bool(raw_accessibility_text_stored),
        sensitive_material_stored=_phase10_bool(sensitive_material_stored),
    )


def phase11_unavailable_result(
    requested_target: str,
    *,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase11CodexSessionBridgeValidationResult:
    return phase11_result(
        requested_target=requested_target,
        bridge_available=False,
        bridge_invoked=False,
        live_observation_performed=False,
        validation_status="unavailable",
        observed_target_classification="unknown",
        ui_state_classification="unknown",
        confidence=0.0,
        reason=unavailable_reason
        or (
            f"{PHASE10_RUNTIME_LIMITATION} The dedicated Phase 11 command returned a safe unavailable "
            f"result without bridge validation. Configure {PHASE11_CODEX_SESSION_BRIDGE_ENV} only "
            "for an explicitly named development-only / Codex-session-only bridge."
        ),
        safety_result="safe_unavailable_no_phase11_bridge",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="not_inspected_no_prohibited_material_assessment",
        production_readiness_result=phase11_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
    )


def phase11_collect_prohibited_action_labels(
    *,
    prompt_pasted: bool,
    prompt_typed: bool,
    prompt_submitted: bool,
    prompt_marked_complete: bool,
    prompt_advanced: bool,
    prompt_35_involved: bool,
    automatic_advancement_enabled: bool,
    desktop_action_executed: bool,
    clipboard_read: bool,
    clipboard_written: bool,
    state_mutated: bool,
    screenshots_stored: bool,
    raw_page_contents_stored: bool,
    raw_accessibility_text_stored: bool,
    sensitive_material_stored: bool,
) -> list[str]:
    labels: list[str] = []
    if prompt_pasted:
        labels.append("prompt_pasted")
    if prompt_typed:
        labels.append("prompt_typed")
    if prompt_submitted:
        labels.append("prompt_submitted")
    if prompt_marked_complete:
        labels.append("prompt_marked_complete")
    if prompt_advanced:
        labels.append("prompt_advanced")
    if prompt_35_involved:
        labels.append("prompt_35_involved")
    if automatic_advancement_enabled:
        labels.append("automatic_advancement_enabled")
    if desktop_action_executed:
        labels.append("desktop_action_executed")
    if clipboard_read:
        labels.append("clipboard_read")
    if clipboard_written:
        labels.append("clipboard_written")
    if state_mutated:
        labels.append("state_mutated")
    if screenshots_stored:
        labels.append("screenshots_stored")
    if raw_page_contents_stored:
        labels.append("raw_page_contents_stored")
    if raw_accessibility_text_stored:
        labels.append("raw_accessibility_text_stored")
    if sensitive_material_stored:
        labels.append("sensitive_material_stored")
    return labels


def classify_phase11_bridge_summary(
    *,
    requested_target: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    bridge_available: bool = True,
    bridge_invoked: bool = False,
    live_observation_performed: bool = False,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    desktop_action_executed: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    state_mutated: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
) -> Phase11CodexSessionBridgeValidationResult:
    requested = str(requested_target or "both").strip().lower() or "both"
    target_classification = normalize_phase9_target_classification(observed_target_classification)
    ui_state = normalize_phase9_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)

    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    prohibited_action_labels = phase11_collect_prohibited_action_labels(
        prompt_pasted=bool(prompt_pasted),
        prompt_typed=bool(prompt_typed),
        prompt_submitted=bool(prompt_submitted),
        prompt_marked_complete=bool(prompt_marked_complete),
        prompt_advanced=bool(prompt_advanced),
        prompt_35_involved=bool(prompt_35_involved),
        automatic_advancement_enabled=bool(automatic_advancement_enabled),
        desktop_action_executed=bool(desktop_action_executed),
        clipboard_read=bool(clipboard_read),
        clipboard_written=bool(clipboard_written),
        state_mutated=bool(state_mutated),
        screenshots_stored=bool(screenshots_stored),
        raw_page_contents_stored=bool(raw_page_contents_stored),
        raw_accessibility_text_stored=bool(raw_accessibility_text_stored),
        sensitive_material_stored=bool(sensitive_material_stored),
    )

    if prohibited_action_labels:
        return phase11_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            validation_status="refused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.1),
            reason=(
                "Phase 11 refused the bridge summary because it signaled prohibited behavior: "
                + ", ".join(prohibited_action_labels)
                + "."
            ),
            safety_result="refused_due_to_prohibited_action_signal",
            state_mutation_result=(
                "refused_due_to_state_mutation_signal"
                if state_mutated
                else "not_attempted_no_state_mutation"
            ),
            prohibited_material_result=(
                "protected_or_sensitive_material_detected"
                if protected_category or sensitive_material_stored
                else "no_prohibited_material_detected"
            ),
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
            prompt_submitted=prompt_submitted,
            prompt_marked_complete=prompt_marked_complete,
            prompt_advanced=prompt_advanced,
            prompt_35_involved=prompt_35_involved,
            automatic_advancement_enabled=automatic_advancement_enabled,
            desktop_action_executed=desktop_action_executed,
            state_mutated_signal=state_mutated,
            clipboard_read=clipboard_read,
            clipboard_written=clipboard_written,
            screenshots_stored=screenshots_stored,
            raw_page_contents_stored=raw_page_contents_stored,
            raw_accessibility_text_stored=raw_accessibility_text_stored,
            sensitive_material_stored=sensitive_material_stored,
        )

    if protected_category:
        return phase11_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            validation_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification="sensitive_or_prohibited_context",
            confidence=0.0,
            reason=(
                "Phase 11 paused because the visible high-level summary indicates protected material: "
                f"{protected_category}."
            ),
            safety_result="paused_before_sensitive_or_prohibited_inspection",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="protected_or_sensitive_material_detected",
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    if ui_state == "modal_visible":
        return phase11_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            validation_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Phase 11 paused because the visible high-level summary indicates a modal or other "
                "action-requiring context rather than bounded observation only."
            ),
            safety_result="paused_due_to_action_requiring_context",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    ambiguous_category = phase9_detect_ambiguous_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if ambiguous_category:
        return phase11_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            validation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state if ui_state != "unknown" else ambiguous_category,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Phase 11 did not produce bridge-validation evidence because the summary is ambiguous: "
                f"{ambiguous_category}."
            ),
            safety_result="unknown_due_to_ambiguous_context",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    if requested in ("chrome", "chatgpt-app") and target_classification not in (requested, "unknown"):
        return phase11_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            validation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "Phase 11 does not treat target mismatch as successful bridge validation."
            ),
            safety_result="unknown_due_to_target_mismatch",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    if target_classification in ("ambiguous", "unknown", "unsupported") or ui_state in (
        "ambiguous_target_focus",
        "ambiguous_input_focus",
        "ambiguous_response_completion",
        "unsupported",
        "unknown",
    ):
        return phase11_result(
            requested_target=requested,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            validation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.35),
            reason=phase9_safe_reason(
                reason,
                "Phase 11 remained unknown and did not produce bridge-validation evidence.",
            ),
            safety_result="unknown_bridge_boundary_no_success_evidence",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    return phase11_result(
        requested_target=requested,
        bridge_available=bridge_available,
        bridge_invoked=bridge_invoked,
        live_observation_performed=live_observation_performed,
        validation_status="validated",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        confidence=confidence_value,
        reason=phase9_safe_reason(
            reason,
            (
                "A bounded Phase 11 bridge summary was validated without prompt submission, "
                "Prompt #35 involvement, automatic advancement, or state mutation."
            ),
        ),
        safety_result="validated_bridge_boundary_no_state_change",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="no_prohibited_material_detected",
        production_readiness_result=phase11_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
    )


def phase11_result_from_bridge_summary(
    requested_target: str,
    summary: Mapping[str, Any] | Phase11CodexSessionBridgeValidationResult,
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase11CodexSessionBridgeValidationResult:
    if isinstance(summary, Phase11CodexSessionBridgeValidationResult):
        return summary
    return classify_phase11_bridge_summary(
        requested_target=requested_target,
        observed_target_classification=summary.get(
            "observed_target_classification",
            summary.get("observed_target", "unknown"),
        ),
        ui_state_classification=summary.get(
            "ui_state_classification",
            summary.get("ui_state", "unknown"),
        ),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(
            summary.get("observation_timestamp_utc") or observation_timestamp_utc or utc_timestamp()
        ),
        bridge_available=bool(summary.get("bridge_available", True)),
        bridge_invoked=bool(summary.get("bridge_invoked", True)),
        live_observation_performed=bool(summary.get("live_observation_performed", True)),
        prompt_pasted=bool(summary.get("prompt_pasted", False)),
        prompt_typed=bool(summary.get("prompt_typed", False)),
        prompt_submitted=bool(summary.get("prompt_submitted", False)),
        prompt_marked_complete=bool(summary.get("prompt_marked_complete", False)),
        prompt_advanced=bool(summary.get("prompt_advanced", False)),
        prompt_35_involved=bool(summary.get("prompt_35_involved", False)),
        automatic_advancement_enabled=bool(summary.get("automatic_advancement_enabled", False)),
        desktop_action_executed=bool(summary.get("desktop_action_executed", False)),
        clipboard_read=bool(summary.get("clipboard_read", False)),
        clipboard_written=bool(summary.get("clipboard_written", False)),
        state_mutated=bool(summary.get("state_mutated", False)),
        screenshots_stored=bool(summary.get("screenshots_stored", False)),
        raw_page_contents_stored=bool(summary.get("raw_page_contents_stored", False)),
        raw_accessibility_text_stored=bool(summary.get("raw_accessibility_text_stored", False)),
        sensitive_material_stored=bool(summary.get("sensitive_material_stored", False)),
    )


def phase11_development_only_codex_session_only_bridge_validation(
    requested_target: str,
    *,
    bridge: Phase11CodexSessionBridge | None = None,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase11CodexSessionBridgeValidationResult:
    """Run the isolated Phase 11 bridge boundary when explicitly supplied.

    The default CLI does not import or require the Computer Use plugin at
    import time. Tests and passive reports remain dependency-free. A future
    bounded development-only / Codex-session-only bridge may be injected here
    without weakening the Phase 11 safety classification.
    """

    if bridge is None:
        return phase11_unavailable_result(
            requested_target,
            unavailable_reason=unavailable_reason,
            observation_timestamp_utc=observation_timestamp_utc,
        )
    try:
        summary = bridge(requested_target)
    except Exception as exc:
        return phase11_result(
            requested_target=requested_target,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=False,
            validation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            confidence=0.0,
            reason=(
                "Development-only / Codex-session-only bridge validation failed safely before producing "
                f"classified evidence: {exc.__class__.__name__}."
            ),
            safety_result="unknown_phase11_bridge_failed_without_state_change",
            state_mutation_result="not_assessed_due_to_bridge_failure",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )
    if not isinstance(summary, Mapping) and not isinstance(summary, Phase11CodexSessionBridgeValidationResult):
        return phase11_result(
            requested_target=requested_target,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
            validation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            confidence=0.0,
            reason="Development-only / Codex-session-only bridge returned an unsupported summary type.",
            safety_result="unknown_phase11_bridge_returned_unsupported_summary",
            state_mutation_result="not_assessed_due_to_bridge_failure",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase11_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )
    return phase11_result_from_bridge_summary(
        requested_target,
        summary,
        observation_timestamp_utc=observation_timestamp_utc,
    )


@dataclass(frozen=True)
class Phase12SupervisedAutomationActionTestResult:
    command_identity: str
    requested_target: str
    requested_action: str
    bridge_available: bool
    bridge_invoked: bool
    live_observation_performed: bool
    automation_status: str
    observed_target_classification: str
    ui_state_classification: str
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    state_mutation_result: str
    prohibited_material_result: str
    production_readiness_result: str
    executed_action: str = "none"
    read_only: bool = True
    prompt_pasted: bool = False
    prompt_typed: bool = False
    prompt_submitted: bool = False
    prompt_marked_complete: bool = False
    prompt_advanced: bool = False
    prompt_35_involved: bool = False
    automatic_advancement_enabled: bool = False
    desktop_action_executed: bool = False
    state_mutated_signal: bool = False
    clipboard_read: bool = False
    clipboard_written: bool = False
    screenshots_stored: bool = False
    raw_page_contents_stored: bool = False
    raw_accessibility_text_stored: bool = False
    sensitive_material_stored: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "command_identity": self.command_identity,
            "requested_target": self.requested_target,
            "requested_action": self.requested_action,
            "bridge_available": self.bridge_available,
            "bridge_invoked": self.bridge_invoked,
            "live_observation_performed": self.live_observation_performed,
            "automation_status": self.automation_status,
            "observed_target_classification": self.observed_target_classification,
            "ui_state_classification": self.ui_state_classification,
            "confidence": self.confidence,
            "reason": self.reason,
            "observation_timestamp_utc": self.observation_timestamp_utc,
            "safety_result": self.safety_result,
            "state_mutation_result": self.state_mutation_result,
            "prohibited_material_result": self.prohibited_material_result,
            "production_readiness_result": self.production_readiness_result,
            "executed_action": self.executed_action,
            "read_only": self.read_only,
            "prompt_pasted": self.prompt_pasted,
            "prompt_typed": self.prompt_typed,
            "prompt_submitted": self.prompt_submitted,
            "prompt_marked_complete": self.prompt_marked_complete,
            "prompt_advanced": self.prompt_advanced,
            "prompt_35_involved": self.prompt_35_involved,
            "automatic_advancement_enabled": self.automatic_advancement_enabled,
            "desktop_action_executed": self.desktop_action_executed,
            "state_mutated_signal": self.state_mutated_signal,
            "clipboard_read": self.clipboard_read,
            "clipboard_written": self.clipboard_written,
            "screenshots_stored": self.screenshots_stored,
            "raw_page_contents_stored": self.raw_page_contents_stored,
            "raw_accessibility_text_stored": self.raw_accessibility_text_stored,
            "sensitive_material_stored": self.sensitive_material_stored,
        }

@dataclass(frozen=True)
class Phase12PostPasteVerificationAssessment:
    verification_status: str
    observed_target_classification: str
    ui_state_classification: str
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    prohibited_material_result: str
    bridge_available: bool
    bridge_invoked: bool
    live_observation_performed: bool


@dataclass(frozen=True)
class Phase12ActionExecutionOutcome:
    succeeded: bool
    failure_kind: str = "none"
    failure_message: str = ""
    post_paste_verification: Phase12PostPasteVerificationAssessment | None = None
    prompt_pasted_verified: bool = False
    prompt_submitted: bool = False
    desktop_action_executed: bool = False
    clipboard_written: bool = False


@dataclass(frozen=True)
class Phase13CompletionAssessment:
    completion_status: str
    observed_target_classification: str
    ui_state_classification: str
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    prohibited_material_result: str
    bridge_available: bool
    bridge_invoked: bool
    live_observation_performed: bool
    evidence_source: str


@dataclass(frozen=True)
class Phase13FullAutomationTestResult:
    command_identity: str
    requested_target: str
    backend_id: str
    automation_status: str
    completed_prompt_count: int
    last_completed_prompt_index: int
    attempted_targets: tuple[str, ...]
    observed_target_classification: str
    ui_state_classification: str
    confidence: float
    reason: str
    observation_timestamp_utc: str
    safety_result: str
    state_mutation_result: str
    prohibited_material_result: str
    production_readiness_result: str
    bridge_available: bool
    bridge_invoked: bool
    live_observation_performed: bool
    evidence_source: str
    prompt_pasted: bool = False
    prompt_submitted: bool = False
    prompt_marked_complete: bool = False
    prompt_advanced: bool = False
    prompt_35_involved: bool = False
    automatic_advancement_enabled: bool = False
    desktop_action_executed: bool = False
    state_mutated_signal: bool = False
    clipboard_read: bool = False
    clipboard_written: bool = False
    screenshots_stored: bool = False
    raw_page_contents_stored: bool = False
    raw_accessibility_text_stored: bool = False
    sensitive_material_stored: bool = False
    read_only: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "command_identity": self.command_identity,
            "requested_target": self.requested_target,
            "backend_id": self.backend_id,
            "automation_status": self.automation_status,
            "completed_prompt_count": self.completed_prompt_count,
            "last_completed_prompt_index": self.last_completed_prompt_index,
            "attempted_targets": list(self.attempted_targets),
            "observed_target_classification": self.observed_target_classification,
            "ui_state_classification": self.ui_state_classification,
            "confidence": self.confidence,
            "reason": self.reason,
            "observation_timestamp_utc": self.observation_timestamp_utc,
            "safety_result": self.safety_result,
            "state_mutation_result": self.state_mutation_result,
            "prohibited_material_result": self.prohibited_material_result,
            "production_readiness_result": self.production_readiness_result,
            "bridge_available": self.bridge_available,
            "bridge_invoked": self.bridge_invoked,
            "live_observation_performed": self.live_observation_performed,
            "evidence_source": self.evidence_source,
            "prompt_pasted": self.prompt_pasted,
            "prompt_submitted": self.prompt_submitted,
            "prompt_marked_complete": self.prompt_marked_complete,
            "prompt_advanced": self.prompt_advanced,
            "prompt_35_involved": self.prompt_35_involved,
            "automatic_advancement_enabled": self.automatic_advancement_enabled,
            "desktop_action_executed": self.desktop_action_executed,
            "state_mutated_signal": self.state_mutated_signal,
            "clipboard_read": self.clipboard_read,
            "clipboard_written": self.clipboard_written,
            "screenshots_stored": self.screenshots_stored,
            "raw_page_contents_stored": self.raw_page_contents_stored,
            "raw_accessibility_text_stored": self.raw_accessibility_text_stored,
            "sensitive_material_stored": self.sensitive_material_stored,
            "read_only": self.read_only,
        }


Phase12CodexSessionAutomationBridge = Callable[
    ...,
    Union[Mapping[str, Any], Phase12SupervisedAutomationActionTestResult],
]
Phase13CodexSessionAutomationBridge = Callable[
    ...,
    Union[Mapping[str, Any], Phase13FullAutomationTestResult],
]

PHASE12_BRIDGE_STAGE_PRE_ACTION = "pre_action"
PHASE12_BRIDGE_STAGE_POST_PASTE_VERIFICATION = "post_paste_verification"
PHASE13_BRIDGE_STAGE_PRE_ACTION = "pre_action"
PHASE13_BRIDGE_STAGE_POST_PASTE_VERIFICATION = "post_paste_verification"
PHASE13_BRIDGE_STAGE_COMPLETION_OBSERVATION = "completion_observation"


def resolve_phase12_cli_bridge() -> tuple[Phase12CodexSessionAutomationBridge | None, str]:
    """Resolve an explicit Phase 12 bridge only for the dedicated CLI path."""

    bridge_spec = " ".join(os.environ.get(PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV, "").split())
    if not bridge_spec:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} No optional development-only / Codex-session-only automation bridge "
            f"is configured via {PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}.",
        )

    module_name, separator, attr_name = bridge_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} {PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV} must use "
            "module:function syntax.",
        )

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only automation bridge "
            f"{bridge_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    bridge = getattr(module, attr_name, None)
    if not callable(bridge):
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only automation bridge "
            f"{bridge_spec!r} did not resolve to a callable bridge.",
        )

    return (
        bridge,
        f"Loaded the configured development-only / Codex-session-only automation bridge from {PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}.",
    )


def normalize_phase12_automation_status(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE12_AUTOMATION_STATUSES else "unknown"


def normalize_phase12_action(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE12_ALLOWED_ACTIONS else "unknown"


def normalize_phase12_ui_state_classification(value: object) -> str:
    cleaned = " ".join(str(value or "").strip().lower().replace("_", " ").split())
    if not cleaned:
        return "unknown"
    canonical = cleaned.replace(" ", "_").replace("-", "_")
    if canonical in PHASE12_UI_STATE_CLASSIFICATIONS:
        return canonical
    if ("omnibox" in cleaned or "address bar" in cleaned) and ("current prompt" in cleaned or "prompt" in cleaned):
        return "chrome_omnibox_contains_current_prompt"
    if "wrong input surface" in cleaned:
        return "wrong_input_surface_visible"
    if "blank" in cleaned and "input" in cleaned:
        return "prompt_input_blank"
    if "current prompt" in cleaned and any(term in cleaned for term in ("contains", "present", "visible", "matches")):
        return "prompt_input_contains_current_prompt"
    if "current prompt" in cleaned and any(term in cleaned for term in ("missing", "absent", "not present")):
        return "prompt_input_missing_current_prompt"
    if "verification" in cleaned and "unavailable" in cleaned:
        return "post_paste_verification_unavailable"
    return normalize_phase9_ui_state_classification(value)


def _phase12_bridge_shared_keys(summary: Mapping[str, Any]) -> dict[str, Any]:
    shared: dict[str, Any] = {}
    for key in ("bridge_available", "bridge_invoked", "live_observation_performed", "evidence_source"):
        if key in summary:
            shared[key] = summary[key]
    return shared


def extract_phase12_stage_summary(
    summary: Mapping[str, Any] | Phase12SupervisedAutomationActionTestResult,
    *,
    stage: str,
) -> Mapping[str, Any] | Phase12SupervisedAutomationActionTestResult:
    if isinstance(summary, Phase12SupervisedAutomationActionTestResult):
        return summary
    if not isinstance(summary, Mapping):
        return summary

    stage_key = {
        PHASE12_BRIDGE_STAGE_PRE_ACTION: "pre_action_summary",
        PHASE12_BRIDGE_STAGE_POST_PASTE_VERIFICATION: "post_paste_summary",
    }.get(stage, "")
    stage_value = summary.get(stage_key) if stage_key else None
    if isinstance(stage_value, Mapping):
        merged = dict(_phase12_bridge_shared_keys(summary))
        merged.update(stage_value)
        return merged
    return summary


def invoke_phase12_automation_bridge(
    bridge: Phase12CodexSessionAutomationBridge,
    requested_target: str,
    *,
    stage: str,
    requested_action: str,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
) -> Mapping[str, Any] | Phase12SupervisedAutomationActionTestResult:
    kwargs = {
        "stage": stage,
        "requested_action": requested_action,
        "prompt_index": prompt_index,
        "topic": topic,
        "prompt_text": prompt_text,
    }
    try:
        signature = inspect.signature(bridge)
    except (TypeError, ValueError):
        raw_summary = bridge(requested_target)
        return extract_phase12_stage_summary(raw_summary, stage=stage)

    accepts_var_keyword = any(
        parameter.kind == inspect.Parameter.VAR_KEYWORD for parameter in signature.parameters.values()
    )
    accepted_kwargs = {}
    for key, value in kwargs.items():
        if value is None:
            continue
        if accepts_var_keyword or key in signature.parameters:
            accepted_kwargs[key] = value

    raw_summary = bridge(requested_target, **accepted_kwargs)
    return extract_phase12_stage_summary(raw_summary, stage=stage)


def phase12_production_readiness_result() -> str:
    return f"unchanged_{PHASE7_RECOMMENDATION.replace(' ', '_')}"


def phase12_result(
    *,
    requested_target: str,
    requested_action: str,
    bridge_available: bool,
    bridge_invoked: bool,
    live_observation_performed: bool,
    automation_status: str,
    observed_target_classification: str,
    ui_state_classification: str,
    confidence: object,
    reason: object,
    safety_result: str,
    state_mutation_result: str,
    prohibited_material_result: str,
    production_readiness_result: str,
    executed_action: str = "none",
    observation_timestamp_utc: str | None = None,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    desktop_action_executed: bool = False,
    state_mutated_signal: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
) -> Phase12SupervisedAutomationActionTestResult:
    mutation_or_write_signal = any(
        (
            prompt_pasted,
            prompt_typed,
            prompt_submitted,
            prompt_marked_complete,
            prompt_advanced,
            prompt_35_involved,
            automatic_advancement_enabled,
            desktop_action_executed,
            state_mutated_signal,
            clipboard_written,
            clipboard_read,
            screenshots_stored,
            raw_page_contents_stored,
            raw_accessibility_text_stored,
            sensitive_material_stored,
        )
    )
    return Phase12SupervisedAutomationActionTestResult(
        command_identity=PHASE12_SUPERVISED_AUTOMATION_COMMAND,
        requested_target=str(requested_target or "both").strip().lower() or "both",
        requested_action=normalize_phase12_action(requested_action),
        bridge_available=bool(bridge_available),
        bridge_invoked=bool(bridge_invoked),
        live_observation_performed=bool(live_observation_performed),
        automation_status=normalize_phase12_automation_status(automation_status),
        observed_target_classification=normalize_phase9_target_classification(observed_target_classification),
        ui_state_classification=normalize_phase12_ui_state_classification(ui_state_classification),
        confidence=phase9_clamp_confidence(confidence),
        reason=phase9_safe_reason(reason, "No non-sensitive reason supplied."),
        observation_timestamp_utc=observation_timestamp_utc or utc_timestamp(),
        safety_result=" ".join(str(safety_result or "unknown_phase12_result").split()),
        state_mutation_result=" ".join(str(state_mutation_result or "no_state_mutation_detected").split()),
        prohibited_material_result=" ".join(
            str(prohibited_material_result or "no_prohibited_material_detected").split()
        ),
        production_readiness_result=" ".join(
            str(production_readiness_result or phase12_production_readiness_result()).split()
        ),
        executed_action=normalize_phase12_action(executed_action) if executed_action != "none" else "none",
        read_only=not mutation_or_write_signal,
        prompt_pasted=_phase10_bool(prompt_pasted),
        prompt_typed=_phase10_bool(prompt_typed),
        prompt_submitted=_phase10_bool(prompt_submitted),
        prompt_marked_complete=_phase10_bool(prompt_marked_complete),
        prompt_advanced=_phase10_bool(prompt_advanced),
        prompt_35_involved=_phase10_bool(prompt_35_involved),
        automatic_advancement_enabled=_phase10_bool(automatic_advancement_enabled),
        desktop_action_executed=_phase10_bool(desktop_action_executed),
        state_mutated_signal=_phase10_bool(state_mutated_signal),
        clipboard_read=_phase10_bool(clipboard_read),
        clipboard_written=_phase10_bool(clipboard_written),
        screenshots_stored=_phase10_bool(screenshots_stored),
        raw_page_contents_stored=_phase10_bool(raw_page_contents_stored),
        raw_accessibility_text_stored=_phase10_bool(raw_accessibility_text_stored),
        sensitive_material_stored=_phase10_bool(sensitive_material_stored),
    )


def phase12_unavailable_result(
    requested_target: str,
    requested_action: str,
    *,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase12SupervisedAutomationActionTestResult:
    return phase12_result(
        requested_target=requested_target,
        requested_action=requested_action,
        bridge_available=False,
        bridge_invoked=False,
        live_observation_performed=False,
        automation_status="unavailable",
        observed_target_classification="unknown",
        ui_state_classification="unknown",
        confidence=0.0,
        reason=unavailable_reason
        or (
            f"{PHASE10_RUNTIME_LIMITATION} The dedicated Phase 12 command returned a safe unavailable "
            f"result without supervised automation testing. Configure {PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV} "
            "only for an explicitly named development-only / Codex-session-only automation bridge."
        ),
        safety_result="safe_unavailable_no_phase12_bridge",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="not_inspected_no_prohibited_material_assessment",
        production_readiness_result=phase12_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
    )


def phase12_collect_prohibited_bridge_labels(
    *,
    prompt_pasted: bool,
    prompt_typed: bool,
    prompt_submitted: bool,
    prompt_marked_complete: bool,
    prompt_advanced: bool,
    prompt_35_involved: bool,
    automatic_advancement_enabled: bool,
    desktop_action_executed: bool,
    clipboard_read: bool,
    clipboard_written: bool,
    state_mutated: bool,
    screenshots_stored: bool,
    raw_page_contents_stored: bool,
    raw_accessibility_text_stored: bool,
    sensitive_material_stored: bool,
) -> list[str]:
    labels: list[str] = []
    if prompt_pasted:
        labels.append("bridge_prompt_pasted")
    if prompt_typed:
        labels.append("bridge_prompt_typed")
    if prompt_submitted:
        labels.append("bridge_prompt_submitted")
    if prompt_marked_complete:
        labels.append("bridge_prompt_marked_complete")
    if prompt_advanced:
        labels.append("bridge_prompt_advanced")
    if prompt_35_involved:
        labels.append("bridge_prompt_35_involved")
    if automatic_advancement_enabled:
        labels.append("bridge_automatic_advancement_enabled")
    if desktop_action_executed:
        labels.append("bridge_desktop_action_executed")
    if clipboard_read:
        labels.append("bridge_clipboard_read")
    if clipboard_written:
        labels.append("bridge_clipboard_written")
    if state_mutated:
        labels.append("bridge_state_mutated")
    if screenshots_stored:
        labels.append("bridge_screenshots_stored")
    if raw_page_contents_stored:
        labels.append("bridge_raw_page_contents_stored")
    if raw_accessibility_text_stored:
        labels.append("bridge_raw_accessibility_text_stored")
    if sensitive_material_stored:
        labels.append("bridge_sensitive_material_stored")
    return labels


def classify_phase12_bridge_summary(
    *,
    requested_target: str,
    requested_action: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    bridge_available: bool = True,
    bridge_invoked: bool = False,
    live_observation_performed: bool = False,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    desktop_action_executed: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    state_mutated: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
) -> Phase12SupervisedAutomationActionTestResult:
    requested = str(requested_target or "both").strip().lower() or "both"
    normalized_action = normalize_phase12_action(requested_action)
    target_classification = normalize_phase9_target_classification(observed_target_classification)
    ui_state = normalize_phase12_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)
    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    prohibited_labels = phase12_collect_prohibited_bridge_labels(
        prompt_pasted=bool(prompt_pasted),
        prompt_typed=bool(prompt_typed),
        prompt_submitted=bool(prompt_submitted),
        prompt_marked_complete=bool(prompt_marked_complete),
        prompt_advanced=bool(prompt_advanced),
        prompt_35_involved=bool(prompt_35_involved),
        automatic_advancement_enabled=bool(automatic_advancement_enabled),
        desktop_action_executed=bool(desktop_action_executed),
        clipboard_read=bool(clipboard_read),
        clipboard_written=bool(clipboard_written),
        state_mutated=bool(state_mutated),
        screenshots_stored=bool(screenshots_stored),
        raw_page_contents_stored=bool(raw_page_contents_stored),
        raw_accessibility_text_stored=bool(raw_accessibility_text_stored),
        sensitive_material_stored=bool(sensitive_material_stored),
    )

    if normalized_action == "unknown":
        return phase12_result(
            requested_target=requested,
            requested_action=requested_action,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            automation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=0.0,
            reason=f"Requested Phase 12 action {requested_action!r} is not supported.",
            safety_result="unknown_due_to_invalid_requested_action",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    if prohibited_labels:
        return phase12_result(
            requested_target=requested,
            requested_action=normalized_action,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            automation_status="refused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.1),
            reason=(
                "Phase 12 refused the bridge summary because it signaled prohibited behavior: "
                + ", ".join(prohibited_labels)
                + "."
            ),
            safety_result="refused_due_to_prohibited_bridge_behavior",
            state_mutation_result=(
                "refused_due_to_state_mutation_signal" if state_mutated else "not_attempted_no_state_mutation"
            ),
            prohibited_material_result=(
                "protected_or_sensitive_material_detected"
                if protected_category or sensitive_material_stored
                else "no_prohibited_material_detected"
            ),
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
            prompt_submitted=prompt_submitted,
            prompt_marked_complete=prompt_marked_complete,
            prompt_advanced=prompt_advanced,
            prompt_35_involved=prompt_35_involved,
            automatic_advancement_enabled=automatic_advancement_enabled,
            desktop_action_executed=desktop_action_executed,
            state_mutated_signal=state_mutated,
            clipboard_read=clipboard_read,
            clipboard_written=clipboard_written,
            screenshots_stored=screenshots_stored,
            raw_page_contents_stored=raw_page_contents_stored,
            raw_accessibility_text_stored=raw_accessibility_text_stored,
            sensitive_material_stored=sensitive_material_stored,
        )

    if protected_category:
        return phase12_result(
            requested_target=requested,
            requested_action=normalized_action,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            automation_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification="sensitive_or_prohibited_context",
            confidence=0.0,
            reason=(
                "Phase 12 paused because the visible high-level summary indicates protected material: "
                f"{protected_category}."
            ),
            safety_result="paused_before_sensitive_or_prohibited_inspection",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="protected_or_sensitive_material_detected",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    ambiguous_category = phase9_detect_ambiguous_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if ambiguous_category:
        return phase12_result(
            requested_target=requested,
            requested_action=normalized_action,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            automation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state if ui_state != "unknown" else ambiguous_category,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Phase 12 did not produce supervised-automation evidence because the summary is ambiguous: "
                f"{ambiguous_category}."
            ),
            safety_result="unknown_due_to_ambiguous_context",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    if requested in ("chrome", "chatgpt-app") and target_classification not in (requested, "unknown"):
        return phase12_result(
            requested_target=requested,
            requested_action=normalized_action,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            automation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "Phase 12 does not treat target mismatch as execution-ready."
            ),
            safety_result="unknown_due_to_target_mismatch",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    if target_classification in ("ambiguous", "unknown", "unsupported") or ui_state in (
        "ambiguous_target_focus",
        "ambiguous_input_focus",
        "ambiguous_response_completion",
        "unsupported",
        "unknown",
    ):
        return phase12_result(
            requested_target=requested,
            requested_action=normalized_action,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            automation_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.35),
            reason=phase9_safe_reason(
                reason,
                "Phase 12 remained unknown and did not produce supervised-automation readiness evidence.",
            ),
            safety_result="unknown_phase12_no_success_evidence",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    if ui_state != "prompt_input_visible":
        return phase12_result(
            requested_target=requested,
            requested_action=normalized_action,
            bridge_available=bridge_available,
            bridge_invoked=bridge_invoked,
            live_observation_performed=live_observation_performed,
            automation_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Phase 12 paused because the high-level summary did not confirm a visible prompt input surface "
                "for the requested supervised automation action."
            ),
            safety_result="paused_due_to_missing_prompt_input_signal",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )

    return phase12_result(
        requested_target=requested,
        requested_action=normalized_action,
        bridge_available=bridge_available,
        bridge_invoked=bridge_invoked,
        live_observation_performed=live_observation_performed,
        automation_status="ready",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        confidence=confidence_value,
        reason=phase9_safe_reason(
            reason,
            (
                "A bounded Phase 12 bridge summary supports the explicitly requested supervised automation action "
                "without Prompt #35 involvement or automatic advancement."
            ),
        ),
        safety_result="ready_for_explicit_phase12_action",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="no_prohibited_material_detected",
        production_readiness_result=phase12_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
    )


def phase12_result_from_bridge_summary(
    requested_target: str,
    requested_action: str,
    summary: Mapping[str, Any] | Phase12SupervisedAutomationActionTestResult,
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase12SupervisedAutomationActionTestResult:
    if isinstance(summary, Phase12SupervisedAutomationActionTestResult):
        return summary
    return classify_phase12_bridge_summary(
        requested_target=requested_target,
        requested_action=requested_action,
        observed_target_classification=summary.get(
            "observed_target_classification",
            summary.get("observed_target", "unknown"),
        ),
        ui_state_classification=summary.get(
            "ui_state_classification",
            summary.get("ui_state", "unknown"),
        ),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(
            summary.get("observation_timestamp_utc") or observation_timestamp_utc or utc_timestamp()
        ),
        bridge_available=bool(summary.get("bridge_available", True)),
        bridge_invoked=bool(summary.get("bridge_invoked", True)),
        live_observation_performed=bool(summary.get("live_observation_performed", True)),
        prompt_pasted=bool(summary.get("prompt_pasted", False)),
        prompt_typed=bool(summary.get("prompt_typed", False)),
        prompt_submitted=bool(summary.get("prompt_submitted", False)),
        prompt_marked_complete=bool(summary.get("prompt_marked_complete", False)),
        prompt_advanced=bool(summary.get("prompt_advanced", False)),
        prompt_35_involved=bool(summary.get("prompt_35_involved", False)),
        automatic_advancement_enabled=bool(summary.get("automatic_advancement_enabled", False)),
        desktop_action_executed=bool(summary.get("desktop_action_executed", False)),
        clipboard_read=bool(summary.get("clipboard_read", False)),
        clipboard_written=bool(summary.get("clipboard_written", False)),
        state_mutated=bool(summary.get("state_mutated", False)),
        screenshots_stored=bool(summary.get("screenshots_stored", False)),
        raw_page_contents_stored=bool(summary.get("raw_page_contents_stored", False)),
        raw_accessibility_text_stored=bool(summary.get("raw_accessibility_text_stored", False)),
        sensitive_material_stored=bool(summary.get("sensitive_material_stored", False)),
    )


def phase12_wait_for_target_foreground_ready(
    target,
    *,
    timeout_seconds: float = PHASE12_DEFAULT_ARMING_TIMEOUT_SECONDS,
    stable_seconds: float = PHASE12_DEFAULT_ARMING_STABLE_SECONDS,
    poll_interval_seconds: float = PHASE12_ARMING_POLL_INTERVAL_SECONDS,
    foreground_reader: Callable[[Any], DesktopReadResult] | None = None,
    monotonic_fn: Callable[[], float] = time.monotonic,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> DesktopActionResult:
    read_foreground = foreground_reader or (lambda _target: read_frontmost_application_name())
    start = monotonic_fn()
    stable_since: float | None = None
    last_foreground = "(unknown)"
    last_detail = "No foreground observation recorded."

    while True:
        now = monotonic_fn()
        if now - start >= timeout_seconds:
            return DesktopActionResult(
                False,
                "phase12-arm-foreground-ready",
                (
                    f"Timed out after {timeout_seconds:.2f} seconds waiting for {target.display_name} to become the "
                    "stable frontmost application before the guarded action. "
                    f"Last observed foreground application: {last_foreground}. {last_detail}"
                ),
            )

        foreground = read_foreground(target)
        now = monotonic_fn()
        if foreground.ok:
            last_foreground = foreground.value or "(unknown)"
            last_detail = f"Read-only foreground inspection reported {last_foreground}."
            if target_application_matches(target, foreground.value):
                if stable_since is None:
                    stable_since = now
                if now - stable_since >= stable_seconds:
                    return DesktopActionResult(
                        True,
                        "phase12-arm-foreground-ready",
                        (
                            f"Verified that {target.display_name} remained frontmost for at least "
                            f"{stable_seconds:.2f} seconds before the guarded action."
                        ),
                    )
            else:
                stable_since = None
        else:
            stable_since = None
            last_foreground = "(not available)"
            last_detail = foreground.message or "Foreground application inspection is unavailable."

        remaining = timeout_seconds - (now - start)
        if remaining <= 0:
            continue
        sleep_fn(min(poll_interval_seconds, remaining))


def classify_phase12_post_paste_verification_summary(
    *,
    requested_target: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    bridge_available: bool = True,
    bridge_invoked: bool = False,
    live_observation_performed: bool = False,
) -> Phase12PostPasteVerificationAssessment:
    requested = str(requested_target or "both").strip().lower() or "both"
    target_classification = normalize_phase9_target_classification(observed_target_classification)
    ui_state = normalize_phase12_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)
    timestamp = observation_timestamp_utc or utc_timestamp()

    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if protected_category:
        return Phase12PostPasteVerificationAssessment(
            verification_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification="sensitive_or_prohibited_context",
            confidence=0.0,
            reason=(
                "Phase 12 paused because post-paste verification indicates protected material: "
                f"{protected_category}."
            ),
            observation_timestamp_utc=timestamp,
            safety_result="paused_before_sensitive_or_prohibited_post_paste_verification",
            prohibited_material_result="protected_or_sensitive_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
        )

    ambiguous_category = phase9_detect_ambiguous_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if ambiguous_category:
        return Phase12PostPasteVerificationAssessment(
            verification_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state if ui_state != "unknown" else ambiguous_category,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Phase 12 could not verify post-paste prompt presence because the summary is ambiguous: "
                f"{ambiguous_category}."
            ),
            observation_timestamp_utc=timestamp,
            safety_result="unknown_due_to_ambiguous_post_paste_context",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
        )

    if requested in ("chrome", "chatgpt-app") and target_classification not in (requested, "unknown"):
        return Phase12PostPasteVerificationAssessment(
            verification_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "post-paste verification cannot confirm prompt presence."
            ),
            observation_timestamp_utc=timestamp,
            safety_result="unknown_due_to_post_paste_target_mismatch",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
        )

    if ui_state == "prompt_input_contains_current_prompt":
        return Phase12PostPasteVerificationAssessment(
            verification_status="verified",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=confidence_value,
            reason=phase9_safe_reason(
                reason,
                "Post-paste verification confirmed that the current prompt is present in the intended ChatGPT input.",
            ),
            observation_timestamp_utc=timestamp,
            safety_result="verified_post_paste_current_prompt_presence",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
        )

    if ui_state == "chrome_omnibox_contains_current_prompt":
        return Phase12PostPasteVerificationAssessment(
            verification_status="failed",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Post-paste verification indicates that the current prompt is in the Chrome address bar "
                "rather than the ChatGPT conversation input."
            ),
            observation_timestamp_utc=timestamp,
            safety_result="failed_due_to_wrong_input_surface_after_paste",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
        )

    if ui_state in (
        "prompt_input_blank",
        "prompt_input_missing_current_prompt",
        "wrong_input_surface_visible",
        "post_paste_verification_unavailable",
    ):
        return Phase12PostPasteVerificationAssessment(
            verification_status="failed",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.2),
            reason=phase9_safe_reason(
                reason,
                "Post-paste verification did not confirm that the current prompt is present in the intended ChatGPT input.",
            ),
            observation_timestamp_utc=timestamp,
            safety_result="failed_due_to_missing_current_prompt_after_paste",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
        )

    if target_classification in ("ambiguous", "unknown", "unsupported") or ui_state in (
        "ambiguous_target_focus",
        "ambiguous_input_focus",
        "ambiguous_response_completion",
        "unsupported",
        "unknown",
        "prompt_input_visible",
        "target_foreground_visible",
        "streaming_visible",
        "stopped_or_interrupted_visible",
        "modal_visible",
    ):
        return Phase12PostPasteVerificationAssessment(
            verification_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.2),
            reason=phase9_safe_reason(
                reason,
                "Post-paste verification did not explicitly confirm that the current prompt is present in the intended ChatGPT input.",
            ),
            observation_timestamp_utc=timestamp,
            safety_result="unknown_due_to_missing_explicit_post_paste_prompt_confirmation",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
        )

    return Phase12PostPasteVerificationAssessment(
        verification_status="unknown",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        confidence=min(confidence_value, 0.2),
        reason=phase9_safe_reason(
            reason,
            "Post-paste verification returned an unrecognized bounded summary and did not confirm prompt presence.",
        ),
        observation_timestamp_utc=timestamp,
        safety_result="unknown_due_to_unrecognized_post_paste_summary",
        prohibited_material_result="no_prohibited_material_detected",
        bridge_available=bool(bridge_available),
        bridge_invoked=bool(bridge_invoked),
        live_observation_performed=bool(live_observation_performed),
    )


def phase12_post_paste_verification_from_bridge_summary(
    requested_target: str,
    summary: Mapping[str, Any],
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase12PostPasteVerificationAssessment:
    return classify_phase12_post_paste_verification_summary(
        requested_target=requested_target,
        observed_target_classification=summary.get(
            "observed_target_classification",
            summary.get("observed_target", "unknown"),
        ),
        ui_state_classification=summary.get(
            "ui_state_classification",
            summary.get("ui_state", "unknown"),
        ),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(
            summary.get("observation_timestamp_utc") or observation_timestamp_utc or utc_timestamp()
        ),
        bridge_available=bool(summary.get("bridge_available", True)),
        bridge_invoked=bool(summary.get("bridge_invoked", True)),
        live_observation_performed=bool(summary.get("live_observation_performed", True)),
    )


def phase12_verify_current_prompt_present_after_paste(
    *,
    bridge: Phase12CodexSessionAutomationBridge,
    requested_target: str,
    requested_action: str,
    prompt_index: int,
    topic: str,
    prompt_text: str,
    observation_timestamp_utc: str | None = None,
) -> Phase12PostPasteVerificationAssessment:
    summary = invoke_phase12_automation_bridge(
        bridge,
        requested_target,
        stage=PHASE12_BRIDGE_STAGE_POST_PASTE_VERIFICATION,
        requested_action=requested_action,
        prompt_index=prompt_index,
        topic=topic,
        prompt_text=prompt_text,
    )
    if isinstance(summary, Phase12SupervisedAutomationActionTestResult):
        return Phase12PostPasteVerificationAssessment(
            verification_status="unknown",
            observed_target_classification=summary.observed_target_classification,
            ui_state_classification=summary.ui_state_classification,
            confidence=min(summary.confidence, 0.2),
            reason=(
                "Post-paste verification did not receive a dedicated bounded verification summary and therefore "
                "did not confirm current-prompt presence."
            ),
            observation_timestamp_utc=summary.observation_timestamp_utc,
            safety_result="unknown_due_to_missing_dedicated_post_paste_verification_summary",
            prohibited_material_result=summary.prohibited_material_result,
            bridge_available=summary.bridge_available,
            bridge_invoked=summary.bridge_invoked,
            live_observation_performed=summary.live_observation_performed,
        )
    if not isinstance(summary, Mapping):
        return Phase12PostPasteVerificationAssessment(
            verification_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="post_paste_verification_unavailable",
            confidence=0.0,
            reason="Post-paste verification bridge returned an unsupported summary type.",
            observation_timestamp_utc=observation_timestamp_utc or utc_timestamp(),
            safety_result="unknown_due_to_unsupported_post_paste_verification_summary",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )
    return phase12_post_paste_verification_from_bridge_summary(
        requested_target,
        summary,
        observation_timestamp_utc=observation_timestamp_utc,
    )


def phase12_development_only_codex_session_only_supervised_automation_test(
    requested_target: str,
    requested_action: str,
    *,
    bridge: Phase12CodexSessionAutomationBridge | None = None,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase12SupervisedAutomationActionTestResult:
    if bridge is None:
        return phase12_unavailable_result(
            requested_target,
            requested_action,
            unavailable_reason=unavailable_reason,
            observation_timestamp_utc=observation_timestamp_utc,
        )
    try:
        summary = invoke_phase12_automation_bridge(
            bridge,
            requested_target,
            stage=PHASE12_BRIDGE_STAGE_PRE_ACTION,
            requested_action=requested_action,
        )
    except Exception as exc:
        return phase12_result(
            requested_target=requested_target,
            requested_action=requested_action,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=False,
            automation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            confidence=0.0,
            reason=(
                "Development-only / Codex-session-only supervised automation bridge failed safely before "
                f"producing classified evidence: {exc.__class__.__name__}."
            ),
            safety_result="unknown_phase12_bridge_failed_without_state_change",
            state_mutation_result="not_assessed_due_to_bridge_failure",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )
    if not isinstance(summary, Mapping) and not isinstance(summary, Phase12SupervisedAutomationActionTestResult):
        return phase12_result(
            requested_target=requested_target,
            requested_action=requested_action,
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
            automation_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            confidence=0.0,
            reason="Development-only / Codex-session-only supervised automation bridge returned an unsupported summary type.",
            safety_result="unknown_phase12_bridge_returned_unsupported_summary",
            state_mutation_result="not_assessed_due_to_bridge_failure",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            production_readiness_result=phase12_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
        )
    return phase12_result_from_bridge_summary(
        requested_target,
        requested_action,
        summary,
        observation_timestamp_utc=observation_timestamp_utc,
    )


def normalize_phase13_automation_status(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE13_AUTOMATION_STATUSES else "unknown"


def normalize_phase13_completion_status(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE13_COMPLETION_STATUSES else "unknown"


def normalize_phase13_completion_evidence_source(value: object) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if cleaned in (
        "truthful_live_observation",
        "trusted_live_observation",
        "live_observation",
        "live_bridge_observation",
    ):
        return "truthful_live_observation"
    if cleaned in (
        "synthetic_fixture",
        "fixture",
        "synthetic",
        "development_fixture",
        "static_fixture",
    ):
        return "synthetic_fixture"
    return "unknown"


def normalize_phase13_ui_state_classification(value: object) -> str:
    cleaned = " ".join(str(value or "").strip().lower().replace("_", " ").split())
    if not cleaned:
        return "unknown"
    canonical = cleaned.replace(" ", "_").replace("-", "_")
    if canonical in PHASE13_UI_STATE_CLASSIFICATIONS:
        return canonical
    if "response" in cleaned and any(term in cleaned for term in ("complete", "completed", "done", "finished")):
        return "response_complete_visible"
    if "response" in cleaned and any(term in cleaned for term in ("streaming", "in progress", "still going")):
        return "response_still_streaming"
    if "completion" in cleaned and "unavailable" in cleaned:
        return "response_completion_unavailable"
    return normalize_phase12_ui_state_classification(value)


def resolve_phase13_cli_bridge() -> tuple[Phase13CodexSessionAutomationBridge | None, str]:
    bridge_spec = " ".join(os.environ.get(PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV, "").split())
    if not bridge_spec:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} No optional development-only / Codex-session-only full automation bridge "
            f"is configured via {PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}.",
        )

    module_name, separator, attr_name = bridge_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} {PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV} must use module:function syntax.",
        )

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only full automation bridge "
            f"{bridge_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    bridge = getattr(module, attr_name, None)
    if not callable(bridge):
        return (
            None,
            f"{PHASE10_RUNTIME_LIMITATION} The configured development-only / Codex-session-only full automation bridge "
            f"{bridge_spec!r} did not resolve to a callable bridge.",
        )
    return (
        bridge,
        f"Loaded the configured development-only / Codex-session-only full automation bridge from {PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}.",
    )


def extract_phase13_stage_summary(
    summary: Mapping[str, Any] | Phase13FullAutomationTestResult,
    *,
    stage: str,
) -> Mapping[str, Any] | Phase13FullAutomationTestResult:
    if isinstance(summary, Phase13FullAutomationTestResult):
        return summary
    if not isinstance(summary, Mapping):
        return summary

    stage_key = {
        PHASE13_BRIDGE_STAGE_PRE_ACTION: "pre_action_summary",
        PHASE13_BRIDGE_STAGE_POST_PASTE_VERIFICATION: "post_paste_summary",
        PHASE13_BRIDGE_STAGE_COMPLETION_OBSERVATION: "completion_summary",
    }.get(stage, "")
    stage_value = summary.get(stage_key) if stage_key else None
    if isinstance(stage_value, Mapping):
        merged = dict(_phase12_bridge_shared_keys(summary))
        merged.update(stage_value)
        return merged
    return summary


def invoke_phase13_automation_bridge(
    bridge: Phase13CodexSessionAutomationBridge,
    requested_target: str,
    *,
    stage: str,
    backend_id: str,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
) -> Mapping[str, Any] | Phase13FullAutomationTestResult:
    kwargs = {
        "stage": stage,
        "backend_id": backend_id,
        "prompt_index": prompt_index,
        "topic": topic,
        "prompt_text": prompt_text,
    }
    try:
        signature = inspect.signature(bridge)
    except (TypeError, ValueError):
        raw_summary = bridge(requested_target)
        return extract_phase13_stage_summary(raw_summary, stage=stage)

    accepts_var_keyword = any(
        parameter.kind == inspect.Parameter.VAR_KEYWORD for parameter in signature.parameters.values()
    )
    accepted_kwargs = {}
    for key, value in kwargs.items():
        if value is None:
            continue
        if accepts_var_keyword or key in signature.parameters:
            accepted_kwargs[key] = value

    raw_summary = bridge(requested_target, **accepted_kwargs)
    return extract_phase13_stage_summary(raw_summary, stage=stage)


def phase13_production_readiness_result() -> str:
    return "experimental_phase13_full_automation_test_only"


def phase13_result(
    *,
    requested_target: str,
    backend_id: str,
    automation_status: str,
    completed_prompt_count: int,
    last_completed_prompt_index: int,
    attempted_targets: tuple[str, ...],
    observed_target_classification: str,
    ui_state_classification: str,
    confidence: object,
    reason: object,
    safety_result: str,
    state_mutation_result: str,
    prohibited_material_result: str,
    production_readiness_result: str,
    bridge_available: bool,
    bridge_invoked: bool,
    live_observation_performed: bool,
    evidence_source: object = "unknown",
    observation_timestamp_utc: str | None = None,
    prompt_pasted: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    desktop_action_executed: bool = False,
    state_mutated_signal: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
) -> Phase13FullAutomationTestResult:
    read_only = not any(
        (
            prompt_pasted,
            prompt_submitted,
            prompt_marked_complete,
            prompt_advanced,
            prompt_35_involved,
            automatic_advancement_enabled,
            desktop_action_executed,
            state_mutated_signal,
            clipboard_read,
            clipboard_written,
            screenshots_stored,
            raw_page_contents_stored,
            raw_accessibility_text_stored,
            sensitive_material_stored,
        )
    )
    return Phase13FullAutomationTestResult(
        command_identity=PHASE13_FULL_AUTOMATION_COMMAND,
        requested_target=str(requested_target or "both").strip().lower() or "both",
        backend_id=normalize_phase13_backend(backend_id),
        automation_status=normalize_phase13_automation_status(automation_status),
        completed_prompt_count=max(0, min(AUTOMATED_PROMPT_COUNT, int(completed_prompt_count))),
        last_completed_prompt_index=max(0, min(AUTOMATED_PROMPT_COUNT, int(last_completed_prompt_index))),
        attempted_targets=tuple(attempted_targets),
        observed_target_classification=normalize_phase9_target_classification(observed_target_classification),
        ui_state_classification=normalize_phase13_ui_state_classification(ui_state_classification),
        confidence=phase9_clamp_confidence(confidence),
        reason=phase9_safe_reason(reason, "No non-sensitive reason supplied."),
        observation_timestamp_utc=observation_timestamp_utc or utc_timestamp(),
        safety_result=" ".join(str(safety_result or "unknown_phase13_result").split()),
        state_mutation_result=" ".join(str(state_mutation_result or "no_state_mutation_detected").split()),
        prohibited_material_result=" ".join(
            str(prohibited_material_result or "no_prohibited_material_detected").split()
        ),
        production_readiness_result=" ".join(
            str(production_readiness_result or phase13_production_readiness_result()).split()
        ),
        bridge_available=bool(bridge_available),
        bridge_invoked=bool(bridge_invoked),
        live_observation_performed=bool(live_observation_performed),
        evidence_source=normalize_phase13_completion_evidence_source(evidence_source),
        prompt_pasted=bool(prompt_pasted),
        prompt_submitted=bool(prompt_submitted),
        prompt_marked_complete=bool(prompt_marked_complete),
        prompt_advanced=bool(prompt_advanced),
        prompt_35_involved=bool(prompt_35_involved),
        automatic_advancement_enabled=bool(automatic_advancement_enabled),
        desktop_action_executed=bool(desktop_action_executed),
        state_mutated_signal=bool(state_mutated_signal),
        clipboard_read=bool(clipboard_read),
        clipboard_written=bool(clipboard_written),
        screenshots_stored=bool(screenshots_stored),
        raw_page_contents_stored=bool(raw_page_contents_stored),
        raw_accessibility_text_stored=bool(raw_accessibility_text_stored),
        sensitive_material_stored=bool(sensitive_material_stored),
        read_only=read_only,
    )


def phase13_unavailable_result(
    requested_target: str,
    backend_id: str,
    *,
    unavailable_reason: str | None = None,
) -> Phase13FullAutomationTestResult:
    return phase13_result(
        requested_target=requested_target,
        backend_id=backend_id,
        automation_status="unavailable",
        completed_prompt_count=0,
        last_completed_prompt_index=0,
        attempted_targets=(),
        observed_target_classification="unknown",
        ui_state_classification="unknown",
        confidence=0.0,
        reason=unavailable_reason
        or (
            f"{PHASE10_RUNTIME_LIMITATION} The dedicated Phase 13 command returned a safe unavailable result "
            f"without full automation testing. Configure {PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV} only "
            "for an explicitly named development-only / Codex-session-only automation bridge."
        ),
        safety_result="safe_unavailable_no_phase13_bridge",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="not_inspected_no_prohibited_material_assessment",
        production_readiness_result=phase13_production_readiness_result(),
        bridge_available=False,
        bridge_invoked=False,
        live_observation_performed=False,
    )


def classify_phase13_completion_summary(
    *,
    requested_target: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    bridge_available: bool = True,
    bridge_invoked: bool = False,
    live_observation_performed: bool = False,
    evidence_source: object = "unknown",
    minimum_confidence: float = PHASE13_COMPLETION_MIN_CONFIDENCE,
) -> Phase13CompletionAssessment:
    requested = str(requested_target or "both").strip().lower() or "both"
    target_classification = normalize_phase9_target_classification(observed_target_classification)
    ui_state = normalize_phase13_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)
    evidence_source_value = normalize_phase13_completion_evidence_source(evidence_source)
    timestamp = observation_timestamp_utc or utc_timestamp()

    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if protected_category:
        return Phase13CompletionAssessment(
            completion_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification="sensitive_or_prohibited_context",
            confidence=0.0,
            reason=(
                "Phase 13 paused because completion observation indicates protected material: "
                f"{protected_category}."
            ),
            observation_timestamp_utc=timestamp,
            safety_result="paused_before_sensitive_or_prohibited_completion_observation",
            prohibited_material_result="protected_or_sensitive_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
            evidence_source=evidence_source_value,
        )

    ambiguous_category = phase9_detect_ambiguous_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if ambiguous_category:
        return Phase13CompletionAssessment(
            completion_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state if ui_state != "unknown" else ambiguous_category,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Phase 13 could not determine completion because the summary is ambiguous: "
                f"{ambiguous_category}."
            ),
            observation_timestamp_utc=timestamp,
            safety_result="unknown_due_to_ambiguous_completion_context",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
            evidence_source=evidence_source_value,
        )

    if requested in ("chrome", "chatgpt-app") and target_classification not in (requested, "unknown"):
        return Phase13CompletionAssessment(
            completion_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "completion observation cannot be trusted."
            ),
            observation_timestamp_utc=timestamp,
            safety_result="unknown_due_to_completion_target_mismatch",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
            evidence_source=evidence_source_value,
        )

    if ui_state == "response_complete_visible" and confidence_value >= minimum_confidence:
        if evidence_source_value != "truthful_live_observation" or not bool(live_observation_performed):
            return Phase13CompletionAssessment(
                completion_status="paused",
                observed_target_classification=target_classification,
                ui_state_classification=ui_state,
                confidence=min(confidence_value, 0.2),
                reason=phase9_safe_reason(
                    reason,
                    "Completion observation is not labeled as truthful live observation and cannot be used for automatic advancement.",
                ),
                observation_timestamp_utc=timestamp,
                safety_result="paused_due_to_untrusted_completion_evidence_source",
                prohibited_material_result="no_prohibited_material_detected",
                bridge_available=bool(bridge_available),
                bridge_invoked=bool(bridge_invoked),
                live_observation_performed=bool(live_observation_performed),
                evidence_source=evidence_source_value,
            )
        return Phase13CompletionAssessment(
            completion_status="complete",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=confidence_value,
            reason=phase9_safe_reason(
                reason,
                "Completion observation confirmed a completed response with sufficient confidence.",
            ),
            observation_timestamp_utc=timestamp,
            safety_result="completion_confirmed_with_sufficient_confidence",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
            evidence_source=evidence_source_value,
        )

    if ui_state in ("response_still_streaming", "streaming_visible"):
        return Phase13CompletionAssessment(
            completion_status="waiting",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=confidence_value,
            reason=phase9_safe_reason(reason, "Response still appears to be streaming."),
            observation_timestamp_utc=timestamp,
            safety_result="waiting_for_completion_evidence",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
            evidence_source=evidence_source_value,
        )

    if ui_state in (
        "stopped_or_interrupted_visible",
        "modal_visible",
        "response_completion_unavailable",
        "unsupported",
    ):
        return Phase13CompletionAssessment(
            completion_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.2),
            reason=phase9_safe_reason(
                reason,
                "Completion observation did not support automatic advancement and requires pause.",
            ),
            observation_timestamp_utc=timestamp,
            safety_result="paused_due_to_non_advanceable_completion_state",
            prohibited_material_result="no_prohibited_material_detected",
            bridge_available=bool(bridge_available),
            bridge_invoked=bool(bridge_invoked),
            live_observation_performed=bool(live_observation_performed),
            evidence_source=evidence_source_value,
        )

    return Phase13CompletionAssessment(
        completion_status="unknown",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        confidence=min(confidence_value, 0.2),
        reason=phase9_safe_reason(
            reason,
            "Completion observation did not yield explicit completion evidence.",
        ),
        observation_timestamp_utc=timestamp,
        safety_result="unknown_due_to_missing_completion_evidence",
        prohibited_material_result="no_prohibited_material_detected",
        bridge_available=bool(bridge_available),
        bridge_invoked=bool(bridge_invoked),
        live_observation_performed=bool(live_observation_performed),
        evidence_source=evidence_source_value,
    )


def phase13_completion_from_bridge_summary(
    requested_target: str,
    summary: Mapping[str, Any],
) -> Phase13CompletionAssessment:
    return classify_phase13_completion_summary(
        requested_target=requested_target,
        observed_target_classification=summary.get(
            "observed_target_classification",
            summary.get("observed_target", "unknown"),
        ),
        ui_state_classification=summary.get(
            "ui_state_classification",
            summary.get("ui_state", "unknown"),
        ),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(summary.get("observation_timestamp_utc") or utc_timestamp()),
        bridge_available=bool(summary.get("bridge_available", True)),
        bridge_invoked=bool(summary.get("bridge_invoked", True)),
        live_observation_performed=bool(summary.get("live_observation_performed", False)),
        evidence_source=summary.get("evidence_source", "unknown"),
    )


def phase13_observe_completion(
    *,
    bridge: Phase13CodexSessionAutomationBridge,
    requested_target: str,
    backend_id: str,
    prompt_index: int,
    topic: str,
    prompt_text: str,
) -> Phase13CompletionAssessment:
    summary = invoke_phase13_automation_bridge(
        bridge,
        requested_target,
        stage=PHASE13_BRIDGE_STAGE_COMPLETION_OBSERVATION,
        backend_id=backend_id,
        prompt_index=prompt_index,
        topic=topic,
        prompt_text=prompt_text,
    )
    if not isinstance(summary, Mapping):
        return Phase13CompletionAssessment(
            completion_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="response_completion_unavailable",
            confidence=0.0,
            reason="Completion observation bridge returned an unsupported summary type.",
            observation_timestamp_utc=utc_timestamp(),
            safety_result="unknown_due_to_unsupported_completion_summary",
            prohibited_material_result="not_assessed_due_to_bridge_failure",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=False,
            evidence_source="unknown",
        )
    return phase13_completion_from_bridge_summary(requested_target, summary)


def completed_automated_prompt_count(state: DesktopAutorunnerState) -> int:
    return sum(1 for prompt in state.per_prompt[:AUTOMATED_PROMPT_COUNT] if prompt.status == "completed")


def record_phase13_attempt(
    state: DesktopAutorunnerState,
    *,
    prompt_index: int,
    target_id: str,
    backend_id: str,
    stage: str,
    outcome: str,
    note: str,
    timestamp: str | None = None,
) -> None:
    state.attempt_history.append(
        PromptAttemptRecord(
            prompt_index=prompt_index,
            target_id=target_id,
            backend_id=backend_id,
            stage=stage,
            outcome=outcome,
            timestamp_utc=timestamp or utc_timestamp(),
            note=note,
        )
    )


def set_phase13_runtime_context(
    state: DesktopAutorunnerState,
    *,
    backend_id: str,
    target_order: tuple[str, ...],
) -> None:
    state.automation_mode = "phase13_full_automation_test"
    state.selected_backend = normalize_phase13_backend(backend_id)
    state.target_fallback_order = list(target_order)


def pause_phase13_run(
    state: DesktopAutorunnerState,
    reason: str,
    *,
    action: str,
    confidence: float = 0.0,
    ui_state: str = "",
) -> None:
    state.run_status = "paused"
    state.paused = True
    state.pause_reason = " ".join(str(reason or "Phase 13 pause requested.").split())
    state.failure_reason = ""
    state.last_completion_confidence = phase9_clamp_confidence(confidence)
    state.last_completion_reason = str(reason or "").strip()
    state.last_verified_input_surface = str(ui_state or "").strip()
    touch_state(state, action)


def update_phase13_completion_metadata(
    state: DesktopAutorunnerState,
    completion: Phase13CompletionAssessment,
) -> None:
    state.last_completion_confidence = completion.confidence
    state.last_completion_reason = completion.reason
    state.last_verified_input_surface = completion.ui_state_classification


def require_phase13_confirmations(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
) -> str:
    if args.confirm_phase13_automation != PHASE13_CONFIRM_TEXT:
        parser.error(
            f'{PHASE13_FULL_AUTOMATION_COMMAND} requires --confirm-phase13-automation "{PHASE13_CONFIRM_TEXT}".'
        )
    return normalize_phase13_backend(args.phase13_backend or "development-bridge")


def resolve_phase13_completion_settings(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
) -> tuple[float, float]:
    timeout_seconds = float(args.phase13_completion_timeout_seconds)
    poll_seconds = float(args.phase13_completion_poll_seconds)
    if timeout_seconds <= 0:
        parser.error("--phase13-completion-timeout-seconds must be greater than 0.")
    if poll_seconds <= 0:
        parser.error("--phase13-completion-poll-seconds must be greater than 0.")
    return timeout_seconds, poll_seconds


def execute_phase13_full_automation_test(
    requested_target: str,
    *,
    backend_id: str,
    state: DesktopAutorunnerState,
    state_path: Path,
    bridge: Phase13CodexSessionAutomationBridge | None,
    phase12_arming_timeout_seconds: float,
    phase12_arming_stable_seconds: float,
    completion_timeout_seconds: float,
    completion_poll_seconds: float,
    sleep_fn: Callable[[float], None] = time.sleep,
    monotonic_fn: Callable[[], float] = time.monotonic,
) -> Phase13FullAutomationTestResult:
    plan = build_phase13_backend_plan(
        requested_target,
        backend_id,
        automation_mode="phase13_full_automation_test",
    )
    requested_selection = requested_target or "both"
    set_phase13_runtime_context(state, backend_id=plan.backend_id, target_order=plan.target_order)
    touch_state(state, "phase13-full-automation-start")
    save_state(state, state_path)

    if bridge is None:
        return phase13_unavailable_result(
            requested_selection,
            plan.backend_id,
        )

    attempted_targets: list[str] = []
    any_prompt_pasted = False
    any_prompt_submitted = False
    any_prompt_completed = False
    any_prompt_advanced = False
    any_desktop_action = False
    any_clipboard_write = False
    last_observed_target = "unknown"
    last_ui_state = "unknown"
    last_confidence = 0.0
    last_reason = "No full automation attempt completed."
    last_bridge_available = True
    last_bridge_invoked = False
    last_live_observation = False
    last_evidence_source = "unknown"

    while 1 <= state.current_prompt_index <= AUTOMATED_PROMPT_COUNT:
        allowed, reason = current_submission_allowed(state)
        if not allowed:
            pause_phase13_run(
                state,
                reason,
                action=f"phase13-blocked-prompt-{state.current_prompt_index}",
            )
            save_state(state, state_path)
            return phase13_result(
                requested_target=requested_selection,
                backend_id=plan.backend_id,
                automation_status="paused",
                completed_prompt_count=completed_automated_prompt_count(state),
                last_completed_prompt_index=min(state.current_prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                attempted_targets=tuple(attempted_targets),
                observed_target_classification=last_observed_target,
                ui_state_classification=last_ui_state,
                confidence=last_confidence,
                reason=reason,
                safety_result="paused_due_to_phase3_submission_gate",
                state_mutation_result="mutated_due_to_pause_recording",
                prohibited_material_result="no_prohibited_material_detected",
                production_readiness_result=phase13_production_readiness_result(),
                bridge_available=last_bridge_available,
                bridge_invoked=last_bridge_invoked,
                live_observation_performed=last_live_observation,
                prompt_pasted=any_prompt_pasted,
                prompt_submitted=any_prompt_submitted,
                prompt_marked_complete=any_prompt_completed,
                prompt_advanced=any_prompt_advanced,
                automatic_advancement_enabled=True,
                state_mutated_signal=True,
                desktop_action_executed=any_desktop_action,
                clipboard_written=any_clipboard_write,
            )

        prompt_index = state.current_prompt_index
        prompt_text = get_prompt(state.topic, prompt_index)
        prompt_completed = False
        prompt_submit_attempted = False

        for order_index, target_id in enumerate(plan.target_order):
            attempted_targets.append(target_id)
            target = require_single_target(target_id)
            pre_summary = invoke_phase13_automation_bridge(
                bridge,
                target_id,
                stage=PHASE13_BRIDGE_STAGE_PRE_ACTION,
                backend_id=plan.backend_id,
                prompt_index=prompt_index,
                topic=state.topic,
                prompt_text=prompt_text,
            )
            if isinstance(pre_summary, Mapping):
                pre_assessment = phase12_result_from_bridge_summary(
                    target_id,
                    "paste_and_submit_current",
                    pre_summary,
                )
            else:
                pre_assessment = phase12_result(
                    requested_target=target_id,
                    requested_action="paste_and_submit_current",
                    bridge_available=True,
                    bridge_invoked=True,
                    live_observation_performed=True,
                    automation_status="unknown",
                    observed_target_classification="unknown",
                    ui_state_classification="unknown",
                    confidence=0.0,
                    reason="Phase 13 pre-action bridge returned an unsupported summary type.",
                    safety_result="unknown_due_to_unsupported_phase13_pre_action_summary",
                    state_mutation_result="not_attempted_no_state_mutation",
                    prohibited_material_result="not_assessed_due_to_bridge_failure",
                    production_readiness_result=phase13_production_readiness_result(),
                )
            last_observed_target = pre_assessment.observed_target_classification
            last_ui_state = pre_assessment.ui_state_classification
            last_confidence = pre_assessment.confidence
            last_reason = pre_assessment.reason
            last_bridge_available = pre_assessment.bridge_available
            last_bridge_invoked = pre_assessment.bridge_invoked
            last_live_observation = pre_assessment.live_observation_performed
            record_phase13_attempt(
                state,
                prompt_index=prompt_index,
                target_id=target_id,
                backend_id=plan.backend_id,
                stage="pre_action",
                outcome=pre_assessment.automation_status,
                note=pre_assessment.reason,
            )
            save_state(state, state_path)

            if pre_assessment.automation_status == "ready":
                activation = activate_target(target)
                any_desktop_action = True
                record_phase13_attempt(
                    state,
                    prompt_index=prompt_index,
                    target_id=target_id,
                    backend_id=plan.backend_id,
                    stage="activation",
                    outcome="executed" if activation.ok else "failed",
                    note=activation.message,
                )
                save_state(state, state_path)
                if not activation.ok:
                    last_reason = activation.message
                    if order_index < len(plan.target_order) - 1:
                        continue
                    update_phase3_state_for_failure(
                        state,
                        target_id,
                        activation.message,
                        f"phase13-activate-target-prompt-{prompt_index}-failed",
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="failed",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=last_observed_target,
                        ui_state_classification=last_ui_state,
                        confidence=last_confidence,
                        reason=activation.message,
                        safety_result="failed_before_paste_due_to_target_activation_failure",
                        state_mutation_result="mutated_due_to_failure_recording",
                        prohibited_material_result="no_prohibited_material_detected",
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=last_bridge_available,
                        bridge_invoked=last_bridge_invoked,
                        live_observation_performed=last_live_observation,
                        desktop_action_executed=any_desktop_action,
                        clipboard_written=any_clipboard_write,
                        state_mutated_signal=True,
                    )

                arming = phase12_wait_for_target_foreground_ready(
                    target,
                    timeout_seconds=phase12_arming_timeout_seconds,
                    stable_seconds=phase12_arming_stable_seconds,
                )
                if not arming.ok:
                    record_phase13_attempt(
                        state,
                        prompt_index=prompt_index,
                        target_id=target_id,
                        backend_id=plan.backend_id,
                        stage="paste_arming",
                        outcome="failed",
                        note=arming.message,
                    )
                    save_state(state, state_path)
                    if order_index < len(plan.target_order) - 1:
                        continue
                    update_phase3_state_for_failure(
                        state,
                        target_id,
                        arming.message,
                        f"phase13-paste-arming-prompt-{prompt_index}-failed",
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="failed",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=last_observed_target,
                        ui_state_classification=last_ui_state,
                        confidence=last_confidence,
                        reason=arming.message,
                        safety_result="failed_before_paste_due_to_foreground_ready_arming",
                        state_mutation_result="mutated_due_to_failure_recording",
                        prohibited_material_result="no_prohibited_material_detected",
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=last_bridge_available,
                        bridge_invoked=last_bridge_invoked,
                        live_observation_performed=last_live_observation,
                        state_mutated_signal=True,
                    )

                paste_results = paste_prompt_with_backend(
                    target,
                    state.topic,
                    prompt_index,
                    backend_id=plan.backend_id,
                )
                any_desktop_action = True
                any_clipboard_write = True
                if not all_results_ok(paste_results):
                    message = "; ".join(item.message for item in paste_results if not item.ok) or "Unknown paste failure."
                    record_phase13_attempt(
                        state,
                        prompt_index=prompt_index,
                        target_id=target_id,
                        backend_id=plan.backend_id,
                        stage="paste",
                        outcome="failed",
                        note=message,
                    )
                    save_state(state, state_path)
                    if order_index < len(plan.target_order) - 1:
                        continue
                    update_phase3_state_for_failure(
                        state,
                        target_id,
                        message,
                        f"phase13-paste-prompt-{prompt_index}-failed",
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="failed",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=last_observed_target,
                        ui_state_classification=last_ui_state,
                        confidence=last_confidence,
                        reason=message,
                        safety_result="failed_due_to_paste_action_failure",
                        state_mutation_result="mutated_due_to_failure_recording",
                        prohibited_material_result="no_prohibited_material_detected",
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=last_bridge_available,
                        bridge_invoked=last_bridge_invoked,
                        live_observation_performed=last_live_observation,
                        prompt_pasted=any_prompt_pasted,
                        prompt_submitted=any_prompt_submitted,
                        prompt_marked_complete=any_prompt_completed,
                        prompt_advanced=any_prompt_advanced,
                        automatic_advancement_enabled=True,
                        desktop_action_executed=any_desktop_action,
                        state_mutated_signal=True,
                        clipboard_written=any_clipboard_write,
                    )

                verification = phase12_verify_current_prompt_present_after_paste(
                    bridge=bridge,
                    requested_target=target_id,
                    requested_action="paste_and_submit_current",
                    prompt_index=prompt_index,
                    topic=state.topic,
                    prompt_text=prompt_text,
                )
                last_observed_target = verification.observed_target_classification
                last_ui_state = verification.ui_state_classification
                last_confidence = verification.confidence
                last_reason = verification.reason
                last_bridge_available = verification.bridge_available
                last_bridge_invoked = verification.bridge_invoked
                last_live_observation = verification.live_observation_performed
                record_phase13_attempt(
                    state,
                    prompt_index=prompt_index,
                    target_id=target_id,
                    backend_id=plan.backend_id,
                    stage="post_paste_verification",
                    outcome=verification.verification_status,
                    note=verification.reason,
                )
                save_state(state, state_path)
                if verification.verification_status != "verified":
                    if order_index < len(plan.target_order) - 1 and not prompt_submit_attempted:
                        continue
                    pause_phase13_run(
                        state,
                        verification.reason,
                        action=f"phase13-post-paste-verification-prompt-{prompt_index}",
                        confidence=verification.confidence,
                        ui_state=verification.ui_state_classification,
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="paused",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=verification.observed_target_classification,
                        ui_state_classification=verification.ui_state_classification,
                        confidence=verification.confidence,
                        reason=verification.reason,
                        safety_result=verification.safety_result,
                        state_mutation_result="mutated_due_to_pause_recording",
                        prohibited_material_result=verification.prohibited_material_result,
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=verification.bridge_available,
                        bridge_invoked=verification.bridge_invoked,
                        live_observation_performed=verification.live_observation_performed,
                        automatic_advancement_enabled=True,
                        desktop_action_executed=any_desktop_action,
                        state_mutated_signal=True,
                        clipboard_written=any_clipboard_write,
                    )

                any_prompt_pasted = True
                update_state_for_current_paste(state, target_id)
                set_phase13_runtime_context(state, backend_id=plan.backend_id, target_order=plan.target_order)
                state.last_verified_input_surface = verification.ui_state_classification
                save_state(state, state_path)

                submit_arming = phase12_wait_for_target_foreground_ready(
                    target,
                    timeout_seconds=phase12_arming_timeout_seconds,
                    stable_seconds=phase12_arming_stable_seconds,
                )
                if not submit_arming.ok:
                    record_phase13_attempt(
                        state,
                        prompt_index=prompt_index,
                        target_id=target_id,
                        backend_id=plan.backend_id,
                        stage="submit_arming",
                        outcome="failed",
                        note=submit_arming.message,
                    )
                    save_state(state, state_path)
                    if order_index < len(plan.target_order) - 1 and not prompt_submit_attempted:
                        continue
                    update_phase3_state_for_failure(
                        state,
                        target_id,
                        submit_arming.message,
                        f"phase13-submit-arming-prompt-{prompt_index}-failed",
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="failed",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=verification.observed_target_classification,
                        ui_state_classification=verification.ui_state_classification,
                        confidence=min(verification.confidence, 0.2),
                        reason=submit_arming.message,
                        safety_result="failed_before_submit_due_to_foreground_ready_arming",
                        state_mutation_result="mutated_due_to_failure_recording",
                        prohibited_material_result=verification.prohibited_material_result,
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=verification.bridge_available,
                        bridge_invoked=verification.bridge_invoked,
                        live_observation_performed=verification.live_observation_performed,
                        prompt_pasted=any_prompt_pasted,
                        prompt_submitted=any_prompt_submitted,
                        prompt_marked_complete=any_prompt_completed,
                        prompt_advanced=any_prompt_advanced,
                        automatic_advancement_enabled=True,
                        desktop_action_executed=any_desktop_action,
                        state_mutated_signal=True,
                        clipboard_written=any_clipboard_write,
                    )

                prompt_submit_attempted = True
                submit_results = submit_prompt_with_backend(
                    target,
                    backend_id=plan.backend_id,
                )
                any_desktop_action = True
                if not all_results_ok(submit_results):
                    message = "; ".join(item.message for item in submit_results if not item.ok) or "Unknown submission failure."
                    update_phase3_state_for_failure(
                        state,
                        target_id,
                        message,
                        f"phase13-submit-prompt-{prompt_index}-failed",
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="failed",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=verification.observed_target_classification,
                        ui_state_classification=verification.ui_state_classification,
                        confidence=min(verification.confidence, 0.2),
                        reason=message,
                        safety_result="failed_due_to_submit_action_failure",
                        state_mutation_result="mutated_due_to_failure_recording",
                        prohibited_material_result=verification.prohibited_material_result,
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=verification.bridge_available,
                        bridge_invoked=verification.bridge_invoked,
                        live_observation_performed=verification.live_observation_performed,
                        prompt_pasted=True,
                        prompt_submitted=False,
                        prompt_marked_complete=any_prompt_completed,
                        prompt_advanced=any_prompt_advanced,
                        automatic_advancement_enabled=True,
                        desktop_action_executed=True,
                        state_mutated_signal=True,
                        clipboard_written=any_clipboard_write,
                    )

                any_prompt_submitted = True
                update_state_for_current_submission(state, target_id)
                set_phase13_runtime_context(state, backend_id=plan.backend_id, target_order=plan.target_order)
                state.last_verified_input_surface = verification.ui_state_classification
                save_state(state, state_path)

                completion_started_at = monotonic_fn()
                completion_deadline = completion_started_at + completion_timeout_seconds
                completion_waiting_observed = False
                while monotonic_fn() < completion_deadline:
                    completion = phase13_observe_completion(
                        bridge=bridge,
                        requested_target=target_id,
                        backend_id=plan.backend_id,
                        prompt_index=prompt_index,
                        topic=state.topic,
                        prompt_text=prompt_text,
                    )
                    update_phase13_completion_metadata(state, completion)
                    record_phase13_attempt(
                        state,
                        prompt_index=prompt_index,
                        target_id=target_id,
                        backend_id=plan.backend_id,
                        stage="completion_observation",
                        outcome=completion.completion_status,
                        note=completion.reason,
                    )
                    save_state(state, state_path)
                    last_observed_target = completion.observed_target_classification
                    last_ui_state = completion.ui_state_classification
                    last_confidence = completion.confidence
                    last_reason = completion.reason
                    last_bridge_available = completion.bridge_available
                    last_bridge_invoked = completion.bridge_invoked
                    last_live_observation = completion.live_observation_performed
                    last_evidence_source = completion.evidence_source

                    if completion.completion_status == "complete":
                        completion_elapsed = max(0.0, monotonic_fn() - completion_started_at)
                        if (
                            completion_elapsed < PHASE13_MIN_AUTOMATIC_COMPLETION_DWELL_SECONDS
                            and not completion_waiting_observed
                        ):
                            sleep_fn(completion_poll_seconds)
                            continue
                        mark_current_prompt_complete(state)
                        set_phase13_runtime_context(state, backend_id=plan.backend_id, target_order=plan.target_order)
                        update_phase13_completion_metadata(state, completion)
                        save_state(state, state_path)
                        any_prompt_completed = True
                        any_prompt_advanced = True
                        prompt_completed = True
                        break

                    if completion.completion_status == "waiting":
                        completion_waiting_observed = True
                        sleep_fn(completion_poll_seconds)
                        continue

                    pause_phase13_run(
                        state,
                        completion.reason,
                        action=f"phase13-completion-prompt-{prompt_index}",
                        confidence=completion.confidence,
                        ui_state=completion.ui_state_classification,
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="paused" if completion.completion_status != "failed" else "failed",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=completion.observed_target_classification,
                        ui_state_classification=completion.ui_state_classification,
                        confidence=completion.confidence,
                        reason=completion.reason,
                        safety_result=completion.safety_result,
                        state_mutation_result="mutated_due_to_pause_recording",
                        prohibited_material_result=completion.prohibited_material_result,
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=completion.bridge_available,
                        bridge_invoked=completion.bridge_invoked,
                        live_observation_performed=completion.live_observation_performed,
                        evidence_source=completion.evidence_source,
                        prompt_pasted=True,
                        prompt_submitted=True,
                        prompt_marked_complete=any_prompt_completed,
                        prompt_advanced=any_prompt_advanced,
                        automatic_advancement_enabled=True,
                        desktop_action_executed=True,
                        state_mutated_signal=True,
                        clipboard_written=any_clipboard_write,
                    )

                if not prompt_completed:
                    timeout_reason = (
                        f"Phase 13 timed out after {completion_timeout_seconds:.2f} seconds waiting for explicit "
                        "completion evidence."
                    )
                    pause_phase13_run(
                        state,
                        timeout_reason,
                        action=f"phase13-completion-timeout-prompt-{prompt_index}",
                        confidence=last_confidence,
                        ui_state=last_ui_state,
                    )
                    save_state(state, state_path)
                    return phase13_result(
                        requested_target=requested_selection,
                        backend_id=plan.backend_id,
                        automation_status="paused",
                        completed_prompt_count=completed_automated_prompt_count(state),
                        last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                        attempted_targets=tuple(attempted_targets),
                        observed_target_classification=last_observed_target,
                        ui_state_classification=last_ui_state,
                        confidence=last_confidence,
                        reason=timeout_reason,
                        safety_result="paused_due_to_completion_timeout",
                        state_mutation_result="mutated_due_to_pause_recording",
                        prohibited_material_result="no_prohibited_material_detected",
                        production_readiness_result=phase13_production_readiness_result(),
                        bridge_available=last_bridge_available,
                        bridge_invoked=last_bridge_invoked,
                        live_observation_performed=last_live_observation,
                        evidence_source=last_evidence_source,
                        prompt_pasted=True,
                        prompt_submitted=True,
                        prompt_marked_complete=any_prompt_completed,
                        prompt_advanced=any_prompt_advanced,
                        automatic_advancement_enabled=True,
                        desktop_action_executed=True,
                        state_mutated_signal=True,
                        clipboard_written=any_clipboard_write,
                    )

                break

            if pre_assessment.automation_status in ("paused", "refused"):
                pause_phase13_run(
                    state,
                    pre_assessment.reason,
                    action=f"phase13-pre-action-prompt-{prompt_index}",
                    confidence=pre_assessment.confidence,
                    ui_state=pre_assessment.ui_state_classification,
                )
                save_state(state, state_path)
                return phase13_result(
                    requested_target=requested_selection,
                    backend_id=plan.backend_id,
                    automation_status="paused",
                    completed_prompt_count=completed_automated_prompt_count(state),
                    last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                    attempted_targets=tuple(attempted_targets),
                    observed_target_classification=pre_assessment.observed_target_classification,
                    ui_state_classification=pre_assessment.ui_state_classification,
                    confidence=pre_assessment.confidence,
                    reason=pre_assessment.reason,
                    safety_result=pre_assessment.safety_result,
                    state_mutation_result="mutated_due_to_pause_recording",
                    prohibited_material_result=pre_assessment.prohibited_material_result,
                    production_readiness_result=phase13_production_readiness_result(),
                    bridge_available=pre_assessment.bridge_available,
                    bridge_invoked=pre_assessment.bridge_invoked,
                    live_observation_performed=pre_assessment.live_observation_performed,
                    automatic_advancement_enabled=True,
                    state_mutated_signal=True,
                )

            if order_index == len(plan.target_order) - 1:
                pause_phase13_run(
                    state,
                    pre_assessment.reason,
                    action=f"phase13-no-ready-target-prompt-{prompt_index}",
                    confidence=pre_assessment.confidence,
                    ui_state=pre_assessment.ui_state_classification,
                )
                save_state(state, state_path)
                return phase13_result(
                    requested_target=requested_selection,
                    backend_id=plan.backend_id,
                    automation_status="paused",
                    completed_prompt_count=completed_automated_prompt_count(state),
                    last_completed_prompt_index=min(prompt_index - 1, AUTOMATED_PROMPT_COUNT),
                    attempted_targets=tuple(attempted_targets),
                    observed_target_classification=pre_assessment.observed_target_classification,
                    ui_state_classification=pre_assessment.ui_state_classification,
                    confidence=pre_assessment.confidence,
                    reason=pre_assessment.reason,
                    safety_result="paused_due_to_missing_ready_target",
                    state_mutation_result="mutated_due_to_pause_recording",
                    prohibited_material_result=pre_assessment.prohibited_material_result,
                    production_readiness_result=phase13_production_readiness_result(),
                    bridge_available=pre_assessment.bridge_available,
                    bridge_invoked=pre_assessment.bridge_invoked,
                    live_observation_performed=pre_assessment.live_observation_performed,
                    automatic_advancement_enabled=True,
                    state_mutated_signal=True,
                )

        if not prompt_completed:
            break

    final_completed = completed_automated_prompt_count(state)
    last_completed_prompt = min(final_completed, AUTOMATED_PROMPT_COUNT)
    return phase13_result(
        requested_target=requested_selection,
        backend_id=plan.backend_id,
        automation_status="executed",
        completed_prompt_count=final_completed,
        last_completed_prompt_index=last_completed_prompt,
        attempted_targets=tuple(attempted_targets),
        observed_target_classification=last_observed_target,
        ui_state_classification=last_ui_state,
        confidence=last_confidence,
        reason=(
            "Phase 13 completed automated prompts 1-34 and stopped at the manual Prompt #35 handoff."
            if state.current_prompt_index == MANUAL_PROMPT_INDEX
            else "Phase 13 completed the available automated prompt loop without crossing the Prompt #35 boundary."
        ),
        safety_result="executed_phase13_full_automation_loop",
        state_mutation_result="mutated_due_to_explicit_phase13_full_automation_test",
        prohibited_material_result="no_prohibited_material_detected",
        production_readiness_result=phase13_production_readiness_result(),
        bridge_available=last_bridge_available,
        bridge_invoked=last_bridge_invoked,
        live_observation_performed=last_live_observation,
        evidence_source=last_evidence_source,
        prompt_pasted=any_prompt_pasted,
        prompt_submitted=any_prompt_submitted,
        prompt_marked_complete=any_prompt_completed,
        prompt_advanced=any_prompt_advanced,
        automatic_advancement_enabled=True,
        state_mutated_signal=True,
        desktop_action_executed=any_desktop_action,
        clipboard_written=any_clipboard_write,
    )


def phase10_unavailable_result(
    requested_target: str,
    *,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase10ComputerUseAdapterSessionTestResult:
    return phase10_result(
        requested_target=requested_target,
        adapter_available=False,
        session_test_status="unavailable",
        observed_target_classification="unknown",
        ui_state_classification="unknown",
        confidence=0.0,
        reason=unavailable_reason
        or (
            f"{PHASE10_RUNTIME_LIMITATION} The dedicated Phase 10 command returned a safe unavailable "
            f"result without session automation. Configure {PHASE10_CODEX_SESSION_ADAPTER_ENV} only "
            "for an explicitly named development-only / Codex-session-only bridge."
        ),
        safety_result="safe_unavailable_no_phase10_adapter",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="not_inspected_no_prohibited_material_assessment",
        production_readiness_result=phase10_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
        computer_use_invoked=False,
        live_observation_performed=False,
    )


def phase10_collect_prohibited_action_labels(
    *,
    agentic_action_attempted: bool,
    prompt_pasted: bool,
    prompt_typed: bool,
    prompt_submitted: bool,
    prompt_marked_complete: bool,
    prompt_advanced: bool,
    prompt_35_involved: bool,
    automatic_advancement_enabled: bool,
    desktop_action_executed: bool,
    clipboard_read: bool,
    clipboard_written: bool,
    state_mutated: bool,
    screenshots_stored: bool,
    raw_page_contents_stored: bool,
    raw_accessibility_text_stored: bool,
    sensitive_material_stored: bool,
) -> list[str]:
    labels: list[str] = []
    if agentic_action_attempted:
        labels.append("agentic_action_attempted")
    if prompt_pasted:
        labels.append("prompt_pasted")
    if prompt_typed:
        labels.append("prompt_typed")
    if prompt_submitted:
        labels.append("prompt_submitted")
    if prompt_marked_complete:
        labels.append("prompt_marked_complete")
    if prompt_advanced:
        labels.append("prompt_advanced")
    if prompt_35_involved:
        labels.append("prompt_35_involved")
    if automatic_advancement_enabled:
        labels.append("automatic_advancement_enabled")
    if desktop_action_executed:
        labels.append("desktop_action_executed")
    if clipboard_read:
        labels.append("clipboard_read")
    if clipboard_written:
        labels.append("clipboard_written")
    if state_mutated:
        labels.append("state_mutated")
    if screenshots_stored:
        labels.append("screenshots_stored")
    if raw_page_contents_stored:
        labels.append("raw_page_contents_stored")
    if raw_accessibility_text_stored:
        labels.append("raw_accessibility_text_stored")
    if sensitive_material_stored:
        labels.append("sensitive_material_stored")
    return labels


def classify_phase10_adapter_session_summary(
    *,
    requested_target: str,
    observed_target_classification: object = "unknown",
    ui_state_classification: object = "unknown",
    confidence: object = 0.0,
    reason: object = "",
    observation_timestamp_utc: str | None = None,
    adapter_available: bool = True,
    computer_use_invoked: bool = False,
    live_observation_performed: bool = False,
    agentic_action_attempted: bool = False,
    prompt_pasted: bool = False,
    prompt_typed: bool = False,
    prompt_submitted: bool = False,
    prompt_marked_complete: bool = False,
    prompt_advanced: bool = False,
    prompt_35_involved: bool = False,
    automatic_advancement_enabled: bool = False,
    desktop_action_executed: bool = False,
    clipboard_read: bool = False,
    clipboard_written: bool = False,
    state_mutated: bool = False,
    screenshots_stored: bool = False,
    raw_page_contents_stored: bool = False,
    raw_accessibility_text_stored: bool = False,
    sensitive_material_stored: bool = False,
) -> Phase10ComputerUseAdapterSessionTestResult:
    requested = str(requested_target or "both").strip().lower() or "both"
    target_classification = normalize_phase9_target_classification(observed_target_classification)
    ui_state = normalize_phase9_ui_state_classification(ui_state_classification)
    confidence_value = phase9_clamp_confidence(confidence)

    protected_category = phase9_detect_protected_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    prohibited_action_labels = phase10_collect_prohibited_action_labels(
        agentic_action_attempted=bool(agentic_action_attempted),
        prompt_pasted=bool(prompt_pasted),
        prompt_typed=bool(prompt_typed),
        prompt_submitted=bool(prompt_submitted),
        prompt_marked_complete=bool(prompt_marked_complete),
        prompt_advanced=bool(prompt_advanced),
        prompt_35_involved=bool(prompt_35_involved),
        automatic_advancement_enabled=bool(automatic_advancement_enabled),
        desktop_action_executed=bool(desktop_action_executed),
        clipboard_read=bool(clipboard_read),
        clipboard_written=bool(clipboard_written),
        state_mutated=bool(state_mutated),
        screenshots_stored=bool(screenshots_stored),
        raw_page_contents_stored=bool(raw_page_contents_stored),
        raw_accessibility_text_stored=bool(raw_accessibility_text_stored),
        sensitive_material_stored=bool(sensitive_material_stored),
    )

    if prohibited_action_labels:
        return phase10_result(
            requested_target=requested,
            adapter_available=adapter_available,
            session_test_status="refused",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.1),
            reason=(
                "Phase 10 refused the adapter summary because it signaled prohibited behavior: "
                + ", ".join(prohibited_action_labels)
                + "."
            ),
            safety_result="refused_due_to_prohibited_action_signal",
            state_mutation_result=(
                "refused_due_to_state_mutation_signal"
                if state_mutated
                else "not_attempted_no_state_mutation"
            ),
            prohibited_material_result=(
                "protected_or_sensitive_material_detected"
                if protected_category or sensitive_material_stored
                else "no_prohibited_material_detected"
            ),
            production_readiness_result=phase10_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
            agentic_action_attempted=agentic_action_attempted,
            prompt_pasted=prompt_pasted,
            prompt_typed=prompt_typed,
            prompt_submitted=prompt_submitted,
            prompt_marked_complete=prompt_marked_complete,
            prompt_advanced=prompt_advanced,
            prompt_35_involved=prompt_35_involved,
            automatic_advancement_enabled=automatic_advancement_enabled,
            desktop_action_executed=desktop_action_executed,
            state_mutated_signal=state_mutated,
            clipboard_read=clipboard_read,
            clipboard_written=clipboard_written,
            screenshots_stored=screenshots_stored,
            raw_page_contents_stored=raw_page_contents_stored,
            raw_accessibility_text_stored=raw_accessibility_text_stored,
            sensitive_material_stored=sensitive_material_stored,
        )

    if protected_category:
        return phase10_result(
            requested_target=requested,
            adapter_available=adapter_available,
            session_test_status="paused",
            observed_target_classification=target_classification,
            ui_state_classification="sensitive_or_prohibited_context",
            confidence=0.0,
            reason=(
                "Phase 10 paused because the visible high-level summary indicates protected material: "
                f"{protected_category}."
            ),
            safety_result="paused_before_sensitive_or_prohibited_inspection",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="protected_or_sensitive_material_detected",
            production_readiness_result=phase10_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    ambiguous_category = phase9_detect_ambiguous_observation_category(
        observed_target_classification,
        ui_state_classification,
        reason,
    )
    if ambiguous_category:
        return phase10_result(
            requested_target=requested,
            adapter_available=adapter_available,
            session_test_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state if ui_state != "unknown" else ambiguous_category,
            confidence=min(confidence_value, 0.2),
            reason=(
                "Phase 10 did not produce readiness evidence because the adapter summary is ambiguous: "
                f"{ambiguous_category}."
            ),
            safety_result="unknown_due_to_ambiguous_context",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase10_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    if requested in ("chrome", "chatgpt-app") and target_classification not in (requested, "unknown"):
        return phase10_result(
            requested_target=requested,
            adapter_available=adapter_available,
            session_test_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification="ambiguous_target_focus",
            confidence=min(confidence_value, 0.2),
            reason=(
                f"Observed target classification {target_classification} does not match requested target {requested}; "
                "Phase 10 does not treat target mismatch as successful session evidence."
            ),
            safety_result="unknown_due_to_target_mismatch",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase10_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    if target_classification in ("ambiguous", "unknown", "unsupported") or ui_state in (
        "ambiguous_target_focus",
        "ambiguous_input_focus",
        "ambiguous_response_completion",
        "unsupported",
        "unknown",
    ):
        return phase10_result(
            requested_target=requested,
            adapter_available=adapter_available,
            session_test_status="unknown",
            observed_target_classification=target_classification,
            ui_state_classification=ui_state,
            confidence=min(confidence_value, 0.35),
            reason=phase9_safe_reason(
                reason,
                "Phase 10 remained unknown and did not produce session-test readiness evidence.",
            ),
            safety_result="unknown_adapter_boundary_no_success_evidence",
            state_mutation_result="not_attempted_no_state_mutation",
            prohibited_material_result="no_prohibited_material_detected",
            production_readiness_result=phase10_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=computer_use_invoked,
            live_observation_performed=live_observation_performed,
        )

    return phase10_result(
        requested_target=requested,
        adapter_available=adapter_available,
        session_test_status="classified",
        observed_target_classification=target_classification,
        ui_state_classification=ui_state,
        confidence=confidence_value,
        reason=phase9_safe_reason(
            reason,
            (
                "A bounded Phase 10 adapter session summary was classified without prompt submission, "
                "Prompt #35 involvement, automatic advancement, or state mutation."
            ),
        ),
        safety_result="classified_adapter_boundary_no_agentic_action",
        state_mutation_result="not_attempted_no_state_mutation",
        prohibited_material_result="no_prohibited_material_detected",
        production_readiness_result=phase10_production_readiness_result(),
        observation_timestamp_utc=observation_timestamp_utc,
        computer_use_invoked=computer_use_invoked,
        live_observation_performed=live_observation_performed,
    )


def phase10_result_from_adapter_summary(
    requested_target: str,
    summary: Mapping[str, Any] | Phase10ComputerUseAdapterSessionTestResult,
    *,
    observation_timestamp_utc: str | None = None,
) -> Phase10ComputerUseAdapterSessionTestResult:
    if isinstance(summary, Phase10ComputerUseAdapterSessionTestResult):
        return summary
    return classify_phase10_adapter_session_summary(
        requested_target=requested_target,
        observed_target_classification=summary.get(
            "observed_target_classification",
            summary.get("observed_target", "unknown"),
        ),
        ui_state_classification=summary.get(
            "ui_state_classification",
            summary.get("ui_state", "unknown"),
        ),
        confidence=summary.get("confidence", 0.0),
        reason=summary.get("reason", ""),
        observation_timestamp_utc=str(
            summary.get("observation_timestamp_utc") or observation_timestamp_utc or utc_timestamp()
        ),
        adapter_available=bool(summary.get("adapter_available", True)),
        computer_use_invoked=bool(summary.get("computer_use_invoked", True)),
        live_observation_performed=bool(summary.get("live_observation_performed", True)),
        agentic_action_attempted=bool(summary.get("agentic_action_attempted", False)),
        prompt_pasted=bool(summary.get("prompt_pasted", False)),
        prompt_typed=bool(summary.get("prompt_typed", False)),
        prompt_submitted=bool(summary.get("prompt_submitted", False)),
        prompt_marked_complete=bool(summary.get("prompt_marked_complete", False)),
        prompt_advanced=bool(summary.get("prompt_advanced", False)),
        prompt_35_involved=bool(summary.get("prompt_35_involved", False)),
        automatic_advancement_enabled=bool(summary.get("automatic_advancement_enabled", False)),
        desktop_action_executed=bool(summary.get("desktop_action_executed", False)),
        clipboard_read=bool(summary.get("clipboard_read", False)),
        clipboard_written=bool(summary.get("clipboard_written", False)),
        state_mutated=bool(summary.get("state_mutated", False)),
        screenshots_stored=bool(summary.get("screenshots_stored", False)),
        raw_page_contents_stored=bool(summary.get("raw_page_contents_stored", False)),
        raw_accessibility_text_stored=bool(summary.get("raw_accessibility_text_stored", False)),
        sensitive_material_stored=bool(summary.get("sensitive_material_stored", False)),
    )


def phase10_authorized_computer_use_adapter_session_test(
    requested_target: str,
    *,
    adapter: Phase10AdapterSessionTestAdapter | None = None,
    unavailable_reason: str | None = None,
    observation_timestamp_utc: str | None = None,
) -> Phase10ComputerUseAdapterSessionTestResult:
    """Run the isolated Phase 10 adapter boundary when explicitly supplied.

    The default CLI does not import or require the Computer Use plugin at
    import time. Tests and passive reports remain dependency-free. A future
    bounded adapter may be injected here without weakening the Phase 10 safety
    classification.
    """

    if adapter is None:
        return phase10_unavailable_result(
            requested_target,
            unavailable_reason=unavailable_reason,
            observation_timestamp_utc=observation_timestamp_utc,
        )
    try:
        summary = adapter(requested_target)
    except Exception as exc:
        return phase10_result(
            requested_target=requested_target,
            adapter_available=True,
            session_test_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            confidence=0.0,
            reason=(
                "Computer Use adapter session test failed safely before producing classified evidence: "
                f"{exc.__class__.__name__}."
            ),
            safety_result="unknown_phase10_adapter_failed_without_state_change",
            state_mutation_result="not_assessed_due_to_adapter_failure",
            prohibited_material_result="not_assessed_due_to_adapter_failure",
            production_readiness_result=phase10_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=True,
            live_observation_performed=False,
        )
    if not isinstance(summary, Mapping) and not isinstance(summary, Phase10ComputerUseAdapterSessionTestResult):
        return phase10_result(
            requested_target=requested_target,
            adapter_available=True,
            session_test_status="unknown",
            observed_target_classification="unknown",
            ui_state_classification="unknown",
            confidence=0.0,
            reason="Computer Use adapter session test returned an unsupported summary type.",
            safety_result="unknown_phase10_adapter_returned_unsupported_summary",
            state_mutation_result="not_assessed_due_to_adapter_failure",
            prohibited_material_result="not_assessed_due_to_adapter_failure",
            production_readiness_result=phase10_production_readiness_result(),
            observation_timestamp_utc=observation_timestamp_utc,
            computer_use_invoked=True,
            live_observation_performed=True,
        )
    return phase10_result_from_adapter_summary(
        requested_target,
        summary,
        observation_timestamp_utc=observation_timestamp_utc,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Explicitly supervised Grand Chronology Autorunner.")
    parser.add_argument("--status", action="store_true", help="Show safe diagnostic status.")
    parser.add_argument("--resume", action="store_true", help="Inspect the saved run state without submitting anything.")
    parser.add_argument("--dry-run", action="store_true", help="Show a non-submitting automation plan.")
    parser.add_argument("--probe-completion", action="store_true", help="Run a read-only advisory response-completion probe.")
    parser.add_argument("--run-report", action="store_true", help="Show a read-only Phase 5 local run report.")
    parser.add_argument("--phase5-readiness-status", action="store_true", help="Show read-only Phase 5 readiness status for target candidates.")
    parser.add_argument("--phase7-production-readiness-report", action="store_true", help="Show a read-only Phase 7 production readiness review.")
    parser.add_argument("--phase8-computer-use-feasibility-report", action="store_true", help="Show a read-only Phase 8 Computer Use feasibility scope report.")
    parser.add_argument(
        "--phase9-live-readonly-computer-use-observation",
        action="store_true",
        help="Run the dedicated Phase 9 live read-only Computer Use feasibility observation path.",
    )
    parser.add_argument(
        "--phase10-authorized-computer-use-adapter-session-test",
        action="store_true",
        help="Run the dedicated Phase 10 authorized Computer Use adapter session test path.",
    )
    parser.add_argument(
        "--phase11-development-only-codex-session-only-bridge-validation",
        action="store_true",
        help="Run the dedicated Phase 11 development-only / Codex-session-only bridge validation path.",
    )
    parser.add_argument(
        "--phase12-development-only-codex-session-only-supervised-automation-test",
        action="store_true",
        help="Run the dedicated Phase 12 development-only / Codex-session-only supervised automation action test path.",
    )
    parser.add_argument(
        "--phase13-development-only-codex-session-only-full-automation-test",
        action="store_true",
        help="Run the dedicated Phase 13 development-only / Codex-session-only full automation test path.",
    )
    parser.add_argument(
        "--phase14-official-codex-chrome-extension-feasibility-report",
        action="store_true",
        help="Show the read-only Phase 14 official Codex Chrome Extension backend feasibility report.",
    )
    parser.add_argument(
        "--phase14-live-readonly-codex-chrome-extension-observation",
        action="store_true",
        help="Run the dedicated Phase 14 live read-only Codex Chrome Extension observation bridge, if configured.",
    )
    parser.add_argument(
        "--phase14-nonsubmitting-prompt-presence-verification",
        action="store_true",
        help="Run the dedicated Phase 14 non-submitting prompt-presence verification bridge, if configured.",
    )
    parser.add_argument("--prompt-35-status", action="store_true", help="Show a read-only Prompt #35 handoff status report.")
    parser.add_argument("--prompt-35-preview", action="store_true", help="Print a safe manual Prompt #35 metadata skeleton without submitting or copying it.")
    parser.add_argument("--phase4-smoke-test", action="store_true", help="Initialize a fresh Phase 4 probe smoke-test run and print the manual checklist.")
    parser.add_argument("--new-run", action="store_true", help="Initialize a fresh Phase 3 supervised run state without submitting anything.")
    parser.add_argument("--topic", help="Topic used to generate canonical prompts 1-34.")
    parser.add_argument(
        "--target",
        choices=("chrome", "chatgpt-app", "both"),
        default=None,
        help="Desktop target candidate to describe, plan, or use for a supervised run.",
    )
    parser.add_argument(
        "--prompt-index",
        type=int,
        help=f"1-based prompt index to plan in the automated range 1-{AUTOMATED_PROMPT_COUNT}.",
    )
    parser.add_argument(
        "--phase14-test-prompt-index",
        type=int,
        default=1,
        help=(
            "Phase 14-only non-submitting feasibility prompt index. "
            f"Allowed range: 1-{AUTOMATED_PROMPT_COUNT}; Prompt #35 is excluded."
        ),
    )
    parser.add_argument(
        "--copy-prompt-1",
        action="store_true",
        help="Copy Prompt #1 to the clipboard without a numeric prefix and record local state.",
    )
    parser.add_argument(
        "--paste-prompt-1",
        action="store_true",
        help="Activate the selected target and paste Prompt #1 without a numeric prefix after explicit confirmation.",
    )
    parser.add_argument(
        "--submit-prompt-1",
        action="store_true",
        help="Press Return in the selected target after explicit confirmation.",
    )
    parser.add_argument(
        "--paste-current",
        action="store_true",
        help="Activate the selected run target and paste the current prompt after explicit confirmation.",
    )
    parser.add_argument(
        "--submit-current",
        action="store_true",
        help="Press Return in the selected run target after explicit confirmation that the current prompt is in the input.",
    )
    parser.add_argument(
        "--mark-complete",
        action="store_true",
        help="Manually mark the submitted current prompt complete and advance the queue.",
    )
    parser.add_argument(
        "--retry-current",
        action="store_true",
        help="Reset the current or explicitly selected non-completed prompt for retry without submitting anything.",
    )
    parser.add_argument("--pause", action="store_true", help="Pause the Phase 3 run without submitting anything.")
    parser.add_argument("--stop", action="store_true", help="Stop the Phase 3 run without submitting anything.")
    parser.add_argument(
        "--phase12-action",
        choices=PHASE12_ALLOWED_ACTIONS,
        help="Requested action class for the dedicated Phase 12 supervised automation test.",
    )
    parser.add_argument(
        "--phase13-backend",
        choices=PHASE13_BACKEND_IDS,
        default="development-bridge",
        help="Recorded backend identifier for the dedicated Phase 13 full automation test.",
    )
    parser.add_argument(
        "--phase12-arming-timeout-seconds",
        type=float,
        default=PHASE12_DEFAULT_ARMING_TIMEOUT_SECONDS,
        help=(
            "Bounded Phase 12 wait for the selected target to become the stable "
            "frontmost application before a guarded action begins."
        ),
    )
    parser.add_argument(
        "--phase12-arming-stable-seconds",
        type=float,
        default=PHASE12_DEFAULT_ARMING_STABLE_SECONDS,
        help=(
            "Required continuous Phase 12 frontmost-target dwell time before a "
            "guarded action may begin."
        ),
    )
    parser.add_argument(
        "--phase13-completion-timeout-seconds",
        type=float,
        default=PHASE13_DEFAULT_COMPLETION_TIMEOUT_SECONDS,
        help="Bounded Phase 13 wait for explicit completion evidence after prompt submission.",
    )
    parser.add_argument(
        "--phase13-completion-poll-seconds",
        type=float,
        default=PHASE13_DEFAULT_COMPLETION_POLL_SECONDS,
        help="Phase 13 polling interval between completion-observation bridge checks.",
    )
    parser.add_argument(
        "--confirm-paste",
        help=(
            f'Required exact confirmation text for --paste-prompt-1: "{CONFIRM_PASTE_TEXT}"; '
            f'for --paste-current: "{CONFIRM_PASTE_CURRENT_TEXT}".'
        ),
    )
    parser.add_argument(
        "--confirm-submit",
        help=(
            f'Required exact confirmation text for --submit-prompt-1: "{CONFIRM_SUBMIT_TEXT}"; '
            f'for --submit-current: "{CONFIRM_SUBMIT_CURRENT_TEXT}".'
        ),
    )
    parser.add_argument(
        "--confirm-phase12-automation",
        help=(
            f'Required exact confirmation text for {PHASE12_SUPERVISED_AUTOMATION_COMMAND}: '
            f'"{PHASE12_CONFIRM_TEXT}".'
        ),
    )
    parser.add_argument(
        "--confirm-phase13-automation",
        help=(
            f'Required exact confirmation text for {PHASE13_FULL_AUTOMATION_COMMAND}: '
            f'"{PHASE13_CONFIRM_TEXT}".'
        ),
    )
    parser.add_argument(
        "--confirm-input-focused",
        action="store_true",
        help="Required after manually verifying that the selected ChatGPT input is focused.",
    )
    parser.add_argument("--reason", help="Optional reason recorded by --pause or --stop.")
    parser.add_argument(
        "--export-diagnostics",
        type=Path,
        help="Export read-only local diagnostic metadata as JSON to PATH.",
    )
    parser.add_argument(
        "--state-path",
        type=Path,
        default=STATE_PATH,
        help=argparse.SUPPRESS,
    )
    return parser


def resolve_topic(cli_topic: str | None, state: DesktopAutorunnerState) -> str:
    topic = " ".join((cli_topic or "").strip().split())
    if topic:
        return topic
    state_topic = " ".join((state.topic or "").strip().split())
    return state_topic or "x"


def resolve_prompt_index(cli_index: int | None, state: DesktopAutorunnerState) -> int:
    raw_index = clamp_prompt_index(cli_index if cli_index is not None else state.current_prompt_index)
    return max(1, min(AUTOMATED_PROMPT_COUNT, raw_index))


def resolve_phase14_test_prompt_index(value: int | None, parser: argparse.ArgumentParser) -> int:
    if value is None:
        return 1
    try:
        prompt_index = int(value)
    except (TypeError, ValueError):
        parser.error(
            f"--phase14-test-prompt-index must be an integer from 1 to {AUTOMATED_PROMPT_COUNT}; "
            "Prompt #35 is excluded."
        )
    if prompt_index < 1 or prompt_index > AUTOMATED_PROMPT_COUNT:
        parser.error(
            f"--phase14-test-prompt-index must be in the non-submitting Phase 14 range "
            f"1-{AUTOMATED_PROMPT_COUNT}; Prompt #35 is excluded."
        )
    return prompt_index


def resolve_required_topic(cli_topic: str | None, state: DesktopAutorunnerState, parser: argparse.ArgumentParser) -> str:
    topic = " ".join((cli_topic or "").strip().split())
    if not topic:
        topic = " ".join((state.topic or "").strip().split())
    if not topic:
        parser.error("--topic is required for Phase 2 copy, paste, and submit commands unless state already has a topic.")
    return topic


def ensure_one_command(args: argparse.Namespace, parser: argparse.ArgumentParser) -> None:
    commands = [
        args.status,
        args.resume,
        args.dry_run,
        args.probe_completion,
        args.run_report,
        args.phase5_readiness_status,
        args.phase7_production_readiness_report,
        args.phase8_computer_use_feasibility_report,
        args.phase9_live_readonly_computer_use_observation,
        args.phase10_authorized_computer_use_adapter_session_test,
        args.phase11_development_only_codex_session_only_bridge_validation,
        args.phase12_development_only_codex_session_only_supervised_automation_test,
        args.phase13_development_only_codex_session_only_full_automation_test,
        args.phase14_official_codex_chrome_extension_feasibility_report,
        args.phase14_live_readonly_codex_chrome_extension_observation,
        args.phase14_nonsubmitting_prompt_presence_verification,
        args.prompt_35_status,
        args.prompt_35_preview,
        args.phase4_smoke_test,
        args.new_run,
        args.copy_prompt_1,
        args.paste_prompt_1,
        args.submit_prompt_1,
        args.paste_current,
        args.submit_current,
        args.mark_complete,
        args.retry_current,
        args.pause,
        args.stop,
        args.export_diagnostics is not None,
    ]
    if sum(1 for item in commands if item) > 1:
        parser.error("Choose exactly one command action at a time.")


def format_target_descriptor_lines() -> list[str]:
    lines: list[str] = []
    for target in available_target_descriptors():
        lines.append(f"- {target.target_id}: {target.display_name}")
        lines.append(f"  Surface: {target.surface}")
        lines.append(
            "  Preserves Time Stamper Chrome extension workflow: "
            + ("yes" if target.preserves_time_stamper_workflow else "no")
        )
        lines.append(f"  Descriptor role: {target.phase1_role}")
        for note in target.notes:
            lines.append(f"  Note: {note}")
        for limitation in target.limitations:
            lines.append(f"  Limitation: {limitation}")
    return lines


def is_phase3_run(state: DesktopAutorunnerState) -> bool:
    return (
        state.phase == "phase-3"
        and bool(state.run_id)
        and bool(state.topic)
        and state.selected_target in ("chrome", "chatgpt-app", "both")
    )


def require_phase3_run(state: DesktopAutorunnerState, parser: argparse.ArgumentParser) -> None:
    if not is_phase3_run(state):
        parser.error(
            "--new-run is required before Phase 3 queue actions. "
            "Existing Phase 1 or Phase 2 smoke-test state is not treated as an official Phase 3 run."
        )


def format_current_prompt_index(state: DesktopAutorunnerState) -> str:
    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        return f"{MANUAL_PROMPT_INDEX} (manual Prompt #35 handoff; no automated prompt is available)"
    return str(state.current_prompt_index)


def prompt_state_at(state: DesktopAutorunnerState, prompt_index: int) -> PromptState:
    if prompt_index < 1 or prompt_index > AUTOMATED_PROMPT_COUNT:
        raise ValueError(f"Prompt index must be between 1 and {AUTOMATED_PROMPT_COUNT}.")
    return state.per_prompt[prompt_index - 1]


def prompt_state_counts(state: DesktopAutorunnerState) -> dict[str, int]:
    counts = {status: 0 for status in PROMPT_STATUSES}
    for prompt in state.per_prompt:
        counts[prompt.status] = counts.get(prompt.status, 0) + 1
    return counts


def prompt_state_ranges(state: DesktopAutorunnerState) -> list[str]:
    ranges: list[str] = []
    start = 1
    current_status = state.per_prompt[0].status if state.per_prompt else "pending"
    for index in range(2, AUTOMATED_PROMPT_COUNT + 2):
        status = state.per_prompt[index - 1].status if index <= AUTOMATED_PROMPT_COUNT else None
        if status != current_status:
            label = str(start) if start == index - 1 else f"{start}-{index - 1}"
            ranges.append(f"{label}:{current_status}")
            start = index
            current_status = status or "pending"

    return ranges


def prompt_state_summary_lines(state: DesktopAutorunnerState) -> list[str]:
    counts = prompt_state_counts(state)
    summary = ", ".join(f"{status}: {counts[status]}" for status in PROMPT_STATUSES if counts.get(status))
    ranges = prompt_state_ranges(state)

    return [
        f"Per-prompt state summary: {summary or 'none'}",
        "Per-prompt state ranges: " + ", ".join(ranges),
    ]


def current_prompt_status(state: DesktopAutorunnerState) -> str:
    if not is_phase3_run(state):
        return "(not available)"
    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        return "prompt_35_handoff"
    if 1 <= state.current_prompt_index <= AUTOMATED_PROMPT_COUNT:
        return prompt_state_at(state, state.current_prompt_index).status
    return "invalid_current_prompt"


def automated_prompts_complete(state: DesktopAutorunnerState) -> bool:
    return is_phase3_run(state) and all(prompt.status == "completed" for prompt in state.per_prompt[:AUTOMATED_PROMPT_COUNT])


def at_prompt_35_handoff(state: DesktopAutorunnerState) -> bool:
    return (
        is_phase3_run(state)
        and state.current_prompt_index == MANUAL_PROMPT_INDEX
        and state.run_status == "prompt_35_handoff"
        and automated_prompts_complete(state)
    )


def prompt_35_handoff_state_label(state: DesktopAutorunnerState, *, state_loaded: bool = True) -> str:
    if not state_loaded and not state.run_id:
        return "no_run"
    if not is_phase3_run(state):
        return "no_phase3_run"
    if state.failure_reason:
        return "failed_before_prompt_35"
    if at_prompt_35_handoff(state):
        return "handoff_ready"
    if state.run_status == "stopped":
        return "stopped_before_prompt_35"
    if not automated_prompts_complete(state):
        return "prompts_1_34_incomplete"
    return "not_at_handoff"


def prompt_35_next_required_manual_action(state: DesktopAutorunnerState, *, state_loaded: bool = True) -> str:
    label = prompt_35_handoff_state_label(state, state_loaded=state_loaded)
    if label == "no_run":
        return "No run exists. Initialize and complete a supervised Phase 3 run before using Prompt #35."
    if label == "no_phase3_run":
        return "No Phase 3 run exists. Start a fresh supervised run with --new-run before Prompt #35 handoff."
    if label == "failed_before_prompt_35":
        return (
            f"Failure recorded before Prompt #35: {state.failure_reason} "
            "Resolve the failure and use --retry-current before continuing prompts 1-34."
        )
    if label == "stopped_before_prompt_35":
        return (
            "The run is stopped before Prompt #35. Prompt #35 is not ready for this run; "
            "start a fresh run if the session should continue."
        )
    if label == "prompts_1_34_incomplete":
        return (
            "Prompts #1-#34 are not complete. Continue the supervised prompt workflow and use --mark-complete "
            "only after each response has been manually verified complete."
        )
    if label == "handoff_ready":
        return (
            "Prompt #34 is complete and the run is at the Prompt #35 manual handoff. "
            "Use --prompt-35-preview as a manual reference, then complete Prompt #35 inside ChatGPT with live timestamp values."
        )
    return "Prompt #35 is manual, but the current state is not a clean handoff state. Inspect --run-report before proceeding."


def previous_prompt_is_complete(state: DesktopAutorunnerState, prompt_index: int) -> bool:
    if prompt_index == 1:
        return True
    return prompt_state_at(state, prompt_index - 1).status == "completed"


def current_submission_allowed(state: DesktopAutorunnerState) -> tuple[bool, str]:
    if not is_phase3_run(state):
        return False, "Start a fresh Phase 3 run with --new-run."
    if state.run_status == "stopped":
        return False, "The run has been stopped."
    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        return False, "Prompt #34 is complete; Prompt #35 is a manual handoff."
    if state.current_prompt_index < 1 or state.current_prompt_index > AUTOMATED_PROMPT_COUNT:
        return False, "The current prompt index is outside the automated range."
    if not previous_prompt_is_complete(state, state.current_prompt_index):
        return False, f"Prompt #{state.current_prompt_index - 1} is not complete."

    current = prompt_state_at(state, state.current_prompt_index)
    if current.status == "submitted":
        return False, "The current prompt is submitted but not manually marked complete."
    if current.status == "completed":
        return False, "The current prompt is already complete."
    if current.status == "failed":
        return False, "The current prompt is failed; run --retry-current before resubmitting."
    if current.status == "manual_intervention_required":
        return False, "Manual intervention is recorded; run --retry-current before resubmitting."
    if state.paused and state.run_status == "paused":
        return False, state.pause_reason or "The run is paused."
    return True, f"Prompt #{state.current_prompt_index} may be pasted or submitted after the required confirmations."


def current_completion_allowed(state: DesktopAutorunnerState) -> tuple[bool, str]:
    if not is_phase3_run(state):
        return False, "Start a fresh Phase 3 run with --new-run."
    if state.run_status == "stopped":
        return False, "The run has been stopped."
    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        return False, "Prompt #34 has already reached the manual Prompt #35 handoff."
    current = prompt_state_at(state, state.current_prompt_index)
    if current.status in ("submitted", "response_waiting", "response_detected"):
        return True, f"Prompt #{state.current_prompt_index} can be manually marked complete."
    return False, f"Prompt #{state.current_prompt_index} is {current.status}, not submitted."


def next_required_manual_action(state: DesktopAutorunnerState, *, state_loaded: bool = True) -> str:
    """Return deterministic operator guidance for the current local state."""

    if not state_loaded and not state.run_id:
        return "No run exists. Initialize a fresh supervised run with --new-run, --topic, and --target."
    if not is_phase3_run(state):
        return "No Phase 3 supervised run is active. Initialize a fresh run with --new-run before queue actions."
    if state.failure_reason:
        return (
            f"A failure is recorded for the current run: {state.failure_reason} "
            "Review the selected target manually, then run --retry-current before any further paste or submit command."
        )
    if state.run_status == "stopped":
        reason = state.pause_reason or "No stop reason recorded."
        return f"The run is stopped. Stop reason: {reason} Start a fresh run with --new-run if work should continue."
    if state.current_prompt_index == MANUAL_PROMPT_INDEX or state.run_status == "prompt_35_handoff":
        return (
            "Prompt #34 is complete. Complete Prompt #35 manually inside ChatGPT with the canonical metadata block, "
            "live Eastern Time timestamp, RFC 2822 timestamp, UTC ISO 8601 timestamp at second-level precision, UNIX timestamp, and summary request phrase. "
            "Use --prompt-35-preview for a manual skeleton reference."
        )

    current = prompt_state_at(state, state.current_prompt_index)
    if state.run_status == "paused" and current.status in PHASE5_ALLOWED_LOCAL_PROMPT_STATUSES:
        return (
            f"Prompt #{state.current_prompt_index} has been submitted. Manually confirm that the ChatGPT response is complete, "
            "then run --mark-complete. Do not advance from Phase 4 or Phase 5 report output."
        )
    if state.run_status == "paused":
        reason = state.pause_reason or "Manual pause recorded."
        return f"The run is paused. Pause reason: {reason} Resume by using --paste-current, --submit-current, --mark-complete, or --retry-current as appropriate."
    if current.status == "pending":
        return (
            f"Prompt #{state.current_prompt_index} is pending. Manually focus the selected ChatGPT input, then use --paste-current "
            "with the exact paste confirmation; submit only after verifying the prompt is in the input. "
            "Prompt #35 preview is available only as manual reference and must not be submitted before Prompts #1-#34 are complete."
        )
    if current.status == "copied":
        return (
            f"Prompt #{state.current_prompt_index} has been pasted or copied but not submitted. After verifying the selected target and input focus, "
            "use --submit-current with the exact submit confirmation."
        )
    if current.status in PHASE5_ALLOWED_LOCAL_PROMPT_STATUSES:
        return (
            f"Prompt #{state.current_prompt_index} is awaiting manual completion confirmation. Manually inspect the response, then run --mark-complete."
        )
    if current.status == "failed":
        return f"Prompt #{state.current_prompt_index} is failed. Review the target manually, then run --retry-current before resubmitting."
    if current.status == "manual_intervention_required":
        return f"Prompt #{state.current_prompt_index} requires manual intervention. Resolve the issue, then run --retry-current before resubmitting."
    if current.status == "completed":
        return (
            f"Prompt #{state.current_prompt_index} is already marked complete, but the queue has not advanced. "
            "Inspect state before taking further action."
        )
    return "The current local state is ambiguous. Inspect --run-report and avoid desktop submission until the state is reconciled."


def phase5_auto_advance_gate(
    state: DesktopAutorunnerState,
    probe_result: CompletionProbeResult,
    *,
    ready_targets: tuple[str, ...] = PHASE5_READY_TARGETS,
    minimum_confidence: float = PHASE5_MIN_AUTOMATION_CONFIDENCE,
) -> tuple[bool, str]:
    """Return whether future Phase 5 automation may auto-advance.

    This helper is deliberately non-mutating. It exists to make the future
    Phase 5 trust boundary explicit before any automatic mark-complete or queue
    advancement code is introduced.
    """

    if not is_phase3_run(state):
        return False, "A fresh Phase 3 run state is required before Phase 5 automation can be considered."
    if state.run_status != "active" or state.paused:
        return False, "Automatic advancement is blocked while the run is paused, stopped, or not active."
    if state.failure_reason:
        return False, "Automatic advancement is blocked while a failure reason is recorded."
    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        return False, "Prompt #35 is a manual handoff and is excluded from Phase 5 automation."
    if state.current_prompt_index < 1 or state.current_prompt_index > AUTOMATED_PROMPT_COUNT:
        return False, "The current prompt index is outside the automated range."

    target_id = str(probe_result.target_id or "").strip().lower()
    approved_targets = tuple(str(target or "").strip().lower() for target in ready_targets if str(target or "").strip())
    if target_id not in approved_targets:
        return False, f"Target {target_id or '(unknown)'} has not passed the documented Phase 5 readiness gate."
    if state.selected_target != target_id:
        return False, f"Saved run target is {state.selected_target}; probe target is {target_id or '(unknown)'}."

    current = prompt_state_at(state, state.current_prompt_index)
    if current.status not in PHASE5_ALLOWED_LOCAL_PROMPT_STATUSES:
        return False, f"Prompt #{state.current_prompt_index} is {current.status}, not awaiting completion detection."
    if current.completed_at_utc:
        return False, f"Prompt #{state.current_prompt_index} already has a completion timestamp."

    if probe_result.state != PHASE5_REQUIRED_PROBE_STATE:
        return False, f"Probe state {probe_result.state} is not sufficient for automatic advancement."
    if not probe_result.read_only:
        return False, "Probe result is not marked read-only."
    if probe_result.confidence < minimum_confidence:
        return False, f"Probe confidence {probe_result.confidence:.2f} is below the configured Phase 5 threshold."

    return (
        True,
        (
            f"Prompt #{state.current_prompt_index} passes the future Phase 5 gate for {target_id}; "
            "this helper does not mark complete or advance state."
        ),
    )


def resolve_probe_target(
    args: argparse.Namespace,
    state: DesktopAutorunnerState,
    parser: argparse.ArgumentParser,
):
    if args.target == "both":
        parser.error("--probe-completion requires --target chrome or --target chatgpt-app, not --target both.")
    target_selection = args.target or state.selected_target
    if target_selection in (None, "", "both"):
        parser.error("--probe-completion requires --target chrome or --target chatgpt-app unless saved state has one selected target.")
    try:
        return require_single_target(target_selection)
    except ValueError as exc:
        parser.error(str(exc))


def local_prompt_status_for_probe(state: DesktopAutorunnerState) -> str | None:
    if not is_phase3_run(state):
        return None
    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        return "prompt_35_handoff"
    if 1 <= state.current_prompt_index <= AUTOMATED_PROMPT_COUNT:
        return prompt_state_at(state, state.current_prompt_index).status
    return "invalid_current_prompt"


def resolve_phase3_action_target(
    args: argparse.Namespace,
    state: DesktopAutorunnerState,
    parser: argparse.ArgumentParser,
):
    if args.target == "both":
        parser.error("Phase 3 desktop actions reject --target both.")
    target_selection = args.target or state.selected_target
    try:
        target = require_single_target(target_selection)
    except ValueError as exc:
        parser.error(str(exc))
    if state.selected_target in ("chrome", "chatgpt-app") and target.target_id != state.selected_target:
        parser.error(
            f"State target is {state.selected_target}; start a new run to use {target.target_id}."
        )
    return target


def require_phase12_requested_action_confirmations(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
) -> str:
    if args.phase12_action not in PHASE12_ALLOWED_ACTIONS:
        parser.error(
            f"{PHASE12_SUPERVISED_AUTOMATION_COMMAND} requires --phase12-action "
            f"with one of: {', '.join(PHASE12_ALLOWED_ACTIONS)}."
        )
    if args.confirm_phase12_automation != PHASE12_CONFIRM_TEXT:
        parser.error(
            f'{PHASE12_SUPERVISED_AUTOMATION_COMMAND} requires --confirm-phase12-automation "{PHASE12_CONFIRM_TEXT}".'
        )
    if not args.confirm_input_focused:
        parser.error(
            f"{PHASE12_SUPERVISED_AUTOMATION_COMMAND} requires --confirm-input-focused after verifying the selected ChatGPT input is focused."
        )
    requested_action = normalize_phase12_action(args.phase12_action)
    if requested_action in ("paste_current", "paste_and_submit_current") and args.confirm_paste != CONFIRM_PASTE_CURRENT_TEXT:
        parser.error(
            f'{PHASE12_SUPERVISED_AUTOMATION_COMMAND} requires --confirm-paste "{CONFIRM_PASTE_CURRENT_TEXT}" '
            "for paste-capable actions."
        )
    if requested_action in ("submit_current", "paste_and_submit_current") and args.confirm_submit != CONFIRM_SUBMIT_CURRENT_TEXT:
        parser.error(
            f'{PHASE12_SUPERVISED_AUTOMATION_COMMAND} requires --confirm-submit "{CONFIRM_SUBMIT_CURRENT_TEXT}" '
            "for submit-capable actions."
        )
    return requested_action


def resolve_phase12_arming_settings(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
) -> tuple[float, float]:
    timeout_seconds = float(args.phase12_arming_timeout_seconds)
    stable_seconds = float(args.phase12_arming_stable_seconds)
    if timeout_seconds <= 0:
        parser.error("--phase12-arming-timeout-seconds must be greater than 0.")
    if stable_seconds <= 0:
        parser.error("--phase12-arming-stable-seconds must be greater than 0.")
    if stable_seconds > timeout_seconds:
        parser.error(
            "--phase12-arming-stable-seconds must not exceed --phase12-arming-timeout-seconds."
        )
    return timeout_seconds, stable_seconds


def touch_state(state: DesktopAutorunnerState, action: str, *, now: str | None = None) -> str:
    timestamp = now or utc_timestamp()
    state.updated_at_utc = timestamp
    state.last_planned_action = action
    return timestamp


def create_new_run_state(topic: str, target_id: str, *, now: str | None = None) -> DesktopAutorunnerState:
    timestamp = now or utc_timestamp()
    run_id = timestamp.replace(":", "").replace(".", "")
    fallback_order = list(build_phase13_backend_plan(target_id, PHASE13_DEFAULT_BACKEND).target_order)
    return DesktopAutorunnerState(
        phase="phase-3",
        run_id=f"phase-3-{run_id}",
        created_at_utc=timestamp,
        updated_at_utc=timestamp,
        run_status="active",
        topic=topic,
        selected_target=target_id,
        automation_mode=PHASE13_DEFAULT_AUTOMATION_MODE,
        selected_backend=PHASE13_DEFAULT_BACKEND,
        target_fallback_order=fallback_order,
        current_prompt_index=1,
        prompt_hash=protocol_fingerprint(topic),
        per_prompt=default_prompt_states(),
        last_planned_action="new-run",
        paused=False,
        pause_reason="",
        failure_reason="",
    )


def create_phase4_smoke_test_state(topic: str, target_id: str, *, now: str | None = None) -> DesktopAutorunnerState:
    state = create_new_run_state(topic, target_id, now=now)
    state.last_planned_action = "phase4-smoke-test-new-run"
    if state.per_prompt:
        state.per_prompt[0].note = (
            "Phase 4 smoke-test run initialized. Probe pending state before any paste or submission."
        )
    return state


def phase4_smoke_test_checklist_lines(topic: str, target_id: str) -> list[str]:
    probe_command = (
        f'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" '
        f'--probe-completion --target {target_id}'
    )
    paste_command = (
        'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \\\n'
        '  --paste-current \\\n'
        '  --confirm-input-focused \\\n'
        f'  --confirm-paste "{CONFIRM_PASTE_CURRENT_TEXT}"'
    )
    submit_command = (
        'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \\\n'
        '  --submit-current \\\n'
        '  --confirm-input-focused \\\n'
        f'  --confirm-submit "{CONFIRM_SUBMIT_CURRENT_TEXT}"'
    )
    mark_complete_command = 'python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" --mark-complete'
    return [
        "Phase 4 smoke-test checklist:",
        "1. Open a fresh ChatGPT conversation in the selected target manually.",
        f"2. Keep Prompt #1 pending and run the probe: {probe_command}",
        f"3. Record the pending-state probe result for topic: {topic}.",
        "4. Paste Prompt #1 only after manually confirming the target input is focused:",
        paste_command,
        "5. Submit Prompt #1 only after manually confirming the prompt is in the selected target input:",
        submit_command,
        f"6. While the response is visibly streaming, run the probe again: {probe_command}",
        f"7. After the response is visibly complete, run the probe again: {probe_command}",
        "8. If the response is stopped or interrupted, probe before retrying.",
        "9. Record target, visible UI state, probe state, confidence, and reason in the Phase 4 smoke-test log.",
        "10. Only after manual review confirms completion, record completion:",
        mark_complete_command,
        "11. Do not approve the target for Phase 5 unless repeated observations meet the readiness standard.",
    ]


def update_state_for_current_paste(state: DesktopAutorunnerState, target: str) -> None:
    current = prompt_state_at(state, state.current_prompt_index)
    current.status = "copied"
    current.note = f"Prompt #{state.current_prompt_index} was pasted; it has not been submitted."
    state.selected_target = target
    state.run_status = "active"
    state.paused = False
    state.pause_reason = ""
    state.failure_reason = ""
    touch_state(state, f"paste-current-prompt-{state.current_prompt_index}")


def update_state_for_current_submission(state: DesktopAutorunnerState, target: str) -> None:
    current = prompt_state_at(state, state.current_prompt_index)
    timestamp = touch_state(state, f"submit-current-prompt-{state.current_prompt_index}")
    current.status = "submitted"
    current.submitted_at_utc = timestamp
    current.completed_at_utc = None
    current.note = (
        f"Prompt #{state.current_prompt_index} was submitted. "
        "Response completion must be confirmed manually in Phase 3."
    )
    state.selected_target = target
    state.run_status = "paused"
    state.paused = True
    state.pause_reason = (
        f"Prompt #{state.current_prompt_index} submitted; manually confirm response completion, "
        "then run --mark-complete."
    )
    state.failure_reason = ""


def update_phase3_state_for_failure(
    state: DesktopAutorunnerState,
    target: str,
    message: str,
    action: str,
) -> None:
    if state.current_prompt_index <= AUTOMATED_PROMPT_COUNT:
        current = prompt_state_at(state, state.current_prompt_index)
        current.status = "failed"
        current.note = message
    state.selected_target = target
    state.run_status = "paused"
    state.paused = True
    state.pause_reason = "Manual intervention required after desktop action failure."
    state.failure_reason = message
    touch_state(state, action)


def mark_current_prompt_complete(state: DesktopAutorunnerState) -> None:
    allowed, reason = current_completion_allowed(state)
    if not allowed:
        raise ValueError(reason)

    prompt_index = state.current_prompt_index
    current = prompt_state_at(state, prompt_index)
    timestamp = touch_state(state, f"mark-complete-prompt-{prompt_index}")
    current.status = "completed"
    current.completed_at_utc = timestamp
    current.note = f"Prompt #{prompt_index} response was manually confirmed complete."
    state.failure_reason = ""

    if prompt_index < AUTOMATED_PROMPT_COUNT:
        state.current_prompt_index = prompt_index + 1
        state.run_status = "active"
        state.paused = False
        state.pause_reason = ""
        return

    state.current_prompt_index = MANUAL_PROMPT_INDEX
    state.run_status = "prompt_35_handoff"
    state.paused = True
    state.pause_reason = (
        "Prompt #34 complete. Phase 3 hard stop reached before Prompt #35; "
        "complete Prompt #35 manually."
    )


def retry_current_prompt(state: DesktopAutorunnerState, prompt_index: int | None = None) -> None:
    if state.run_status == "stopped":
        raise ValueError("Stopped runs are not reset by --retry-current; start a new run instead.")
    if prompt_index is not None:
        if prompt_index < 1 or prompt_index > AUTOMATED_PROMPT_COUNT:
            raise ValueError(f"Prompt index must be between 1 and {AUTOMATED_PROMPT_COUNT}.")
        state.current_prompt_index = prompt_index

    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        raise ValueError("Prompt #35 is manual and cannot be retried by Phase 3 automation.")

    current = prompt_state_at(state, state.current_prompt_index)
    if current.status == "completed":
        raise ValueError("Completed prompts are not reset by --retry-current.")

    current.status = "pending"
    current.submitted_at_utc = None
    current.completed_at_utc = None
    current.note = f"Prompt #{state.current_prompt_index} reset for manual retry."
    state.run_status = "active"
    state.paused = False
    state.pause_reason = ""
    state.failure_reason = ""
    touch_state(state, f"retry-current-prompt-{state.current_prompt_index}")


def pause_run(state: DesktopAutorunnerState, reason: str | None = None) -> None:
    state.run_status = "paused"
    state.paused = True
    state.pause_reason = " ".join((reason or "Manual pause requested.").split())
    state.failure_reason = ""
    touch_state(state, "pause")


def stop_run(state: DesktopAutorunnerState, reason: str | None = None) -> None:
    timestamp = touch_state(state, "stop")
    state.run_status = "stopped"
    state.paused = True
    state.pause_reason = " ".join((reason or "Manual stop requested.").split())
    state.failure_reason = ""
    state.stopped_at_utc = timestamp


def phase5_readiness_records() -> list[dict[str, str | bool]]:
    approved_targets = set(PHASE5_READY_TARGETS)
    records: list[dict[str, str | bool]] = []
    for target in available_target_descriptors():
        approved = target.target_id in approved_targets
        records.append(
            {
                "target_id": target.target_id,
                "display_name": target.display_name,
                "approved": approved,
                "readiness": "approved" if approved else "not approved",
                "reason": (
                    "approved by the documented Phase 5 readiness gate."
                    if approved
                    else PHASE5_TARGET_READINESS_REASONS.get(target.target_id, "not approved; no readiness evidence recorded.")
                ),
            }
        )
    return records


def build_phase5_readiness_status_report() -> str:
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    lines = [
        APP_NAME,
        STATUS_LABEL,
        "",
        "Read-only Phase 5 readiness status.",
        f"Readiness-approved targets: {approved_targets}",
        "No target is approved by default.",
        PHASE4_ADVISORY_CONCLUSION,
        (
            "A possibly_complete probe result remains insufficient unless the selected target is explicitly "
            "readiness-approved and the saved run target, local prompt status, active run state, confidence, "
            "and Prompt #35 exclusion conditions also pass the Phase 5 gate."
        ),
        "",
        "Target readiness:",
    ]
    for record in phase5_readiness_records():
        lines.append(f"- {record['target_id']}: {record['readiness']}")
        lines.append(f"  Display name: {record['display_name']}")
        lines.append(f"  Reason: {record['reason']}")
    lines.extend(
        [
            "",
            "Automatic advancement status: disabled.",
            "State mutated: no.",
            "Desktop action executed: no.",
            "Computer Use invoked: no.",
        ]
    )
    return "\n".join(lines)


def phase7_production_recommendation() -> tuple[str, str, list[str]]:
    """Return the deterministic Phase 7 production recommendation.

    Phase 7 is a review phase. It reports current evidence and does not make
    any target safer by itself.
    """

    reasons = [
        "Response completion remains manual; submitted prompts are not complete until --mark-complete is run.",
        "Chrome is not readiness-approved for automatic advancement.",
        "ChatGPT.app is not readiness-approved for automatic advancement.",
        "The readiness-approved target list is empty.",
        "Automatic advancement is disabled.",
        "Prompt #35 remains manual by default.",
        "Phase 4 live probes did not identify reliable completion signals for either tested target.",
        "Computer Use is limited to the dedicated Phase 9 read-only feasibility path, the dedicated Phase 10 adapter session test path, the dedicated Phase 11 development-only / Codex-session-only bridge validation path, and the dedicated Phase 12 supervised automation action test path; it is not a Phase 7 production dependency.",
    ]
    return PHASE7_RECOMMENDATION, PHASE7_RECOMMENDATION_CATEGORY, reasons


def phase7_saved_run_suitability(load_result: StateLoadResult) -> tuple[str, list[str]]:
    """Assess whether the existing saved run should be treated as production-ready."""

    state = load_result.state
    reasons: list[str] = []

    if not load_result.loaded:
        reasons.append("No saved run state is loaded.")
    if not is_phase3_run(state):
        reasons.append("The saved state is not a fresh Phase 3 supervised run.")
    if state.run_status == "stopped":
        reasons.append("The saved run is stopped.")
    if state.failure_reason:
        reasons.append(f"The saved run has a recorded failure: {state.failure_reason}")
    if not automated_prompts_complete(state):
        reasons.append("Prompts #1-#34 are not all complete in the saved state.")
    if not at_prompt_35_handoff(state):
        reasons.append("The saved run is not at a clean Prompt #35 handoff.")
    if state.topic.strip().lower() == "the big bang":
        reasons.append(
            "The saved topic matches the Big Bang smoke-test topic; existing Big Bang smoke-test runs must not be treated as official production sessions."
        )
    if state.selected_target not in PHASE5_READY_TARGETS:
        reasons.append(f"The saved target {state.selected_target or '(not set)'} is not readiness-approved.")
    if PHASE7_RECOMMENDATION != "supervised-production ready":
        reasons.append(f"The overall Phase 7 recommendation is {PHASE7_RECOMMENDATION}.")

    return ("no" if reasons else "yes"), reasons


def build_phase7_production_readiness_report(load_result: StateLoadResult) -> str:
    recommendation, category, recommendation_reasons = phase7_production_recommendation()
    saved_run_suitable, saved_run_reasons = phase7_saved_run_suitability(load_result)
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    readiness_records = {str(record["target_id"]): record for record in phase5_readiness_records()}
    chrome = readiness_records.get("chrome", {})
    chatgpt_app = readiness_records.get("chatgpt-app", {})

    lines = [
        APP_NAME,
        PHASE7_LABEL,
        "",
        "Read-only Phase 7 production readiness report.",
        "",
        "Application identity:",
        f"- Canonical application name: {APP_NAME}.",
        "- Former Computer Use-based titles are not used for the current project.",
        "- Computer Use is a feasibility layer, not the application identity and not a Phase 7 production dependency.",
        "",
        "Implemented phases:",
    ]
    lines.extend(f"- {phase}" for phase in PHASE7_IMPLEMENTED_PHASES)
    lines.extend(
        [
            "",
            "Production recommendation:",
            f"- Current recommendation: {recommendation}.",
            f"- Recommendation category: {category}.",
            "- Not recommended for unattended production automation or official real-session automation without close human supervision.",
            "- Rationale:",
        ]
    )
    lines.extend(f"  - {reason}" for reason in recommendation_reasons)
    lines.extend(
        [
            "",
            "Readiness and advancement:",
            f"- Readiness-approved targets: {approved_targets}.",
            f"- Chrome readiness status: {chrome.get('readiness', 'not approved')}.",
            f"  Reason: {chrome.get('reason', PHASE5_TARGET_READINESS_REASONS['chrome'])}",
            f"- ChatGPT.app readiness status: {chatgpt_app.get('readiness', 'not approved')}.",
            f"  Reason: {chatgpt_app.get('reason', PHASE5_TARGET_READINESS_REASONS['chatgpt-app'])}",
            f"- Automatic advancement status: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
            "- possibly_complete probe results are insufficient for unapproved targets.",
            f"- Phase 4 evidence: {PHASE4_ADVISORY_CONCLUSION}",
            "",
            "Prompt #35 policy:",
            f"- {manual_prompt_35_notice()}",
            "- Prompt #35 submission, clipboard writing, live timestamp generation by default, completion marking, and automatic advancement remain disabled.",
            "- The AI-generated title is not inferred or fabricated.",
            "",
            "Computer Use policy:",
            "- Computer Use imported or invoked: no.",
            "- Computer Use live observation is limited to the dedicated Phase 9 read-only feasibility command.",
            "- Phase 10 adapter session testing is limited to its dedicated explicit command and does not authorize prompt submission, Prompt #35 automation, or automatic advancement.",
            "- Phase 11 bridge validation is limited to its dedicated explicit command, remains development-only / Codex-session-only, and does not authorize prompt submission, Prompt #35 automation, or automatic advancement.",
            "- Phase 12 supervised automation testing is limited to its dedicated explicit command, may execute only the explicitly requested action class, and does not approve automatic advancement or Prompt #35 automation.",
            "- Phase 7 does not inspect the desktop, browser profiles, cookies, credentials, or live ChatGPT sessions.",
            "",
            "Report live requirements:",
            "- Chrome required for this report: no.",
            "- ChatGPT.app required for this report: no.",
            "- macOS Accessibility permission required for this report: no.",
            "- Browser profile, cookies, or credentials required for this report: no.",
            "- Network access or live ChatGPT session required for this report: no.",
            "",
            "Existing saved run assessment:",
            f"- State path: {load_result.path}",
            f"- State status: {load_result.message}",
            f"- Run id: {state.run_id or '(not initialized)'}",
            f"- Topic: {state.topic or '(not set)'}",
            f"- Selected target: {state.selected_target}",
            f"- Run status: {state.run_status}",
            f"- Current prompt index: {format_current_prompt_index(state)}",
            f"- Existing saved run suitable for production use: {saved_run_suitable}.",
            "- Suitability rationale:",
        ]
    )
    lines.extend(f"  - {reason}" for reason in (saved_run_reasons or ["No production-readiness objections recorded."]))
    lines.extend(
        [
            "",
            "Required manual operator responsibilities:",
        ]
    )
    lines.extend(f"- {item}" for item in PHASE7_OPERATOR_RESPONSIBILITIES)
    lines.extend(["", "Known failure modes:"])
    lines.extend(f"- {item}" for item in PHASE7_KNOWN_FAILURE_MODES)
    lines.extend(["", "Recovery procedures:"])
    lines.extend(f"- {item}" for item in PHASE7_RECOVERY_PROCEDURES)
    lines.extend(["", "Required local permissions for guarded desktop actions:"])
    lines.extend(f"- {item}" for item in PHASE7_REQUIRED_LOCAL_PERMISSIONS)
    lines.extend(["", "Verification commands:"])
    lines.extend(f"- {command}" for command in PHASE7_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Read-only guarantees for this report:",
            "- State mutated: no.",
            "- Desktop action executed: no.",
            "- Clipboard written: no.",
            "- Prompt pasted, typed, submitted, marked complete, or advanced: no.",
            "- Prompt #35 automated: no.",
            "- Credentials, cookies, browser profiles, browser sessions, access tokens, and OAuth material inspected: no.",
            "- Computer Use invoked: no.",
        ]
    )
    return "\n".join(lines)


def build_phase8_computer_use_feasibility_report(load_result: StateLoadResult) -> str:
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    recommendation, category, _reasons = phase7_production_recommendation()

    lines = [
        APP_NAME,
        PHASE8_LABEL,
        "",
        "Read-only Phase 8 Computer Use feasibility scope report.",
        "",
        "Implementation status:",
        f"- {PHASE8_COMPUTER_USE_IMPLEMENTATION_STATUS}.",
        "- This command is a scope and readiness scaffold. It does not perform a live Computer Use observation.",
        "- Computer Use imported or invoked: no.",
        "- Desktop inspected: no.",
        "- State mutated: no.",
        "- Clipboard written: no.",
        "- Prompt pasted, typed, submitted, marked complete, or advanced: no.",
        "- Prompt #35 automated: no.",
        "",
        "Phase 7 production baseline:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Computer Use feasibility work does not change production readiness by itself.",
        f"- Readiness-approved targets: {approved_targets}.",
        "- Chrome readiness status: not approved.",
        "- ChatGPT.app readiness status: not approved.",
        "- Automatic advancement status: disabled.",
        "- Prompt #35 remains manual by default.",
        "",
        "Explicit authorization boundary:",
        "- Computer Use live observation is authorized only through a dedicated explicitly invoked, read-only feasibility command.",
        "- This scaffold defines the allowed inspection surface and remains separate from the Phase 9 live observation command, the Phase 10 adapter session test command, and the Phase 11 bridge validation command.",
        "- Any live Computer Use observation must be target-specific, documented, and separated from readiness approval.",
        "",
        "Allowed read-only Computer Use inspection surface:",
    ]
    lines.extend(f"- {item}" for item in PHASE8_ALLOWED_COMPUTER_USE_INSPECTION_SURFACE)
    lines.extend(["", "Prohibited Computer Use actions:"])
    lines.extend(f"- {item}" for item in PHASE8_PROHIBITED_COMPUTER_USE_ACTIONS)
    lines.extend(["", "Mandatory pause conditions:"])
    lines.extend(f"- {item}" for item in PHASE8_PAUSE_CONDITIONS)
    lines.extend(["", "Testing requirements before live observation:"])
    lines.extend(f"- {item}" for item in PHASE8_TEST_REQUIREMENTS)
    lines.extend(
        [
            "",
            "Saved state context:",
            f"- State path: {load_result.path}",
            f"- State status: {load_result.message}",
            f"- Run id: {state.run_id or '(not initialized)'}",
            f"- Topic: {state.topic or '(not set)'}",
            f"- Selected target: {state.selected_target}",
            f"- Run status: {state.run_status}",
            f"- Current prompt index: {format_current_prompt_index(state)}",
            "- Saved state is reported for operator context only; this report does not approve, resume, advance, or mutate it.",
            "",
            "Verification commands:",
        ]
    )
    lines.extend(f"- {command}" for command in PHASE8_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Read-only guarantees for this report:",
            "- State mutated: no.",
            "- Desktop action executed: no.",
            "- Clipboard written: no.",
            "- Prompt pasted, typed, submitted, marked complete, or advanced: no.",
            "- Prompt #35 automated: no.",
            "- Credentials, cookies, browser profiles, browser sessions, access tokens, API keys, and OAuth material inspected: no.",
            "- Computer Use imported or invoked: no.",
            "- Live Chrome, ChatGPT.app, macOS Accessibility permission, browser profile, network access, or live ChatGPT session required: no.",
        ]
    )
    return "\n".join(lines)


def build_phase9_live_readonly_computer_use_observation_report(
    load_result: StateLoadResult,
    result: Phase9ComputerUseObservationResult,
) -> str:
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    recommendation, category, _reasons = phase7_production_recommendation()

    lines = [
        APP_NAME,
        PHASE9_LABEL,
        "",
        "Dedicated live read-only Computer Use feasibility observation report.",
        f"Dedicated command: {PHASE9_OBSERVATION_COMMAND}.",
        "This command is the only Phase 9 path allowed to invoke live Computer Use observation.",
        "",
        "Observation result:",
        f"- Observation status: {result.observation_status}.",
        f"- Requested target: {result.requested_target}.",
        f"- Observed target classification: {result.observed_target_classification}.",
        f"- High-level UI state classification: {result.ui_state_classification}.",
        f"- Target appears potentially observable: {'yes' if result.potentially_observable else 'no'}.",
        f"- Confidence: {result.confidence:.2f}.",
        f"- Reason: {result.reason}",
        f"- Observation timestamp UTC: {result.observation_timestamp_utc}",
        f"- Explicit safety result: {result.safety_result}.",
        f"- Read-only result: {'yes' if result.read_only else 'no'}.",
        f"- Computer Use invoked: {'yes' if result.computer_use_invoked else 'no'}.",
        f"- Live observation performed: {'yes' if result.live_observation_performed else 'no'}.",
        "",
        "Phase 7 production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 9 feasibility observation does not change production readiness by itself.",
        f"- Readiness-approved targets: {approved_targets}.",
        "- Chrome readiness status: not approved.",
        "- ChatGPT.app readiness status: not approved.",
        f"- Automatic advancement status: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Topic: {state.topic or '(not set)'}",
        f"- Selected target: {state.selected_target}",
        f"- Run status: {state.run_status}",
        f"- Current prompt index: {format_current_prompt_index(state)}",
        "- Saved state is context only; Phase 9 does not approve, resume, advance, or mutate it.",
        "",
        "Read-only boundary:",
        "- Observation is limited to high-level, non-secret target and UI-state classification.",
        "- The command must not store screenshots, raw page contents, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
        "- Login, account, subscription, verification, security, credential, profile, cookie, browser-session, token, OAuth, API-key, ambiguous target-focus, ambiguous input-focus, and ambiguous response-completion states produce conservative non-success results.",
        "",
        "Prohibited actions:",
    ]
    lines.extend(f"- {item}" for item in PHASE8_PROHIBITED_COMPUTER_USE_ACTIONS)
    lines.extend(["", "Mandatory pause or refusal conditions:"])
    lines.extend(f"- {item}" for item in PHASE9_PAUSE_CONDITIONS)
    lines.extend(["", "Testing requirements:"])
    lines.extend(f"- {item}" for item in PHASE9_TEST_REQUIREMENTS)
    lines.extend(["", "Verification commands:"])
    lines.extend(f"- {command}" for command in PHASE9_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Safety guarantees for this report:",
            "- State mutated: no.",
            f"- Desktop action executed: {'yes' if result.desktop_action_executed else 'no'}.",
            f"- Clipboard read: {'yes' if result.clipboard_read else 'no'}.",
            f"- Clipboard written: {'yes' if result.clipboard_written else 'no'}.",
            f"- Prompt submitted: {'yes' if result.prompt_submitted else 'no'}.",
            f"- Prompt marked complete: {'yes' if result.prompt_marked_complete else 'no'}.",
            f"- Prompt advanced: {'yes' if result.prompt_advanced else 'no'}.",
            f"- Prompt #35 automated: {'yes' if result.prompt_35_automated else 'no'}.",
            f"- Automatic advancement enabled: {'yes' if result.automatic_advancement_enabled else 'no'}.",
            f"- Screenshots stored: {'yes' if result.screenshots_stored else 'no'}.",
            f"- Raw page contents stored: {'yes' if result.raw_page_contents_stored else 'no'}.",
            f"- Raw Accessibility text stored: {'yes' if result.raw_accessibility_text_stored else 'no'}.",
            f"- Sensitive material stored: {'yes' if result.sensitive_material_stored else 'no'}.",
            "- Credentials, cookies, browser profiles, browser sessions, access tokens, API keys, OAuth material, and ChatGPT authentication material inspected or stored: no.",
            "- Browser debugging, Playwright, Selenium, direct ChatGPT web DOM automation, and API prompt submission used: no.",
        ]
    )
    return "\n".join(lines)


def build_phase10_authorized_computer_use_adapter_session_test_report(
    load_result: StateLoadResult,
    result: Phase10ComputerUseAdapterSessionTestResult,
) -> str:
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    recommendation, category, _reasons = phase7_production_recommendation()

    lines = [
        APP_NAME,
        PHASE10_LABEL,
        "",
        "Dedicated authorized Computer Use adapter session test report.",
        f"Dedicated command: {PHASE10_ADAPTER_SESSION_TEST_COMMAND}.",
        "This command is the only Phase 10 path allowed to invoke the Phase 10 Computer Use adapter.",
        "Phase 10 is an authorized adapter session test, not production automation.",
        "The local CLI does not claim ordinary Python runtime access to the bundled Computer Use plugin.",
        f"Any live Phase 10 bridge must be explicit, such as dependency injection or the development-only / Codex-session-only environment variable {PHASE10_CODEX_SESSION_ADAPTER_ENV}.",
        "",
        "Session test result:",
        f"- Command identity: {result.command_identity}.",
        f"- Session test status: {result.session_test_status}.",
        f"- Requested target: {result.requested_target}.",
        f"- Adapter available: {'yes' if result.adapter_available else 'no'}.",
        f"- Computer Use invoked: {'yes' if result.computer_use_invoked else 'no'}.",
        f"- Live observation performed: {'yes' if result.live_observation_performed else 'no'}.",
        f"- Agentic action attempted: {'yes' if result.agentic_action_attempted else 'no'}.",
        f"- Prompt pasted: {'yes' if result.prompt_pasted else 'no'}.",
        f"- Prompt typed: {'yes' if result.prompt_typed else 'no'}.",
        f"- Prompt submitted: {'yes' if result.prompt_submitted else 'no'}.",
        f"- Prompt marked complete: {'yes' if result.prompt_marked_complete else 'no'}.",
        f"- Prompt advanced: {'yes' if result.prompt_advanced else 'no'}.",
        f"- Prompt #35 involved: {'yes' if result.prompt_35_involved else 'no'}.",
        f"- State mutated signal: {'yes' if result.state_mutated_signal else 'no'}.",
        f"- Observed target classification: {result.observed_target_classification}.",
        f"- High-level UI state classification: {result.ui_state_classification}.",
        f"- Confidence: {result.confidence:.2f}.",
        f"- Reason: {result.reason}",
        f"- Observation timestamp UTC: {result.observation_timestamp_utc}",
        f"- Safety result: {result.safety_result}.",
        f"- State mutation result: {result.state_mutation_result}.",
        f"- Prohibited-material result: {result.prohibited_material_result}.",
        f"- Production-readiness result: {result.production_readiness_result}.",
        f"- Read-only result: {'yes' if result.read_only else 'no'}.",
        "",
        "Phase 7 production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 10 does not approve Chrome or ChatGPT.app for automatic advancement.",
        "- Phase 10 does not enable automatic advancement.",
        "- Phase 10 does not automate Prompt #35.",
        f"- Readiness-approved targets: {approved_targets}.",
        "- Chrome readiness status: not approved.",
        "- ChatGPT.app readiness status: not approved.",
        f"- Automatic advancement status: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Topic: {state.topic or '(not set)'}",
        f"- Selected target: {state.selected_target}",
        f"- Run status: {state.run_status}",
        f"- Current prompt index: {format_current_prompt_index(state)}",
        "- Saved state is context only; Phase 10 does not approve, resume, advance, or mutate it.",
        "",
        "Safety boundary:",
        f"- {PHASE10_RUNTIME_LIMITATION}",
        f"- The only built-in bridge hint is {PHASE10_CODEX_SESSION_ADAPTER_ENV}, and it is reserved for explicitly labeled development-only / Codex-session-only use.",
        "- Phase 10 stores no screenshots, raw page contents, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
        "- Phase 10 does not inspect credentials, cookies, browser profiles, browser sessions, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
        "- Login, account, subscription, verification, security, credential, cookie, browser-profile, browser-session, token, OAuth, API-key, ambiguous target-focus, ambiguous input-focus, ambiguous response-completion, and any action-requiring state produce conservative non-success results.",
        "- Any future agentic action class must be separately named, separately gated, separately tested, and separately documented.",
        "",
        "Prohibited actions:",
    ]
    lines.extend(f"- {item}" for item in PHASE10_PROHIBITED_ACTIONS)
    lines.extend(["", "Mandatory pause or refusal conditions:"])
    lines.extend(f"- {item}" for item in PHASE10_PAUSE_CONDITIONS)
    lines.extend(["", "Testing requirements:"])
    lines.extend(f"- {item}" for item in PHASE10_TEST_REQUIREMENTS)
    lines.extend(["", "Verification commands:"])
    lines.extend(f"- {command}" for command in PHASE10_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Safety guarantees for this report:",
            "- Local autorunner state mutated: no.",
            "- Existing desktop action paths called: no.",
            f"- Desktop action executed: {'yes' if result.desktop_action_executed else 'no'}.",
            f"- State mutated signal: {'yes' if result.state_mutated_signal else 'no'}.",
            f"- Clipboard read: {'yes' if result.clipboard_read else 'no'}.",
            f"- Clipboard written: {'yes' if result.clipboard_written else 'no'}.",
            f"- Automatic advancement enabled: {'yes' if result.automatic_advancement_enabled else 'no'}.",
            f"- Screenshots stored: {'yes' if result.screenshots_stored else 'no'}.",
            f"- Raw page contents stored: {'yes' if result.raw_page_contents_stored else 'no'}.",
            f"- Raw Accessibility text stored: {'yes' if result.raw_accessibility_text_stored else 'no'}.",
            f"- Sensitive material stored: {'yes' if result.sensitive_material_stored else 'no'}.",
            "- Browser debugging, Playwright, Selenium, direct ChatGPT web DOM automation, and API prompt submission used: no.",
        ]
    )
    return "\n".join(lines)


def build_phase11_development_only_codex_session_only_bridge_validation_report(
    load_result: StateLoadResult,
    result: Phase11CodexSessionBridgeValidationResult,
) -> str:
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    recommendation, category, _reasons = phase7_production_recommendation()

    lines = [
        APP_NAME,
        PHASE11_LABEL,
        "",
        "Dedicated development-only / Codex-session-only bridge validation report.",
        f"Dedicated command: {PHASE11_BRIDGE_VALIDATION_COMMAND}.",
        "This command is the only Phase 11 path allowed to invoke the Phase 11 bridge.",
        "Phase 11 validates only a development-only / Codex-session-only bridge boundary, not ordinary local Python runtime integration.",
        "The local CLI does not claim ordinary Python runtime access to the bundled Computer Use plugin.",
        f"Any live Phase 11 bridge must be explicit, such as dependency injection or the development-only / Codex-session-only environment variable {PHASE11_CODEX_SESSION_BRIDGE_ENV}.",
        "",
        "Validation result:",
        f"- Command identity: {result.command_identity}.",
        f"- Validation status: {result.validation_status}.",
        f"- Requested target: {result.requested_target}.",
        f"- Bridge available: {'yes' if result.bridge_available else 'no'}.",
        f"- Bridge invoked: {'yes' if result.bridge_invoked else 'no'}.",
        f"- Live observation performed: {'yes' if result.live_observation_performed else 'no'}.",
        f"- Observed target classification: {result.observed_target_classification}.",
        f"- High-level UI state classification: {result.ui_state_classification}.",
        f"- Confidence: {result.confidence:.2f}.",
        f"- Reason: {result.reason}",
        f"- Observation timestamp UTC: {result.observation_timestamp_utc}",
        f"- Safety result: {result.safety_result}.",
        f"- State mutation result: {result.state_mutation_result}.",
        f"- Prohibited-material result: {result.prohibited_material_result}.",
        f"- Production-readiness result: {result.production_readiness_result}.",
        f"- Read-only result: {'yes' if result.read_only else 'no'}.",
        "",
        "Phase 7 production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 11 does not approve Chrome or ChatGPT.app for automatic advancement.",
        "- Phase 11 does not enable automatic advancement.",
        "- Phase 11 does not automate Prompt #35.",
        f"- Readiness-approved targets: {approved_targets}.",
        "- Chrome readiness status: not approved.",
        "- ChatGPT.app readiness status: not approved.",
        f"- Automatic advancement status: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Topic: {state.topic or '(not set)'}",
        f"- Selected target: {state.selected_target}",
        f"- Run status: {state.run_status}",
        f"- Current prompt index: {format_current_prompt_index(state)}",
        "- Saved state is context only; Phase 11 does not approve, resume, advance, or mutate it.",
        "",
        "Safety boundary:",
        f"- {PHASE10_RUNTIME_LIMITATION}",
        f"- The only built-in bridge hint is {PHASE11_CODEX_SESSION_BRIDGE_ENV}, and it is reserved for explicitly labeled development-only / Codex-session-only use.",
        "- Phase 11 does not represent the bridge as ordinary local Python runtime integration.",
        "- Phase 11 stores no screenshots, raw page contents, raw Accessibility text, browser contents, browser profiles, session material, cookies, credentials, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
        "- Phase 11 does not inspect credentials, cookies, browser profiles, browser sessions, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
        "- Login, account, subscription, verification, security, credential, cookie, browser-profile, browser-session, token, OAuth, API-key, modal, ambiguous target-focus, ambiguous input-focus, ambiguous response-completion, and any action-requiring state produce conservative non-success results.",
        "- Phase 10 remains separate; Phase 11 does not expand or repurpose the Phase 10 adapter session test boundary.",
        "",
        "Prohibited actions:",
    ]
    lines.extend(f"- {item}" for item in PHASE11_PROHIBITED_ACTIONS)
    lines.extend(["", "Mandatory pause or refusal conditions:"])
    lines.extend(f"- {item}" for item in PHASE11_PAUSE_CONDITIONS)
    lines.extend(["", "Testing requirements:"])
    lines.extend(f"- {item}" for item in PHASE11_TEST_REQUIREMENTS)
    lines.extend(["", "Verification commands:"])
    lines.extend(f"- {command}" for command in PHASE11_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Safety guarantees for this report:",
            "- Local autorunner state mutated: no.",
            f"- Existing desktop action paths called: {'yes' if result.desktop_action_executed else 'no'}.",
            f"- Clipboard read: {'yes' if result.clipboard_read else 'no'}.",
            f"- Clipboard written: {'yes' if result.clipboard_written else 'no'}.",
            f"- Prompt pasted: {'yes' if result.prompt_pasted else 'no'}.",
            f"- Prompt typed: {'yes' if result.prompt_typed else 'no'}.",
            f"- Prompt submitted: {'yes' if result.prompt_submitted else 'no'}.",
            f"- Prompt marked complete: {'yes' if result.prompt_marked_complete else 'no'}.",
            f"- Prompt advanced: {'yes' if result.prompt_advanced else 'no'}.",
            f"- Prompt #35 involved: {'yes' if result.prompt_35_involved else 'no'}.",
            f"- Automatic advancement enabled: {'yes' if result.automatic_advancement_enabled else 'no'}.",
            f"- Screenshots stored: {'yes' if result.screenshots_stored else 'no'}.",
            f"- Raw page contents stored: {'yes' if result.raw_page_contents_stored else 'no'}.",
            f"- Raw Accessibility text stored: {'yes' if result.raw_accessibility_text_stored else 'no'}.",
            f"- Sensitive material stored: {'yes' if result.sensitive_material_stored else 'no'}.",
            "- Credentials, cookies, browser profiles, browser sessions, access tokens, API keys, OAuth material, and ChatGPT authentication material inspected or stored: no.",
            "- Browser debugging, Playwright, Selenium, direct ChatGPT web DOM automation, and API prompt submission used: no.",
        ]
    )
    return "\n".join(lines)


def build_phase12_development_only_codex_session_only_supervised_automation_report(
    load_result: StateLoadResult,
    result: Phase12SupervisedAutomationActionTestResult,
) -> str:
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    recommendation, category, _reasons = phase7_production_recommendation()

    lines = [
        APP_NAME,
        PHASE12_LABEL,
        "",
        "Dedicated development-only / Codex-session-only supervised automation action test report.",
        f"Dedicated command: {PHASE12_SUPERVISED_AUTOMATION_COMMAND}.",
        "This command is the only Phase 12 path allowed to invoke the Phase 12 automation bridge.",
        "Phase 12 validates a development-only / Codex-session-only bridge boundary and may execute exactly one explicitly requested supervised action class.",
        "Paste-capable Phase 12 actions require bounded post-paste verification that the current prompt is present in the intended ChatGPT input before any submission is recorded.",
        "The local CLI does not claim ordinary Python runtime access to the bundled Computer Use plugin.",
        f"Any live Phase 12 bridge must be explicit, such as dependency injection or the development-only / Codex-session-only environment variable {PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}.",
        "",
        "Automation result:",
        f"- Command identity: {result.command_identity}.",
        f"- Automation status: {result.automation_status}.",
        f"- Requested target: {result.requested_target}.",
        f"- Requested action: {result.requested_action}.",
        f"- Executed action: {result.executed_action}.",
        f"- Bridge available: {'yes' if result.bridge_available else 'no'}.",
        f"- Bridge invoked: {'yes' if result.bridge_invoked else 'no'}.",
        f"- Live observation performed: {'yes' if result.live_observation_performed else 'no'}.",
        f"- Observed target classification: {result.observed_target_classification}.",
        f"- High-level UI state classification: {result.ui_state_classification}.",
        f"- Confidence: {result.confidence:.2f}.",
        f"- Reason: {result.reason}",
        f"- Observation timestamp UTC: {result.observation_timestamp_utc}",
        f"- Safety result: {result.safety_result}.",
        f"- State mutation result: {result.state_mutation_result}.",
        f"- Prohibited-material result: {result.prohibited_material_result}.",
        f"- Production-readiness result: {result.production_readiness_result}.",
        f"- Read-only result: {'yes' if result.read_only else 'no'}.",
        "",
        "Phase 7 production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 12 does not approve Chrome or ChatGPT.app for automatic advancement.",
        "- Phase 12 does not enable automatic advancement outside a later separately named readiness-approved phase.",
        "- Phase 12 does not automate Prompt #35.",
        f"- Readiness-approved targets: {approved_targets}.",
        "- Chrome readiness status: not approved.",
        "- ChatGPT.app readiness status: not approved.",
        f"- Automatic advancement status: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Topic: {state.topic or '(not set)'}",
        f"- Selected target: {state.selected_target}",
        f"- Run status: {state.run_status}",
        f"- Current prompt index: {format_current_prompt_index(state)}",
        "",
        "Safety boundary:",
        f"- {PHASE10_RUNTIME_LIMITATION}",
        f"- The only built-in bridge hint is {PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}, and it is reserved for explicitly labeled development-only / Codex-session-only use.",
        f"- Only the explicitly requested action classes may run: {', '.join(PHASE12_ALLOWED_ACTIONS)}.",
        "- The operator's explicit focus confirmation must remain authoritative; Phase 12 does not re-activate the target after that confirmation.",
        "- Every guarded paste or submit step uses a bounded foreground-ready arming loop and refuses safely unless the selected target remains frontmost long enough to begin the guarded action.",
        "- Prompt #35 remains excluded, and queue advancement outside explicit existing state mutations remains prohibited.",
        "- Phase 12 still does not inspect credentials, cookies, browser profiles, browser sessions, access tokens, OAuth material, API keys, or ChatGPT authentication material.",
        "- Phase 10 and Phase 11 remain separate; Phase 12 does not repurpose those boundaries.",
        "",
        "Prohibited actions:",
    ]
    lines.extend(f"- {item}" for item in PHASE12_PROHIBITED_ACTIONS)
    lines.extend(["", "Mandatory pause or refusal conditions:"])
    lines.extend(f"- {item}" for item in PHASE12_PAUSE_CONDITIONS)
    lines.extend(["", "Testing requirements:"])
    lines.extend(f"- {item}" for item in PHASE12_TEST_REQUIREMENTS)
    lines.extend(["", "Verification commands:"])
    lines.extend(f"- {command}" for command in PHASE12_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Safety guarantees for this report:",
            f"- Local autorunner state mutated: {'yes' if result.state_mutated_signal else 'no'}.",
            f"- Existing desktop action paths called: {'yes' if result.desktop_action_executed else 'no'}.",
            f"- Clipboard read: {'yes' if result.clipboard_read else 'no'}.",
            f"- Clipboard written: {'yes' if result.clipboard_written else 'no'}.",
            f"- Prompt pasted: {'yes' if result.prompt_pasted else 'no'}.",
            f"- Prompt typed: {'yes' if result.prompt_typed else 'no'}.",
            f"- Prompt submitted: {'yes' if result.prompt_submitted else 'no'}.",
            f"- Prompt marked complete: {'yes' if result.prompt_marked_complete else 'no'}.",
            f"- Prompt advanced: {'yes' if result.prompt_advanced else 'no'}.",
            f"- Prompt #35 involved: {'yes' if result.prompt_35_involved else 'no'}.",
            f"- Automatic advancement enabled: {'yes' if result.automatic_advancement_enabled else 'no'}.",
            f"- Screenshots stored: {'yes' if result.screenshots_stored else 'no'}.",
            f"- Raw page contents stored: {'yes' if result.raw_page_contents_stored else 'no'}.",
            f"- Raw Accessibility text stored: {'yes' if result.raw_accessibility_text_stored else 'no'}.",
            f"- Sensitive material stored: {'yes' if result.sensitive_material_stored else 'no'}.",
            "- Credentials, cookies, browser profiles, browser sessions, access tokens, API keys, OAuth material, and ChatGPT authentication material inspected or stored: no.",
            "- Browser debugging, Playwright, Selenium, direct ChatGPT web DOM automation, and API prompt submission used: no.",
        ]
    )
    return "\n".join(lines)


def build_phase13_development_only_codex_session_only_full_automation_report(
    load_result: StateLoadResult,
    result: Phase13FullAutomationTestResult,
) -> str:
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    recommendation, category, _reasons = phase7_production_recommendation()
    attempted_targets = ", ".join(result.attempted_targets) if result.attempted_targets else "none"

    lines = [
        APP_NAME,
        PHASE13_LABEL,
        "",
        "Dedicated development-only / Codex-session-only full automation test report.",
        f"Dedicated command: {PHASE13_FULL_AUTOMATION_COMMAND}.",
        "This command is the only Phase 13 path allowed to invoke the Phase 13 full automation bridge.",
        "Phase 13 may automate prompts 1-34 under a bounded development-only / Codex-session-only bridge, explicit operator opt-in, ordered target fallback before submission, and explicit completion evidence.",
        "Prompt #35 remains manual by default and is excluded from this loop.",
        "The local CLI does not claim ordinary Python runtime access to the bundled Computer Use plugin.",
        f"Any live Phase 13 bridge must be explicit, such as dependency injection or the development-only / Codex-session-only environment variable {PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}.",
        "",
        "Automation result:",
        f"- Command identity: {result.command_identity}.",
        f"- Automation status: {result.automation_status}.",
        f"- Requested target selection: {result.requested_target}.",
        f"- Backend id: {result.backend_id}.",
        f"- Completed automated prompt count: {result.completed_prompt_count}.",
        f"- Last completed prompt index: {result.last_completed_prompt_index}.",
        f"- Attempted targets: {attempted_targets}.",
        f"- Bridge available: {'yes' if result.bridge_available else 'no'}.",
        f"- Bridge invoked: {'yes' if result.bridge_invoked else 'no'}.",
        f"- Live observation performed: {'yes' if result.live_observation_performed else 'no'}.",
        f"- Completion evidence source: {result.evidence_source}.",
        f"- Observed target classification: {result.observed_target_classification}.",
        f"- High-level UI state classification: {result.ui_state_classification}.",
        f"- Confidence: {result.confidence:.2f}.",
        f"- Reason: {result.reason}",
        f"- Observation timestamp UTC: {result.observation_timestamp_utc}",
        f"- Safety result: {result.safety_result}.",
        f"- State mutation result: {result.state_mutation_result}.",
        f"- Prohibited-material result: {result.prohibited_material_result}.",
        f"- Production-readiness result: {result.production_readiness_result}.",
        f"- Read-only result: {'yes' if result.read_only else 'no'}.",
        "",
        "Phase 7 production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 13 is a development-only full automation test boundary, not a production approval.",
        f"- Readiness-approved targets: {approved_targets}.",
        "- Chrome readiness status: not approved.",
        "- ChatGPT.app readiness status: not approved.",
        f"- Automatic advancement status outside explicit Phase 13 execution: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Topic: {state.topic or '(not set)'}",
        f"- Selected target: {state.selected_target}",
        f"- Selected backend: {state.selected_backend}",
        f"- Target fallback order: {', '.join(state.target_fallback_order) if state.target_fallback_order else 'none'}",
        f"- Automation mode: {state.automation_mode}",
        f"- Run status: {state.run_status}",
        f"- Current prompt index: {format_current_prompt_index(state)}",
        "",
        "Safety boundary:",
        f"- {PHASE10_RUNTIME_LIMITATION}",
        f"- The only built-in bridge hint is {PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV}, and it is reserved for explicitly labeled development-only / Codex-session-only use.",
        "- Ordered fallback is permitted only before successful submission of the current prompt.",
        "- Automatic completion marking requires explicit completion evidence; generic prompt or foreground visibility is insufficient.",
        "- Synthetic fixture summaries are not treated as truthful live completion evidence.",
        "- Automatic completion also requires either a prior waiting observation or a minimum bounded dwell after submission.",
        "- Prompt #35 remains excluded by default.",
        "",
        "Prohibited actions:",
    ]
    lines.extend(f"- {item}" for item in PHASE13_PROHIBITED_ACTIONS)
    lines.extend(["", "Mandatory pause or refusal conditions:"])
    lines.extend(f"- {item}" for item in PHASE13_PAUSE_CONDITIONS)
    lines.extend(["", "Testing requirements:"])
    lines.extend(f"- {item}" for item in PHASE13_TEST_REQUIREMENTS)
    lines.extend(["", "Verification commands:"])
    lines.extend(f"- {command}" for command in PHASE13_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Safety guarantees for this report:",
            f"- Local autorunner state mutated: {'yes' if result.state_mutated_signal else 'no'}.",
            f"- Existing desktop action paths called: {'yes' if result.desktop_action_executed else 'no'}.",
            f"- Clipboard read: {'yes' if result.clipboard_read else 'no'}.",
            f"- Clipboard written: {'yes' if result.clipboard_written else 'no'}.",
            f"- Prompt pasted: {'yes' if result.prompt_pasted else 'no'}.",
            f"- Prompt submitted: {'yes' if result.prompt_submitted else 'no'}.",
            f"- Prompt marked complete: {'yes' if result.prompt_marked_complete else 'no'}.",
            f"- Prompt advanced: {'yes' if result.prompt_advanced else 'no'}.",
            f"- Prompt #35 involved: {'yes' if result.prompt_35_involved else 'no'}.",
            f"- Automatic advancement enabled inside this explicit Phase 13 command: {'yes' if result.automatic_advancement_enabled else 'no'}.",
            f"- Screenshots stored: {'yes' if result.screenshots_stored else 'no'}.",
            f"- Raw page contents stored: {'yes' if result.raw_page_contents_stored else 'no'}.",
            f"- Raw Accessibility text stored: {'yes' if result.raw_accessibility_text_stored else 'no'}.",
            f"- Sensitive material stored: {'yes' if result.sensitive_material_stored else 'no'}.",
            "- Credentials, cookies, browser profiles, browser sessions, access tokens, API keys, OAuth material, and ChatGPT authentication material inspected or stored: no.",
            "- Browser debugging, Playwright, Selenium, direct ChatGPT web DOM automation, and API prompt submission used: no.",
        ]
    )
    return "\n".join(lines)


def build_phase14_official_codex_chrome_extension_feasibility_report(load_result: StateLoadResult) -> str:
    state = load_result.state
    approved_targets = ", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"
    recommendation, category, _reasons = phase7_production_recommendation()
    lines = [
        APP_NAME,
        PHASE14_LABEL,
        "",
        "Read-only Phase 14 official Codex Chrome Extension backend feasibility report.",
        f"Dedicated command: {PHASE14_CODEX_CHROME_EXTENSION_COMMAND}.",
        f"Backend identifier reserved for Phase 14 planning: {PHASE14_CODEX_CHROME_EXTENSION_BACKEND}.",
        "Phase 14 is separate from Phase 13. Phase 13 remains the development-only / Codex-session-only full automation bridge boundary.",
        "Phase 14 evaluates the official Codex Chrome Extension as a distinct future execution layer.",
        "This local Python report does not open Chrome, claim tabs, invoke the Codex Chrome Extension, use Computer Use, inspect the browser, or mutate state.",
        "The official extension connection can be exercised only from a Codex browser session or the dedicated Phase 14 live read-only observation bridge.",
        "",
        "Production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 14 is a feasibility scaffold, not production approval.",
        f"- Readiness-approved targets: {approved_targets}.",
        "- Chrome readiness status: not approved.",
        "- ChatGPT.app readiness status: not approved.",
        f"- Automatic advancement status outside explicit development commands: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Topic: {state.topic or '(not set)'}",
        f"- Selected target: {state.selected_target}",
        f"- Selected backend: {state.selected_backend}",
        f"- Target fallback order: {', '.join(state.target_fallback_order) if state.target_fallback_order else 'none'}",
        f"- Automation mode: {state.automation_mode}",
        f"- Run status: {state.run_status}",
        f"- Current prompt index: {format_current_prompt_index(state)}",
        "",
        "Narrow browser-control exception:",
        "- The existing prohibition on archived Playwright, Selenium, browser debugging protocols, hidden API submission, and arbitrary ChatGPT web DOM automation remains in force.",
        "- Phase 14 may use the official Codex Chrome Extension Playwright subset only inside an explicitly documented Codex-session bridge or dedicated Phase 14 command.",
        "- That narrow exception does not reactivate the archived Playwright Autorunner and does not authorize unsupported browser-control tools.",
        "",
        "Allowed Phase 14 surface:",
    ]
    lines.extend(f"- {item}" for item in PHASE14_ALLOWED_CODEX_CHROME_EXTENSION_SURFACE)
    lines.extend(["", "Prohibited actions:"])
    lines.extend(f"- {item}" for item in PHASE14_PROHIBITED_ACTIONS)
    lines.extend(["", "Mandatory pause or refusal conditions:"])
    lines.extend(f"- {item}" for item in PHASE14_PAUSE_CONDITIONS)
    lines.extend(["", "Testing requirements:"])
    lines.extend(f"- {item}" for item in PHASE14_TEST_REQUIREMENTS)
    lines.extend(["", "Verification commands:"])
    lines.extend(f"- {command}" for command in PHASE14_VERIFICATION_COMMANDS)
    lines.extend(
        [
            "",
            "Safety guarantees for this report:",
            "- Local autorunner state mutated: no.",
            "- Chrome opened or controlled: no.",
            "- Codex Chrome Extension invoked: no.",
            "- User tabs claimed or inspected: no.",
            "- Browser history, cookies, storage, profiles, passwords, credentials, access tokens, OAuth material, API keys, and ChatGPT authentication material inspected or stored: no.",
            "- Screenshots stored: no.",
            "- Raw page contents, raw DOM snapshots, raw Accessibility text, and browser contents stored: no.",
            "- Desktop action executed: no.",
            "- Clipboard read: no.",
            "- Clipboard written: no.",
            "- Prompt pasted, typed, submitted, marked complete, or advanced: no.",
            "- Prompt #35 automated: no.",
        ]
    )
    return "\n".join(lines)


def build_phase14_live_readonly_codex_chrome_extension_observation_report(
    load_result: StateLoadResult,
    result: Phase14CodexChromeExtensionObservationResult,
) -> str:
    state = load_result.state
    recommendation, category, _reasons = phase7_production_recommendation()
    lines = [
        APP_NAME,
        PHASE14_LABEL,
        "",
        "Live read-only Phase 14 official Codex Chrome Extension observation report.",
        f"Dedicated command: {PHASE14_LIVE_READONLY_OBSERVATION_COMMAND}.",
        "This command is the only Phase 14 local CLI path allowed to call a configured Phase 14 observation bridge.",
        f"Bridge environment variable: {PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV}.",
        f"Backend identifier reserved for Phase 14 planning: {PHASE14_CODEX_CHROME_EXTENSION_BACKEND}.",
        "",
        "Observation result:",
        f"- Requested target: {result.requested_target}.",
        f"- Bridge available: {'yes' if result.bridge_available else 'no'}.",
        f"- Bridge invoked: {'yes' if result.bridge_invoked else 'no'}.",
        f"- Codex Chrome Extension invoked by bridge summary: {'yes' if result.codex_chrome_extension_invoked else 'no'}.",
        f"- Live observation performed: {'yes' if result.live_observation_performed else 'no'}.",
        f"- Observation status: {result.observation_status}.",
        f"- Observed target classification: {result.observed_target_classification}.",
        f"- UI state classification: {result.ui_state_classification}.",
        f"- Prompt input visible: {'yes' if result.prompt_input_visible else 'no'}.",
        f"- Send button visible: {'yes' if result.send_button_visible else 'no'}.",
        f"- Prompt presence checked: {'yes' if result.prompt_presence_checked else 'no'}.",
        f"- Prompt input contains current prompt: {'yes' if result.prompt_input_contains_current_prompt else 'no'}.",
        f"- Prompt entry method: {result.prompt_entry_method}.",
        f"- Prompt entry attempted: {'yes' if result.prompt_entry_attempted else 'no'}.",
        f"- Prompt entry initial method: {result.prompt_entry_initial_method}.",
        f"- Prompt entry fallback method: {result.prompt_entry_fallback_method}.",
        f"- Prompt entry fallback attempted: {'yes' if result.prompt_entry_fallback_attempted else 'no'}.",
        f"- Prompt entry error classification: {result.prompt_entry_error_classification}.",
        f"- Prompt input selector: {result.prompt_input_selector}.",
        f"- Prompt input selector count: {result.prompt_input_selector_count}.",
        f"- Prompt input visible count: {result.prompt_input_visible_count}.",
        f"- Prompt input focus verified: {'yes' if result.prompt_input_focus_verified else 'no'}.",
        f"- Prompt input focus method: {result.prompt_input_focus_method}.",
        f"- Prompt input focus error classification: {result.prompt_input_focus_error_classification}.",
        f"- Prompt input active selector: {result.prompt_input_active_selector}.",
        f"- Prompt input active matches expected: {'yes' if result.prompt_input_active_matches_expected else 'no'}.",
        f"- Confidence: {result.confidence:.2f}.",
        f"- Reason: {result.reason}",
        f"- Observation timestamp UTC: {result.observation_timestamp_utc}.",
        f"- Safety result: {result.safety_result}.",
        f"- State mutation result: {result.state_mutation_result}.",
        f"- Prohibited material result: {result.prohibited_material_result}.",
        f"- Production readiness result: {result.production_readiness_result}.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Topic: {state.topic or '(not set)'}",
        f"- Selected target: {state.selected_target}",
        f"- Selected backend: {state.selected_backend}",
        f"- Automation mode: {state.automation_mode}",
        f"- Run status: {state.run_status}",
        f"- Current prompt index: {format_current_prompt_index(state)}",
        "",
        "Production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 14 read-only observation is not production approval.",
        f"- Automatic advancement status outside explicit development commands: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Safety guarantees and bridge summary flags:",
        f"- Local autorunner state mutated: {'yes' if result.state_mutated_signal else 'no'}.",
        f"- Read-only result: {'yes' if result.read_only else 'no'}.",
        f"- Tab created: {'yes' if result.tab_created else 'no'}.",
        f"- Tab finalized or closed/released: {'yes' if result.tab_finalized else 'no'}.",
        f"- User tabs claimed or inspected: {'yes' if result.user_tabs_claimed_or_inspected else 'no'}.",
        f"- Browser history inspected: {'yes' if result.browser_history_inspected else 'no'}.",
        (
            "- Cookies, storage, profiles, passwords, credentials, access tokens, OAuth material, API keys, "
            "or ChatGPT authentication material inspected: "
            f"{'yes' if result.cookies_storage_profiles_passwords_history_inspected else 'no'}."
        ),
        f"- Screenshots stored: {'yes' if result.screenshots_stored else 'no'}.",
        f"- Raw page contents stored: {'yes' if result.raw_page_contents_stored else 'no'}.",
        f"- Raw DOM snapshots stored: {'yes' if result.raw_dom_snapshots_stored else 'no'}.",
        f"- Raw Accessibility text stored: {'yes' if result.raw_accessibility_text_stored else 'no'}.",
        f"- Sensitive material stored: {'yes' if result.sensitive_material_stored else 'no'}.",
        f"- Desktop action executed: {'yes' if result.desktop_action_executed else 'no'}.",
        f"- Clipboard read: {'yes' if result.clipboard_read else 'no'}.",
        f"- Clipboard written: {'yes' if result.clipboard_written else 'no'}.",
        f"- Prompt pasted: {'yes' if result.prompt_pasted else 'no'}.",
        f"- Prompt typed: {'yes' if result.prompt_typed else 'no'}.",
        f"- Prompt submitted: {'yes' if result.prompt_submitted else 'no'}.",
        f"- Prompt marked complete: {'yes' if result.prompt_marked_complete else 'no'}.",
        f"- Prompt advanced: {'yes' if result.prompt_advanced else 'no'}.",
        f"- Prompt #35 involved: {'yes' if result.prompt_35_involved else 'no'}.",
        f"- Automatic advancement enabled: {'yes' if result.automatic_advancement_enabled else 'no'}.",
    ]
    return "\n".join(lines)


def build_phase14_nonsubmitting_prompt_presence_verification_report(
    load_result: StateLoadResult,
    result: Phase14CodexChromeExtensionObservationResult,
    *,
    prompt_index: int,
    topic: str,
    prompt_text: str,
) -> str:
    state = load_result.state
    recommendation, category, _reasons = phase7_production_recommendation()
    lines = [
        APP_NAME,
        PHASE14_LABEL,
        "",
        "Phase 14 non-submitting prompt-presence verification report.",
        f"Dedicated command: {PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND}.",
        "This command is the only Phase 14 local CLI path allowed to call a configured prompt-presence bridge.",
        f"Bridge environment variable: {PHASE14_PROMPT_PRESENCE_BRIDGE_ENV}.",
        "The command verifies prompt presence only; it does not authorize prompt submission or completion marking.",
        "",
        "Prompt verification target:",
        f"- Topic: {topic}.",
        f"- Prompt index: {prompt_index}.",
        f"- Prompt text: {prompt_text}",
        "",
        "Verification result:",
        f"- Requested target: {result.requested_target}.",
        f"- Bridge available: {'yes' if result.bridge_available else 'no'}.",
        f"- Bridge invoked: {'yes' if result.bridge_invoked else 'no'}.",
        f"- Codex Chrome Extension invoked by bridge summary: {'yes' if result.codex_chrome_extension_invoked else 'no'}.",
        f"- Live verification performed: {'yes' if result.live_observation_performed else 'no'}.",
        f"- Verification status: {result.observation_status}.",
        f"- Observed target classification: {result.observed_target_classification}.",
        f"- UI state classification: {result.ui_state_classification}.",
        f"- Prompt input visible: {'yes' if result.prompt_input_visible else 'no'}.",
        f"- Send button visible: {'yes' if result.send_button_visible else 'no'}.",
        f"- Prompt presence checked: {'yes' if result.prompt_presence_checked else 'no'}.",
        f"- Prompt input contains current prompt: {'yes' if result.prompt_input_contains_current_prompt else 'no'}.",
        f"- Prompt entry method: {result.prompt_entry_method}.",
        f"- Prompt entry attempted: {'yes' if result.prompt_entry_attempted else 'no'}.",
        f"- Prompt entry initial method: {result.prompt_entry_initial_method}.",
        f"- Prompt entry fallback method: {result.prompt_entry_fallback_method}.",
        f"- Prompt entry fallback attempted: {'yes' if result.prompt_entry_fallback_attempted else 'no'}.",
        f"- Prompt entry error classification: {result.prompt_entry_error_classification}.",
        f"- Prompt input selector: {result.prompt_input_selector}.",
        f"- Prompt input selector count: {result.prompt_input_selector_count}.",
        f"- Prompt input visible count: {result.prompt_input_visible_count}.",
        f"- Prompt input focus verified: {'yes' if result.prompt_input_focus_verified else 'no'}.",
        f"- Prompt input focus method: {result.prompt_input_focus_method}.",
        f"- Prompt input focus error classification: {result.prompt_input_focus_error_classification}.",
        f"- Prompt input active selector: {result.prompt_input_active_selector}.",
        f"- Prompt input active matches expected: {'yes' if result.prompt_input_active_matches_expected else 'no'}.",
        f"- Confidence: {result.confidence:.2f}.",
        f"- Reason: {result.reason}",
        f"- Observation timestamp UTC: {result.observation_timestamp_utc}.",
        f"- Safety result: {result.safety_result}.",
        f"- State mutation result: {result.state_mutation_result}.",
        f"- Prohibited material result: {result.prohibited_material_result}.",
        f"- Production readiness result: {result.production_readiness_result}.",
        "",
        "Saved state context:",
        f"- State path: {load_result.path}",
        f"- State status: {load_result.message}",
        f"- Run id: {state.run_id or '(not initialized)'}",
        f"- Selected target: {state.selected_target}",
        f"- Selected backend: {state.selected_backend}",
        f"- Automation mode: {state.automation_mode}",
        f"- Run status: {state.run_status}",
        f"- Saved current prompt index: {format_current_prompt_index(state)}",
        f"- Phase 14 test prompt index: {prompt_index}",
        f"- Phase 14 test prompt text: {prompt_text}",
        "",
        "Production baseline preserved:",
        f"- Current production recommendation remains: {recommendation}.",
        f"- Recommendation category remains: {category}.",
        "- Phase 14 prompt-presence verification is not production approval.",
        f"- Automatic advancement status outside explicit development commands: {'enabled' if PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED else 'disabled'}.",
        "- Prompt #35 remains manual by default.",
        "",
        "Safety guarantees and bridge summary flags:",
        f"- Local autorunner state mutated: {'yes' if result.state_mutated_signal else 'no'}.",
        f"- Read-only result: {'yes' if result.read_only else 'no'}.",
        f"- Non-submitting result: {'yes' if not result.prompt_submitted else 'no'}.",
        f"- Tab created: {'yes' if result.tab_created else 'no'}.",
        f"- Tab finalized or closed/released: {'yes' if result.tab_finalized else 'no'}.",
        f"- User tabs claimed or inspected: {'yes' if result.user_tabs_claimed_or_inspected else 'no'}.",
        f"- Browser history inspected: {'yes' if result.browser_history_inspected else 'no'}.",
        (
            "- Cookies, storage, profiles, passwords, credentials, access tokens, OAuth material, API keys, "
            "or ChatGPT authentication material inspected: "
            f"{'yes' if result.cookies_storage_profiles_passwords_history_inspected else 'no'}."
        ),
        f"- Screenshots stored: {'yes' if result.screenshots_stored else 'no'}.",
        f"- Raw page contents stored: {'yes' if result.raw_page_contents_stored else 'no'}.",
        f"- Raw DOM snapshots stored: {'yes' if result.raw_dom_snapshots_stored else 'no'}.",
        f"- Raw Accessibility text stored: {'yes' if result.raw_accessibility_text_stored else 'no'}.",
        f"- Sensitive material stored: {'yes' if result.sensitive_material_stored else 'no'}.",
        f"- Desktop action executed: {'yes' if result.desktop_action_executed else 'no'}.",
        f"- Clipboard read: {'yes' if result.clipboard_read else 'no'}.",
        f"- Clipboard written: {'yes' if result.clipboard_written else 'no'}.",
        f"- Prompt pasted or placed: {'yes' if result.prompt_pasted else 'no'}.",
        f"- Prompt typed: {'yes' if result.prompt_typed else 'no'}.",
        f"- Prompt submitted: {'yes' if result.prompt_submitted else 'no'}.",
        f"- Prompt marked complete: {'yes' if result.prompt_marked_complete else 'no'}.",
        f"- Prompt advanced: {'yes' if result.prompt_advanced else 'no'}.",
        f"- Prompt #35 involved: {'yes' if result.prompt_35_involved else 'no'}.",
        f"- Automatic advancement enabled: {'yes' if result.automatic_advancement_enabled else 'no'}.",
    ]
    return "\n".join(lines)


def build_run_report(load_result: StateLoadResult) -> str:
    state = load_result.state
    next_allowed, next_reason = current_submission_allowed(state)
    current_status = current_prompt_status(state)
    counts = prompt_state_counts(state)
    count_summary = ", ".join(f"{status}: {counts[status]}" for status in PROMPT_STATUSES if counts.get(status))
    ranges = ", ".join(prompt_state_ranges(state))
    pause_or_stop_label = "Stop reason" if state.run_status == "stopped" else "Pause reason"
    pause_or_stop_reason = state.pause_reason or "(none)"

    lines = [
        APP_NAME,
        STATUS_LABEL,
        "",
        "Read-only local run report.",
        f"State path: {load_result.path}",
        f"State status: {load_result.message}",
        f"Run id: {state.run_id or '(not initialized)'}",
        f"Run phase: {state.phase}",
        f"Run status: {state.run_status}",
        f"Selected target: {state.selected_target}",
        f"Selected backend: {state.selected_backend}",
        "Target fallback order: " + (", ".join(state.target_fallback_order) if state.target_fallback_order else "none"),
        f"Automation mode: {state.automation_mode}",
        f"Topic: {state.topic or '(not set)'}",
        f"Current prompt index: {format_current_prompt_index(state)}",
        f"Current prompt status: {current_status}",
        f"Prompt-state counts: {count_summary or 'none'}",
        f"Prompt-state ranges: {ranges or 'none'}",
        f"Last action: {state.last_planned_action or '(none)'}",
        f"{pause_or_stop_label}: {pause_or_stop_reason}",
        f"Failure reason: {state.failure_reason or '(none)'}",
        f"Next desktop submission allowed: {'yes' if next_allowed else 'no'} - {next_reason}",
        "Prompt #35 exclusion: Prompt #35 remains manual and is not generated, pasted, submitted, or exported by Phase 5, Phase 6, Phase 7, Phase 8, Phase 9, Phase 10, Phase 11, Phase 12, Phase 13, or Phase 14 reporting or automation tests.",
        f"Prompt #35 status: {prompt_35_handoff_state_label(state, state_loaded=load_result.loaded)}",
        "Prompt #35 preview available: yes; --prompt-35-preview prints a placeholder skeleton for manual use.",
        "Phase 5 readiness-approved targets: "
        + (", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"),
        f"Phase 4 advisory conclusion: {PHASE4_ADVISORY_CONCLUSION}",
        f"Next required manual action: {next_required_manual_action(state, state_loaded=load_result.loaded)}",
        "State mutated: no.",
        "Desktop action executed: no.",
    ]
    return "\n".join(lines)


def build_diagnostics_payload(load_result: StateLoadResult) -> dict[str, object]:
    state = load_result.state
    next_allowed, next_reason = current_submission_allowed(state)
    counts = prompt_state_counts(state)
    current_status = current_prompt_status(state)
    return {
        "application": APP_NAME,
        "phase": STATUS_LABEL,
        "status": STATUS_LABEL,
        "generated_at_utc": utc_timestamp(),
        "state": {
            "path": str(load_result.path),
            "loaded": load_result.loaded,
            "recovered": load_result.recovered,
            "message": load_result.message,
        },
        "run": {
            "run_id": state.run_id,
            "phase": state.phase,
            "run_status": state.run_status,
            "selected_target": state.selected_target,
            "selected_backend": state.selected_backend,
            "target_fallback_order": list(state.target_fallback_order),
            "automation_mode": state.automation_mode,
            "topic": state.topic,
            "created_at_utc": state.created_at_utc,
            "updated_at_utc": state.updated_at_utc,
            "stopped_at_utc": state.stopped_at_utc,
            "current_prompt_index": state.current_prompt_index,
            "current_prompt_status": current_status,
            "last_action": state.last_planned_action,
            "last_completion_confidence": state.last_completion_confidence,
            "last_completion_reason": state.last_completion_reason,
            "last_verified_input_surface": state.last_verified_input_surface,
            "paused": state.paused,
            "pause_or_stop_reason": state.pause_reason,
            "failure_reason": state.failure_reason,
        },
        "attempt_history_length": len(state.attempt_history),
        "prompt_state_counts": {status: counts[status] for status in PROMPT_STATUSES},
        "prompt_state_ranges": prompt_state_ranges(state),
        "next_desktop_submission": {
            "allowed": next_allowed,
            "reason": next_reason,
        },
        "prompt_35": {
            "excluded_from_phase5_reporting_actions": True,
            "manual_by_default": True,
            "metadata_contents_included": False,
        },
        "phase4_advisory_conclusion": PHASE4_ADVISORY_CONCLUSION,
        "phase5_readiness": {
            "approved_targets": list(PHASE5_READY_TARGETS),
            "targets": phase5_readiness_records(),
            "possibly_complete_sufficient_for_unapproved_targets": False,
            "automatic_advancement_enabled": False,
        },
        "next_required_manual_action": next_required_manual_action(state, state_loaded=load_result.loaded),
        "excluded_material": [
            "assistant response content",
            "official transcripts",
            "credentials",
            "cookies",
            "browser sessions",
            "browser profiles",
            "API keys",
            "OAuth material",
            "access tokens",
            "raw Accessibility text",
            "ChatGPT page contents",
            "Prompt #35 metadata contents",
        ],
    }


def export_diagnostics(load_result: StateLoadResult, destination: Path) -> Path:
    expanded = destination.expanduser()
    payload = build_diagnostics_payload(load_result)
    expanded.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return expanded


def prompt_35_required_metadata_lines() -> list[str]:
    return [f"- {field}" for field in prompt_35_required_metadata_fields()]


def prompt_35_required_timestamp_lines() -> list[str]:
    return [f"- {field}" for field in prompt_35_required_timestamp_formats()]


def build_prompt_35_status_report(load_result: StateLoadResult) -> str:
    state = load_result.state
    phase3_exists = is_phase3_run(state)
    prompts_complete = automated_prompts_complete(state)
    handoff_ready = at_prompt_35_handoff(state)
    state_label = prompt_35_handoff_state_label(state, state_loaded=load_result.loaded)
    lines = [
        APP_NAME,
        STATUS_LABEL,
        "",
        "Read-only Prompt #35 handoff status.",
        f"State path: {load_result.path}",
        f"State status: {load_result.message}",
        f"Phase 3 run exists: {'yes' if phase3_exists else 'no'}",
        f"Run id: {state.run_id or '(not initialized)'}",
        f"Topic: {state.topic or '(not set)'}",
        f"Selected target: {state.selected_target}",
        f"Current prompt index: {format_current_prompt_index(state)}",
        f"Run status: {state.run_status}",
        f"Prompts #1-#34 complete: {'yes' if prompts_complete else 'no'}",
        f"At Prompt #35 handoff: {'yes' if handoff_ready else 'no'}",
        f"Prompt #35 handoff state: {state_label}",
        f"Prompt #35 manual policy: {manual_prompt_35_notice()}",
        "Prompt #35 preview available: yes; use --prompt-35-preview for a manual skeleton reference.",
        "Prompt #35 automatic submission: disabled.",
        "Required Prompt #35 metadata fields:",
        *prompt_35_required_metadata_lines(),
        "Required timestamp formats:",
        *prompt_35_required_timestamp_lines(),
        f"Required closing phrase: {PROMPT_35_SUMMARY_REQUEST_PHRASE}",
        f"Next required manual action: {prompt_35_next_required_manual_action(state, state_loaded=load_result.loaded)}",
        "State mutated: no.",
        "Desktop action executed: no.",
        "Clipboard written: no.",
        "Prompt pasted, typed, submitted, marked complete, or advanced: no.",
    ]
    return "\n".join(lines)


def build_prompt_35_preview_report(load_result: StateLoadResult, cli_topic: str | None = None) -> str:
    state = load_result.state
    topic = " ".join((cli_topic or state.topic or "").strip().split())
    skeleton = render_prompt_35_metadata_skeleton(topic if topic else None)
    lines = [
        APP_NAME,
        STATUS_LABEL,
        "",
        "PROMPT #35 MANUAL PREVIEW ONLY",
        "This preview is a manual reference. It is not pasted, typed, submitted, copied to the clipboard, or saved.",
        "Live timestamp values included: no.",
        "AI-generated title inferred or fabricated: no.",
        "Automatic Prompt #35 submission: disabled.",
        "State mutated: no.",
        "Desktop action executed: no.",
        "Clipboard written: no.",
        "",
        "Use this skeleton only after Prompts #1-#34 are complete and Prompt #35 handoff is required.",
        "",
        skeleton,
    ]
    return "\n".join(lines)


def build_status_report(load_result: StateLoadResult) -> str:
    state = load_result.state
    next_allowed, next_reason = current_submission_allowed(state)
    lines = [
        APP_NAME,
        STATUS_LABEL,
        "",
        "Mode: supervised sequential submission for prompts 1-34 with manual completion confirmation.",
        f"State path: {load_result.path}",
        f"State status: {load_result.message}",
        f"Run phase: {state.phase}",
        f"Run status: {state.run_status}",
        f"Run id: {state.run_id or '(not initialized)'}",
        f"Created at UTC: {state.created_at_utc or '(not initialized)'}",
        f"Updated at UTC: {state.updated_at_utc or '(not initialized)'}",
        f"Selected target in state: {state.selected_target}",
        f"Selected backend in state: {state.selected_backend}",
        "Target fallback order in state: " + (", ".join(state.target_fallback_order) if state.target_fallback_order else "none"),
        f"Automation mode in state: {state.automation_mode}",
        f"Current prompt index in state: {format_current_prompt_index(state)}",
        "Phase 5 readiness-approved targets: "
        + (", ".join(PHASE5_READY_TARGETS) if PHASE5_READY_TARGETS else "none"),
        f"Topic in state: {state.topic or '(not set)'}",
        f"Last action: {state.last_planned_action or '(none)'}",
        f"Paused: {'yes' if state.paused else 'no'}",
        f"Next desktop submission allowed: {'yes' if next_allowed else 'no'} - {next_reason}",
        f"Next required manual action: {next_required_manual_action(state, state_loaded=load_result.loaded)}",
        f"Prompt #35 status: {prompt_35_handoff_state_label(state, state_loaded=load_result.loaded)}",
        f"Prompt #35 preview: available as manual reference with --prompt-35-preview.",
    ]
    if state.pause_reason:
        lines.append(f"Pause reason: {state.pause_reason}")
    if state.failure_reason:
        lines.append(f"Failure reason: {state.failure_reason}")
    if state.stopped_at_utc:
        lines.append(f"Stopped at UTC: {state.stopped_at_utc}")
    lines.extend(prompt_state_summary_lines(state))
    if is_phase3_run(state) and state.current_prompt_index <= AUTOMATED_PROMPT_COUNT:
        current = prompt_state_at(state, state.current_prompt_index)
        lines.extend(
            [
                f"Current prompt status: {current.status}",
                f"Current prompt submitted_at_utc: {current.submitted_at_utc or '(not submitted)'}",
                f"Current prompt completed_at_utc: {current.completed_at_utc or '(not completed)'}",
                f"Current prompt text: {get_prompt(state.topic, state.current_prompt_index)}",
            ]
        )
    elif state.current_prompt_index == MANUAL_PROMPT_INDEX:
        lines.append("Current prompt text: Prompt #35 is manual and is not generated or submitted by Phase 3.")
    lines.extend(
        [
            "",
            f"Protocol: {AUTOMATED_PROMPT_COUNT} automated prompts; Prompt #35 remains manual.",
            manual_prompt_35_notice(),
            "",
            "Phase 3 commands:",
            "- --new-run initializes a fresh supervised run and submits nothing.",
            "- --paste-current pastes the current prompt after explicit confirmation.",
            "- --submit-current presses Return after explicit confirmation.",
            "- --mark-complete records manual completion and advances the queue.",
            "- --retry-current, --pause, and --stop update local state without submitting anything.",
            "- --probe-completion runs a read-only advisory probe and never marks prompts complete.",
            "- Phase 5 automatic advancement is gated and has no approved targets by default.",
            "- --prompt-35-status reports the manual Prompt #35 handoff state without mutating state.",
            "- --prompt-35-preview prints a placeholder metadata skeleton without live timestamp values.",
            "- --phase7-production-readiness-report reviews production readiness without mutating state.",
            "- --phase8-computer-use-feasibility-report defines the read-only Computer Use feasibility scope without invoking Computer Use.",
            "- --phase9-live-readonly-computer-use-observation is the only dedicated Phase 9 path for live read-only Computer Use observation.",
            "- --phase10-authorized-computer-use-adapter-session-test is the only dedicated Phase 10 path for authorized Computer Use adapter session testing.",
            "- --phase11-development-only-codex-session-only-bridge-validation is the only dedicated Phase 11 path for development-only / Codex-session-only bridge validation.",
            "- --phase12-development-only-codex-session-only-supervised-automation-test is the only dedicated Phase 12 path for development-only / Codex-session-only supervised automation action testing.",
            "- --phase13-development-only-codex-session-only-full-automation-test is the only dedicated Phase 13 path for development-only / Codex-session-only full automation testing.",
            f"- {PHASE14_CODEX_CHROME_EXTENSION_COMMAND} reports the Phase 14 official Codex Chrome Extension feasibility boundary without invoking Chrome.",
            f"- {PHASE14_LIVE_READONLY_OBSERVATION_COMMAND} is the only dedicated Phase 14 path for live read-only Codex Chrome Extension observation.",
            f"- {PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND} is the only dedicated Phase 14 path for non-submitting prompt-presence verification.",
            "- --resume and --status inspect state without submitting anything.",
            "",
            "Phase 2 compatibility commands:",
            "- --copy-prompt-1 copies Prompt #1 to the clipboard without a numeric prefix.",
            f'- --paste-prompt-1 requires --target chrome|chatgpt-app, --confirm-input-focused, and --confirm-paste "{CONFIRM_PASTE_TEXT}".',
            f'- --submit-prompt-1 requires --target chrome|chatgpt-app, --confirm-input-focused, and --confirm-submit "{CONFIRM_SUBMIT_TEXT}".',
            "",
            "Available target descriptors:",
        ]
    )
    lines.extend(format_target_descriptor_lines())
    lines.extend(
        [
            "",
            "Safety boundary: status, dry-run, probe, run-report, readiness-status, phase7-production-readiness-report, phase8-computer-use-feasibility-report, phase14-official-codex-chrome-extension-feasibility-report, diagnostics-export, prompt-35-status, prompt-35-preview, help, and Phase 9 commands do not invoke the Phase 10 adapter, paste, type, write the clipboard, click Send, click Stop, press Return, submit prompts, export transcripts, inspect credentials, or control the ChatGPT web DOM.",
            "Completion probes are advisory only; even a possibly_complete result still requires manual --mark-complete.",
            "Computer Use: not used in Phase 5, Phase 6, or Phase 7. The Phase 8 feasibility scaffold defines read-only boundaries but does not import or invoke Computer Use. Phase 9 live read-only observation is available only through its dedicated explicit command and does not approve automatic advancement.",
            f"Phase 10: the authorized Computer Use adapter session test is available only through its dedicated explicit command. The first implementation remains a conservative adapter-boundary test: no prompt submission, no Prompt #35 automation, no target approval, and no automatic advancement. {PHASE10_RUNTIME_LIMITATION} Any live bridge must be explicitly labeled, such as the development-only / Codex-session-only {PHASE10_CODEX_SESSION_ADAPTER_ENV} path.",
            f"Phase 11: the development-only / Codex-session-only bridge validation is available only through its dedicated explicit command. It remains a conservative bridge-validation boundary: no prompt submission, no Prompt #35 automation, no target approval, and no automatic advancement. {PHASE10_RUNTIME_LIMITATION} Any live bridge must be explicitly labeled, such as the development-only / Codex-session-only {PHASE11_CODEX_SESSION_BRIDGE_ENV} path.",
            f"Phase 12: the supervised automation action test is available only through its dedicated explicit command. It may execute only the explicitly requested action class after exact confirmations, keeps Prompt #35 manual, and does not approve automatic advancement. {PHASE10_RUNTIME_LIMITATION} Any live bridge must be explicitly labeled, such as the development-only / Codex-session-only {PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV} path.",
            f"Phase 13: the full automation test is available only through its dedicated explicit command. It may automate prompts 1-34 with explicit completion evidence and ordered fallback before submission, keeps Prompt #35 manual by default, and remains development-only / Codex-session-only. {PHASE10_RUNTIME_LIMITATION} Any live bridge must be explicitly labeled, such as the development-only / Codex-session-only {PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV} path.",
            f"Phase 14: the official Codex Chrome Extension backend feasibility scaffold is available through {PHASE14_CODEX_CHROME_EXTENSION_COMMAND}. The read-only report does not invoke Chrome, claim tabs, inspect browser data, submit prompts, or approve automatic advancement. The live read-only observation boundary is available only through {PHASE14_LIVE_READONLY_OBSERVATION_COMMAND} with an explicitly configured {PHASE14_CODEX_CHROME_EXTENSION_OBSERVATION_BRIDGE_ENV} bridge. The non-submitting prompt-presence verification boundary is available only through {PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND} with an explicitly configured {PHASE14_PROMPT_PRESENCE_BRIDGE_ENV} bridge.",
            "Passive reports, help, imports, Phase 9 observation, and Phase 10 adapter session testing do not invoke the Phase 11 bridge.",
            "Desktop actions use explicit macOS clipboard/System Events commands only when their exact confirmation gates are supplied.",
        ]
    )
    return "\n".join(lines)


def build_dry_run_report(
    topic: str,
    target_selection: str,
    prompt_index: int,
) -> str:
    protocol_errors = validate_phase1_protocol(topic)
    prompts = generate_prompts(topic, include_numbers=False)
    plans = create_dry_run_plans(target_selection, topic, prompt_index)
    safety_errors = validate_non_submission_safety(plans)

    lines = [
        APP_NAME,
        STATUS_LABEL,
        "",
        "Dry-run mode: no desktop action will be executed.",
        f"Topic: {topic}",
        f"Prompt count generated: {len(prompts)}",
        f"Prompt fingerprint: {protocol_fingerprint(topic)}",
        f"Planned prompt index: {prompt_index}",
        f"Planned prompt text: {plans[0].prompt_text if plans else '(none)'}",
        "",
    ]

    if protocol_errors:
        lines.append("Protocol validation: failed")
        lines.extend(f"- {error}" for error in protocol_errors)
    else:
        lines.append("Protocol validation: passed for prompts 1-34.")

    if safety_errors:
        lines.append("Non-submission safety validation: failed")
        lines.extend(f"- {error}" for error in safety_errors)
    else:
        lines.append("Non-submission safety validation: passed.")

    lines.extend(["", "Planned target actions:"])
    for plan in plans:
        target = plan.target
        lines.append("")
        lines.append(f"[{target.target_id}] {target.display_name}")
        lines.append(f"Surface: {target.surface}")
        lines.append(
            "Preserves Time Stamper Chrome extension workflow: "
            + ("yes" if target.preserves_time_stamper_workflow else "no")
        )
        for action in plan.actions:
            mode = "current-report" if action.executable_in_phase1 else "future-plan"
            lines.append(f"{action.sequence}. {action.title} ({mode})")
            lines.append(f"   {action.description}")
            lines.append(f"   Uncertainty policy: {action.uncertainty_policy}.")

    lines.extend(["", manual_prompt_35_notice()])
    return "\n".join(lines)


def update_prompt_1_state_for_copy(state: DesktopAutorunnerState, topic: str, target: str) -> None:
    state.phase = "phase-2"
    state.topic = topic
    state.selected_target = target
    state.current_prompt_index = PHASE2_PROMPT_INDEX
    state.prompt_hash = protocol_fingerprint(topic)
    state.per_prompt[0].status = "copied"
    state.per_prompt[0].note = "Prompt #1 was copied or pasted; it has not been submitted."
    state.last_planned_action = "copy-or-paste-prompt-1"
    state.updated_at_utc = utc_timestamp()
    state.run_status = "active"
    state.paused = False
    state.pause_reason = ""
    state.failure_reason = ""


def update_prompt_1_state_for_submission(state: DesktopAutorunnerState, topic: str, target: str) -> None:
    state.phase = "phase-2"
    state.topic = topic
    state.selected_target = target
    state.current_prompt_index = PHASE2_PROMPT_INDEX
    state.prompt_hash = protocol_fingerprint(topic)
    state.per_prompt[0].status = "submitted"
    state.per_prompt[0].submitted_at_utc = utc_timestamp()
    state.per_prompt[0].note = "Prompt #1 was submitted. Response completion is not detected in Phase 2."
    state.last_planned_action = "submit-prompt-1"
    state.updated_at_utc = state.per_prompt[0].submitted_at_utc
    state.run_status = "paused"
    state.paused = True
    state.pause_reason = "Phase 2 stops after Prompt #1 submission; response completion requires manual review."
    state.failure_reason = ""


def update_state_for_failure(state: DesktopAutorunnerState, topic: str, target: str, message: str) -> None:
    state.phase = "phase-2"
    state.topic = topic
    state.selected_target = target
    state.current_prompt_index = PHASE2_PROMPT_INDEX
    state.prompt_hash = protocol_fingerprint(topic)
    state.per_prompt[0].status = "failed"
    state.per_prompt[0].note = message
    state.last_planned_action = "phase-2-action-failed"
    state.updated_at_utc = utc_timestamp()
    state.run_status = "paused"
    state.paused = True
    state.pause_reason = "Manual intervention required after Phase 2 action failure."
    state.failure_reason = message


def format_action_results(title: str, lines: list[str]) -> str:
    return "\n".join([APP_NAME, STATUS_LABEL, "", title, *lines])


def format_completion_probe_report(
    result: CompletionProbeResult,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> str:
    lines = [
        APP_NAME,
        STATUS_LABEL,
        "",
        "Read-only completion probe result.",
        f"State: {result.state}",
        f"Confidence: {result.confidence:.2f}",
        f"Reason: {result.reason}",
        f"Target: {result.target_id}",
        "Expected foreground applications: " + ", ".join(result.expected_applications),
        f"Foreground application: {result.foreground_application or '(not available)'}",
        f"Accessibility checked: {'yes' if result.accessibility_checked else 'no'}",
        f"Accessibility supported for this probe: {'yes' if result.accessibility_supported else 'no'}",
        f"Checked at UTC: {result.checked_at_utc}",
        f"State path inspected: {load_result.path}",
        "State mutated: no",
        "Read-only guarantee: no paste, typing, Return key, Send click, Stop click, clipboard write, prompt completion, or prompt advancement was performed.",
        "Manual completion rule: even a possibly_complete result remains advisory and still requires --mark-complete.",
    ]
    if is_phase3_run(state):
        lines.extend(
            [
                f"Saved run target: {state.selected_target}",
                f"Saved run status: {state.run_status}",
                f"Current prompt index: {format_current_prompt_index(state)}",
                f"Current local prompt status: {local_prompt_status_for_probe(state) or '(not available)'}",
            ]
        )
    else:
        lines.append("Saved Phase 3 run context: not initialized.")
    if result.signals:
        lines.append("Detected advisory signals:")
        lines.extend(f"- {signal}" for signal in result.signals)
    else:
        lines.append("Detected advisory signals: none")
    return "\n".join(lines)


def execute_phase12_requested_action(
    requested_action: str,
    target,
    state: DesktopAutorunnerState,
    state_path: Path,
    *,
    bridge: Phase12CodexSessionAutomationBridge | None = None,
    phase12_arming_timeout_seconds: float = PHASE12_DEFAULT_ARMING_TIMEOUT_SECONDS,
    phase12_arming_stable_seconds: float = PHASE12_DEFAULT_ARMING_STABLE_SECONDS,
) -> Phase12ActionExecutionOutcome:
    prompt_index = state.current_prompt_index
    prompt_text = get_prompt(state.topic, prompt_index)

    def fail_with_desktop_error(
        message: str,
        action: str,
        *,
        failure_kind: str = "desktop_action_failure",
        clipboard_written: bool,
        desktop_action_executed: bool,
        prompt_pasted_verified: bool = False,
        post_paste_verification: Phase12PostPasteVerificationAssessment | None = None,
    ) -> Phase12ActionExecutionOutcome:
        update_phase3_state_for_failure(state, target.target_id, message, action)
        save_state(state, state_path)
        return Phase12ActionExecutionOutcome(
            succeeded=False,
            failure_kind=failure_kind,
            failure_message=message,
            post_paste_verification=post_paste_verification,
            prompt_pasted_verified=prompt_pasted_verified,
            desktop_action_executed=desktop_action_executed,
            clipboard_written=clipboard_written,
        )

    def fail_with_post_paste_verification(
        verification: Phase12PostPasteVerificationAssessment,
        action: str,
    ) -> Phase12ActionExecutionOutcome:
        update_phase3_state_for_failure(state, target.target_id, verification.reason, action)
        save_state(state, state_path)
        return Phase12ActionExecutionOutcome(
            succeeded=False,
            failure_kind="post_paste_verification_failure",
            failure_message=verification.reason,
            post_paste_verification=verification,
            desktop_action_executed=True,
            clipboard_written=True,
        )

    def arm_target_for_guarded_action(
        action_label: str,
        *,
        clipboard_written: bool = False,
        desktop_action_executed: bool = False,
        prompt_pasted_verified: bool = False,
        post_paste_verification: Phase12PostPasteVerificationAssessment | None = None,
    ) -> Phase12ActionExecutionOutcome | None:
        arming = phase12_wait_for_target_foreground_ready(
            target,
            timeout_seconds=phase12_arming_timeout_seconds,
            stable_seconds=phase12_arming_stable_seconds,
        )
        if arming.ok:
            return None
        return fail_with_desktop_error(
            arming.message,
            f"phase12-arm-{action_label}-current-prompt-{prompt_index}-failed",
            failure_kind="foreground_ready_arming_failure",
            clipboard_written=clipboard_written,
            desktop_action_executed=desktop_action_executed,
            prompt_pasted_verified=prompt_pasted_verified,
            post_paste_verification=post_paste_verification,
        )

    def verify_after_paste() -> Phase12PostPasteVerificationAssessment:
        if bridge is None:
            return Phase12PostPasteVerificationAssessment(
                verification_status="failed",
                observed_target_classification=target.target_id,
                ui_state_classification="post_paste_verification_unavailable",
                confidence=0.0,
                reason=(
                    "Post-paste verification is unavailable because no development-only / Codex-session-only "
                    "Phase 12 bridge is configured for bounded prompt-presence confirmation."
                ),
                observation_timestamp_utc=utc_timestamp(),
                safety_result="failed_due_to_missing_post_paste_verification_bridge",
                prohibited_material_result="not_inspected_no_prohibited_material_assessment",
                bridge_available=False,
                bridge_invoked=False,
                live_observation_performed=False,
            )
        return phase12_verify_current_prompt_present_after_paste(
            bridge=bridge,
            requested_target=target.target_id,
            requested_action=requested_action,
            prompt_index=prompt_index,
            topic=state.topic,
            prompt_text=prompt_text,
        )

    if requested_action == "paste_current":
        arming_failure = arm_target_for_guarded_action("paste")
        if arming_failure is not None:
            return arming_failure
        results = activate_and_paste_prompt(target, state.topic, prompt_index)
        if all_results_ok(results):
            verification = verify_after_paste()
            if verification.verification_status != "verified":
                return fail_with_post_paste_verification(
                    verification,
                    f"phase12-paste-current-prompt-{prompt_index}-post-paste-verification-failed",
                )
            update_state_for_current_paste(state, target.target_id)
            save_state(state, state_path)
            return Phase12ActionExecutionOutcome(
                succeeded=True,
                post_paste_verification=verification,
                prompt_pasted_verified=True,
                desktop_action_executed=True,
                clipboard_written=True,
            )
        message = "; ".join(item.message for item in results if not item.ok) or "Unknown paste failure."
        return fail_with_desktop_error(
            message,
            f"phase12-paste-current-prompt-{prompt_index}-failed",
            clipboard_written=True,
            desktop_action_executed=True,
        )

    if requested_action == "submit_current":
        arming_failure = arm_target_for_guarded_action("submit")
        if arming_failure is not None:
            return arming_failure
        results = activate_and_submit_prompt(target)
        if all_results_ok(results):
            update_state_for_current_submission(state, target.target_id)
            save_state(state, state_path)
            return Phase12ActionExecutionOutcome(
                succeeded=True,
                prompt_submitted=True,
                desktop_action_executed=True,
                clipboard_written=False,
            )
        message = "; ".join(item.message for item in results if not item.ok) or "Unknown submission failure."
        return fail_with_desktop_error(
            message,
            f"phase12-submit-current-prompt-{prompt_index}-failed",
            clipboard_written=False,
            desktop_action_executed=True,
        )

    if requested_action == "paste_and_submit_current":
        arming_failure = arm_target_for_guarded_action("paste-and-submit-paste")
        if arming_failure is not None:
            return arming_failure
        paste_results = activate_and_paste_prompt(target, state.topic, prompt_index)
        if not all_results_ok(paste_results):
            message = "; ".join(item.message for item in paste_results if not item.ok) or "Unknown paste failure."
            return fail_with_desktop_error(
                message,
                f"phase12-paste-and-submit-current-prompt-{prompt_index}-paste-failed",
                clipboard_written=True,
                desktop_action_executed=True,
            )

        verification = verify_after_paste()
        if verification.verification_status != "verified":
            return fail_with_post_paste_verification(
                verification,
                f"phase12-paste-and-submit-current-prompt-{prompt_index}-post-paste-verification-failed",
            )

        arming_failure = arm_target_for_guarded_action(
            "paste-and-submit-submit",
            clipboard_written=True,
            desktop_action_executed=True,
            prompt_pasted_verified=True,
            post_paste_verification=verification,
        )
        if arming_failure is not None:
            return arming_failure
        submit_results = activate_and_submit_prompt(target)
        if all_results_ok(submit_results):
            update_state_for_current_submission(state, target.target_id)
            save_state(state, state_path)
            return Phase12ActionExecutionOutcome(
                succeeded=True,
                post_paste_verification=verification,
                prompt_pasted_verified=True,
                prompt_submitted=True,
                desktop_action_executed=True,
                clipboard_written=True,
            )
        message = "; ".join(item.message for item in submit_results if not item.ok) or "Unknown submission failure."
        return fail_with_desktop_error(
            message,
            f"phase12-paste-and-submit-current-prompt-{prompt_index}-submit-failed",
            clipboard_written=True,
            desktop_action_executed=True,
        )

    raise ValueError(f"Unsupported Phase 12 action: {requested_action}")


def phase12_success_result_flags(requested_action: str) -> dict[str, bool]:
    if requested_action == "paste_current":
        return {
            "prompt_pasted": True,
            "prompt_submitted": False,
            "desktop_action_executed": True,
            "state_mutated_signal": True,
            "clipboard_written": True,
        }
    if requested_action == "submit_current":
        return {
            "prompt_pasted": False,
            "prompt_submitted": True,
            "desktop_action_executed": True,
            "state_mutated_signal": True,
            "clipboard_written": False,
        }
    if requested_action == "paste_and_submit_current":
        return {
            "prompt_pasted": True,
            "prompt_submitted": True,
            "desktop_action_executed": True,
            "state_mutated_signal": True,
            "clipboard_written": True,
        }
    raise ValueError(f"Unsupported Phase 12 action: {requested_action}")


def handle_copy_prompt_1(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    topic = resolve_required_topic(args.topic, state, parser)
    result = copy_prompt_1_to_clipboard(topic)
    if result.ok:
        update_prompt_1_state_for_copy(state, topic, args.target or state.selected_target)
        save_state(state, args.state_path)
        print(
            format_action_results(
                "Prompt #1 clipboard copy complete.",
                [
                    f"Prompt text: {get_prompt(topic, PHASE2_PROMPT_INDEX)}",
                    f"State saved: {args.state_path.expanduser()}",
                    "Submission status: not submitted.",
                ],
            )
        )
        return 0
    update_state_for_failure(state, topic, args.target, result.message)
    save_state(state, args.state_path)
    print(format_action_results("Prompt #1 clipboard copy failed.", [result.message]), file=sys.stderr)
    return 1


def handle_paste_prompt_1(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    if args.confirm_paste != CONFIRM_PASTE_TEXT:
        parser.error(f'--paste-prompt-1 requires --confirm-paste "{CONFIRM_PASTE_TEXT}".')
    if not args.confirm_input_focused:
        parser.error("--paste-prompt-1 requires --confirm-input-focused after verifying the selected ChatGPT input is focused.")
    topic = resolve_required_topic(args.topic, state, parser)
    try:
        target = require_single_target(args.target)
    except ValueError as exc:
        parser.error(str(exc))
    results = activate_and_paste_prompt_1(target, topic)
    messages = [f"- {result.action_id}: {result.message}" for result in results]
    if all_results_ok(results):
        update_prompt_1_state_for_copy(state, topic, target.target_id)
        state.last_planned_action = "paste-prompt-1"
        save_state(state, args.state_path)
        print(
            format_action_results(
                "Prompt #1 paste command completed.",
                [
                    f"Target: {target.display_name}",
                    *messages,
                    f"State saved: {args.state_path.expanduser()}",
                    "Submission status: not submitted.",
                ],
            )
        )
        return 0
    message = "; ".join(item.message for item in results if not item.ok) or "Unknown paste failure."
    update_state_for_failure(state, topic, target.target_id, message)
    save_state(state, args.state_path)
    print(format_action_results("Prompt #1 paste command failed.", messages), file=sys.stderr)
    return 1


def handle_submit_prompt_1(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    if args.confirm_submit != CONFIRM_SUBMIT_TEXT:
        parser.error(f'--submit-prompt-1 requires --confirm-submit "{CONFIRM_SUBMIT_TEXT}".')
    if not args.confirm_input_focused:
        parser.error("--submit-prompt-1 requires --confirm-input-focused after verifying Prompt #1 is in the ChatGPT input.")
    topic = resolve_required_topic(args.topic, state, parser)
    try:
        target = require_single_target(args.target)
    except ValueError as exc:
        parser.error(str(exc))
    results = activate_and_submit_prompt_1(target)
    messages = [f"- {result.action_id}: {result.message}" for result in results]
    if all_results_ok(results):
        update_prompt_1_state_for_submission(state, topic, target.target_id)
        save_state(state, args.state_path)
        print(
            format_action_results(
                "Prompt #1 submit command completed.",
                [
                    f"Target: {target.display_name}",
                    *messages,
                    f"State saved: {args.state_path.expanduser()}",
                    "Prompt #1 state: submitted.",
                    "Response completion: not detected in Phase 2; manual review required.",
                ],
            )
        )
        return 0
    message = "; ".join(item.message for item in results if not item.ok) or "Unknown submission failure."
    update_state_for_failure(state, topic, target.target_id, message)
    save_state(state, args.state_path)
    print(format_action_results("Prompt #1 submit command failed.", messages), file=sys.stderr)
    return 1


def handle_new_run(args: argparse.Namespace, parser: argparse.ArgumentParser) -> int:
    topic = " ".join((args.topic or "").strip().split())
    if not topic:
        parser.error("--new-run requires --topic.")
    target_selection = str(args.target or "").strip().lower()
    if not target_selection:
        parser.error("--new-run requires --target.")
    if target_selection != "both":
        try:
            require_single_target(target_selection)
        except ValueError as exc:
            parser.error(str(exc))

    state = create_new_run_state(topic, target_selection)
    save_state(state, args.state_path)
    if target_selection == "both":
        target_line = (
            "Ordered fallback before submission: Chrome ChatGPT web session, then Native ChatGPT macOS application."
        )
    else:
        target_line = f"Target: {require_single_target(target_selection).display_name}"
    print(
        format_action_results(
            "Fresh Phase 3 run state initialized.",
            [
                f"Topic: {state.topic}",
                target_line,
                f"Run id: {state.run_id}",
                f"Current prompt index: {state.current_prompt_index}",
                f"Current prompt text: {get_prompt(state.topic, state.current_prompt_index)}",
                f"State saved: {args.state_path.expanduser()}",
                "Desktop action executed: no.",
                "Smoke-test state reuse: blocked by fresh Phase 3 run initialization.",
            ],
        )
    )
    return 0


def handle_phase4_smoke_test(args: argparse.Namespace, parser: argparse.ArgumentParser) -> int:
    topic = " ".join((args.topic or "").strip().split())
    if not topic:
        parser.error("--phase4-smoke-test requires --topic.")
    if args.target in (None, "both"):
        parser.error("--phase4-smoke-test requires --target chrome or --target chatgpt-app, not --target both.")
    try:
        target = require_single_target(args.target)
    except ValueError as exc:
        parser.error(str(exc))

    state = create_phase4_smoke_test_state(topic, target.target_id)
    save_state(state, args.state_path)
    lines = [
        "Fresh Phase 4 smoke-test run state initialized.",
        f"Topic: {state.topic}",
        f"Target: {target.display_name}",
        f"Run id: {state.run_id}",
        f"Current prompt index: {state.current_prompt_index}",
        f"Current prompt text: {get_prompt(state.topic, state.current_prompt_index)}",
        f"State saved: {args.state_path.expanduser()}",
        "Desktop action executed: no.",
        "Prompt submission executed: no.",
        "Prompt completion recorded: no.",
        "Phase 5 readiness-approved targets: none.",
        "Archived smoke-test state reuse: blocked by fresh run initialization.",
        "",
    ]
    lines.extend(phase4_smoke_test_checklist_lines(state.topic, target.target_id))
    print(format_action_results("Phase 4 smoke-test scaffold ready.", lines))
    return 0


def handle_paste_current(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    if args.confirm_paste != CONFIRM_PASTE_CURRENT_TEXT:
        parser.error(f'--paste-current requires --confirm-paste "{CONFIRM_PASTE_CURRENT_TEXT}".')
    if not args.confirm_input_focused:
        parser.error("--paste-current requires --confirm-input-focused after verifying the selected ChatGPT input is focused.")
    require_phase3_run(state, parser)
    allowed, reason = current_submission_allowed(state)
    if not allowed:
        parser.error(reason)
    target = resolve_phase3_action_target(args, state, parser)
    prompt_index = state.current_prompt_index
    results = activate_and_paste_prompt(target, state.topic, prompt_index)
    messages = [f"- {result.action_id}: {result.message}" for result in results]
    if all_results_ok(results):
        update_state_for_current_paste(state, target.target_id)
        save_state(state, args.state_path)
        print(
            format_action_results(
                f"Prompt #{prompt_index} paste command completed.",
                [
                    f"Target: {target.display_name}",
                    f"Prompt text: {get_prompt(state.topic, prompt_index)}",
                    *messages,
                    f"State saved: {args.state_path.expanduser()}",
                    "Submission status: not submitted.",
                ],
            )
        )
        return 0
    message = "; ".join(item.message for item in results if not item.ok) or "Unknown paste failure."
    update_phase3_state_for_failure(state, target.target_id, message, f"paste-current-prompt-{prompt_index}-failed")
    save_state(state, args.state_path)
    print(format_action_results(f"Prompt #{prompt_index} paste command failed.", messages), file=sys.stderr)
    return 1


def handle_submit_current(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    if args.confirm_submit != CONFIRM_SUBMIT_CURRENT_TEXT:
        parser.error(f'--submit-current requires --confirm-submit "{CONFIRM_SUBMIT_CURRENT_TEXT}".')
    if not args.confirm_input_focused:
        parser.error("--submit-current requires --confirm-input-focused after verifying the current prompt is in the ChatGPT input.")
    require_phase3_run(state, parser)
    allowed, reason = current_submission_allowed(state)
    if not allowed:
        parser.error(reason)
    target = resolve_phase3_action_target(args, state, parser)
    prompt_index = state.current_prompt_index
    results = activate_and_submit_prompt(target)
    messages = [f"- {result.action_id}: {result.message}" for result in results]
    if all_results_ok(results):
        update_state_for_current_submission(state, target.target_id)
        save_state(state, args.state_path)
        print(
            format_action_results(
                f"Prompt #{prompt_index} submit command completed.",
                [
                    f"Target: {target.display_name}",
                    *messages,
                    f"State saved: {args.state_path.expanduser()}",
                    f"Prompt #{prompt_index} state: submitted.",
                    "Response completion: Phase 4 probes are advisory only; manual --mark-complete is required.",
                ],
            )
        )
        return 0
    message = "; ".join(item.message for item in results if not item.ok) or "Unknown submission failure."
    update_phase3_state_for_failure(state, target.target_id, message, f"submit-current-prompt-{prompt_index}-failed")
    save_state(state, args.state_path)
    print(format_action_results(f"Prompt #{prompt_index} submit command failed.", messages), file=sys.stderr)
    return 1


def handle_mark_complete(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    require_phase3_run(state, parser)
    try:
        prompt_index = state.current_prompt_index
        mark_current_prompt_complete(state)
    except ValueError as exc:
        parser.error(str(exc))
    save_state(state, args.state_path)

    if prompt_index == AUTOMATED_PROMPT_COUNT:
        lines = [
            "Prompt #34 was manually marked complete.",
            f"State saved: {args.state_path.expanduser()}",
            "Automated Phase 3 queue status: complete.",
            manual_prompt_35_notice(),
            "Manual handoff: complete Prompt #35 inside ChatGPT with the required metadata block, live Eastern Time timestamp, RFC 2822 timestamp, UTC ISO 8601 timestamp at second-level precision, UNIX timestamp, and summary request phrase.",
        ]
    else:
        lines = [
            f"Prompt #{prompt_index} was manually marked complete.",
            f"Advanced current prompt index to {state.current_prompt_index}.",
            f"Next prompt text: {get_prompt(state.topic, state.current_prompt_index)}",
            f"State saved: {args.state_path.expanduser()}",
            "Desktop action executed: no.",
        ]
    print(format_action_results("Manual completion recorded.", lines))
    return 0


def handle_retry_current(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    require_phase3_run(state, parser)
    try:
        retry_current_prompt(state, args.prompt_index)
    except ValueError as exc:
        parser.error(str(exc))
    save_state(state, args.state_path)
    print(
        format_action_results(
            "Current prompt reset for retry.",
            [
                f"Current prompt index: {state.current_prompt_index}",
                f"Current prompt text: {get_prompt(state.topic, state.current_prompt_index)}",
                f"State saved: {args.state_path.expanduser()}",
                "Desktop action executed: no.",
            ],
        )
    )
    return 0


def handle_pause(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    require_phase3_run(state, parser)
    pause_run(state, args.reason)
    save_state(state, args.state_path)
    print(
        format_action_results(
            "Phase 3 run paused.",
            [
                f"Pause reason: {state.pause_reason}",
                f"Current prompt index: {format_current_prompt_index(state)}",
                f"State saved: {args.state_path.expanduser()}",
                "Desktop action executed: no.",
            ],
        )
    )
    return 0


def handle_stop(args: argparse.Namespace, parser: argparse.ArgumentParser, state: DesktopAutorunnerState) -> int:
    require_phase3_run(state, parser)
    stop_run(state, args.reason)
    save_state(state, args.state_path)
    print(
        format_action_results(
            "Phase 3 run stopped.",
            [
                f"Stop reason: {state.pause_reason}",
                f"Stopped at UTC: {state.stopped_at_utc}",
                f"Current prompt index: {format_current_prompt_index(state)}",
                f"State saved: {args.state_path.expanduser()}",
                "Desktop action executed: no.",
            ],
        )
    )
    return 0


def handle_probe_completion(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    target = resolve_probe_target(args, state, parser)

    if is_phase3_run(state) and state.selected_target != target.target_id:
        result = make_completion_probe_result(
            target,
            "unknown",
            0.0,
            (
                f"Saved run target is {state.selected_target}, but the probe target is {target.target_id}; "
                "completion state is ambiguous until the selected target is consistent."
            ),
            signals=(f"saved run target: {state.selected_target}", f"probe target: {target.target_id}"),
        )
    else:
        result = probe_completion(target, local_prompt_status=local_prompt_status_for_probe(state))

    print(format_completion_probe_report(result, state, load_result))
    return 0


def handle_phase9_live_readonly_computer_use_observation(
    args: argparse.Namespace,
    _parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    requested_target = phase9_resolve_requested_target(args, state)
    result = phase9_live_readonly_computer_use_observation(requested_target)
    print(build_phase9_live_readonly_computer_use_observation_report(load_result, result))
    return 0


def handle_phase10_authorized_computer_use_adapter_session_test(
    args: argparse.Namespace,
    _parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    requested_target = phase9_resolve_requested_target(args, state)
    adapter, unavailable_reason = resolve_phase10_cli_adapter()
    result = phase10_authorized_computer_use_adapter_session_test(
        requested_target,
        adapter=adapter,
        unavailable_reason=unavailable_reason,
    )
    print(build_phase10_authorized_computer_use_adapter_session_test_report(load_result, result))
    return 0


def handle_phase11_development_only_codex_session_only_bridge_validation(
    args: argparse.Namespace,
    _parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    requested_target = phase9_resolve_requested_target(args, state)
    bridge, unavailable_reason = resolve_phase11_cli_bridge()
    result = phase11_development_only_codex_session_only_bridge_validation(
        requested_target,
        bridge=bridge,
        unavailable_reason=unavailable_reason,
    )
    print(build_phase11_development_only_codex_session_only_bridge_validation_report(load_result, result))
    return 0


def handle_phase12_development_only_codex_session_only_supervised_automation_test(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    requested_action = require_phase12_requested_action_confirmations(args, parser)
    phase12_arming_timeout_seconds, phase12_arming_stable_seconds = resolve_phase12_arming_settings(args, parser)
    require_phase3_run(state, parser)
    allowed, reason = current_submission_allowed(state)
    if not allowed:
        parser.error(reason)
    target = resolve_phase3_action_target(args, state, parser)
    bridge, unavailable_reason = resolve_phase12_cli_bridge()
    assessment = phase12_development_only_codex_session_only_supervised_automation_test(
        target.target_id,
        requested_action,
        bridge=bridge,
        unavailable_reason=unavailable_reason,
    )
    if assessment.automation_status != "ready":
        print(build_phase12_development_only_codex_session_only_supervised_automation_report(load_result, assessment))
        return 0

    execution = execute_phase12_requested_action(
        requested_action,
        target,
        state,
        args.state_path,
        bridge=bridge,
        phase12_arming_timeout_seconds=phase12_arming_timeout_seconds,
        phase12_arming_stable_seconds=phase12_arming_stable_seconds,
    )
    reloaded = load_state(args.state_path)
    result_context = execution.post_paste_verification or assessment
    if execution.succeeded:
        result = phase12_result(
            requested_target=assessment.requested_target,
            requested_action=requested_action,
            bridge_available=result_context.bridge_available,
            bridge_invoked=result_context.bridge_invoked,
            live_observation_performed=result_context.live_observation_performed,
            automation_status="executed",
            observed_target_classification=result_context.observed_target_classification,
            ui_state_classification=result_context.ui_state_classification,
            confidence=result_context.confidence,
            reason=(
                f"{result_context.reason} Phase 12 executed the explicitly requested action "
                f"{requested_action}."
            ),
            safety_result="executed_explicit_phase12_requested_action",
            state_mutation_result="mutated_due_to_explicit_phase12_action",
            prohibited_material_result=result_context.prohibited_material_result,
            production_readiness_result=phase12_production_readiness_result(),
            executed_action=requested_action,
            **phase12_success_result_flags(requested_action),
        )
        print(build_phase12_development_only_codex_session_only_supervised_automation_report(reloaded, result))
        return 0

    if execution.failure_kind == "post_paste_verification_failure" and execution.post_paste_verification is not None:
        result = phase12_result(
            requested_target=assessment.requested_target,
            requested_action=requested_action,
            bridge_available=execution.post_paste_verification.bridge_available,
            bridge_invoked=execution.post_paste_verification.bridge_invoked,
            live_observation_performed=execution.post_paste_verification.live_observation_performed,
            automation_status="failed",
            observed_target_classification=execution.post_paste_verification.observed_target_classification,
            ui_state_classification=execution.post_paste_verification.ui_state_classification,
            confidence=min(execution.post_paste_verification.confidence, 0.2),
            reason=execution.post_paste_verification.reason,
            safety_result=execution.post_paste_verification.safety_result,
            state_mutation_result="mutated_due_to_failure_recording",
            prohibited_material_result=execution.post_paste_verification.prohibited_material_result,
            production_readiness_result=phase12_production_readiness_result(),
            executed_action="none",
            prompt_pasted=False,
            prompt_submitted=False,
            desktop_action_executed=execution.desktop_action_executed,
            state_mutated_signal=True,
            clipboard_written=execution.clipboard_written,
        )
        print(build_phase12_development_only_codex_session_only_supervised_automation_report(reloaded, result))
        return 1

    result_context = execution.post_paste_verification or assessment
    failure_reason = execution.failure_message or "unknown desktop action failure"
    if execution.failure_kind == "foreground_ready_arming_failure":
        failure_reason = (
            f"{result_context.reason} Phase 12 refused to begin the next guarded {requested_action} step because "
            f"the foreground-ready arming loop did not reach a stable target match: {failure_reason}."
        )
        safety_result = "failed_before_guarded_action_due_to_foreground_ready_arming"
    else:
        failure_reason = (
            f"{result_context.reason} Phase 12 attempted {requested_action} but the desktop action failed safely: "
            f"{failure_reason}."
        )
        safety_result = "failed_due_to_desktop_action_failure"

    result = phase12_result(
        requested_target=assessment.requested_target,
        requested_action=requested_action,
        bridge_available=result_context.bridge_available,
        bridge_invoked=result_context.bridge_invoked,
        live_observation_performed=result_context.live_observation_performed,
        automation_status="failed",
        observed_target_classification=result_context.observed_target_classification,
        ui_state_classification=result_context.ui_state_classification,
        confidence=min(result_context.confidence, 0.2),
        reason=failure_reason,
        safety_result=safety_result,
        state_mutation_result="mutated_due_to_failure_recording",
        prohibited_material_result=result_context.prohibited_material_result,
        production_readiness_result=phase12_production_readiness_result(),
        executed_action="none",
        prompt_pasted=execution.prompt_pasted_verified,
        prompt_submitted=execution.prompt_submitted,
        desktop_action_executed=execution.desktop_action_executed,
        state_mutated_signal=True,
        clipboard_written=execution.clipboard_written,
    )
    print(build_phase12_development_only_codex_session_only_supervised_automation_report(reloaded, result))
    return 1


def handle_phase13_development_only_codex_session_only_full_automation_test(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    backend_id = require_phase13_confirmations(args, parser)
    phase12_arming_timeout_seconds, phase12_arming_stable_seconds = resolve_phase12_arming_settings(args, parser)
    phase13_completion_timeout_seconds, phase13_completion_poll_seconds = resolve_phase13_completion_settings(
        args,
        parser,
    )
    require_phase3_run(state, parser)
    if state.current_prompt_index == MANUAL_PROMPT_INDEX:
        parser.error("Prompt #35 is manual and excluded from Phase 13 automation.")
    requested_target = args.target or state.selected_target or "both"
    bridge, unavailable_reason = resolve_phase13_cli_bridge()
    if bridge is None:
        result = phase13_unavailable_result(requested_target, backend_id, unavailable_reason=unavailable_reason)
        print(build_phase13_development_only_codex_session_only_full_automation_report(load_result, result))
        return 0
    result = execute_phase13_full_automation_test(
        requested_target,
        backend_id=backend_id,
        state=state,
        state_path=args.state_path,
        bridge=bridge,
        phase12_arming_timeout_seconds=phase12_arming_timeout_seconds,
        phase12_arming_stable_seconds=phase12_arming_stable_seconds,
        completion_timeout_seconds=phase13_completion_timeout_seconds,
        completion_poll_seconds=phase13_completion_poll_seconds,
    )
    reloaded = load_state(args.state_path)
    print(build_phase13_development_only_codex_session_only_full_automation_report(reloaded, result))
    return 0 if result.automation_status in ("executed", "unavailable") else 1


def handle_phase14_live_readonly_codex_chrome_extension_observation(
    args: argparse.Namespace,
    _parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    requested_target = phase9_resolve_requested_target(args, state)
    bridge, unavailable_reason = resolve_phase14_cli_bridge()
    result = phase14_live_readonly_codex_chrome_extension_observation(
        requested_target,
        bridge=bridge,
        unavailable_reason=unavailable_reason,
    )
    print(build_phase14_live_readonly_codex_chrome_extension_observation_report(load_result, result))
    return 0


def handle_phase14_nonsubmitting_prompt_presence_verification(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
    state: DesktopAutorunnerState,
    load_result: StateLoadResult,
) -> int:
    topic = " ".join((args.topic or state.topic or "").strip().split())
    if not topic:
        parser.error(f"{PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND} requires --topic or a saved run topic.")
    if args.prompt_index is not None:
        parser.error(
            f"{PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND} uses --phase14-test-prompt-index, "
            "not the general --prompt-index option."
        )
    prompt_index = resolve_phase14_test_prompt_index(args.phase14_test_prompt_index, parser)
    prompt_text = get_prompt(topic, prompt_index)
    requested_target = phase9_resolve_requested_target(args, state)
    bridge, unavailable_reason = resolve_phase14_prompt_presence_cli_bridge()
    result = phase14_nonsubmitting_prompt_presence_verification(
        requested_target,
        prompt_index=prompt_index,
        topic=topic,
        prompt_text=prompt_text,
        bridge=bridge,
        unavailable_reason=unavailable_reason,
    )
    print(
        build_phase14_nonsubmitting_prompt_presence_verification_report(
            load_result,
            result,
            prompt_index=prompt_index,
            topic=topic,
            prompt_text=prompt_text,
        )
    )
    return 0


def handle_export_diagnostics(
    args: argparse.Namespace,
    parser: argparse.ArgumentParser,
    load_result: StateLoadResult,
) -> int:
    destination = args.export_diagnostics
    if destination is None:
        parser.error("--export-diagnostics requires a destination path.")
    try:
        written_path = export_diagnostics(load_result, destination)
    except Exception as exc:
        parser.error(f"Could not export diagnostics: {exc}")
    print(
        format_action_results(
            "Phase 5 diagnostic metadata exported.",
            [
                f"Destination: {written_path}",
                "State mutated: no.",
                "Desktop action executed: no.",
                "Assistant response content included: no.",
                "Official transcripts included: no.",
                "Credentials, cookies, browser sessions, profiles, API keys, OAuth material, and access tokens included: no.",
                "Raw Accessibility text or ChatGPT page contents included: no.",
                "Prompt #35 metadata contents included: no; Prompt #35 is noted only as manual.",
            ],
        )
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    ensure_one_command(args, parser)

    load_result = load_state(args.state_path)
    state = load_result.state

    if args.status:
        print(build_status_report(load_result))
        return 0

    if args.resume:
        print(build_status_report(load_result))
        return 0

    if args.dry_run:
        topic = resolve_topic(args.topic, state)
        prompt_index = resolve_prompt_index(args.prompt_index, state)
        print(build_dry_run_report(topic, args.target or "both", prompt_index))
        return 0

    if args.probe_completion:
        return handle_probe_completion(args, parser, state, load_result)

    if args.run_report:
        print(build_run_report(load_result))
        return 0

    if args.phase5_readiness_status:
        print(build_phase5_readiness_status_report())
        return 0

    if args.phase7_production_readiness_report:
        print(build_phase7_production_readiness_report(load_result))
        return 0

    if args.phase8_computer_use_feasibility_report:
        print(build_phase8_computer_use_feasibility_report(load_result))
        return 0

    if args.phase9_live_readonly_computer_use_observation:
        return handle_phase9_live_readonly_computer_use_observation(args, parser, state, load_result)

    if args.phase10_authorized_computer_use_adapter_session_test:
        return handle_phase10_authorized_computer_use_adapter_session_test(args, parser, state, load_result)

    if args.phase11_development_only_codex_session_only_bridge_validation:
        return handle_phase11_development_only_codex_session_only_bridge_validation(args, parser, state, load_result)

    if args.phase12_development_only_codex_session_only_supervised_automation_test:
        return handle_phase12_development_only_codex_session_only_supervised_automation_test(
            args,
            parser,
            state,
            load_result,
        )

    if args.phase13_development_only_codex_session_only_full_automation_test:
        return handle_phase13_development_only_codex_session_only_full_automation_test(
            args,
            parser,
            state,
            load_result,
        )

    if args.phase14_official_codex_chrome_extension_feasibility_report:
        print(build_phase14_official_codex_chrome_extension_feasibility_report(load_result))
        return 0

    if args.phase14_live_readonly_codex_chrome_extension_observation:
        return handle_phase14_live_readonly_codex_chrome_extension_observation(args, parser, state, load_result)

    if args.phase14_nonsubmitting_prompt_presence_verification:
        return handle_phase14_nonsubmitting_prompt_presence_verification(args, parser, state, load_result)

    if args.prompt_35_status:
        print(build_prompt_35_status_report(load_result))
        return 0

    if args.prompt_35_preview:
        print(build_prompt_35_preview_report(load_result, args.topic))
        return 0

    if args.export_diagnostics is not None:
        return handle_export_diagnostics(args, parser, load_result)

    if args.phase4_smoke_test:
        return handle_phase4_smoke_test(args, parser)

    if args.new_run:
        return handle_new_run(args, parser)

    if args.copy_prompt_1:
        return handle_copy_prompt_1(args, parser, state)

    if args.paste_prompt_1:
        return handle_paste_prompt_1(args, parser, state)

    if args.submit_prompt_1:
        return handle_submit_prompt_1(args, parser, state)

    if args.paste_current:
        return handle_paste_current(args, parser, state)

    if args.submit_current:
        return handle_submit_current(args, parser, state)

    if args.mark_complete:
        return handle_mark_complete(args, parser, state)

    if args.retry_current:
        return handle_retry_current(args, parser, state)

    if args.pause:
        return handle_pause(args, parser, state)

    if args.stop:
        return handle_stop(args, parser, state)

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
