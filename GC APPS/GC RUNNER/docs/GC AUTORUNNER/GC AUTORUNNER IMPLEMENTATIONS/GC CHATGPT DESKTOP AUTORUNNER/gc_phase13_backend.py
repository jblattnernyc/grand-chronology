#!/usr/bin/env python3
"""Phase 13 backend and ordered target-fallback helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

PHASE13_BACKEND_IDS = (
    "system-events",
    "computer-use",
    "hybrid",
    "development-bridge",
)
PHASE14_CODEX_CHROME_EXTENSION_BACKEND = "codex-chrome-extension"
RECOGNIZED_BACKEND_IDS = PHASE13_BACKEND_IDS + (
    PHASE14_CODEX_CHROME_EXTENSION_BACKEND,
)
PHASE13_DEFAULT_BACKEND = "system-events"
PHASE13_AUTOMATION_MODES = (
    "manual",
    "phase13_full_automation_test",
)
PHASE13_DEFAULT_AUTOMATION_MODE = "manual"
PHASE13_SUPPORTED_TARGETS = (
    "chrome",
    "chatgpt-app",
)
PHASE13_DEFAULT_FALLBACK_ORDER = PHASE13_SUPPORTED_TARGETS


@dataclass(frozen=True)
class Phase13BackendPlan:
    automation_mode: str
    backend_id: str
    target_order: tuple[str, ...]


def normalize_phase13_backend(value: Any) -> str:
    cleaned = str(value or "").strip().lower().replace("_", "-")
    return cleaned if cleaned in RECOGNIZED_BACKEND_IDS else PHASE13_DEFAULT_BACKEND


def normalize_phase13_automation_mode(value: Any) -> str:
    cleaned = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return cleaned if cleaned in PHASE13_AUTOMATION_MODES else PHASE13_DEFAULT_AUTOMATION_MODE


def normalize_phase13_target_fallback_order(value: Any) -> list[str]:
    if isinstance(value, str):
        raw_items = [item.strip().lower() for item in value.split(",")]
    elif isinstance(value, (list, tuple)):
        raw_items = [str(item or "").strip().lower() for item in value]
    else:
        raw_items = []

    normalized: list[str] = []
    for item in raw_items:
        if item in PHASE13_SUPPORTED_TARGETS and item not in normalized:
            normalized.append(item)
    if normalized:
        return normalized
    return list(PHASE13_DEFAULT_FALLBACK_ORDER)


def resolve_phase13_target_order(selection: str | None) -> tuple[str, ...]:
    cleaned = str(selection or "").strip().lower()
    if cleaned == "both":
        return PHASE13_DEFAULT_FALLBACK_ORDER
    if cleaned in PHASE13_SUPPORTED_TARGETS:
        return (cleaned,)
    return PHASE13_DEFAULT_FALLBACK_ORDER


def build_phase13_backend_plan(
    target_selection: str | None,
    backend_id: str | None,
    *,
    automation_mode: str = PHASE13_DEFAULT_AUTOMATION_MODE,
) -> Phase13BackendPlan:
    return Phase13BackendPlan(
        automation_mode=normalize_phase13_automation_mode(automation_mode),
        backend_id=normalize_phase13_backend(backend_id),
        target_order=resolve_phase13_target_order(target_selection),
    )


__all__ = [
    "PHASE13_AUTOMATION_MODES",
    "PHASE13_BACKEND_IDS",
    "PHASE13_DEFAULT_AUTOMATION_MODE",
    "PHASE13_DEFAULT_BACKEND",
    "PHASE13_DEFAULT_FALLBACK_ORDER",
    "PHASE13_SUPPORTED_TARGETS",
    "PHASE14_CODEX_CHROME_EXTENSION_BACKEND",
    "RECOGNIZED_BACKEND_IDS",
    "Phase13BackendPlan",
    "build_phase13_backend_plan",
    "normalize_phase13_automation_mode",
    "normalize_phase13_backend",
    "normalize_phase13_target_fallback_order",
    "resolve_phase13_target_order",
]
