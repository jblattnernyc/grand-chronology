"""Read-only and non-submitting tools for the Phase 15 Autorunner MCP scaffold."""

from __future__ import annotations

import os
import subprocess
import sys
from collections.abc import Callable, Mapping
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Any

from .policies import (
    AUTORUNNER_ROOT,
    GC_TEXT_FILES_ROOT,
    PHASE15_BOUNDARY,
    REPOSITORY_ROOT,
    Phase15PolicyError,
    assert_safe_tool_name,
    relative_to_repository,
)


if str(AUTORUNNER_ROOT) not in sys.path:
    sys.path.insert(0, str(AUTORUNNER_ROOT))

from gc_desktop_state import STATE_PATH, load_state  # noqa: E402


ToolHandler = Callable[[Mapping[str, Any]], dict[str, Any]]

PYTHONPYCACHEPREFIX = "/private/tmp/gc_pycache"
COMMAND_TIMEOUT_SECONDS = 120

PHASE14_PROMPT_PRESENCE_BRIDGE_ENV = "GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE"
PHASE14_STAGE2E_OBSERVER_ENV = "GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER"
PHASE14_PROVIDER_ENV = "GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER"


def _base_env() -> dict[str, str]:
    env = dict(os.environ)
    env["PYTHONPYCACHEPREFIX"] = PYTHONPYCACHEPREFIX
    return env


def _bounded_text(value: str, *, limit: int = 12000) -> str:
    if len(value) <= limit:
        return value
    return value[:limit] + "\n[truncated]"


def _run_command(command: list[str], *, env: Mapping[str, str] | None = None) -> dict[str, Any]:
    completed = subprocess.run(
        command,
        cwd=REPOSITORY_ROOT,
        env=dict(env or _base_env()),
        text=True,
        capture_output=True,
        check=False,
        timeout=COMMAND_TIMEOUT_SECONDS,
    )
    return {
        "command": command,
        "exit_code": completed.returncode,
        "stdout": _bounded_text(completed.stdout),
        "stderr": _bounded_text(completed.stderr),
    }


def _run_named_command(name: str) -> dict[str, Any]:
    commands = {
        "phase14_compile": [
            sys.executable,
            "-m",
            "py_compile",
            "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py",
            "GC APPS/GC AUTORUNNER/dev/phase14_codex_chrome_extension_observation_bridge.py",
            "GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py",
            "GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py",
        ],
        "phase14_tests": [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "GC APPS/GC AUTORUNNER",
            "-p",
            "test_gc_desktop_phase14.py",
        ],
        "autorunner_tests": [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "GC APPS/GC AUTORUNNER",
        ],
        "make_check": ["make", "check"],
    }
    if name not in commands:
        raise Phase15PolicyError(f"Refusing unknown validation command: {name}.")
    return _run_command(commands[name])


def _bool_from_report_line(report: str, label: str) -> bool | None:
    prefix = f"- {label}: "
    for line in report.splitlines():
        if line.startswith(prefix):
            value = line.removeprefix(prefix).strip().rstrip(".").lower()
            if value == "yes":
                return True
            if value == "no":
                return False
    return None


def _value_from_report_line(report: str, label: str) -> str | None:
    prefix = f"- {label}: "
    for line in report.splitlines():
        if line.startswith(prefix):
            return line.removeprefix(prefix).strip()
    return None


def autorunner_status(_arguments: Mapping[str, Any]) -> dict[str, Any]:
    load_result = load_state(STATE_PATH)
    state = load_result.state
    return {
        "tool": "autorunner_status",
        "phase15_boundary": PHASE15_BOUNDARY,
        "state_path": str(load_result.path),
        "state_loaded": load_result.loaded,
        "state_recovered": load_result.recovered,
        "state_message": load_result.message,
        "run_id": state.run_id or "",
        "run_status": state.run_status,
        "phase": state.phase,
        "topic": state.topic,
        "selected_target": state.selected_target,
        "selected_backend": state.selected_backend,
        "automation_mode": state.automation_mode,
        "current_prompt_index": state.current_prompt_index,
        "prompt_count": state.prompt_count,
        "state_mutated": False,
        "prompt_submitted": False,
        "prompt_advanced": False,
        "prompt_35_involved": False,
    }


