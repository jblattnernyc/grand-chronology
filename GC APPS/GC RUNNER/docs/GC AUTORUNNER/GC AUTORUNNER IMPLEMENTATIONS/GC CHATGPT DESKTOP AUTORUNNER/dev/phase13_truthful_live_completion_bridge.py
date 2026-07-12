"""Truthful live Phase 13 completion-observation bridge.

This development-only / Codex-session-only bridge is intentionally separate
from the synthetic Phase 13 fixture. Its default local observation path reads
only the high-level frontmost application name and therefore cannot certify
response completion by itself. It returns truthful live evidence only after a
live observation path explicitly reports a reliable high-level completion
classification.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any

from gc_desktop_control import (
    DesktopReadResult,
    get_target_descriptor,
    read_frontmost_application_name,
    target_application_matches,
    utc_timestamp,
)


SUPPORTED_TARGETS = ("chrome", "chatgpt-app")
TRUTHFUL_LIVE_OBSERVATION = "truthful_live_observation"
SYNTHETIC_FIXTURE = "synthetic_fixture"
COMPLETION_STAGE = "completion_observation"
PRE_ACTION_STAGE = "pre_action"
POST_PASTE_STAGE = "post_paste_verification"

ForegroundReader = Callable[[str], DesktopReadResult]
LiveCompletionObserver = Callable[..., Mapping[str, Any]]


def _normalize_target(value: Any) -> str:
    cleaned = str(value or "").strip().lower()
    return cleaned if cleaned in SUPPORTED_TARGETS else "unknown"


def _normalize_stage(value: Any) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if cleaned in (PRE_ACTION_STAGE, POST_PASTE_STAGE, COMPLETION_STAGE):
        return cleaned
    return PRE_ACTION_STAGE


def _normalize_evidence_source(value: Any) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if cleaned == TRUTHFUL_LIVE_OBSERVATION:
        return TRUTHFUL_LIVE_OBSERVATION
    if cleaned in ("synthetic", "fixture", "synthetic_fixture", "static_fixture", "development_fixture"):
        return SYNTHETIC_FIXTURE
    return "unknown"


def _normalize_ui_state(value: Any) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if cleaned in (
        "prompt_input_visible",
        "prompt_input_contains_current_prompt",
        "post_paste_verification_unavailable",
        "response_complete_visible",
        "response_still_streaming",
        "response_completion_unavailable",
        "unknown",
    ):
        return cleaned
    if "still" in cleaned and ("streaming" in cleaned or "generating" in cleaned):
        return "response_still_streaming"
    if "complete" in cleaned or "completed" in cleaned or "finished" in cleaned:
        return "response_complete_visible"
    if "unavailable" in cleaned:
        return "response_completion_unavailable"
    return "unknown"


def _clamp_confidence(value: Any) -> float:
    try:
        confidence = float(value)
    except (TypeError, ValueError):
        confidence = 0.0
    return max(0.0, min(1.0, confidence))


def _safe_reason(value: Any, fallback: str) -> str:
    return " ".join(str(value or fallback).split())


def _default_foreground_reader(_requested_target: str) -> DesktopReadResult:
    return read_frontmost_application_name()


def _classify_foreground_application(application_name: str) -> str:
    for target_id in SUPPORTED_TARGETS:
        target = get_target_descriptor(target_id)
        if target_application_matches(target, application_name):
            return target_id
    return "unsupported" if application_name else "unknown"


def _foreground_observation(
    requested_target: str,
    *,
    foreground_reader: ForegroundReader | None = None,
) -> dict[str, Any]:
    read_foreground = foreground_reader or _default_foreground_reader
    timestamp = utc_timestamp()
    try:
        foreground = read_foreground(requested_target)
    except Exception as exc:
        return {
            "observed_target_classification": "unknown",
            "foreground_application_observed": "",
            "live_observation_performed": False,
            "evidence_source": "unknown",
            "confidence": 0.0,
            "observation_timestamp_utc": timestamp,
            "reason": f"Live foreground observation failed safely: {exc.__class__.__name__}.",
        }

    if not foreground.ok:
        return {
            "observed_target_classification": "unknown",
            "foreground_application_observed": "",
            "live_observation_performed": False,
            "evidence_source": "unknown",
            "confidence": 0.0,
            "observation_timestamp_utc": timestamp,
            "reason": _safe_reason(foreground.message, "Live foreground observation is unavailable."),
        }

    observed_target = _classify_foreground_application(foreground.value)
    target_matches = observed_target == requested_target
    return {
        "observed_target_classification": observed_target,
        "foreground_application_observed": foreground.value,
        "live_observation_performed": True,
        "evidence_source": TRUTHFUL_LIVE_OBSERVATION,
        "confidence": 0.85 if target_matches else 0.2,
        "observation_timestamp_utc": timestamp,
        "reason": (
            f"Live foreground observation confirmed {requested_target} is frontmost."
            if target_matches
            else (
                f"Live foreground observation found {foreground.value or '(unknown)'} frontmost, "
                f"not {requested_target}."
            )
        ),
    }


def _base_result(
    requested_target: str,
    stage: str,
    *,
    foreground_reader: ForegroundReader | None = None,
) -> dict[str, Any]:
    foreground = _foreground_observation(requested_target, foreground_reader=foreground_reader)
    return {
        "bridge_available": True,
        "bridge_invoked": True,
        "requested_target": requested_target,
        "stage": stage,
        "observed_target_classification": foreground["observed_target_classification"],
        "ui_state_classification": "unknown",
        "confidence": foreground["confidence"],
        "reason": foreground["reason"],
        "observation_timestamp_utc": foreground["observation_timestamp_utc"],
        "live_observation_performed": foreground["live_observation_performed"],
        "evidence_source": foreground["evidence_source"],
        "foreground_application_observed": foreground["foreground_application_observed"],
    }


def observe_live_completion(
    requested_target: str,
    *,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
) -> dict[str, Any]:
    """Return the default safe result when no reliable live signal is available."""

    _ = (requested_target, prompt_index, topic, prompt_text)
    return {
        "ui_state_classification": "response_completion_unavailable",
        "confidence": 0.0,
        "reason": (
            "No reliable high-level live completion signal is available through the default local bridge. "
            "Foreground status alone is not completion evidence."
        ),
        "live_observation_performed": False,
        "evidence_source": "unknown",
    }


def _merge_completion_observation(
    base: dict[str, Any],
    observer_summary: Mapping[str, Any],
) -> dict[str, Any]:
    result = dict(base)
    foreground_target = _normalize_target(base.get("observed_target_classification", "unknown"))
    requested_target = _normalize_target(base.get("requested_target", "unknown"))
    foreground_target_matches = foreground_target == requested_target
    observer_live = bool(observer_summary.get("live_observation_performed", False))
    observer_source = _normalize_evidence_source(observer_summary.get("evidence_source", "unknown"))
    observer_ui_state = _normalize_ui_state(observer_summary.get("ui_state_classification", "unknown"))
    observer_target = _normalize_target(
        observer_summary.get("observed_target_classification", observer_summary.get("observed_target", "unknown"))
    )

    if foreground_target not in SUPPORTED_TARGETS and observer_target in SUPPORTED_TARGETS:
        result["observed_target_classification"] = observer_target

    result["confidence"] = _clamp_confidence(observer_summary.get("confidence", result["confidence"]))
    result["observation_timestamp_utc"] = str(
        observer_summary.get("observation_timestamp_utc") or result["observation_timestamp_utc"]
    )
    result["reason"] = _safe_reason(observer_summary.get("reason"), result["reason"])

    trusted_completion_observer = (
        foreground_target_matches and observer_live and observer_source == TRUTHFUL_LIVE_OBSERVATION
    )
    if trusted_completion_observer:
        result["ui_state_classification"] = observer_ui_state
        result["live_observation_performed"] = True
        result["evidence_source"] = TRUTHFUL_LIVE_OBSERVATION
        return result

    result["ui_state_classification"] = (
        "response_still_streaming" if observer_ui_state == "response_still_streaming" else "response_completion_unavailable"
    )
    result["confidence"] = min(result["confidence"], 0.2)
    result["live_observation_performed"] = False
    result["evidence_source"] = observer_source
    if observer_ui_state == "response_complete_visible":
        result["reason"] = (
            "A completion-like observer summary was not produced by a truthful live completion observation path; "
            "the bridge refused to convert it into completion evidence."
        )
    return result


def build_bridge(
    requested_target: str,
    *,
    stage: str = PRE_ACTION_STAGE,
    backend_id: str | None = None,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
    foreground_reader: ForegroundReader | None = None,
    live_completion_observer: LiveCompletionObserver | None = None,
) -> dict[str, Any]:
    target_id = _normalize_target(requested_target)
    normalized_stage = _normalize_stage(stage)
    result = _base_result(target_id, normalized_stage, foreground_reader=foreground_reader)

    if normalized_stage == PRE_ACTION_STAGE:
        result["ui_state_classification"] = "unknown"
        result["reason"] = (
            result["reason"]
            + " This bridge does not certify prompt-input readiness from foreground status alone."
        )
    elif normalized_stage == POST_PASTE_STAGE:
        result["ui_state_classification"] = "post_paste_verification_unavailable"
        result["confidence"] = min(result["confidence"], 0.2)
        result["reason"] = (
            result["reason"]
            + " This bridge does not inspect prompt text and cannot verify post-paste prompt presence."
        )
    elif normalized_stage == COMPLETION_STAGE:
        observer = live_completion_observer or observe_live_completion
        observer_summary = observer(
            target_id,
            prompt_index=prompt_index,
            topic=topic,
            prompt_text=prompt_text,
        )
        result = _merge_completion_observation(result, observer_summary)

    if backend_id is not None:
        result["backend_id"] = backend_id
    if prompt_index is not None:
        result["prompt_index"] = prompt_index
    if topic is not None:
        result["topic"] = topic
    if prompt_text is not None:
        result["prompt_text_provided"] = True
    return result
