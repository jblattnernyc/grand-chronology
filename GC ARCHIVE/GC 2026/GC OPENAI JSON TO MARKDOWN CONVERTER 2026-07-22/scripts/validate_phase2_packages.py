#!/usr/bin/env python3
"""Validate Phase 2 package completeness without modifying source evidence."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    EXPECTED_EXPORT_ZIP_SHA256,
    WORKSPACE_ROOT,
    sha256_file,
    utc_now,
    write_json,
)


PACKAGE_ROOT = WORKSPACE_ROOT / "staging/phase2_pilot_packages"
PILOT_RESULTS = WORKSPACE_ROOT / "results/phase2_pilot_results.json"
OUTPUT = WORKSPACE_ROOT / "results/phase2_package_validation.json"


def validate_created_package(row: dict[str, Any]) -> dict[str, Any]:
    package = Path(row["package_path"]).resolve()
    manifest_path = package / "manifest.json"
    markdown_path = package / "transcript.md"
    errors: list[str] = []

    if not package.is_dir():
        errors.append("package directory is absent")
        return {"name": row["name"], "errors": errors, "passed": False}
    if not manifest_path.is_file():
        errors.append("manifest.json is absent")
    if not markdown_path.is_file():
        errors.append("transcript.md is absent")
    if errors:
        return {"name": row["name"], "errors": errors, "passed": False}

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    markdown = markdown_path.read_text(encoding="utf-8")
    package_meta = manifest.get("package") or {}
    copied_assets = package_meta.get("copied_assets") or []
    asset_records = [
        asset
        for message in manifest.get("message_inventory") or []
        for asset in message.get("assets") or []
    ]

    if manifest.get("authorized_for_gc_text_files") is not False:
        errors.append("archive authorization flag is not false")
    if package_meta.get("atomic_directory_commit") is not True:
        errors.append("atomic-directory-commit flag is not true")
    if package_meta.get("package_status") != row.get("package_status"):
        errors.append("package status differs from pilot result")
    if sha256_file(markdown_path) != package_meta.get("markdown_sha256"):
        errors.append("transcript checksum differs from manifest")
    if markdown_path.stat().st_size != package_meta.get("markdown_size_bytes"):
        errors.append("transcript size differs from manifest")
    if len(copied_assets) != package_meta.get("copied_asset_count"):
        errors.append("copied-asset count differs from manifest")
    if len(copied_assets) != row.get("copied_asset_count"):
        errors.append("copied-asset count differs from pilot result")

    copied_by_relative = {
        record.get("destination_relative_path"): record for record in copied_assets
    }
    source_hashes_unchanged = True
    for asset in asset_records:
        relative = asset.get("markdown_relative_path")
        if relative not in markdown:
            errors.append(f"Markdown omits asset link: {relative}")
        destination = (package / str(relative)).resolve()
        try:
            destination.relative_to(package)
        except ValueError:
            errors.append(f"asset path escapes package: {relative}")
            continue
        if not destination.is_file():
            errors.append(f"asset file is absent: {relative}")
            continue
        copied = copied_by_relative.get(relative) or {}
        destination_hash = sha256_file(destination)
        if destination_hash != asset.get("source_sha256"):
            errors.append(f"asset differs from recorded source hash: {relative}")
        if destination_hash != copied.get("destination_sha256"):
            errors.append(f"asset differs from copied-asset hash: {relative}")
        source = Path(str(asset.get("source_path") or "")).resolve()
        try:
            source.relative_to(DEFAULT_EXPORT_DIR.resolve())
        except ValueError:
            errors.append(f"asset source escapes official export: {relative}")
            continue
        if not source.is_file() or sha256_file(source) != asset.get("source_sha256"):
            source_hashes_unchanged = False
            errors.append(f"official source asset is absent or changed: {relative}")
        if copied.get("source_sha256_before") != copied.get("source_sha256_after"):
            source_hashes_unchanged = False
            errors.append(f"source asset changed during copy: {relative}")

    expected_status = "QUARANTINE" if manifest.get("citation_quarantine", {}).get("items") else "READY"
    if package_meta.get("package_status") != expected_status:
        errors.append("package status is inconsistent with citation quarantine")

    return {
        "name": row["name"],
        "conversation_id": row["conversation_id"],
        "package_status": package_meta.get("package_status"),
        "asset_records": len(asset_records),
        "copied_assets": len(copied_assets),
        "source_asset_hashes_unchanged": source_hashes_unchanged,
        "errors": errors,
        "passed": not errors,
    }


def main() -> int:
    pilot = json.loads(PILOT_RESULTS.read_text(encoding="utf-8"))
    cases: list[dict[str, Any]] = []
    for row in pilot["rows"]:
        destination = Path(row["package_path"])
        if row["outcome"] == "PACKAGE_CREATED":
            cases.append(validate_created_package(row))
        else:
            exists = destination.exists()
            cases.append(
                {
                    "name": row["name"],
                    "conversation_id": row["conversation_id"],
                    "expected_outcome": "STRICT_REFUSAL_CONFIRMED",
                    "partial_package_exists": exists,
                    "errors": ["strict refusal left a package"] if exists else [],
                    "passed": not exists,
                }
            )

    zip_hash = sha256_file(DEFAULT_EXPORT_ZIP)
    result = {
        "validated_at_utc": utc_now(),
        "package_root": str(PACKAGE_ROOT),
        "cases": cases,
        "summary": {
            "cases": len(cases),
            "passed": sum(case["passed"] for case in cases),
            "failed": sum(not case["passed"] for case in cases),
            "created_packages": sum(
                row["outcome"] == "PACKAGE_CREATED" for row in pilot["rows"]
            ),
            "strict_refusals_without_partial_package": sum(
                row["outcome"] == "STRICT_REFUSAL_CONFIRMED"
                and not Path(row["package_path"]).exists()
                for row in pilot["rows"]
            ),
            "copied_assets_verified": sum(
                int(case.get("copied_assets", 0)) for case in cases
            ),
            "source_zip_sha256": zip_hash,
            "source_zip_checksum_matches_expected": zip_hash
            == EXPECTED_EXPORT_ZIP_SHA256,
            "authorized_for_gc_text_files": False,
        },
    }
    write_json(OUTPUT, result)
    print(json.dumps(result["summary"], indent=2))
    return 0 if result["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