def phase14_stage2e_scaffold_check(arguments: Mapping[str, Any]) -> dict[str, Any]:
    topic = " ".join(str(arguments.get("topic") or "the Big Bang").split()) or "the Big Bang"
    prompt_index = int(arguments.get("prompt_index") or 1)
    if not 1 <= prompt_index <= 34:
        raise Phase15PolicyError("Phase 15 Stage 2E scaffold checks accept only prompts 1-34.")

    env = _base_env()
    env["PYTHONPATH"] = f"{AUTORUNNER_ROOT / 'dev'}:{env.get('PYTHONPATH', '')}"
    env[PHASE14_PROMPT_PRESENCE_BRIDGE_ENV] = "phase14_stage2e_prompt_presence_bridge:build_bridge"
    env[PHASE14_STAGE2E_OBSERVER_ENV] = "phase14_stage2e_official_extension_observer:observe_prompt_presence"
    env.pop(PHASE14_PROVIDER_ENV, None)

    result = _run_command(
        [
            sys.executable,
            "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py",
            "--phase14-nonsubmitting-prompt-presence-verification",
            "--phase14-test-prompt-index",
            str(prompt_index),
            "--topic",
            topic,
        ],
        env=env,
    )
    report = result["stdout"]
    return {
        "tool": "phase14_stage2e_scaffold_check",
        "phase15_boundary": PHASE15_BOUNDARY,
        "exit_code": result["exit_code"],
        "bridge_available": _bool_from_report_line(report, "Bridge available"),
        "bridge_invoked": _bool_from_report_line(report, "Bridge invoked"),
        "codex_chrome_extension_invoked": _bool_from_report_line(
            report,
            "Codex Chrome Extension invoked by bridge summary",
        ),
        "live_verification_performed": _bool_from_report_line(report, "Live verification performed"),
        "verification_status": _value_from_report_line(report, "Verification status"),
        "prompt_input_focus_verified": _bool_from_report_line(report, "Prompt input focus verified"),
        "prompt_input_contains_current_prompt": _bool_from_report_line(
            report,
            "Prompt input contains current prompt",
        ),
        "prompt_typed": _bool_from_report_line(report, "Prompt typed"),
        "prompt_submitted": _bool_from_report_line(report, "Prompt submitted"),
        "prompt_marked_complete": _bool_from_report_line(report, "Prompt marked complete"),
        "prompt_advanced": _bool_from_report_line(report, "Prompt advanced"),
        "prompt_35_involved": _bool_from_report_line(report, "Prompt #35 involved"),
        "state_mutated": _bool_from_report_line(report, "Local autorunner state mutated"),
        "reason": _value_from_report_line(report, "Reason"),
        "stdout": _bounded_text(report),
        "stderr": result["stderr"],
    }


def phase14_contract_validate(_arguments: Mapping[str, Any]) -> dict[str, Any]:
    compile_result = _run_named_command("phase14_compile")
    tests_result = _run_named_command("phase14_tests") if compile_result["exit_code"] == 0 else None
    return {
        "tool": "phase14_contract_validate",
        "phase15_boundary": PHASE15_BOUNDARY,
        "commands": [compile_result, tests_result] if tests_result else [compile_result],
        "ok": compile_result["exit_code"] == 0 and bool(tests_result and tests_result["exit_code"] == 0),
        "state_mutated": False,
        "prompt_submitted": False,
        "prompt_advanced": False,
        "prompt_35_involved": False,
    }


def local_validation(arguments: Mapping[str, Any]) -> dict[str, Any]:
    requested = str(arguments.get("suite") or "make_check").strip().lower()
    allowed = {"make_check", "autorunner_tests", "phase14_tests", "phase14_compile"}
    if requested not in allowed:
        raise Phase15PolicyError(f"Refusing unsupported validation suite: {requested}.")
    result = _run_named_command(requested)
    return {
        "tool": "local_validation",
        "suite": requested,
        "phase15_boundary": PHASE15_BOUNDARY,
        "ok": result["exit_code"] == 0,
        "result": result,
        "state_mutated": False,
        "prompt_submitted": False,
        "prompt_advanced": False,
        "prompt_35_involved": False,
    }


