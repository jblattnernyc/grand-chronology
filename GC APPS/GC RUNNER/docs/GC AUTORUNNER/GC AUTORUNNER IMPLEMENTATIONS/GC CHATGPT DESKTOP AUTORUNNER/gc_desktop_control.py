#!/usr/bin/env python3
"""Desktop target descriptors and guarded action helpers.

This module does not import Computer Use, AppleScript, Playwright, Selenium, a
browser debugging protocol, or any ChatGPT API client. Guarded paste and submit
helpers assume that the operator has already focused the correct ChatGPT input
surface before command invocation. They therefore avoid re-activating the
target after the explicit focus-confirmation gate, because re-activation can
shift focus to the wrong control, such as the Chrome address bar.
"""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Iterable

from gc_desktop_autorunner_core import AUTOMATED_PROMPT_COUNT, get_prompt

PHASE2_PROMPT_INDEX = 1
CONFIRM_PASTE_TEXT = "PASTE PROMPT 1"
CONFIRM_SUBMIT_TEXT = "SUBMIT PROMPT 1"
CONFIRM_PASTE_CURRENT_TEXT = "PASTE CURRENT PROMPT"
CONFIRM_SUBMIT_CURRENT_TEXT = "SUBMIT CURRENT PROMPT"

PROBE_RESULT_STATES = (
    "unknown",
    "not_ready",
    "possibly_streaming",
    "possibly_complete",
    "stopped_or_interrupted",
    "target_not_foreground",
    "unsupported",
)
PROBE_READY_PROMPT_STATUSES = ("submitted", "response_waiting", "response_detected")


@dataclass(frozen=True)
class TargetDescriptor:
    target_id: str
    display_name: str
    application_names: tuple[str, ...]
    surface: str
    preserves_time_stamper_workflow: bool
    phase1_role: str
    notes: tuple[str, ...]
    limitations: tuple[str, ...]


@dataclass(frozen=True)
class PlannedAction:
    sequence: int
    target_id: str
    action_id: str
    title: str
    description: str
    phase1_allowed: bool
    executable_in_phase1: bool = False
    future_capability: bool = False
    submits_prompt: bool = False
    mutates_clipboard: bool = False
    types_text: bool = False
    clicks_send: bool = False
    presses_return: bool = False
    controls_web_dom: bool = False
    uses_api_submission: bool = False
    uncertainty_policy: str = "pause and require user action"


@dataclass(frozen=True)
class DryRunPlan:
    target: TargetDescriptor
    topic: str
    prompt_index: int
    prompt_text: str
    actions: tuple[PlannedAction, ...]


@dataclass(frozen=True)
class DesktopActionResult:
    ok: bool
    action_id: str
    message: str


@dataclass(frozen=True)
class DesktopReadResult:
    ok: bool
    action_id: str
    value: str = ""
    message: str = ""


@dataclass(frozen=True)
class CompletionProbeResult:
    target_id: str
    state: str
    confidence: float
    reason: str
    foreground_application: str = ""
    expected_applications: tuple[str, ...] = ()
    signals: tuple[str, ...] = ()
    accessibility_checked: bool = False
    accessibility_supported: bool = False
    checked_at_utc: str = ""
    read_only: bool = True
    auto_advance_allowed: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "target_id": self.target_id,
            "state": self.state,
            "confidence": self.confidence,
            "reason": self.reason,
            "foreground_application": self.foreground_application,
            "expected_applications": list(self.expected_applications),
            "signals": list(self.signals),
            "accessibility_checked": self.accessibility_checked,
            "accessibility_supported": self.accessibility_supported,
            "checked_at_utc": self.checked_at_utc,
            "read_only": self.read_only,
            "auto_advance_allowed": self.auto_advance_allowed,
        }


