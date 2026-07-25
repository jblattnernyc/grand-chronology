#!/usr/bin/env python3
"""Capture and compare bounded methodology-adoption preservation evidence."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path


GC_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
CONVERTER_ROOT = (
    GC_ROOT
    / "GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22"
)
EVIDENCE_ROOT = CONVERTER_ROOT / "METHODOLOGY ADOPTION 2026-07-24"
PHASE5_ROOT = CONVERTER_ROOT / "PHASE 5 STAGING AND VALIDATION"
STAGER_ROOT = GC_ROOT / "GC APPS/GC OPENAI EXPORT STAGER"

AUTHORIZED_DOCUMENTS = (
    GC_ROOT / "GC_GUIDELINES.md",
    GC_ROOT / "AGENTS.md",
    GC_ROOT / "README.md",
    GC_ROOT / "USER_GUIDE.md",
)

PROTECTED_APPLICATIONS = (
    GC_ROOT / "GC APPS/GC RUNNER",
    GC_ROOT / "GC APPS/GC VERIFIER",
    GC_ROOT / "GC APPS/GC NLP",
    GC_ROOT / "GC APPS/GC MCP SERVER",
)

OTHER_INSTRUCTIONS = (
    GC_ROOT / "skills/grand-chronology",
    GC_ROOT / "GC APPS/GC RUNNER/AGENTS.md",
    GC_ROOT / "GC APPS/GC VERIFIER/AGENTS.md",
    GC_ROOT / "GC APPS/GC NLP/AGENTS.md",
    GC_ROOT / "GC APPS/GC MCP SERVER/AGENTS.md",
    GC_ROOT / "GC APPS/GC OPENAI EXPORT STAGER/AGENTS.md",
    GC_ROOT / "GC TEXT FILES/GC INDEX/AGENTS.md",
)

OFFICIAL_EXPORTS = (
    Path(
        "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
        "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
        "2026-07-06-14-53-30-0520ecb14eec4c2f8d92bd088c67c15b.zip"
    ),
    Path(
        "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
        "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
        "2026-07-21-19-34-12-fd8235ccc41d44dd98932118f80c0d52.zip"
    ),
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


def iter_paths(
    roots: tuple[Path, ...],
    *,
    include_suffixes: set[str] | None = None,
    exclude_suffixes: set[str] | None = None,
    exclude_roots: tuple[Path, ...] = (),
) -> list[Path]:
    excluded = tuple(path.resolve(strict=False) for path in exclude_roots)
    candidates: list[Path] = []

    def is_excluded(path: Path) -> bool:
        resolved = path.resolve(strict=False)
        return any(resolved == root or root in resolved.parents for root in excluded)

    for root in roots:
        if root.is_file() or root.is_symlink():
            candidates.append(root)
        elif root.is_dir():
            for directory, dirnames, filenames in os.walk(root, followlinks=False):
                dirnames[:] = sorted(dirnames)
                filenames.sort()
                directory_path = Path(directory)
                candidates.extend(directory_path / filename for filename in filenames)

    selected: list[Path] = []
    for path in sorted(set(candidates), key=str):
        if is_excluded(path):
            continue
        suffix = path.suffix.lower()
        if include_suffixes is not None and suffix not in include_suffixes:
            continue
        if exclude_suffixes is not None and suffix in exclude_suffixes:
            continue
        selected.append(path)
    return selected


def inventory(
    category: str,
    roots: tuple[Path, ...],
    *,
    include_suffixes: set[str] | None = None,
    exclude_suffixes: set[str] | None = None,
    exclude_roots: tuple[Path, ...] = (),
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for path in iter_paths(
        roots,
        include_suffixes=include_suffixes,
        exclude_suffixes=exclude_suffixes,
        exclude_roots=exclude_roots,
    ):
        if path.is_symlink():
            rows.append(
                {
                    "category": category,
                    "path": str(path),
                    "kind": "symlink",
                    "target": os.readlink(path),
                }
            )
        elif path.is_file():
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
    serialized = b"".join(
        (
            json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            + "\n"
        ).encode("utf-8")
        for row in rows
    )
    return sha256_bytes(serialized)


def git_output(*args: str) -> str:
    completed = subprocess.run(
        ["git", *args],
        cwd=GC_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout


def tracked_paths(roots: tuple[Path, ...]) -> tuple[Path, ...]:
    relative_roots = [str(root.relative_to(GC_ROOT)) for root in roots]
    completed = subprocess.run(
        ["git", "ls-files", "-z", "--", *relative_roots],
        cwd=GC_ROOT,
        check=True,
        capture_output=True,
    )
    return tuple(
        GC_ROOT / item.decode("utf-8")
        for item in completed.stdout.split(b"\0")
        if item
    )


def snapshot() -> dict[str, object]:
    categories: dict[str, list[dict[str, object]]] = {
        "authorized_methodology_documents": inventory(
            "authorized_methodology_documents", AUTHORIZED_DOCUMENTS
        ),
        "protected_applications": inventory(
            "protected_applications", tracked_paths(PROTECTED_APPLICATIONS)
        ),
        "stager_implementation": inventory(
            "stager_implementation", (STAGER_ROOT,)
        ),
        "other_methodology_and_instructions": inventory(
            "other_methodology_and_instructions", OTHER_INSTRUCTIONS
        ),
        "completed_phase1_through_phase5": inventory(
            "completed_phase1_through_phase5",
            (CONVERTER_ROOT,),
            exclude_roots=(EVIDENCE_ROOT,),
        ),
        "official_export_source_evidence": inventory(
            "official_export_source_evidence", OFFICIAL_EXPORTS
        ),
        "archived_transcripts": inventory(
            "archived_transcripts",
            (GC_ROOT / "GC TEXT FILES",),
            include_suffixes={".md", ".txt"},
        ),
        "gc_text_files_nontranscript": inventory(
            "gc_text_files_nontranscript",
            (GC_ROOT / "GC TEXT FILES",),
            exclude_suffixes={".md", ".txt"},
        ),
    }
    rows = [
        row
        for category in sorted(categories)
        for row in categories[category]
    ]
    summaries = {
        category: {
            "entry_count": len(category_rows),
            "file_count": sum(row["kind"] == "file" for row in category_rows),
            "symlink_count": sum(
                row["kind"] == "symlink" for row in category_rows
            ),
            "combined_sha256": combined_digest(category_rows),
        }
        for category, category_rows in categories.items()
    }
    diff = subprocess.run(
        ["git", "diff", "--binary", "--no-ext-diff"],
        cwd=GC_ROOT,
        check=True,
        capture_output=True,
    ).stdout
    return {
        "record_type": "methodology_adoption_preservation_snapshot",
        "schema_version": "1.0",
        "created_at_utc": utc_now(),
        "gc_root": str(GC_ROOT),
        "evidence_root": str(EVIDENCE_ROOT),
        "authorization": {
            "path": str(
                PHASE5_ROOT
                / "PROPOSED_LATER_METHODOLOGY_CHANGE_AUTHORIZATION_FINAL.md"
            ),
            "sha256": (
                "1f2ade804bbc8958879a7bc7ed54e73c7a7bec4469b1d2fc01c007d78a0f3d1e"
            ),
            "decision": "APPROVED_AS_WRITTEN",
        },
        "categories": summaries,
        "overall_entry_count": len(rows),
        "overall_combined_sha256": combined_digest(rows),
        "git": {
            "head": git_output("rev-parse", "HEAD").strip(),
            "branch": git_output("branch", "--show-current").strip(),
            "status_short": git_output("status", "--short", "--branch"),
            "status_porcelain_v2": git_output(
                "status", "--porcelain=v2", "--branch"
            ),
            "tracked_diff_sha256": sha256_bytes(diff),
            "tracked_diff_size_bytes": len(diff),
        },
        "rows": rows,
    }


def write_new(path: Path, document: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite existing evidence: {path}")
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(document, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")


def compare(
    baseline: dict[str, object], current: dict[str, object]
) -> dict[str, object]:
    baseline_rows = {
        (row["category"], row["path"]): row for row in baseline["rows"]
    }
    current_rows = {
        (row["category"], row["path"]): row for row in current["rows"]
    }
    keys = sorted(set(baseline_rows) | set(current_rows))
    differences: list[dict[str, object]] = []
    for key in keys:
        before = baseline_rows.get(key)
        after = current_rows.get(key)
        if before != after:
            differences.append(
                {
                    "category": key[0],
                    "path": key[1],
                    "change": (
                        "added"
                        if before is None
                        else "removed"
                        if after is None
                        else "changed"
                    ),
                    "before": before,
                    "after": after,
                }
            )

    authorized_paths = {str(path) for path in AUTHORIZED_DOCUMENTS}
    authorized_differences = [
        item
        for item in differences
        if item["category"] == "authorized_methodology_documents"
        and item["path"] in authorized_paths
        and item["change"] == "changed"
    ]
    violations = [
        item
        for item in differences
        if item not in authorized_differences
    ]
    changed_authorized_paths = {
        str(item["path"]) for item in authorized_differences
    }
    missing_authorized_changes = sorted(
        authorized_paths - changed_authorized_paths
    )
    head_unchanged = baseline["git"]["head"] == current["git"]["head"]
    branch_unchanged = baseline["git"]["branch"] == current["git"]["branch"]
    passed = (
        not violations
        and not missing_authorized_changes
        and head_unchanged
        and branch_unchanged
    )
    return {
        "record_type": "methodology_adoption_preservation_comparison",
        "schema_version": "1.0",
        "created_at_utc": utc_now(),
        "result": "PASS" if passed else "FAIL",
        "authorized_change_paths": sorted(authorized_paths),
        "observed_authorized_changes": sorted(changed_authorized_paths),
        "missing_authorized_changes": missing_authorized_changes,
        "unauthorized_difference_count": len(violations),
        "unauthorized_differences": violations,
        "immutable_categories_unchanged": not violations,
        "git_head_unchanged": head_unchanged,
        "git_branch_unchanged": branch_unchanged,
        "baseline_overall_entry_count": baseline["overall_entry_count"],
        "current_overall_entry_count": current["overall_entry_count"],
        "baseline_git": baseline["git"],
        "current_git": current["git"],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)

    capture_parser = subparsers.add_parser("capture")
    capture_parser.add_argument("--output", type=Path, required=True)

    compare_parser = subparsers.add_parser("compare")
    compare_parser.add_argument("--baseline", type=Path, required=True)
    compare_parser.add_argument("--snapshot-output", type=Path, required=True)
    compare_parser.add_argument("--report-output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.command == "capture":
        current = snapshot()
        write_new(args.output, current)
        print(
            json.dumps(
                {
                    "result": "CAPTURED",
                    "output": str(args.output),
                    "entry_count": current["overall_entry_count"],
                },
                sort_keys=True,
            )
        )
        return 0

    with args.baseline.open("r", encoding="utf-8") as handle:
        baseline = json.load(handle)
    current = snapshot()
    report = compare(baseline, current)
    write_new(args.snapshot_output, current)
    write_new(args.report_output, report)
    print(
        json.dumps(
            {
                "result": report["result"],
                "snapshot_output": str(args.snapshot_output),
                "report_output": str(args.report_output),
                "unauthorized_difference_count": report[
                    "unauthorized_difference_count"
                ],
            },
            sort_keys=True,
        )
    )
    return 0 if report["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
