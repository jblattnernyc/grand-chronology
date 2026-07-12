#!/usr/bin/env python3
"""Readable JSON state for the Grand Chronology desktop Autorunner.

The state model is intentionally local and credential-free. It never stores
passwords, cookies, browser sessions, browser profiles, API keys, OAuth
material, tokens, or ChatGPT authentication material.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Mapping

from gc_phase13_backend import (
    PHASE13_DEFAULT_AUTOMATION_MODE,
    PHASE13_DEFAULT_BACKEND,
    normalize_phase13_automation_mode,
    normalize_phase13_backend,
    normalize_phase13_target_fallback_order,
)

STATE_PATH = Path.home() / ".grand_chronology_desktop_autorunner_state.json"
SCHEMA_VERSION = 4
PROMPT_COUNT = 34
MANUAL_PROMPT_INDEX = 35
MAX_CURRENT_PROMPT_INDEX = MANUAL_PROMPT_INDEX

TARGET_SELECTIONS = ("chrome", "chatgpt-app", "both")
DEFAULT_TARGET_SELECTION = "both"
PHASES = ("uninitialized", "phase-1", "phase-2", "phase-3")
RUN_STATUSES = ("uninitialized", "active", "paused", "stopped", "prompt_35_handoff")

PROMPT_STATUSES = (
    "pending",
    "copied",
    "submitted",
    "response_waiting",
    "response_detected",
    "completed",
    "manual_intervention_required",
    "failed",
)

FORBIDDEN_STATE_KEY_PARTS = (
    "password",
    "credential",
    "cookie",
    "session_cookie",
    "browser_session",
    "chrome_profile",
    "browser_profile",
    "api_key",
    "access_token",
    "refresh_token",
    "oauth",
    "auth_material",
    "chatgpt_auth",
)


@dataclass
class PromptState:
    index: int
    status: str = "pending"
    submitted_at_utc: str | None = None
    completed_at_utc: str | None = None
    note: str = ""


@dataclass
class PromptAttemptRecord:
    prompt_index: int
    target_id: str
    backend_id: str
    stage: str
    outcome: str
    timestamp_utc: str | None = None
    note: str = ""


@dataclass
class DesktopAutorunnerState:
    schema_version: int = SCHEMA_VERSION
    phase: str = "uninitialized"
    run_id: str = ""
    created_at_utc: str | None = None
    updated_at_utc: str | None = None
    stopped_at_utc: str | None = None
    run_status: str = "uninitialized"
    topic: str = ""
    selected_target: str = DEFAULT_TARGET_SELECTION
    automation_mode: str = PHASE13_DEFAULT_AUTOMATION_MODE
    selected_backend: str = PHASE13_DEFAULT_BACKEND
    target_fallback_order: list[str] = field(default_factory=list)
    current_prompt_index: int = 1
    prompt_count: int = PROMPT_COUNT
    prompt_hash: str = ""
    per_prompt: list[PromptState] = field(default_factory=list)
    attempt_history: list[PromptAttemptRecord] = field(default_factory=list)
    last_completion_confidence: float = 0.0
    last_completion_reason: str = ""
    last_verified_input_surface: str = ""
    last_planned_action: str = ""
    paused: bool = False
    pause_reason: str = ""
    failure_reason: str = ""

    def __post_init__(self) -> None:
        self.phase = normalize_phase(self.phase)
        self.run_id = str(self.run_id or "").strip()
        self.created_at_utc = normalize_optional_string(self.created_at_utc)
        self.updated_at_utc = normalize_optional_string(self.updated_at_utc)
        self.stopped_at_utc = normalize_optional_string(self.stopped_at_utc)
        self.run_status = normalize_run_status(self.run_status)
        self.per_prompt = normalize_prompt_states(self.per_prompt)
        self.current_prompt_index = clamp_prompt_index(self.current_prompt_index)
        self.selected_target = normalize_target_selection(self.selected_target)
        self.automation_mode = normalize_phase13_automation_mode(self.automation_mode)
        self.selected_backend = normalize_phase13_backend(self.selected_backend)
        self.target_fallback_order = normalize_phase13_target_fallback_order(self.target_fallback_order)
        self.attempt_history = normalize_attempt_history(self.attempt_history)
        self.last_completion_confidence = clamp_confidence(self.last_completion_confidence)
        self.last_completion_reason = str(self.last_completion_reason or "").strip()
        self.last_verified_input_surface = str(self.last_verified_input_surface or "").strip()
        self.prompt_count = PROMPT_COUNT

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["per_prompt"] = [asdict(item) for item in self.per_prompt]
        data["attempt_history"] = [asdict(item) for item in self.attempt_history]
        return data


@dataclass(frozen=True)
class StateLoadResult:
    state: DesktopAutorunnerState
    path: Path
    loaded: bool
    recovered: bool
    message: str


def default_prompt_states() -> list[PromptState]:
    return [PromptState(index=i) for i in range(1, PROMPT_COUNT + 1)]


def default_state() -> DesktopAutorunnerState:
    return DesktopAutorunnerState(per_prompt=default_prompt_states())


def clamp_confidence(value: Any) -> float:
    try:
        confidence = float(value)
    except (TypeError, ValueError):
        confidence = 0.0
    return max(0.0, min(1.0, confidence))


def clamp_prompt_index(value: Any) -> int:
    try:
        index = int(value)
    except (TypeError, ValueError):
        index = 1
    return max(1, min(MAX_CURRENT_PROMPT_INDEX, index))


def clamp_prompt_state_index(value: Any) -> int:
    try:
        index = int(value)
    except (TypeError, ValueError):
        index = 1
    return max(1, min(PROMPT_COUNT, index))


def normalize_target_selection(value: Any) -> str:
    cleaned = str(value or "").strip().lower()
    return cleaned if cleaned in TARGET_SELECTIONS else DEFAULT_TARGET_SELECTION


def normalize_status(value: Any) -> str:
    cleaned = str(value or "").strip().lower()
    return cleaned if cleaned in PROMPT_STATUSES else "pending"


def normalize_phase(value: Any) -> str:
    cleaned = str(value or "").strip().lower()
    return cleaned if cleaned in PHASES else "uninitialized"


def normalize_run_status(value: Any) -> str:
    cleaned = str(value or "").strip().lower()
    return cleaned if cleaned in RUN_STATUSES else "uninitialized"


def normalize_prompt_states(raw: Any) -> list[PromptState]:
    if not isinstance(raw, list):
        return default_prompt_states()

    by_index: dict[int, PromptState] = {}
    for offset, item in enumerate(raw, start=1):
        if isinstance(item, PromptState):
            index = clamp_prompt_state_index(item.index)
            by_index[index] = PromptState(
                index=index,
                status=normalize_status(item.status),
                submitted_at_utc=normalize_optional_string(item.submitted_at_utc),
                completed_at_utc=normalize_optional_string(item.completed_at_utc),
                note=str(item.note or ""),
            )
        elif isinstance(item, Mapping):
            index = clamp_prompt_state_index(item.get("index", offset))
            by_index[index] = PromptState(
                index=index,
                status=normalize_status(item.get("status", "pending")),
                submitted_at_utc=normalize_optional_string(item.get("submitted_at_utc")),
                completed_at_utc=normalize_optional_string(item.get("completed_at_utc")),
                note=str(item.get("note", "")),
            )
        else:
            by_index[offset] = PromptState(index=offset, status=normalize_status(item))

    return [by_index.get(i, PromptState(index=i)) for i in range(1, PROMPT_COUNT + 1)]


def normalize_attempt_history(raw: Any) -> list[PromptAttemptRecord]:
    if not isinstance(raw, list):
        return []

    history: list[PromptAttemptRecord] = []
    for item in raw:
        if isinstance(item, PromptAttemptRecord):
            history.append(
                PromptAttemptRecord(
                    prompt_index=clamp_prompt_index(item.prompt_index),
                    target_id=normalize_target_selection(item.target_id),
                    backend_id=normalize_phase13_backend(item.backend_id),
                    stage=str(item.stage or "").strip(),
                    outcome=str(item.outcome or "").strip(),
                    timestamp_utc=normalize_optional_string(item.timestamp_utc),
                    note=str(item.note or "").strip(),
                )
            )
            continue
        if isinstance(item, Mapping):
            history.append(
                PromptAttemptRecord(
                    prompt_index=clamp_prompt_index(item.get("prompt_index", 1)),
                    target_id=normalize_target_selection(item.get("target_id", DEFAULT_TARGET_SELECTION)),
                    backend_id=normalize_phase13_backend(item.get("backend_id", PHASE13_DEFAULT_BACKEND)),
                    stage=str(item.get("stage", "")).strip(),
                    outcome=str(item.get("outcome", "")).strip(),
                    timestamp_utc=normalize_optional_string(item.get("timestamp_utc")),
                    note=str(item.get("note", "")).strip(),
                )
            )
    return history


def normalize_optional_string(value: Any) -> str | None:
    if value is None:
        return None
    cleaned = str(value).strip()
    return cleaned or None


def has_forbidden_state_keys(data: Any) -> bool:
    """Return True if a mapping contains credential-like key names."""

    if isinstance(data, Mapping):
        for key, value in data.items():
            normalized = str(key).strip().lower().replace("-", "_")
            if any(part in normalized for part in FORBIDDEN_STATE_KEY_PARTS):
                return True
            if has_forbidden_state_keys(value):
                return True
    elif isinstance(data, list):
        return any(has_forbidden_state_keys(item) for item in data)
    return False


def normalize_state_data(data: Any) -> DesktopAutorunnerState:
    if not isinstance(data, Mapping):
        return default_state()

    return DesktopAutorunnerState(
        schema_version=SCHEMA_VERSION,
        phase=normalize_phase(data.get("phase", "uninitialized")),
        run_id=str(data.get("run_id", "")).strip(),
        created_at_utc=normalize_optional_string(data.get("created_at_utc")),
        updated_at_utc=normalize_optional_string(data.get("updated_at_utc")),
        stopped_at_utc=normalize_optional_string(data.get("stopped_at_utc")),
        run_status=normalize_run_status(data.get("run_status", "uninitialized")),
        topic=str(data.get("topic", "")).strip(),
        selected_target=normalize_target_selection(data.get("selected_target", DEFAULT_TARGET_SELECTION)),
        automation_mode=normalize_phase13_automation_mode(
            data.get("automation_mode", PHASE13_DEFAULT_AUTOMATION_MODE)
        ),
        selected_backend=normalize_phase13_backend(data.get("selected_backend", PHASE13_DEFAULT_BACKEND)),
        target_fallback_order=normalize_phase13_target_fallback_order(data.get("target_fallback_order")),
        current_prompt_index=clamp_prompt_index(data.get("current_prompt_index", 1)),
        prompt_count=PROMPT_COUNT,
        prompt_hash=str(data.get("prompt_hash", "")).strip(),
        per_prompt=normalize_prompt_states(data.get("per_prompt")),
        attempt_history=normalize_attempt_history(data.get("attempt_history")),
        last_completion_confidence=clamp_confidence(data.get("last_completion_confidence", 0.0)),
        last_completion_reason=str(data.get("last_completion_reason", "")).strip(),
        last_verified_input_surface=str(data.get("last_verified_input_surface", "")).strip(),
        last_planned_action=str(data.get("last_planned_action", "")).strip(),
        paused=bool(data.get("paused", False)),
        pause_reason=str(data.get("pause_reason", "")).strip(),
        failure_reason=str(data.get("failure_reason", "")).strip(),
    )


def load_state(path: Path = STATE_PATH) -> StateLoadResult:
    expanded = path.expanduser()
    if not expanded.exists():
        return StateLoadResult(
            state=default_state(),
            path=expanded,
            loaded=False,
            recovered=False,
            message="State file not found; using safe defaults.",
        )

    try:
        raw = json.loads(expanded.read_text(encoding="utf-8"))
    except Exception as exc:
        return StateLoadResult(
            state=default_state(),
            path=expanded,
            loaded=False,
            recovered=True,
            message=f"State file could not be parsed; using safe defaults ({exc.__class__.__name__}).",
        )

    if has_forbidden_state_keys(raw):
        return StateLoadResult(
            state=default_state(),
            path=expanded,
            loaded=False,
            recovered=True,
            message="State file contained forbidden credential-like keys; using safe defaults.",
        )

    return StateLoadResult(
        state=normalize_state_data(raw),
        path=expanded,
        loaded=True,
        recovered=False,
        message="State file loaded and normalized.",
    )


def save_state(state: DesktopAutorunnerState, path: Path = STATE_PATH) -> None:
    expanded = path.expanduser()
    data = state.to_dict()
    if has_forbidden_state_keys(data):
        raise ValueError("Refusing to save state containing forbidden credential-like keys.")
    expanded.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


__all__ = [
    "STATE_PATH",
    "SCHEMA_VERSION",
    "PROMPT_COUNT",
    "MANUAL_PROMPT_INDEX",
    "MAX_CURRENT_PROMPT_INDEX",
    "TARGET_SELECTIONS",
    "DEFAULT_TARGET_SELECTION",
    "PHASES",
    "RUN_STATUSES",
    "PROMPT_STATUSES",
    "PromptState",
    "PromptAttemptRecord",
    "DesktopAutorunnerState",
    "StateLoadResult",
    "clamp_confidence",
    "default_prompt_states",
    "default_state",
    "clamp_prompt_index",
    "clamp_prompt_state_index",
    "normalize_target_selection",
    "normalize_status",
    "normalize_phase",
    "normalize_run_status",
    "normalize_prompt_states",
    "normalize_attempt_history",
    "has_forbidden_state_keys",
    "normalize_state_data",
    "load_state",
    "save_state",
]
