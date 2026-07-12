"""Phase 14 Stage 2E official-extension observer adapter.

This development-only observer is the named callable intended for
`GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER`. It does not claim
ordinary local Python access to the official Codex Chrome Extension. By
default it returns truthful unavailable metadata.

If a future Codex runtime supplies an official-extension provider, configure it
with `GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER` in
`module:function` form. The provider must perform only non-submitting
prompt-presence work through the official Phase 14 Codex Chrome Extension
boundary and must return bounded metadata. This module strips raw-content-like
fields and preserves prohibited-action flags so the Autorunner classifier can
refuse unsafe summaries.
"""

from __future__ import annotations

import importlib
import inspect
import os
from collections.abc import Callable, Mapping
from datetime import datetime, timezone
from typing import Any


PROVIDER_ENV = "GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER"
PROMPT_PRESENCE_STAGE = "prompt_presence_verification"

OfficialExtensionProvider = Callable[..., Mapping[str, Any]]

BOUNDED_KEYS = frozenset(
    {
        "observed_target_classification",
        "ui_state_classification",
        "prompt_input_visible",
        "send_button_visible",
        "prompt_input_contains_current_prompt",
        "prompt_presence_checked",
        "prompt_pasted",
        "prompt_typed",
        "prompt_entry_method",
        "prompt_entry_attempted",
        "prompt_entry_initial_method",
        "prompt_entry_fallback_method",
        "prompt_entry_fallback_attempted",
        "prompt_entry_error_classification",
        "prompt_input_selector",
        "prompt_input_selector_count",
        "prompt_input_visible_count",
        "prompt_input_focus_verified",
        "prompt_input_focus_method",
        "prompt_input_focus_error_classification",
        "prompt_input_active_selector",
        "prompt_input_active_matches_expected",
        "confidence",
        "reason",
        "observation_timestamp_utc",
        "bridge_available",
        "bridge_invoked",
        "live_observation_performed",
        "codex_chrome_extension_invoked",
        "tab_created",
        "tab_finalized",
        "user_tabs_claimed_or_inspected",
        "browser_history_inspected",
        "cookies_storage_profiles_passwords_history_inspected",
        "screenshots_stored",
        "raw_page_contents_stored",
        "raw_dom_snapshots_stored",
        "raw_accessibility_text_stored",
        "sensitive_material_stored",
        "desktop_action_executed",
        "clipboard_read",
        "clipboard_written",
        "prompt_submitted",
        "prompt_marked_complete",
        "prompt_advanced",
        "prompt_35_involved",
        "automatic_advancement_enabled",
        "state_mutated",
    }
)

RAW_CONTENT_KEYS = frozenset(
    {
        "screenshot",
        "screenshots",
        "screenshot_bytes",
        "screenshot_path",
        "raw_page_content",
        "raw_page_contents",
        "page_content",
        "page_contents",
        "raw_dom_snapshot",
        "raw_dom_snapshots",
        "dom_snapshot",
        "dom_snapshots",
        "raw_accessibility_text",
        "accessibility_text",
        "browser_history",
        "cookies",
        "local_storage",
        "session_storage",
        "profiles",
        "passwords",
        "credentials",
        "tokens",
        "oauth_material",
        "api_keys",
        "chatgpt_authentication_material",
    }
)


def _utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _safe_text(value: Any, fallback: str) -> str:
    return " ".join(str(value or fallback).split())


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
        "send_button_visible": False,
        "prompt_input_contains_current_prompt": False,
        "prompt_presence_checked": False,
        "prompt_typed": False,
        "prompt_entry_attempted": False,
        "prompt_entry_method": "none",
        "prompt_entry_initial_method": "none",
        "prompt_entry_fallback_method": "none",
        "prompt_entry_fallback_attempted": False,
        "prompt_entry_error_classification": "none",
        "prompt_input_selector": "unknown",
        "prompt_input_selector_count": 0,
        "prompt_input_visible_count": 0,
        "prompt_input_focus_verified": False,
        "prompt_input_focus_method": "none",
        "prompt_input_focus_error_classification": "none",
        "prompt_input_active_selector": "unknown",
        "prompt_input_active_matches_expected": False,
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


def _resolve_provider() -> tuple[OfficialExtensionProvider | None, str]:
    provider_spec = " ".join(os.environ.get(PROVIDER_ENV, "").split())
    if not provider_spec:
        return (
            None,
            f"No official Codex Chrome Extension provider is configured via {PROVIDER_ENV}.",
        )

    module_name, separator, attr_name = provider_spec.partition(":")
    if not module_name or not separator or not attr_name:
        return None, f"{PROVIDER_ENV} must use module:function syntax."

    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return (
            None,
            f"The configured official-extension provider {provider_spec!r} could not be imported safely: {exc.__class__.__name__}.",
        )

    provider = getattr(module, attr_name, None)
    if not callable(provider):
        return None, f"The configured official-extension provider {provider_spec!r} did not resolve to a callable."
    return provider, f"Loaded official-extension provider from {PROVIDER_ENV}."


