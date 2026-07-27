#!/usr/bin/env python3
"""Create or compare a deterministic Phase 5 preservation snapshot.

This utility reads protected sources and writes evidence only beneath the
authorized Phase 5 evidence directory. It never follows symlinks and never
modifies a protected source.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path


GC_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
EVIDENCE_ROOT = (
    GC_ROOT
    / "GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22"
    / "PHASE 5 STAGING AND VALIDATION"
)
CONVERTER_ROOT = EVIDENCE_ROOT.parent
STAGER_ROOT = GC_ROOT / "GC APPS/GC OPENAI EXPORT STAGER"

OFFICIAL_EXPORTS = (
    Path(
        "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
        "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
        "2026-07-06-14-53-30-0520ecb14eec4c2f8d92bd088c67c15b"
    ),
    Path(
        "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
        "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
        "2026-07-21-19-34-12-fd8235ccc41d44dd98932118f80c0d52"
    ),
)

PROTECTED_APPLICATIONS = (
    GC_ROOT / "GC APPS/GC RUNNER",
    GC_ROOT / "GC APPS/GC VERIFIER",
    GC_ROOT / "GC APPS/GC NLP",
    GC_ROOT / "GC APPS/GC MCP SERVER",
)

METHODOLOGY_FILES = (
    GC_ROOT / "GC_GUIDELINES.md",
    GC_ROOT / "AGENTS.md",
    GC_ROOT / "USER_GUIDE.md",
    GC_ROOT / "skills/grand-chronology/SKILL.md",
    GC_ROOT / "GC APPS/GC RUNNER/AGENTS.md",
    GC_ROOT / "GC APPS/GC VERIFIER/AGENTS.md",
    GC_ROOT / "GC APPS/GC NLP/AGENTS.md",
    GC_ROOT / "GC APPS/GC MCP SERVER/AGENTS.md",
    GC_ROOT / "GC TEXT FILES/GC INDEX/AGENTS.md",
)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inventory_paths(
    category: str,
    paths: list[Path],
    *,
    include_suffixes: set[str] | None = None,
    exclude_suffixes: set[str] | None = None,
    exclude_roots: tuple[Path, ...] = (),
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    resolved_excludes = tuple(path.resolve() for path in exclude_roots)

    def excluded(path: Path) -> bool:
        resolved = path.resolve(strict=False)
        return any(resolved == root or root in resolved.parents for root in resolved_excludes)

    candidates: list[Path] = []
    for root in paths:
        if root.is_file() or root.is_symlink():
            candidates.append(root)
        elif root.is_dir():
            for directory, dirnames, filenames in os.walk(root, followlinks=False):
                directory_path = Path(directory)
                dirnames[:] = sorted(dirnames)
                filenames.sort()
                candidates.extend(directory_path / name for name in filenames)

    for path in sorted(set(candidates), key=lambda item: str(item)):
        if excluded(path):
            continue
        if include_suffixes is not None and path.suffix.lower() not in include_suffixes:
            continue
        if exclude_suffixes is not None and path.suffix.lower() in exclude_suffixes:
            continue
        if path.is_symlink():
            rows.append(
                {
                    "category": category,
                    "path": str(path),
                    "kind": "symlink",
                    "target": os.readlink(path),
                }
            )
            continue
        if not path.is_file():
            continue
        stat = path.stat()
        rows.append(
            {
                "category": category,
                "path": str(path),
                "kind": "file",
                "size_bytes": stat.st_size,
                "sha256": sha256_file(path),
            }
        )
    return rows


def combined_digest(rows: list[dict[str, object]]) -> str:
    canonical = b"".join(
        (
            json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            + "\n"
        ).encode("utf-8")
        for row in rows
    )
    return sha256_bytes(canonical)


def git_output(*args: str) -> str:
    process = subprocess.run(
        ["git", *args],
        cwd=GC_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return process.stdout


def tracked_paths(roots: tuple[Path, ...]) -> list[Path]:
    relative_roots = [str(root.relative_to(GC_ROOT)) for root in roots]
    process = subprocess.run(
        ["git", "ls-files", "-z", "--", *relative_roots],
        cwd=GC_ROOT,
        check=True,
        capture_output=True,
    )
    return [
        GC_ROOT / item.decode("utf-8")
        for item in process.stdout.split(b"\0")
        if item
    ]


def build_snapshot() -> dict[str, object]:
    categories: dict[str, list[dict[str, object]]] = {}
    categories["protected_applications"] = inventory_paths(
        "protected_applications", tracked_paths(PROTECTED_APPLICATIONS)
    )
    categories["methodology_and_instructions"] = inventory_paths(
        "methodology_and_instructions", list(METHODOLOGY_FILES)
    )
    categories["completed_phase1_through_phase4b"] = inventory_paths(
        "completed_phase1_through_phase4b",
        [CONVERTER_ROOT],
        exclude_roots=(EVIDENCE_ROOT,),
    )
    export_paths = [Path(str(extraction) + ".zip") for extraction in OFFICIAL_EXPORTS]
    categories["official_export_source_evidence"] = inventory_paths(
        "official_export_source_evidence", export_paths
    )
    categories["archived_transcripts"] = inventory_paths(
        "archived_transcripts",
        [GC_ROOT / "GC TEXT FILES"],
        include_suffixes={".md", ".txt"},
    )
    categories["gc_text_files_nontranscript"] = inventory_paths(
        "gc_text_files_nontranscript",
        [GC_ROOT / "GC TEXT FILES"],
        exclude_suffixes={".md", ".txt"},
    )

    category_summaries = {
        category: {
            "entry_count": len(rows),
            "regular_file_count": sum(row["kind"] == "file" for row in rows),
            "symlink_count": sum(row["kind"] == "symlink" for row in rows),
            "combined_sha256": combined_digest(rows),
        }
        for category, rows in categories.items()
    }
    all_rows = [
        row
        for category in sorted(categories)
        for row in categories[category]
    ]
    status_short = git_output("status", "--short", "--branch")
    status_porcelain = git_output("status", "--porcelain=v2", "--branch")
    diff_binary = subprocess.run(
        ["git", "diff", "--binary", "--no-ext-diff"],
        cwd=GC_ROOT,
        check=True,
        capture_output=True,
    ).stdout
    return {
        "record_type": "phase5_preservation_snapshot",
        "schema_version": "1.0",
        "created_at_utc": utc_now(),
        "gc_root": str(GC_ROOT),
        "authorized_evidence_root": str(EVIDENCE_ROOT),
        "stager_root_existed": STAGER_ROOT.exists(),
        "categories": category_summaries,
        "overall_entry_count": len(all_rows),
        "overall_combined_sha256": combined_digest(all_rows),
        "git": {
            "head": git_output("rev-parse", "HEAD").strip(),
            "branch": git_output("branch", "--show-current").strip(),
            "status_short": status_short,
            "status_porcelain_v2": status_porcelain,
            "diff_binary_sha256": sha256_bytes(diff_binary),
            "diff_binary_size_bytes": len(diff_binary),
        },
        "rows": all_rows,
    }


def write_snapshot(snapshot: dict[str, object], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise FileExistsError(f"Refusing to overwrite snapshot: {destination}")
    with destination.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(snapshot, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")


def compare(baseline: dict[str, object], current: dict[str, object]) -> dict[str, object]:
    baseline_rows = {
        (row["category"], row["path"]): row for row in baseline["rows"]
    }
    current_rows = {
        (row["category"], row["path"]): row for row in current["rows"]
    }
    missing = sorted(set(baseline_rows) - set(current_rows))
    added = sorted(set(current_rows) - set(baseline_rows))
    changed = sorted(
        key
        for key in set(baseline_rows) & set(current_rows)
        if baseline_rows[key] != current_rows[key]
    )
    protected_unchanged = not missing and not added and not changed
    return {
        "record_type": "phase5_preservation_comparison",
        "schema_version": "1.0",
        "compared_at_utc": utc_now(),
        "baseline_created_at_utc": baseline["created_at_utc"],
        "baseline_overall_combined_sha256": baseline["overall_combined_sha256"],
        "current_overall_combined_sha256": current["overall_combined_sha256"],
        "protected_sources_unchanged": protected_unchanged,
        "protected_entries_missing": len(missing),
        "protected_entries_added_unexpectedly": len(added),
        "protected_entries_changed": len(changed),
        "missing_entries": [{"category": a, "path": b} for a, b in missing],
        "added_entries": [{"category": a, "path": b} for a, b in added],
        "changed_entries": [{"category": a, "path": b} for a, b in changed],
        "baseline_categories": baseline["categories"],
        "current_categories": current["categories"],
        "baseline_git": baseline["git"],
        "current_git": current["git"],
        "verifier_executed_by_this_tool": False,
        "overall_outcome": "PASS" if protected_unchanged else "FAIL",
        "status": "PASS" if protected_unchanged else "FAIL",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    create_parser = subparsers.add_parser("create")
    create_parser.add_argument("--output", type=Path, required=True)
    compare_parser = subparsers.add_parser("compare")
    compare_parser.add_argument("--baseline", type=Path, required=True)
    compare_parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    current = build_snapshot()
    if args.command == "create":
        write_snapshot(current, args.output)
        summary = {
            key: value for key, value in current.items() if key != "rows"
        }
        print(json.dumps(summary, indent=2, sort_keys=True))
        return 0

    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    result = compare(baseline, current)
    write_snapshot(result, args.output)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