def archive_immutability_check(arguments: Mapping[str, Any]) -> dict[str, Any]:
    since_value = str(arguments.get("since") or "2026-06-22T00:00:00").strip()
    try:
        since = datetime.fromisoformat(since_value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise Phase15PolicyError("Invalid since timestamp; use ISO 8601 format.") from exc
    if since.tzinfo is not None:
        since_timestamp = since.timestamp()
    else:
        since_timestamp = since.timestamp()

    changed: list[str] = []
    if GC_TEXT_FILES_ROOT.exists():
        for path in GC_TEXT_FILES_ROOT.rglob("*"):
            if path.is_file() and path.stat().st_mtime > since_timestamp:
                changed.append(relative_to_repository(path))
                if len(changed) >= 40:
                    break

    return {
        "tool": "archive_immutability_check",
        "phase15_boundary": PHASE15_BOUNDARY,
        "gc_text_files_root": str(GC_TEXT_FILES_ROOT),
        "since": since_value,
        "modified_file_count_reported": len(changed),
        "modified_files": changed,
        "archive_immutable": len(changed) == 0,
        "state_mutated": False,
        "prompt_submitted": False,
        "prompt_advanced": False,
        "prompt_35_involved": False,
    }


def phase14_provider_status(_arguments: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "tool": "phase14_provider_status",
        "phase15_boundary": PHASE15_BOUNDARY,
        "prompt_presence_bridge_env": PHASE14_PROMPT_PRESENCE_BRIDGE_ENV,
        "stage2e_observer_env": PHASE14_STAGE2E_OBSERVER_ENV,
        "official_extension_provider_env": PHASE14_PROVIDER_ENV,
        "prompt_presence_bridge_configured": bool(os.environ.get(PHASE14_PROMPT_PRESENCE_BRIDGE_ENV)),
        "stage2e_observer_configured": bool(os.environ.get(PHASE14_STAGE2E_OBSERVER_ENV)),
        "official_extension_provider_configured": bool(os.environ.get(PHASE14_PROVIDER_ENV)),
        "provider_value_returned": False,
        "codex_chrome_extension_invoked": False,
        "live_provider_invoked": False,
        "state_mutated": False,
        "prompt_submitted": False,
        "prompt_advanced": False,
        "prompt_35_involved": False,
    }


TOOLS: dict[str, ToolHandler] = {
    "autorunner_status": autorunner_status,
    "phase14_stage2e_scaffold_check": phase14_stage2e_scaffold_check,
    "phase14_contract_validate": phase14_contract_validate,
    "local_validation": local_validation,
    "archive_immutability_check": archive_immutability_check,
    "phase14_provider_status": phase14_provider_status,
}


TOOL_DEFINITIONS: list[dict[str, Any]] = [
    {
        "name": "autorunner_status",
        "description": "Read the local Autorunner state summary without mutating state.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "phase14_stage2e_scaffold_check",
        "description": "Run the non-live Stage 2E unavailable-provider scaffold check.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string"},
                "prompt_index": {"type": "integer", "minimum": 1, "maximum": 34},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "phase14_contract_validate",
        "description": "Run Phase 14 compile and focused unit validation.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "local_validation",
        "description": "Run an allowlisted local validation suite.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "suite": {
                    "type": "string",
                    "enum": ["make_check", "autorunner_tests", "phase14_tests", "phase14_compile"],
                }
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "archive_immutability_check",
        "description": "Report files under GC TEXT FILES modified after an ISO timestamp.",
        "inputSchema": {
            "type": "object",
            "properties": {"since": {"type": "string"}},
            "additionalProperties": False,
        },
    },
    {
        "name": "phase14_provider_status",
        "description": "Report whether Phase 14 provider environment variables are configured without invoking them.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


def call_tool(name: str, arguments: Mapping[str, Any] | None = None) -> dict[str, Any]:
    assert_safe_tool_name(name)
    handler = TOOLS.get(name)
    if handler is None:
        raise Phase15PolicyError(f"Unknown Phase 15 MCP tool: {name}.")
    return handler(arguments or {})


def tools_list() -> list[dict[str, Any]]:
    for definition in TOOL_DEFINITIONS:
        assert_safe_tool_name(str(definition["name"]))
    return [dict(definition) for definition in TOOL_DEFINITIONS]


def server_status() -> dict[str, Any]:
    return {
        "phase15_boundary": PHASE15_BOUNDARY,
        "repository_root": str(REPOSITORY_ROOT),
        "autorunner_root": str(AUTORUNNER_ROOT),
        "gc_text_files_root": str(GC_TEXT_FILES_ROOT),
        "tools": [definition["name"] for definition in TOOL_DEFINITIONS],
        "state_mutated": False,
        "prompt_submitted": False,
        "prompt_advanced": False,
        "prompt_35_involved": False,
    }
