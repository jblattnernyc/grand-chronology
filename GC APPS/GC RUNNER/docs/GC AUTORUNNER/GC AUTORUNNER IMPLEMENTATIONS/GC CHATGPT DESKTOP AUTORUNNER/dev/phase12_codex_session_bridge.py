"""Development-only / Codex-session-only Phase 12 bridge fixture.

This workspace-local fixture exists only to feed bounded high-level summaries
into the existing Phase 12 environment-variable hook during supervised
automation testing. It supports a pre-action summary and an optional
post-paste verification summary. It does not invoke Computer Use at local
Python runtime and must not be treated as ordinary production automation.
"""

from __future__ import annotations

import json
import os
from typing import Any


SUMMARY_ENV = "GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON"


def _load_summary_payload() -> dict[str, Any]:
    raw = os.environ.get(SUMMARY_ENV, "").strip()
    if not raw:
        raise RuntimeError(f"{SUMMARY_ENV} is required for the Phase 12 bridge fixture.")

    summary = json.loads(raw)
    if not isinstance(summary, dict):
        raise TypeError("Phase 12 bridge summary JSON must decode to an object.")
    return summary


def _select_stage_summary(summary: dict[str, Any], stage: str) -> dict[str, Any]:
    stage_key = {
        "pre_action": "pre_action_summary",
        "post_paste_verification": "post_paste_summary",
    }.get(stage, "")
    stage_summary = summary.get(stage_key) if stage_key else None
    if isinstance(stage_summary, dict):
        return dict(stage_summary)
    return dict(summary)


def build_bridge(
    requested_target: str,
    *,
    stage: str = "pre_action",
    requested_action: str | None = None,
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
) -> dict[str, Any]:
    summary = _load_summary_payload()
    result = _select_stage_summary(summary, stage)
    result.setdefault("bridge_available", True)
    result.setdefault("bridge_invoked", True)
    result.setdefault("live_observation_performed", True)
    result.setdefault(
        "reason",
        "High-level bounded summary supplied by a development-only / Codex-session-only bridge fixture.",
    )
    result.setdefault("requested_target", requested_target)
    result.setdefault("stage", stage)
    if requested_action is not None:
        result.setdefault("requested_action", requested_action)
    if prompt_index is not None:
        result.setdefault("prompt_index", prompt_index)
    if topic is not None:
        result.setdefault("topic", topic)
    if prompt_text is not None:
        result.setdefault("prompt_text_provided", True)
    return result
