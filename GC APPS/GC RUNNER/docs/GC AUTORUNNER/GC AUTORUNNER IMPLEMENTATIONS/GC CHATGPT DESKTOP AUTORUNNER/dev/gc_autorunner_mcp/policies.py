"""Safety policy for the Phase 15 Autorunner MCP control-plane scaffold."""

from __future__ import annotations

from pathlib import Path


PACKAGE_DIR = Path(__file__).resolve().parent
AUTORUNNER_ROOT = PACKAGE_DIR.parents[1]
REPOSITORY_ROOT = PACKAGE_DIR.parents[4]
GC_TEXT_FILES_ROOT = REPOSITORY_ROOT / "GC TEXT FILES"

SERVER_NAME = "grand-chronology-autorunner-mcp"
SERVER_VERSION = "0.1.0-phase15"

PROHIBITED_TOOL_NAME_PARTS = (
    "submit",
    "send",
    "enter",
    "return",
    "advance",
    "complete",
    "prompt35",
    "prompt_35",
    "cookie",
    "storage",
    "credential",
    "password",
    "token",
    "history",
    "screenshot",
    "dom_snapshot",
    "raw_dom",
    "raw_page",
    "accessibility_text",
)

PHASE15_BOUNDARY = (
    "Phase 15 is a read-only and non-submitting Autorunner MCP control-plane "
    "feasibility scaffold. It does not submit prompts, press Enter or Return, "
    "click Send, mark completion, advance state, automate Prompt #35, inspect "
    "private browser material, store raw browser contents, or modify archived "
    "transcripts under GC TEXT FILES."
)


class Phase15PolicyError(ValueError):
    """Raised when a requested MCP operation violates the Phase 15 boundary."""


def assert_safe_tool_name(tool_name: str) -> None:
    cleaned = str(tool_name or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not cleaned:
        raise Phase15PolicyError("Tool name is required.")
    for part in PROHIBITED_TOOL_NAME_PARTS:
        if part in cleaned:
            raise Phase15PolicyError(f"Refusing prohibited Phase 15 tool name: {tool_name}.")


def relative_to_repository(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(REPOSITORY_ROOT))
    except ValueError:
        return str(resolved)
