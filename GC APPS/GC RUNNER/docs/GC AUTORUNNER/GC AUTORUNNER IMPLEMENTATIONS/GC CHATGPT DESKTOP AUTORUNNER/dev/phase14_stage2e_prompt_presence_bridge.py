"""Development-only Phase 14 Stage 2E prompt-presence bridge.

This bridge is a truthful adapter boundary for non-submitting Stage 2E
prompt-presence checks. Ordinary local Python cannot access the official Codex
Chrome Extension by itself, so the default result is safely unavailable unless
an explicit observer callable is supplied through the
`GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER` environment variable
or through tests.

The observer is responsible for using only the official Phase 14 Codex Chrome
Extension boundary. This module normalizes the observer's bounded summary into
the Autorunner evidence contract; it does not submit prompts, press Enter,
click Send, mark completion, advance state, store raw browser contents, or
involve Prompt #35.
"""

from __future__ import annotations

import importlib
import inspect
import os
from collections.abc import Callable, Mapping
from datetime import datetime, timezone
from typing import Any


OBSERVER_ENV = "GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER"
PROMPT_PRESENCE_STAGE = "prompt_presence_verification"

PromptPresenceObserver = Callable[..., Mapping[str, Any]]


def _utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _safe_text(value: Any, fallback: str) -> str:
    return " ".join(str(value or fallback).split())


def _normalize_target(value: Any) -> str:
    cleaned = str(value or "").strip().lower()
    return cleaned if cleaned in ("chrome", "chatgpt-web") else "chrome"


def _resolve_observer() -> tuple[PromptPresenceObserver | None, str]:
    bridge_spec = " ".join(os.environ.get(OBSERVER_ENV, "").split())
    if not bridge_spec:
        return (
            None,
            f"No official-extension Stage 2E prompt-presence observer is configured via {OBSERVER_ENV}.",
        )

    module_name, separator, attr_name = bridge_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return (
            None,
            f"{OBSERVER_ENV} must use module:function syntax.",
        )

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"The configured Stage 2E observer {bridge_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    observer = getattr(module, attr_name, None)
    if not callable(observer):
        return (
            None,
            f"The configured Stage 2E observer {bridge_spec!r} did not resolve to a callable.",
        )
    return observer, f"Loaded Stage 2E observer from {OBSERVER_ENV}."


def _call_observer(
    observer: PromptPresenceObserver,
    requested_target: str,
    *,
    prompt_index: int | None,
    topic: str | None,
    prompt_text: str | None,
    submit: bool,
) -> Mapping[str, Any]:
    kwargs = {
        "stage": PROMPT_PRESENCE_STAGE,
        "prompt_index": prompt_index,
        "topic": topic,
        "prompt_text": prompt_text,
        "submit": False,
    }
    try:
        signature = inspect.signature(observer)
    except (TypeError, ValueError):
        return observer(requested_target)

    accepts_var_keyword = any(
        parameter.kind == inspect.Parameter.VAR_KEYWORD for parameter in signature.parameters.values()
    )
    accepted_kwargs = {}
    for key, value in kwargs.items():
        if accepts_var_keyword or key in signature.parameters:
            accepted_kwargs[key] = value
    if accepts_var_keyword or "submit" in signature.parameters:
        accepted_kwargs["submit"] = False if submit else False
    return observer(requested_target, **accepted_kwargs)


def _unavailable_result(requested_target: str, reason: str) -> dict[str, Any]:
    return {
        "requested_target": requested_target,
        "bridge_available": False,
        "bridge_invoked": True,
        "codex_chrome_extension_invoked": False,
        "live_observation_performed": False,
        "observed_target_classification": "unknown",
        "ui_state_classification": "unknown",
        "prompt_input_visible": False,
        "prompt_input_selector": "unknown",
        "prompt_input_selector_count": 0,
        "prompt_input_visible_count": 0,
        "prompt_input_focus_verified": False,
        "prompt_input_focus_method": "none",
        "prompt_input_focus_error_classification": "none",
        "prompt_input_active_selector": "unknown",
        "prompt_input_active_matches_expected": False,
        "prompt_input_contains_current_prompt": False,
        "prompt_presence_checked": False,
        "prompt_typed": False,
        "prompt_entry_attempted": False,
        "prompt_entry_method": "none",
        "prompt_entry_initial_method": "none",
        "prompt_entry_fallback_method": "none",
        "prompt_entry_fallback_attempted": False,
        "prompt_entry_error_classification": "none",
        "prompt_submitted": False,
        "prompt_marked_complete": False,
        "prompt_advanced": False,
        "prompt_35_involved": False,
        "automatic_advancement_enabled": False,
        "state_mutated": False,
        "confidence": 0.0,
        "reason": reason,
        "observation_timestamp_utc": _utc_timestamp(),
    }