TARGET_DESCRIPTORS: dict[str, TargetDescriptor] = {
    "chrome": TargetDescriptor(
        target_id="chrome",
        display_name="Chrome ChatGPT web session",
        application_names=("Google Chrome",),
        surface="User-managed ChatGPT web session in Chrome",
        preserves_time_stamper_workflow=True,
        phase1_role="supervised target candidate",
        notes=(
            "Chrome remains the candidate that can preserve the Time Stamper extension workflow.",
            "The active prototype does not inspect the browser DOM, debugging protocol, cookies, sessions, or profiles.",
        ),
        limitations=(
            "Chrome installation, login state, selected tab, and input focus are not treated as known.",
            "Future activation or focus checks must pause if the foreground target is ambiguous.",
        ),
    ),
    "chatgpt-app": TargetDescriptor(
        target_id="chatgpt-app",
        display_name="Native ChatGPT macOS application",
        application_names=("ChatGPT", "ChatGPT.app"),
        surface="User-managed native ChatGPT macOS application",
        preserves_time_stamper_workflow=False,
        phase1_role="supervised target candidate",
        notes=(
            "ChatGPT.app may expose different app-level state than Chrome, but the active prototype does not verify it.",
            "The active prototype stores no ChatGPT account, authentication, or application-session material.",
        ),
        limitations=(
            "Application installation, login state, foreground state, and input focus are not treated as known.",
            "The Time Stamper Chrome extension workflow is not available inside ChatGPT.app.",
        ),
    ),
}


def available_target_descriptors() -> tuple[TargetDescriptor, ...]:
    return tuple(TARGET_DESCRIPTORS[key] for key in ("chrome", "chatgpt-app"))


def get_target_descriptor(target_id: str) -> TargetDescriptor:
    try:
        return TARGET_DESCRIPTORS[target_id]
    except KeyError as exc:
        raise ValueError(f"Unknown target: {target_id}") from exc


def resolve_target_selection(selection: str) -> tuple[TargetDescriptor, ...]:
    cleaned = (selection or "both").strip().lower()
    if cleaned == "both":
        return available_target_descriptors()
    return (get_target_descriptor(cleaned),)


def build_phase1_actions(target: TargetDescriptor) -> tuple[PlannedAction, ...]:
    tid = target.target_id
    return (
        PlannedAction(
            sequence=1,
            target_id=tid,
            action_id="describe-target",
            title="Describe target candidate",
            description="Report the target descriptor and known target limitations.",
            phase1_allowed=True,
            executable_in_phase1=True,
        ),
        PlannedAction(
            sequence=2,
            target_id=tid,
            action_id="plan-locate-or-activate",
            title="Plan target location or activation",
            description=(
                "Record that a future supervised backend may locate or activate the visible target. "
                "Dry-run mode does not activate applications."
            ),
            phase1_allowed=True,
            future_capability=True,
        ),
        PlannedAction(
            sequence=3,
            target_id=tid,
            action_id="plan-foreground-confirmation",
            title="Plan foreground confirmation",
            description=(
                "Record that a future supervised backend must confirm the selected target is foreground "
                "before any insertion or submission step."
            ),
            phase1_allowed=True,
            future_capability=True,
        ),
        PlannedAction(
            sequence=4,
            target_id=tid,
            action_id="plan-input-area-check",
            title="Plan ChatGPT input-area check",
            description=(
                "Record that a future supervised backend may look for the ChatGPT input area. "
                "Uncertain input focus is a pause condition."
            ),
            phase1_allowed=True,
            future_capability=True,
        ),
        PlannedAction(
            sequence=5,
            target_id=tid,
            action_id="prepare-prompt-text-in-memory",
            title="Prepare prompt text in memory",
            description=(
                "Render the canonical prompt locally for display in the dry-run report. "
                "Dry-run mode does not write the clipboard, paste, type, or insert text."
            ),
            phase1_allowed=True,
            executable_in_phase1=True,
        ),
        PlannedAction(
            sequence=6,
            target_id=tid,
            action_id="future-submission-gate",
            title="Block prompt submission in dry-run mode",
            description=(
                "Submission requires an explicit guarded submit command. "
                "Dry-run mode does not click Send, press Return, or submit prompts."
            ),
            phase1_allowed=True,
            future_capability=True,
        ),
        PlannedAction(
            sequence=7,
            target_id=tid,
            action_id="advisory-response-completion-probe",
            title="Plan advisory response-completion probe",
            description=(
                "Record that Phase 4 completion probes are read-only advisory diagnostics. "
                "Automatic advancement remains future work, and ambiguous completion state must not be treated as success."
            ),
            phase1_allowed=True,
            future_capability=True,
        ),
    )


def create_dry_run_plan(target: TargetDescriptor, topic: str, prompt_index: int) -> DryRunPlan:
    if prompt_index < 1 or prompt_index > AUTOMATED_PROMPT_COUNT:
        raise ValueError(f"Prompt index must be between 1 and {AUTOMATED_PROMPT_COUNT}.")
    return DryRunPlan(
        target=target,
        topic=topic,
        prompt_index=prompt_index,
        prompt_text=get_prompt(topic, prompt_index),
        actions=build_phase1_actions(target),
    )


