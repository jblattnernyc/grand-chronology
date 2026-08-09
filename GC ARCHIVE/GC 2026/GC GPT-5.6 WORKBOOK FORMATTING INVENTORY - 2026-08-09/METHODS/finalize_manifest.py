#!/usr/bin/env python3
"""Finalize the archival manifest and package checksum catalogue."""

from __future__ import annotations

import hashlib
import json
import platform
import sys
from collections import Counter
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
MANIFEST_PATH = OUTPUT_ROOT / "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY MANIFEST - 2026-08-09.json"
CHECKSUM_CATALOGUE_PATH = METHODS_ROOT / "ARCHIVE_PACKAGE_CHECKSUMS.sha256"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def file_record(path: Path) -> dict[str, Any]:
    return {
        "inventory_relative_path": path.relative_to(OUTPUT_ROOT).as_posix(),
        "absolute_path": str(path),
        "size_bytes": path.stat().st_size,
        "sha256": sha256_file(path),
    }


def package_files(exclude: set[Path]) -> list[Path]:
    return sorted(
        (
            path
            for path in OUTPUT_ROOT.rglob("*")
            if path.is_file() and not path.is_symlink() and path not in exclude
        ),
        key=lambda path: path.relative_to(OUTPUT_ROOT).as_posix(),
    )