def _bounded_observer_result(
    requested_target: str,
    observer_summary: Mapping[str, Any],
    *,
    reason_prefix: str,
) -> dict[str, Any]:
    result = dict(observer_summary)
    result.setdefault("requested_target", requested_target)
    result.setdefault("bridge_available", True)
    result.setdefault("bridge_invoked", True)
    result.setdefault("codex_chrome_extension_invoked", True)
    result.setdefault("live_observation_performed", bool(result.get("codex_chrome_extension_invoked", False)))
    result.setdefault("observed_target_classification", "chatgpt-web")
    result.setdefault("ui_state_classification", "unknown")
    result.setdefault("prompt_input_visible", False)
    result.setdefault("prompt_input_selector", "unknown")
    result.setdefault("prompt_input_selector_count", 0)
    result.setdefault("prompt_input_visible_count", 0)
    result.setdefault("prompt_input_focus_verified", False)
    result.setdefault("prompt_input_focus_method", "none")
    result.setdefault("prompt_input_focus_error_classification", "none")
    result.setdefault("prompt_input_active_selector", "unknown")
    result.setdefault("prompt_input_active_matches_expected", False)
    result.setdefault("prompt_input_contains_current_prompt", bool(result.get("bounded_readback_confirmed", False)))
    result.setdefault("prompt_presence_checked", bool(result.get("bounded_readback_performed", False)))
    result.setdefault("prompt_typed", False)
    result.setdefault("prompt_entry_attempted", bool(result.get("prompt_typed", False)))
    result.setdefault("prompt_entry_method", "none")
    result.setdefault("prompt_entry_initial_method", "none")
    result.setdefault("prompt_entry_fallback_method", "none")
    result.setdefault("prompt_entry_fallback_attempted", False)
    result.setdefault("prompt_entry_error_classification", "none")
    result.setdefault("prompt_submitted", False)
    result.setdefault("prompt_marked_complete", False)
    result.setdefault("prompt_advanced", False)
    result.setdefault("prompt_35_involved", False)
    result.setdefault("automatic_advancement_enabled", False)
    result.setdefault("state_mutated", False)
    result.setdefault("confidence", 0.0)
    result.setdefault("observation_timestamp_utc", _utc_timestamp())
    result["reason"] = _safe_text(
        result.get("reason"),
        f"{reason_prefix} returned bounded Stage 2E prompt-presence metadata.",
    )
    return result


def build_bridge(
    requested_target: str,
    *,
    stage: str = PROMPT_PRESENCE_STAGE,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
    submit: bool = False,
    live_prompt_presence_observer: PromptPresenceObserver | None = None,
) -> dict[str, Any]:
    """Return bounded Stage 2E prompt-presence metadata.

    The `submit` argument is ignored except for safety reporting. This bridge is
    non-submitting by design; observer callables receive `submit=False`.
    """

    target = _normalize_target(requested_target)
    if stage != PROMPT_PRESENCE_STAGE:
        return _unavailable_result(
            target,
            f"Unsupported Phase 14 Stage 2E stage {stage!r}; expected {PROMPT_PRESENCE_STAGE!r}.",
        )
    if submit:
        return _unavailable_result(
            target,
            "Stage 2E prompt-presence verification is non-submitting and refused a submit request.",
        )

    observer = live_prompt_presence_observer
    observer_reason = "Injected Stage 2E observer"
    if observer is None:
        observer, observer_reason = _resolve_observer()
    if observer is None:
        return _unavailable_result(target, observer_reason)

    try:
        summary = _call_observer(
            observer,
            target,
            prompt_index=prompt_index,
            topic=topic,
            prompt_text=prompt_text,
            submit=False,
        )
    except Exception as exc:
        return _unavailable_result(
            target,
            f"Stage 2E prompt-presence observer failed safely before producing bounded evidence: {exc.__class__.__name__}.",
        )

    if not isinstance(summary, Mapping):
        return _unavailable_result(
            target,
            "Stage 2E prompt-presence observer returned an unsupported summary type.",
        )
    return _bounded_observer_result(target, summary, reason_prefix=observer_reason)