def create_dry_run_plans(selection: str, topic: str, prompt_index: int) -> tuple[DryRunPlan, ...]:
    return tuple(
        create_dry_run_plan(target, topic, prompt_index)
        for target in resolve_target_selection(selection)
    )


def validate_non_submission_safety(plans: Iterable[DryRunPlan]) -> list[str]:
    errors: list[str] = []
    for plan in plans:
        for action in plan.actions:
            if action.submits_prompt:
                errors.append(f"{plan.target.target_id}:{action.action_id} can submit prompts.")
            if action.mutates_clipboard:
                errors.append(f"{plan.target.target_id}:{action.action_id} mutates the clipboard.")
            if action.types_text:
                errors.append(f"{plan.target.target_id}:{action.action_id} types text.")
            if action.clicks_send:
                errors.append(f"{plan.target.target_id}:{action.action_id} clicks Send.")
            if action.presses_return:
                errors.append(f"{plan.target.target_id}:{action.action_id} presses Return.")
            if action.controls_web_dom:
                errors.append(f"{plan.target.target_id}:{action.action_id} controls the web DOM.")
            if action.uses_api_submission:
                errors.append(f"{plan.target.target_id}:{action.action_id} uses API submission.")
    return errors


def utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def normalize_completion_probe_state(value: object) -> str:
    cleaned = str(value or "").strip().lower()
    return cleaned if cleaned in PROBE_RESULT_STATES else "unknown"


def clamp_probe_confidence(value: object) -> float:
    try:
        confidence = float(value)
    except (TypeError, ValueError):
        confidence = 0.0
    return max(0.0, min(1.0, confidence))


def make_completion_probe_result(
    target: TargetDescriptor,
    state: object,
    confidence: object,
    reason: str,
    *,
    foreground_application: str = "",
    signals: Iterable[str] = (),
    accessibility_checked: bool = False,
    accessibility_supported: bool = False,
    checked_at_utc: str | None = None,
) -> CompletionProbeResult:
    return CompletionProbeResult(
        target_id=target.target_id,
        state=normalize_completion_probe_state(state),
        confidence=clamp_probe_confidence(confidence),
        reason=" ".join((reason or "No reason supplied.").split()),
        foreground_application=" ".join((foreground_application or "").split()),
        expected_applications=target.application_names,
        signals=tuple(" ".join(str(signal).split()) for signal in signals if str(signal).strip()),
        accessibility_checked=bool(accessibility_checked),
        accessibility_supported=bool(accessibility_supported),
        checked_at_utc=checked_at_utc or utc_timestamp(),
        read_only=True,
        auto_advance_allowed=False,
    )


def require_single_target(selection: str) -> TargetDescriptor:
    cleaned = (selection or "").strip().lower()
    if cleaned in ("", "both"):
        raise ValueError("Desktop actions require --target chrome or --target chatgpt-app, not --target both.")
    return get_target_descriptor(cleaned)


def primary_application_name(target: TargetDescriptor) -> str:
    return target.application_names[0]


def target_application_matches(target: TargetDescriptor, application_name: str) -> bool:
    cleaned = " ".join((application_name or "").strip().split()).lower()
    if not cleaned:
        return False
    normalized_cleaned = cleaned.removesuffix(".app")
    for candidate in target.application_names:
        normalized_candidate = candidate.strip().lower().removesuffix(".app")
        if normalized_cleaned == normalized_candidate:
            return True
    return False


def _run_subprocess(
    args: list[str],
    *,
    input_text: str | None = None,
    timeout: float | None = None,
    runner=subprocess.run,
) -> subprocess.CompletedProcess:
    kwargs = {
        "check": True,
        "capture_output": True,
        "text": True,
    }
    if input_text is not None:
        kwargs["input"] = input_text
    if timeout is not None:
        kwargs["timeout"] = timeout
    return runner(args, **kwargs)


def run_osascript_read(
    script: str,
    *,
    action_id: str = "osascript-read",
    runner=subprocess.run,
    timeout: float | None = 3.0,
) -> DesktopReadResult:
    try:
        completed = _run_subprocess(["osascript", "-e", script], runner=runner, timeout=timeout)
    except Exception as exc:
        return DesktopReadResult(False, action_id, "", f"Read-only macOS inspection failed: {exc}")
    return DesktopReadResult(
        True,
        action_id,
        str(completed.stdout or "").strip(),
        "Read-only macOS inspection completed.",
    )


