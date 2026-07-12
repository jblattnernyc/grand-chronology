"""Development-only / Codex-session-only Phase 13 bridge fixture.

This workspace-local fixture feeds bounded high-level summaries into the
dedicated Phase 13 full automation command. It supports shared stage summaries,
target-specific stage summaries, and prompt-specific stage summaries. It does
not invoke Computer Use at local Python runtime and must not be treated as
ordinary production automation.
"""

from __future__ import annotations

import json
import os
from typing import Any


SUMMARY_ENV = "GC_AUTORUNNER_PHASE13_CODEX_SESSION_SUMMARY_JSON"


def _load_summary_payload() -> dict[str, Any]:
    raw = os.environ.get(SUMMARY_ENV, "").strip()
    if not raw:
        raise RuntimeError(f"{SUMMARY_ENV} is required for the Phase 13 bridge fixture.")

    summary = json.loads(raw)
    if not isinstance(summary, dict):
        raise TypeError("Phase 13 bridge summary JSON must decode to an object.")
    return summary


def _stage_key(stage: str) -> str:
    return {
        "pre_action": "pre_action_summary",
        "post_paste_verification": "post_paste_summary",
        "completion_observation": "completion_summary",
    }.get(stage, "")


def _looks_like_summary(value: Any) -> bool:
    return isinstance(value, dict) and any(
        key in value
        for key in (
            "observed_target_classification",
            "observed_target",
            "ui_state_classification",
            "ui_state",
            "confidence",
            "reason",
            "bridge_available",
            "bridge_invoked",
            "live_observation_performed",
        )
    )


def _stage_summary(container: Any, stage: str) -> dict[str, Any] | None:
    if not isinstance(container, dict):
        return None
    stage_summary = container.get(_stage_key(stage))
    if isinstance(stage_summary, dict):
        return dict(stage_summary)
    if _looks_like_summary(container):
        return dict(container)
    return None


def _target_specific_summary(summary: dict[str, Any], requested_target: str, stage: str) -> dict[str, Any] | None:
    target_summaries = summary.get("target_summaries")
    if not isinstance(target_summaries, dict):
        return None
    target_summary = target_summaries.get(str(requested_target or "").strip().lower())
    return _stage_summary(target_summary, stage)


def _prompt_specific_summary(summary: dict[str, Any], prompt_index: int | None, stage: str) -> dict[str, Any] | None:
    if prompt_index is None:
        return None
    prompt_summaries = summary.get("prompt_summaries")
    if not isinstance(prompt_summaries, dict):
        return None
    prompt_summary = prompt_summaries.get(str(prompt_index))
    if not isinstance(prompt_summary, dict):
        return None
    return _stage_summary(prompt_summary, stage)


def _prompt_specific_target_summary(
    summary: dict[str, Any],
    prompt_index: int | None,
    requested_target: str,
    stage: str,
) -> dict[str, Any] | None:
    if prompt_index is None:
        return None
    prompt_summaries = summary.get("prompt_summaries")
    if not isinstance(prompt_summaries, dict):
        return None
    prompt_summary = prompt_summaries.get(str(prompt_index))
    if not isinstance(prompt_summary, dict):
        return None
    return _target_specific_summary(prompt_summary, requested_target, stage)


def _shared_stage_summary(summary: dict[str, Any], stage: str) -> dict[str, Any]:
    resolved = _stage_summary(summary, stage)
    if resolved is not None:
        return resolved
    return dict(summary)


def build_bridge(
    requested_target: str,
    *,
    stage: str = "pre_action",
    backend_id: str | None = None,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
) -> dict[str, Any]:
    summary = _load_summary_payload()
    result = (
        _prompt_specific_target_summary(summary, prompt_index, requested_target, stage)
        or _prompt_specific_summary(summary, prompt_index, stage)
        or _target_specific_summary(summary, requested_target, stage)
        or _shared_stage_summary(summary, stage)
    )
    result["bridge_available"] = bool(result.get("bridge_available", True))
    result["bridge_invoked"] = bool(result.get("bridge_invoked", True))
    result["live_observation_performed"] = False
    result["evidence_source"] = "synthetic_fixture"
    result.setdefault(
        "reason",
        "High-level bounded synthetic summary supplied by a development-only / Codex-session-only Phase 13 bridge fixture.",
    )
    result.setdefault("requested_target", requested_target)
    result.setdefault("stage", stage)
    if backend_id is not None:
        result.setdefault("backend_id", backend_id)
    if prompt_index is not None:
        result.setdefault("prompt_index", prompt_index)
    if topic is not None:
        result.setdefault("topic", topic)
    if prompt_text is not None:
        result.setdefault("prompt_text_provided", True)
    return result