def _call_provider(
    provider: OfficialExtensionProvider,
    requested_target: str,
    *,
    stage: str,
    prompt_index: int | None,
    topic: str | None,
    prompt_text: str | None,
) -> Mapping[str, Any]:
    kwargs = {
        "stage": stage,
        "prompt_index": prompt_index,
        "topic": topic,
        "prompt_text": prompt_text,
        "submit": False,
    }
    try:
        signature = inspect.signature(provider)
    except (TypeError, ValueError):
        return provider(requested_target)

    accepts_var_keyword = any(
        parameter.kind == inspect.Parameter.VAR_KEYWORD for parameter in signature.parameters.values()
    )
    accepted_kwargs = {}
    for key, value in kwargs.items():
        if accepts_var_keyword or key in signature.parameters:
            accepted_kwargs[key] = value
    return provider(requested_target, **accepted_kwargs)


def _raw_content_flags(summary: Mapping[str, Any]) -> dict[str, bool]:
    keys = {str(key) for key in summary}
    return {
        "screenshots_stored": bool(keys & {"screenshot", "screenshots", "screenshot_bytes", "screenshot_path"}),
        "raw_page_contents_stored": bool(
            keys & {"raw_page_content", "raw_page_contents", "page_content", "page_contents"}
        ),
        "raw_dom_snapshots_stored": bool(
            keys & {"raw_dom_snapshot", "raw_dom_snapshots", "dom_snapshot", "dom_snapshots"}
        ),
        "raw_accessibility_text_stored": bool(keys & {"raw_accessibility_text", "accessibility_text"}),
        "browser_history_inspected": bool(keys & {"browser_history"}),
        "cookies_storage_profiles_passwords_history_inspected": bool(
            keys
            & {
                "cookies",
                "local_storage",
                "session_storage",
                "profiles",
                "passwords",
                "credentials",
                "tokens",
                "oauth_material",
                "api_keys",
                "chatgpt_authentication_material",
            }
        ),
    }


def _bounded_provider_result(
    requested_target: str,
    summary: Mapping[str, Any],
    *,
    provider_reason: str,
) -> dict[str, Any]:
    result = {key: summary[key] for key in BOUNDED_KEYS if key in summary}
    for key, value in _raw_content_flags(summary).items():
        result[key] = bool(result.get(key, False) or value)

    result.setdefault("requested_target", requested_target)
    result.setdefault("bridge_available", True)
    result.setdefault("bridge_invoked", True)
    result.setdefault("codex_chrome_extension_invoked", True)
    result.setdefault("live_observation_performed", bool(result.get("codex_chrome_extension_invoked", False)))
    result.setdefault("observed_target_classification", "chatgpt-web")
    result.setdefault("ui_state_classification", "unknown")
    result.setdefault("prompt_input_visible", False)
    result.setdefault("send_button_visible", False)
    result.setdefault("prompt_input_contains_current_prompt", False)
    result.setdefault("prompt_presence_checked", False)
    result.setdefault("prompt_typed", False)
    result.setdefault("prompt_entry_attempted", bool(result.get("prompt_typed", False)))
    result.setdefault("prompt_entry_method", "none")
    result.setdefault("prompt_entry_initial_method", "none")
    result.setdefault("prompt_entry_fallback_method", "none")
    result.setdefault("prompt_entry_fallback_attempted", False)
    result.setdefault("prompt_entry_error_classification", "none")
    result.setdefault("prompt_input_selector", "unknown")
    result.setdefault("prompt_input_selector_count", 0)
    result.setdefault("prompt_input_visible_count", 0)
    result.setdefault("prompt_input_focus_verified", False)
    result.setdefault("prompt_input_focus_method", "none")
    result.setdefault("prompt_input_focus_error_classification", "none")
    result.setdefault("prompt_input_active_selector", "unknown")
    result.setdefault("prompt_input_active_matches_expected", False)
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
        f"{provider_reason} returned bounded Stage 2E official-extension prompt-presence metadata.",
    )
    return result


def observe_prompt_presence(
    requested_target: str,
    *,
    stage: str = PROMPT_PRESENCE_STAGE,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
    submit: bool = False,
    official_extension_provider: OfficialExtensionProvider | None = None,
) -> dict[str, Any]:
    """Return bounded Stage 2E prompt-presence metadata from an official provider."""

    if stage != PROMPT_PRESENCE_STAGE:
        return _unavailable_result(
            requested_target,
            f"Unsupported Phase 14 Stage 2E stage {stage!r}; expected {PROMPT_PRESENCE_STAGE!r}.",
        )
    if submit:
        return _unavailable_result(
            requested_target,
            "Stage 2E official-extension prompt-presence observation is non-submitting and refused a submit request.",
        )

    provider = official_extension_provider
    provider_reason = "Injected official-extension provider"
    if provider is None:
        provider, provider_reason = _resolve_provider()
    if provider is None:
        return _unavailable_result(requested_target, provider_reason)

    try:
        summary = _call_provider(
            provider,
            requested_target,
            stage=stage,
            prompt_index=prompt_index,
            topic=topic,
            prompt_text=prompt_text,
        )
    except Exception as exc:
        return _unavailable_result(
            requested_target,
            f"Official-extension provider failed safely before returning bounded evidence: {exc.__class__.__name__}.",
        )

    if not isinstance(summary, Mapping):
        return _unavailable_result(
            requested_target,
            "Official-extension provider returned an unsupported summary type.",
        )
    return _bounded_provider_result(requested_target, summary, provider_reason=provider_reason)