def read_frontmost_application_name(*, runner=subprocess.run) -> DesktopReadResult:
    script = 'tell application "System Events" to get name of first application process whose frontmost is true'
    result = run_osascript_read(
        script,
        action_id="read-frontmost-application",
        runner=runner,
        timeout=2.0,
    )
    if not result.ok:
        return result
    if not result.value:
        return DesktopReadResult(False, result.action_id, "", "No frontmost application name was returned.")
    return result


def verify_target_is_foreground(target: TargetDescriptor, *, runner=subprocess.run) -> DesktopActionResult:
    foreground = read_frontmost_application_name(runner=runner)
    expected = ", ".join(target.application_names)
    if not foreground.ok:
        return DesktopActionResult(
            False,
            "verify-frontmost-target",
            (
                "Frontmost application verification failed before the guarded action: "
                f"{foreground.message or 'Foreground application inspection is unavailable.'} "
                f"Expected one of: {expected or '(unknown)'}."
            ),
        )

    foreground_app = foreground.value
    if not target_application_matches(target, foreground_app):
        return DesktopActionResult(
            False,
            "verify-frontmost-target",
            (
                f"Frontmost application is {foreground_app or '(unknown)'}, not {target.display_name}; "
                "the guarded action was refused to avoid pasting or submitting into the wrong application."
            ),
        )

    return DesktopActionResult(
        True,
        "verify-frontmost-target",
        f"Verified frontmost application {foreground_app} for {target.display_name}.",
    )


ACCESSIBILITY_SNAPSHOT_SCRIPT = """
tell application "System Events"
    set frontProc to first application process whose frontmost is true
    set outputLines to {}
    try
        set frontWindow to front window of frontProc
    on error errMsg
        return "ACCESSIBILITY_UNAVAILABLE: " & errMsg
    end try
    try
        set uiElements to entire contents of frontWindow
    on error errMsg
        return "ACCESSIBILITY_UNAVAILABLE: " & errMsg
    end try
    set maxItems to 350
    repeat with uiElement in uiElements
        if (count of outputLines) is greater than maxItems then exit repeat
        try
            set elementName to name of uiElement
            if elementName is not missing value and elementName is not "" then set end of outputLines to elementName as text
        end try
        try
            set elementDescription to description of uiElement
            if elementDescription is not missing value and elementDescription is not "" then set end of outputLines to elementDescription as text
        end try
        try
            set elementValue to value of uiElement
            if elementValue is not missing value and elementValue is not "" then set end of outputLines to elementValue as text
        end try
    end repeat
    if (count of outputLines) is 0 then return ""
    set AppleScript's text item delimiters to linefeed
    return outputLines as text
end tell
""".strip()


def read_accessibility_snapshot_for_frontmost(
    target: TargetDescriptor,
    *,
    runner=subprocess.run,
    max_chars: int = 16000,
) -> DesktopReadResult:
    result = run_osascript_read(
        ACCESSIBILITY_SNAPSHOT_SCRIPT,
        action_id="read-accessibility-snapshot",
        runner=runner,
        timeout=3.0,
    )
    if not result.ok:
        return result
    if result.value.startswith("ACCESSIBILITY_UNAVAILABLE:"):
        return DesktopReadResult(False, result.action_id, "", result.value)
    bounded_value = result.value[:max_chars]
    return DesktopReadResult(
        True,
        result.action_id,
        bounded_value,
        f"Read-only Accessibility snapshot collected for {target.display_name}.",
    )


def _accessibility_lines(accessible_text: str) -> tuple[str, ...]:
    return tuple(
        " ".join(line.strip().lower().split())
        for line in (accessible_text or "").splitlines()
        if line.strip()
    )


def _contains_any(haystack: str, needles: Iterable[str]) -> bool:
    return any(needle in haystack for needle in needles)


