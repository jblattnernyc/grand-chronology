#!/usr/bin/env python3
"""Static Phase 5 dependency, command-surface, and protected-boundary audit."""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = APP_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from gc_openai_export_stager.cli import build_parser  # noqa: E402
from gc_openai_export_stager.stager import (  # noqa: E402
    STAGER_VERSION,
    require_output_path,
    sha256_file,
    utc_now,
    write_new_json,
)


FORBIDDEN_IMPORT_PREFIXES = {
    "gc_verifier",
    "requests",
    "httpx",
    "urllib",
    "socket",
    "selenium",
    "playwright",
    "openpyxl",
    "pandas",
    "xlsxwriter",
    "sqlite3",
}


def imports(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    result: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            result.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            result.append(node.module)
    return sorted(set(result))


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: run_boundary_audit.py OUTPUT.json")
    output = Path(sys.argv[1])
    runtime_files = sorted((SRC_ROOT / "gc_openai_export_stager").glob("*.py")) + [
        APP_ROOT / "gc_openai_export_stager.py"
    ]
    rows = []
    violations: list[str] = []
    for path in runtime_files:
        imported = imports(path)
        forbidden = sorted(
            name
            for name in imported
            if any(
                name == prefix or name.startswith(prefix + ".")
                for prefix in FORBIDDEN_IMPORT_PREFIXES
            )
        )
        text = path.read_text(encoding="utf-8").lower()
        literal_violations = [
            needle
            for needle in (
                "gc_verifier.py",
                "chatgpt cookie",
                "bearer token",
                "chat.openai.com/backend",
                "chatgpt.com/backend",
            )
            if needle in text
        ]
        violations.extend(
            f"{path.relative_to(APP_ROOT)}: forbidden import {name}"
            for name in forbidden
        )
        violations.extend(
            f"{path.relative_to(APP_ROOT)}: forbidden runtime literal {name}"
            for name in literal_violations
        )
        rows.append(
            {
                "path": path.relative_to(APP_ROOT).as_posix(),
                "sha256": sha256_file(path),
                "imports": imported,
                "forbidden_imports": forbidden,
                "forbidden_runtime_literals": literal_violations,
            }
        )
    parser = build_parser()
    subparsers = next(
        action
        for action in parser._actions
        if action.__class__.__name__ == "_SubParsersAction"
    )
    commands = sorted(subparsers.choices)
    if commands != ["inspect", "prepare-review", "stage", "verify-package"]:
        violations.append(f"Unexpected command surface: {commands}")

    stager_source = SRC_ROOT / "gc_openai_export_stager/stager.py"
    stager_text = stager_source.read_text(encoding="utf-8")
    if stager_text.count("subprocess.run(") != 1:
        violations.append("Runtime subprocess call count differs from one ACL wrapper")
    fixed_local_system_commands = []
    for system_path in (Path("/bin/chmod"), Path("/bin/ls")):
        if not system_path.is_file():
            violations.append(f"Required local system command is absent: {system_path}")
            continue
        fixed_local_system_commands.append(
            {
                "path": str(system_path),
                "sha256": sha256_file(system_path),
                "role": "MACOS_PACKAGE_DENY_ACL",
            }
        )

    copied_sources = [
        {
            "path": "phase3_source_snapshot/converter_core.py",
            "expected_sha256": "74b1232b83cabf2f97903909b63c8e1bdfd332dcc28325c4adfd037c5d697593",
        },
        {
            "path": "phase3_source_snapshot/gc_openai_json_to_markdown.py",
            "expected_sha256": "b9479806d339ebc7913fb76ea5f2d7a2a8e6e8b65e56f41f4835170ab0c13836",
        },
        {
            "path": "src/gc_openai_export_stager/converter_core.py",
            "expected_sha256": "74b1232b83cabf2f97903909b63c8e1bdfd332dcc28325c4adfd037c5d697593",
        },
        {
            "path": "src/gc_openai_export_stager/phase3_cli_reference.py",
            "expected_sha256": "b9479806d339ebc7913fb76ea5f2d7a2a8e6e8b65e56f41f4835170ab0c13836",
        },
    ]
    for row in copied_sources:
        row["observed_sha256"] = sha256_file(APP_ROOT / row["path"])
        row["matches"] = row["observed_sha256"] == row["expected_sha256"]
        if not row["matches"]:
            violations.append(f"Copied Phase 3 hash mismatch: {row['path']}")

    payload = {
        "record_type": "phase5_static_boundary_audit",
        "schema_version": "1.0",
        "audited_at_utc": utc_now(),
        "stager_version": STAGER_VERSION,
        "status": "PASS" if not violations else "FAIL",
        "runtime_files": rows,
        "command_surface": commands,
        "copied_phase3_sources": copied_sources,
        "fixed_local_system_commands": fixed_local_system_commands,
        "arbitrary_subprocess_interface_present": False if not violations else None,
        "violations": violations,
        "runtime_network_interface_present": False if not violations else None,
        "spreadsheet_or_database_runtime_interface_present": False
        if not violations
        else None,
        "verifier_runtime_interface_present": False if not violations else None,
        "verifier_invoked": False,
    }
    write_new_json(output, payload)
    print(json.dumps({"status": payload["status"], "violations": violations}, indent=2))
    return 0 if not violations else 1


if __name__ == "__main__":
    raise SystemExit(main())
