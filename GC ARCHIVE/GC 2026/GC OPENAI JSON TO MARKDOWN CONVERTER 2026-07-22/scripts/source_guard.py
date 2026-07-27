#!/usr/bin/env python3
"""Create and verify SHA-256 inventories of protected source material."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path
from typing import Iterable

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    WORKSPACE_ROOT,
    sha256_file,
    utc_now,
    write_json,
    write_text,
)


GC_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
PROTECTED_ROOTS = [
    DEFAULT_EXPORT_DIR,
    GC_ROOT / "GC TEXT FILES",
    GC_ROOT / "GC APPS",
    GC_ROOT / "GC ARCHIVE/GC 2026/SUPERPOWER CHATGPT TEMPORARY STAGING",
    GC_ROOT
    / "GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT EXPORT FIDELITY AUDIT 2026-07-22",
    GC_ROOT / "skills/grand-chronology",
]
PROTECTED_FILES = [
    DEFAULT_EXPORT_ZIP,
    GC_ROOT / "AGENTS.md",
    GC_ROOT / "GC_GUIDELINES.md",
    GC_ROOT / "USER_GUIDE.md",
]
SKIP_DIRECTORY_NAMES = {
    ".git",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "node_modules",
    "outputs",
}


def iter_tree_files(root: Path) -> Iterable[Path]:
    """Walk without following links and prune generated dependency trees."""
    for directory, names, filenames in os.walk(root, followlinks=False):
        names[:] = [name for name in names if name not in SKIP_DIRECTORY_NAMES]
        base = Path(directory)
        for filename in sorted(filenames):
            path = base / filename
            if path.is_file() and not path.is_symlink():
                yield path


def iter_files() -> Iterable[Path]:
    seen: set[Path] = set()
    for path in PROTECTED_FILES:
        if path.is_file():
            resolved = path.resolve()
            if resolved not in seen:
                seen.add(resolved)
                yield path
    for root in PROTECTED_ROOTS:
        if not root.exists():
            continue
        for path in iter_tree_files(root):
            if WORKSPACE_ROOT.resolve() in path.resolve().parents:
                continue
            resolved = path.resolve()
            if resolved not in seen:
                seen.add(resolved)
                yield path


def snapshot() -> dict:
    files = {}
    for path in iter_files():
        stat = path.stat()
        files[str(path.resolve())] = {
            "size_bytes": stat.st_size,
            "sha256": sha256_file(path),
        }
    git_status = subprocess.run(
        ["git", "status", "--short", "--branch", "--untracked-files=all"],
        cwd=GC_ROOT,
        check=True,
        text=True,
        capture_output=True,
    ).stdout
    return {
        "created_at_utc": utc_now(),
        "protected_file_count": len(files),
        "files": files,
        "git_status": git_status,
    }


def compare(baseline: dict, current: dict) -> dict:
    before = baseline["files"]
    after = current["files"]
    changed = sorted(
        path
        for path in before.keys() & after.keys()
        if before[path]["sha256"] != after[path]["sha256"]
        or before[path]["size_bytes"] != after[path]["size_bytes"]
    )
    missing = sorted(before.keys() - after.keys())
    added = sorted(after.keys() - before.keys())
    return {
        "checked_at_utc": utc_now(),
        "baseline_file_count": len(before),
        "current_file_count": len(after),
        "changed_files": changed,
        "missing_files": missing,
        "new_protected_files": added,
        "git_status_unchanged": baseline.get("git_status") == current.get("git_status"),
        "preservation_check_pass": not changed
        and not missing
        and not added
        and baseline.get("git_status") == current.get("git_status"),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["baseline", "check"])
    parser.add_argument(
        "--baseline",
        type=Path,
        default=WORKSPACE_ROOT / "results/source_preservation_baseline.json",
    )
    parser.add_argument(
        "--result",
        type=Path,
        default=WORKSPACE_ROOT / "results/source_preservation_check.json",
    )
    parser.add_argument(
        "--git-status",
        type=Path,
        default=WORKSPACE_ROOT / "results/git_status_baseline.txt",
    )
    args = parser.parse_args()
    current = snapshot()
    if args.command == "baseline":
        write_json(args.baseline, current)
        write_text(args.git_status, current["git_status"])
        print(json.dumps({
            "baseline_file_count": current["protected_file_count"],
            "baseline": str(args.baseline.resolve()),
        }, indent=2))
        return 0
    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    result = compare(baseline, current)
    write_json(args.result, result)
    print(json.dumps(result, indent=2))
    return 0 if result["preservation_check_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