def classify_completion_signals(
    accessible_text: str,
    *,
    local_prompt_status: str | None = None,
) -> tuple[str, float, str, tuple[str, ...]]:
    normalized_text = " ".join((accessible_text or "").lower().split())
    lines = _accessibility_lines(accessible_text)
    signals: list[str] = []
    local_status = str(local_prompt_status or "").strip().lower()

    if not normalized_text:
        return (
            "unknown",
            0.0,
            "Accessibility inspection returned no readable completion signals.",
            tuple(signals),
        )

    stopped_terms = (
        "stopped reasoning",
        "continue generating",
        "network error",
        "something went wrong",
        "response was interrupted",
        "generation stopped",
    )
    if _contains_any(normalized_text, stopped_terms):
        signals.append("interruption or stopped-response text detected")
        return (
            "stopped_or_interrupted",
            0.85,
            "Accessible text suggests the response was stopped or interrupted.",
            tuple(signals),
        )

    stop_terms = (
        "stop generating",
        "stop responding",
        "stop response",
        "stop streaming",
        "cancel response",
    )
    exact_stop_labels = {"stop", "stop generating", "stop responding"}
    if _contains_any(normalized_text, stop_terms) or any(line in exact_stop_labels for line in lines):
        signals.append("stop control appears detectable")
        return (
            "possibly_streaming",
            0.7,
            "A stop-generation control appears to be present, which suggests the response may still be streaming.",
            tuple(signals),
        )

    send_terms = (
        "send message",
        "send prompt",
    )
    exact_send_labels = {"send", "send message"}
    input_terms = (
        "message chatgpt",
        "ask anything",
        "message chatgpt...",
    )
    if _contains_any(normalized_text, send_terms) or any(line in exact_send_labels for line in lines):
        signals.append("send control appears detectable")
        if local_status in PROBE_READY_PROMPT_STATUSES:
            return (
                "possibly_complete",
                0.55,
                "The target is foreground and a send control appears available, but Phase 4 treats this only as advisory.",
                tuple(signals),
            )
        return (
            "possibly_complete",
            0.35,
            "A send control appears available, but no submitted local prompt status was supplied for stronger context.",
            tuple(signals),
        )

    if _contains_any(normalized_text, input_terms):
        signals.append("input control appears detectable")
        return (
            "unknown",
            0.25,
            "An input control appears detectable, but the send/stop response state remains ambiguous.",
            tuple(signals),
        )

    return (
        "unknown",
        0.1,
        "Accessibility text was available, but no stable completion signal was detected.",
        tuple(signals),
    )


ForegroundReader = Callable[[TargetDescriptor], DesktopReadResult]
AccessibilityReader = Callable[[TargetDescriptor], DesktopReadResult]


def probe_completion(
    target: TargetDescriptor,
    *,
    local_prompt_status: str | None = None,
    foreground_reader: ForegroundReader | None = None,
    accessibility_reader: AccessibilityReader | None = None,
    runner=subprocess.run,
    now: str | None = None,
) -> CompletionProbeResult:
    checked_at = now or utc_timestamp()
    read_foreground = foreground_reader or (lambda _target: read_frontmost_application_name(runner=runner))
    read_accessibility = accessibility_reader or (
        lambda probe_target: read_accessibility_snapshot_for_frontmost(probe_target, runner=runner)
    )

    try:
        foreground = read_foreground(target)
    except Exception as exc:
        return make_completion_probe_result(
            target,
            "unsupported",
            0.0,
            f"Foreground application inspection is unavailable: {exc}",
            checked_at_utc=checked_at,
        )

    if not foreground.ok:
        return make_completion_probe_result(
            target,
            "unsupported",
            0.0,
            foreground.message or "Foreground application inspection is unavailable.",
            checked_at_utc=checked_at,
        )

    foreground_app = foreground.value
    if not target_application_matches(target, foreground_app):
        return make_completion_probe_result(
            target,
            "target_not_foreground",
            1.0,
            (
                f"Selected target {target.target_id} is not foreground; "
                f"frontmost application is {foreground_app or '(unknown)'}."
            ),
            foreground_application=foreground_app,
            signals=(f"frontmost application: {foreground_app or '(unknown)'}",),
            checked_at_utc=checked_at,
        )

    local_status = str(local_prompt_status or "").strip().lower()
    if local_status and local_status not in PROBE_READY_PROMPT_STATUSES:
        return make_completion_probe_result(
            target,
            "not_ready",
            0.95,
            (
                f"Local prompt status is {local_status}; completion probes are advisory diagnostics "
                "for prompts that have already been submitted and are awaiting manual review."
            ),
            foreground_application=foreground_app,
            signals=(f"local prompt status: {local_status}",),
            checked_at_utc=checked_at,
        )

    try:
        snapshot = read_accessibility(target)
    except Exception as exc:
        return make_completion_probe_result(
            target,
            "unsupported",
            0.2,
            f"Read-only Accessibility inspection is unavailable: {exc}",
            foreground_application=foreground_app,
            accessibility_checked=True,
            accessibility_supported=False,
            checked_at_utc=checked_at,
        )

    if not snapshot.ok:
        return make_completion_probe_result(
            target,
            "unsupported",
            0.2,
            snapshot.message or "Read-only Accessibility inspection is unavailable.",
            foreground_application=foreground_app,
            accessibility_checked=True,
            accessibility_supported=False,
            checked_at_utc=checked_at,
        )

    state, confidence, reason, signals = classify_completion_signals(
        snapshot.value,
        local_prompt_status=local_status or None,
    )
    return make_completion_probe_result(
        target,
        state,
        confidence,
        reason,
        foreground_application=foreground_app,
        signals=signals,
        accessibility_checked=True,
        accessibility_supported=True,
        checked_at_utc=checked_at,
    )