def main() -> int:
    initial = read_json(METHODS_ROOT / "INITIAL_STATE.json")
    structural = read_json(METHODS_ROOT / "STRUCTURAL_INVENTORY.json")
    artifact = read_json(METHODS_ROOT / "ARTIFACT_TOOL_INSPECTION.json")
    visual = read_json(METHODS_ROOT / "VISUAL_REVIEW.json")
    verification = read_json(METHODS_ROOT / "FINAL_VERIFICATION.json")
    inventory = read_json(OUTPUT_ROOT / "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09.json")

    # The catalogue covers every package file that exists before the manifest and
    # catalogue are written. The manifest then records the catalogue's checksum,
    # providing checksum coverage for every generated file except the manifest's
    # necessarily non-self-referential bytes.
    catalogue_targets = package_files({MANIFEST_PATH, CHECKSUM_CATALOGUE_PATH})
    catalogue_lines = [
        f"{sha256_file(path)}  {path.relative_to(OUTPUT_ROOT).as_posix()}"
        for path in catalogue_targets
    ]
    CHECKSUM_CATALOGUE_PATH.write_text("\n".join(catalogue_lines) + "\n", encoding="utf-8")

    generated_files = package_files({MANIFEST_PATH})
    generated_records = [file_record(path) for path in generated_files]
    classification_counts = Counter(
        item["recommended_classification"] for item in inventory["workbooks"]
    )

    required_files = [
        "README.md",
        "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09.csv",
        "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09.json",
        "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY REPORT - 2026-08-09.md",
        "GC GPT-5.6 WORKBOOK FORMATTING STANDARD PROPOSAL - 2026-08-09.md",
        "GC GPT-5.6 WORKBOOK FORMATTING ROLLOUT PLAN - 2026-08-09.md",
        "PREVIEWS",
    ]
    required_status = []
    for relative in required_files:
        path = OUTPUT_ROOT / relative
        required_status.append(
            {
                "inventory_relative_path": relative,
                "exists": path.exists(),
                "kind": "directory" if path.is_dir() else "file" if path.is_file() else None,
            }
        )

    manifest = {
        "manifest_identity": {
            "title": "GC GPT-5.6 WORKBOOK FORMATTING INVENTORY MANIFEST - 2026-08-09",
            "inventory_date": "2026-08-09",
            "finalized_at_local": datetime.now().astimezone().isoformat(timespec="seconds"),
            "record_status": "Completed additive archival inventory package",
            "manifest_self_checksum_policy": (
                "The manifest does not embed its own checksum because that would be self-referential. "
                "It records SHA-256 checksums for every other generated file, including the checksum catalogue."
            ),
        },
        "authority_and_scope": {
            "authority": "Owner-authorized comprehensive GPT-5.6 workbook-formatting inventory dated 2026-08-09",
            "project_root": str(PROJECT_ROOT),
            "source_root": str(SOURCE_ROOT),
            "output_root": str(OUTPUT_ROOT),
            "pilot_commit": "5736e41a0981a5fa40c545a5844f7fb9faab72be",
            "source_workbook_count": len(inventory["workbooks"]),
            "source_worksheet_count": inventory["summary"]["worksheet_count"],
            "excluded_candidate_count": structural["scope"]["excluded_candidate_count"],
            "excluded_candidates": structural["scope"]["excluded_candidates"],
        },
        "tool_and_runtime_information": {
            "operating_system": platform.platform(),
            "manifest_python_executable": sys.executable,
            "manifest_python_version": platform.python_version(),
            "structural_inspection": structural["method"],
            "artifact_tool_inspection_and_rendering": artifact["method"],
            "visual_review_method": visual["review_method"],
            "workspace_dependency_bundle": "26.805.11740",
        },
        "inventory_results": {
            "classification_totals": dict(sorted(classification_counts.items())),
            "schema_groups": inventory["summary"]["schema_groups"],
            "formula_count": inventory["summary"]["formula_count"],
            "visible_formula_error_count": inventory["summary"]["visible_formula_error_count"],
            "successful_artifact_tool_imports": artifact["imported_workbook_count"],
            "successful_previews": artifact["successful_preview_count"],
            "visually_reviewed_worksheets": visual["reviewed_worksheet_count"],
        },
        "source_workbook_checksums": verification["source_checksum_verification"]["workbooks"],
        "source_integrity_verification": {
            "all_before_after_checksums_identical": verification["source_checksum_verification"]["all_before_after_checksums_identical"],
            "all_sizes_identical": verification["source_checksum_verification"]["all_sizes_identical"],
            "all_modification_timestamps_identical": verification["source_checksum_verification"]["all_modification_timestamps_identical"],
            "all_sources_regular_nonsymlink_files": verification["source_checksum_verification"]["all_sources_regular_nonsymlink_files"],
        },
        "count_reconciliation": {
            **verification["count_reconciliation"],
            "manifest_source_workbooks": len(inventory["workbooks"]),
            "manifest_count_matches": len(inventory["workbooks"]) == 9,
        },
        "repository_safety_verification": verification["repository_verification"],
        "required_deliverables": required_status,
        "generated_file_checksum_scope": {
            "generated_file_count_excluding_manifest": len(generated_records),
            "checksum_algorithm": "SHA-256",
            "checksum_catalogue": file_record(CHECKSUM_CATALOGUE_PATH),
            "catalogue_target_count": len(catalogue_targets),
            "manifest_excluded_from_its_own_checksum_list": True,
        },
        "generated_files": generated_records,
        "verification_results": {
            "overall_verification_pass": verification["overall_verification_pass"],
            "all_required_deliverables_present": all(item["exists"] for item in required_status),
            "all_repository_changes_confined_to_output_root": verification["repository_verification"]["all_repository_changes_confined_to_new_inventory_folder"],
            "no_tracked_file_changes": verification["repository_verification"]["no_tracked_file_changes"],
            "no_source_workbook_change": verification["source_checksum_verification"]["all_before_after_checksums_identical"],
            "no_transcript_or_existing_archive_or_sqlite_or_application_or_documentation_change": verification["repository_verification"]["no_transcript_or_sqlite_or_application_or_documentation_change"],
            "network_recovery_test_run": False,
            "git_commit_created": False,
            "git_push_performed": False,
        },
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "manifest": str(MANIFEST_PATH),
                "manifest_size_bytes": MANIFEST_PATH.stat().st_size,
                "manifest_sha256_external": sha256_file(MANIFEST_PATH),
                "generated_file_count_excluding_manifest": len(generated_records),
                "required_deliverables_present": all(item["exists"] for item in required_status),
                "overall_verification_pass": verification["overall_verification_pass"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
