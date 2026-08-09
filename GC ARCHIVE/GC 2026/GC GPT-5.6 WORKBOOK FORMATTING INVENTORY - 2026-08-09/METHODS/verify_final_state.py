#!/usr/bin/env python3
"""Reconcile counts, source checksums, and repository-change confinement."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
SOURCE_ROOT = PROJECT_ROOT / "GC TEXT FILES/GC GPT-5.6"
OUTPUT_ROOT = (
    PROJECT_ROOT
    / "GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09"
)
METHODS_ROOT = OUTPUT_ROOT / "METHODS"
INITIAL_PATH = METHODS_ROOT / "INITIAL_STATE.json"
STRUCTURAL_PATH = METHODS_ROOT / "STRUCTURAL_INVENTORY.json"
ARTIFACT_PATH = METHODS_ROOT / "ARTIFACT_TOOL_INSPECTION.json"
VISUAL_PATH = METHODS_ROOT / "VISUAL_REVIEW.json"
BUILD_PATH = METHODS_ROOT / "BUILD_SUMMARY.json"
FINAL_PATH = METHODS_ROOT / "FINAL_VERIFICATION.json"
INVENTORY_JSON = OUTPUT_ROOT / "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09.json"
INVENTORY_CSV = OUTPUT_ROOT / "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09.csv"
REPORT_PATH = OUTPUT_ROOT / "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY REPORT - 2026-08-09.md"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run_git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=PROJECT_ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return result.stdout.rstrip("\n")


def git_status_paths(porcelain: str) -> list[str]:
    paths = []
    for line in porcelain.split("\0"):
        if not line:
            continue
        value = line[3:]
        if " -> " in value:
            value = value.split(" -> ", 1)[1]
        paths.append(value)
    return paths


def main() -> int:
    initial = read_json(INITIAL_PATH)
    structural = read_json(STRUCTURAL_PATH)
    artifact = read_json(ARTIFACT_PATH)
    visual = read_json(VISUAL_PATH)
    build = read_json(BUILD_PATH)
    inventory = read_json(INVENTORY_JSON)

    initial_by_path = {item["relative_path"]: item for item in initial["source_workbooks"]}
    final_sources = []
    for relative_path, initial_item in sorted(initial_by_path.items()):
        path = PROJECT_ROOT / relative_path
        stat_result = path.stat()
        final_sha = sha256_file(path)
        final_sources.append(
            {
                "absolute_path": str(path),
                "repository_relative_path": relative_path,
                "sha256_before": initial_item["sha256"],
                "sha256_after": final_sha,
                "checksum_identity": final_sha == initial_item["sha256"],
                "size_bytes_before": initial_item["size_bytes"],
                "size_bytes_after": stat_result.st_size,
                "size_identity": stat_result.st_size == initial_item["size_bytes"],
                "modification_timestamp_before": initial_item["modified_local"],
                "modification_timestamp_after": datetime.fromtimestamp(stat_result.st_mtime)
                .astimezone()
                .isoformat(timespec="seconds"),
                "modification_timestamp_identity": datetime.fromtimestamp(stat_result.st_mtime)
                .astimezone()
                .isoformat(timespec="seconds")
                == initial_item["modified_local"],
                "regular_file": path.is_file() and not path.is_symlink(),
            }
        )

    with INVENTORY_CSV.open("r", encoding="utf-8", newline="") as handle:
        csv_rows = list(csv.DictReader(handle))

    report_text = REPORT_PATH.read_text(encoding="utf-8")
    preview_paths = sorted((OUTPUT_ROOT / "PREVIEWS").rglob("*.png"))

    porcelain = run_git("status", "--porcelain=v1", "--untracked-files=all", "-z")
    status_paths = git_status_paths(porcelain)
    output_relative = OUTPUT_ROOT.relative_to(PROJECT_ROOT).as_posix()
    all_changes_confined = all(
        path == output_relative or path.startswith(output_relative + "/") for path in status_paths
    )

    tracked_diff = run_git("diff", "--name-status")
    cached_diff = run_git("diff", "--cached", "--name-status")
    text_files_diff = run_git("diff", "--name-status", "--", "GC TEXT FILES")
    archive_tracked_diff = run_git("diff", "--name-status", "--", "GC ARCHIVE")
    public_edition_diff = run_git("diff", "--name-status", "--", "GC PUBLIC EDITION")
    diff_check = run_git("diff", "--check")
    branch_status = run_git("status", "--short", "--branch")

    count_reconciliation = {
        "filesystem_source_workbooks": len(final_sources),
        "structural_inventory_workbooks": len(structural["workbooks"]),
        "artifact_tool_workbooks": artifact["workbook_count"],
        "csv_rows": len(csv_rows),
        "json_workbooks": len(inventory["workbooks"]),
        "report_declared_workbooks": 9 if "9 legitimate Microsoft Excel workbooks" in report_text else None,
        "build_summary_workbooks": build["workbook_count"],
        "manifest_source_workbooks": "populated during manifest finalization",
        "all_workbook_counts_equal_nine": all(
            value == 9
            for value in (
                len(final_sources),
                len(structural["workbooks"]),
                artifact["workbook_count"],
                len(csv_rows),
                len(inventory["workbooks"]),
                build["workbook_count"],
            )
        ),
        "structural_inventory_worksheets": sum(item["worksheet_count"] or 0 for item in structural["workbooks"]),
        "artifact_tool_worksheets": artifact["worksheet_count"],
        "visual_reviewed_worksheets": visual["reviewed_worksheet_count"],
        "json_worksheets": sum(item["worksheet_count"] or 0 for item in inventory["workbooks"]),
        "preview_png_files": len(preview_paths),
        "all_worksheet_counts_equal_nine": all(
            value == 9
            for value in (
                sum(item["worksheet_count"] or 0 for item in structural["workbooks"]),
                artifact["worksheet_count"],
                visual["reviewed_worksheet_count"],
                sum(item["worksheet_count"] or 0 for item in inventory["workbooks"]),
                len(preview_paths),
            )
        ),
    }

    required_core_files = [
        OUTPUT_ROOT / "README.md",
        INVENTORY_CSV,
        INVENTORY_JSON,
        REPORT_PATH,
        OUTPUT_ROOT / "GC GPT-5.6 WORKBOOK FORMATTING STANDARD PROPOSAL - 2026-08-09.md",
        OUTPUT_ROOT / "GC GPT-5.6 WORKBOOK FORMATTING ROLLOUT PLAN - 2026-08-09.md",
    ]

    payload = {
        "verification_completed_at_local": datetime.now().astimezone().isoformat(timespec="seconds"),
        "source_checksum_verification": {
            "source_workbook_count": len(final_sources),
            "all_before_after_checksums_identical": all(item["checksum_identity"] for item in final_sources),
            "all_sizes_identical": all(item["size_identity"] for item in final_sources),
            "all_modification_timestamps_identical": all(
                item["modification_timestamp_identity"] for item in final_sources
            ),
            "all_sources_regular_nonsymlink_files": all(item["regular_file"] for item in final_sources),
            "workbooks": final_sources,
        },
        "count_reconciliation": count_reconciliation,
        "core_deliverable_verification": {
            "all_required_core_files_exist": all(path.is_file() for path in required_core_files),
            "files": [
                {
                    "path": str(path),
                    "exists": path.is_file(),
                    "size_bytes": path.stat().st_size if path.is_file() else None,
                    "sha256": sha256_file(path) if path.is_file() else None,
                }
                for path in required_core_files
            ],
            "preview_count": len(preview_paths),
            "all_previews_nonempty": all(path.stat().st_size > 0 for path in preview_paths),
        },
        "repository_verification": {
            "baseline_branch_status": initial["git"]["branch_status"],
            "baseline_working_tree_clean": initial["git"]["working_tree_clean"],
            "baseline_head_commit": initial["git"]["head_commit"],
            "final_branch_status_before_manifest": branch_status,
            "porcelain_status_paths": status_paths,
            "all_repository_changes_confined_to_new_inventory_folder": all_changes_confined,
            "tracked_worktree_diff_name_status": tracked_diff,
            "cached_diff_name_status": cached_diff,
            "gc_text_files_tracked_diff_name_status": text_files_diff,
            "gc_archive_tracked_diff_name_status": archive_tracked_diff,
            "gc_public_edition_tracked_diff_name_status": public_edition_diff,
            "git_diff_check_output": diff_check,
            "no_tracked_file_changes": tracked_diff == "" and cached_diff == "",
            "no_gc_text_files_tracked_changes": text_files_diff == "",
            "no_existing_archive_tracked_changes": archive_tracked_diff == "",
            "no_gc_public_edition_tracked_changes": public_edition_diff == "",
            "no_transcript_or_sqlite_or_application_or_documentation_change": (
                tracked_diff == "" and cached_diff == "" and all_changes_confined
            ),
        },
        "overall_verification_pass": all(
            (
                all(item["checksum_identity"] for item in final_sources),
                count_reconciliation["all_workbook_counts_equal_nine"],
                count_reconciliation["all_worksheet_counts_equal_nine"],
                all(path.is_file() for path in required_core_files),
                all_changes_confined,
                tracked_diff == "",
                cached_diff == "",
                text_files_diff == "",
                archive_tracked_diff == "",
                public_edition_diff == "",
                diff_check == "",
            )
        ),
    }
    FINAL_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(FINAL_PATH),
                "source_checksums_identical": payload["source_checksum_verification"]["all_before_after_checksums_identical"],
                "counts_reconciled": count_reconciliation["all_workbook_counts_equal_nine"]
                and count_reconciliation["all_worksheet_counts_equal_nine"],
                "all_changes_confined": all_changes_confined,
                "no_tracked_changes": payload["repository_verification"]["no_tracked_file_changes"],
                "overall_verification_pass": payload["overall_verification_pass"],
            },
            indent=2,
        )
    )
    return 0 if payload["overall_verification_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