def copy_text_to_clipboard(
    text: str,
    *,
    action_id: str = "copy-to-clipboard",
    success_message: str = "Prompt copied to the clipboard.",
    runner=subprocess.run,
) -> DesktopActionResult:
    if not text:
        return DesktopActionResult(False, action_id, "No prompt text was provided.")
    try:
        _run_subprocess(["pbcopy"], input_text=text, runner=runner)
    except Exception as exc:
        return DesktopActionResult(False, action_id, f"Clipboard copy failed: {exc}")
    return DesktopActionResult(True, action_id, success_message)


def run_osascript(script: str, *, runner=subprocess.run) -> DesktopActionResult:
    try:
        _run_subprocess(["osascript", "-e", script], runner=runner)
    except Exception as exc:
        return DesktopActionResult(False, "osascript", f"macOS automation failed: {exc}")
    return DesktopActionResult(True, "osascript", "macOS automation command completed.")


def activate_target(target: TargetDescriptor, *, runner=subprocess.run) -> DesktopActionResult:
    app_name = primary_application_name(target)
    script = f'tell application "{app_name}" to activate'
    result = run_osascript(script, runner=runner)
    if not result.ok:
        try:
            _run_subprocess(["open", "-a", app_name], runner=runner)
        except Exception as exc:
            return DesktopActionResult(
                False,
                "activate-target",
                f"{result.message}; open -a fallback failed: {exc}",
            )
        return DesktopActionResult(
            True,
            "activate-target",
            f"Activated {target.display_name} using open -a fallback after AppleScript activation failed.",
        )
    return DesktopActionResult(True, "activate-target", f"Activated {target.display_name}.")


def paste_clipboard_into_foreground(*, runner=subprocess.run) -> DesktopActionResult:
    script = 'tell application "System Events" to keystroke "v" using command down'
    result = run_osascript(script, runner=runner)
    if not result.ok:
        return DesktopActionResult(False, "paste-clipboard", result.message)
    return DesktopActionResult(True, "paste-clipboard", "Issued Command-V to the foreground target.")


def press_return_in_foreground(*, runner=subprocess.run) -> DesktopActionResult:
    script = 'tell application "System Events" to key code 36'
    result = run_osascript(script, runner=runner)
    if not result.ok:
        return DesktopActionResult(False, "press-return", result.message)
    return DesktopActionResult(True, "press-return", "Issued Return to the foreground target.")


def copy_prompt_to_clipboard(topic: str, prompt_index: int, *, runner=subprocess.run) -> DesktopActionResult:
    prompt = get_prompt(topic, prompt_index)
    return copy_text_to_clipboard(
        prompt,
        action_id="copy-current-prompt-to-clipboard",
        success_message=f"Prompt #{prompt_index} copied to the clipboard.",
        runner=runner,
    )


def copy_prompt_1_to_clipboard(topic: str, *, runner=subprocess.run) -> DesktopActionResult:
    prompt = get_prompt(topic, PHASE2_PROMPT_INDEX)
    return copy_text_to_clipboard(
        prompt,
        action_id="copy-to-clipboard",
        success_message="Prompt #1 copied to the clipboard.",
        runner=runner,
    )


