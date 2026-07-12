"""Development-only Phase 14 Codex Chrome Extension observation bridge fixture.

This module does not control Chrome. It lets tests and local command-line
checks feed a bounded, non-sensitive observation summary into the Phase 14
classifier through an explicitly configured environment variable. Stage 2C
prompt-presence summaries may include only bounded composer-readiness metadata,
such as an allowlisted selector label and selector/visible counts. Stage 2D
summaries may also include bounded non-submitting typed-entry fallback metadata.
Stage 2E summaries may also include bounded prompt-input focus verification
metadata, such as focus method, focus error classification, active selector,
and whether the active element matched the expected prompt input. These fields
are metadata only and do not authorize prompt submission, completion marking,
state advancement, raw browser-content storage, or Prompt #35 automation.
"""

from __future__ import annotations

import json
import os
from collections.abc import Mapping
from typing import Any

SUMMARY_ENV = "GC_AUTORUNNER_PHASE14_OBSERVATION_SUMMARY_JSON"
PROMPT_PRESENCE_SUMMARY_ENV = "GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_SUMMARY_JSON"


def _load_summary() -> dict[str, Any]:
    raw = os.environ.get(PROMPT_PRESENCE_SUMMARY_ENV, "") or os.environ.get(SUMMARY_ENV, "")
    if not raw.strip():
        raise RuntimeError(
            f"{SUMMARY_ENV} or {PROMPT_PRESENCE_SUMMARY_ENV} is required for the Phase 14 bridge fixture."
        )
    summary = json.loads(raw)
    if not isinstance(summary, dict):
        raise TypeError("Phase 14 bridge summary JSON must decode to an object.")
    return summary


def build_bridge(
    default_summary: Mapping[str, Any] | None = None,
):
    """Return a bridge callable that supplies a bounded Phase 14 summary."""

    def bridge(requested_target: str, **_kwargs: object) -> dict[str, Any]:
        result = dict(default_summary or _load_summary())
        result.setdefault("requested_target", requested_target)
        result.setdefault("bridge_available", True)
        result.setdefault("bridge_invoked", True)
        result.setdefault("codex_chrome_extension_invoked", True)
        result.setdefault("live_observation_performed", True)
        result.setdefault(
            "reason",
            "High-level bounded summary supplied by a development-only Phase 14 bridge fixture.",
        )
        return result

    return bridge


default_bridge = build_bridge()