def activate_and_paste_prompt(
    target: TargetDescriptor,
    topic: str,
    prompt_index: int,
    *,
    runner=subprocess.run,
) -> list[DesktopActionResult]:
    results = [verify_target_is_foreground(target, runner=runner)]
    if not results[-1].ok:
        return results
    results.append(copy_prompt_to_clipboard(topic, prompt_index, runner=runner))
    if not results[-1].ok:
        return results
    results.append(paste_clipboard_into_foreground(runner=runner))
    return results


def activate_and_paste_prompt_1(
    target: TargetDescriptor,
    topic: str,
    *,
    runner=subprocess.run,
) -> list[DesktopActionResult]:
    prompt = get_prompt(topic, PHASE2_PROMPT_INDEX)
    results = [verify_target_is_foreground(target, runner=runner)]
    if not results[-1].ok:
        return results
    results.append(
        copy_text_to_clipboard(
            prompt,
            action_id="copy-to-clipboard",
            success_message="Prompt #1 copied to the clipboard.",
            runner=runner,
        )
    )
    if not results[-1].ok:
        return results
    results.append(paste_clipboard_into_foreground(runner=runner))
    return results


def activate_and_submit_prompt(
    target: TargetDescriptor,
    *,
    runner=subprocess.run,
) -> list[DesktopActionResult]:
    results = [verify_target_is_foreground(target, runner=runner)]
    if not results[-1].ok:
        return results
    results.append(press_return_in_foreground(runner=runner))
    return results


def activate_and_submit_prompt_1(
    target: TargetDescriptor,
    *,
    runner=subprocess.run,
) -> list[DesktopActionResult]:
    return activate_and_submit_prompt(target, runner=runner)


def paste_prompt_with_backend(
    target: TargetDescriptor,
    topic: str,
    prompt_index: int,
    *,
    backend_id: str = "system-events",
    runner=subprocess.run,
) -> list[DesktopActionResult]:
    """Backend-neutral paste wrapper.

    The current local CLI still executes guarded paste actions only through the
    existing System Events / clipboard path. Phase 13 records backend choice in
    state and reporting, but it does not claim ordinary direct local Python
    runtime access to another automation backend.
    """

    _ = backend_id
    return activate_and_paste_prompt(target, topic, prompt_index, runner=runner)


def submit_prompt_with_backend(
    target: TargetDescriptor,
    *,
    backend_id: str = "system-events",
    runner=subprocess.run,
) -> list[DesktopActionResult]:
    """Backend-neutral submit wrapper with the current truthful runtime boundary."""

    _ = backend_id
    return activate_and_submit_prompt(target, runner=runner)


def all_results_ok(results: Iterable[DesktopActionResult]) -> bool:
    return all(result.ok for result in results)


__all__ = [
    "PHASE2_PROMPT_INDEX",
    "CONFIRM_PASTE_TEXT",
    "CONFIRM_SUBMIT_TEXT",
    "CONFIRM_PASTE_CURRENT_TEXT",
    "CONFIRM_SUBMIT_CURRENT_TEXT",
    "PROBE_RESULT_STATES",
    "PROBE_READY_PROMPT_STATUSES",
    "TargetDescriptor",
    "PlannedAction",
    "DryRunPlan",
    "DesktopActionResult",
    "DesktopReadResult",
    "CompletionProbeResult",
    "available_target_descriptors",
    "get_target_descriptor",
    "resolve_target_selection",
    "build_phase1_actions",
    "create_dry_run_plan",
    "create_dry_run_plans",
    "validate_non_submission_safety",
    "utc_timestamp",
    "normalize_completion_probe_state",
    "clamp_probe_confidence",
    "make_completion_probe_result",
    "require_single_target",
    "primary_application_name",
    "target_application_matches",
    "run_osascript_read",
    "read_frontmost_application_name",
    "verify_target_is_foreground",
    "read_accessibility_snapshot_for_frontmost",
    "classify_completion_signals",
    "probe_completion",
    "copy_text_to_clipboard",
    "run_osascript",
    "activate_target",
    "paste_clipboard_into_foreground",
    "press_return_in_foreground",
    "copy_prompt_to_clipboard",
    "copy_prompt_1_to_clipboard",
    "activate_and_paste_prompt",
    "activate_and_paste_prompt_1",
    "activate_and_submit_prompt",
    "activate_and_submit_prompt_1",
    "paste_prompt_with_backend",
    "submit_prompt_with_backend",
    "all_results_ok",
]
