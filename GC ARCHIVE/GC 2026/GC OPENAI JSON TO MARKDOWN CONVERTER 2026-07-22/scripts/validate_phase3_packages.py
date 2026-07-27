#!/usr/bin/env python3
"""Validate Phase 3 package hashes, links, boundaries, and media signatures."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    EXPECTED_EXPORT_ZIP_SHA256,
    WORKSPACE_ROOT,
    detect_asset_media_signature,
    sha256_file,
    utc_now,
    write_json,
)
from run_cross_export_validation import (
    EXPECTED_PRIOR_ZIP_SHA256,
    PRIOR_EXPORT_DIR,
    PRIOR_EXPORT_ZIP,
)


PACKAGE_ROOT = WORKSPACE_ROOT / "staging/phase3_pilot_packages"
PILOT_RESULTS = WORKSPACE_ROOT / "results/phase3_pilot_results.json"
OUTPUT = WORKSPACE_ROOT / "results/phase3_package_validation.json"
ALLOWED_EXPORTS = {DEFAULT_EXPORT_DIR.resolve(), PRIOR_EXPORT_DIR.resolve()}


def validate_created_package(row: dict[str, Any]) -> dict[str, Any]:
    package = Path(row["package_path"]).resolve()
    manifest_path = package / "manifest.json"
    markdown_path = package / "transcript.md"
    errors: list[str] = []
    if not package.is_dir():
        return {"name": row["name"], "errors": ["package is absent"], "passed": False}
    if not manifest_path.is_file() or not markdown_path.is_file():
        return {
            "name": row["name"],
            "errors": ["manifest or transcript is absent"],
            "passed": False,
        }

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
    if package_meta.get("format_version") != "1.1":
        errors.append("package format is not 1.1")
    if package_meta.get("atomic_directory_commit") is not True:
        errors.append("atomic commit flag is not true")
    if package_meta.get("package_status") != row.get("package_status"):
        errors.append("package status differs from pilot result")
    if sha256_file(markdown_path) != package_meta.get("markdown_sha256"):
        errors.append("transcript checksum differs from manifest")
    if len(copied_assets) != row.get("copied_asset_count"):
        errors.append("copied asset count differs from pilot result")

    copied_by_relative = {
        record.get("destination_relative_path"): record for record in copied_assets
    }
    validated_signatures = 0
    for asset in asset_records:
        if asset.get("quarantine_category"):
            continue
        relative = str(asset.get("markdown_relative_path") or "")
        if relative not in markdown:
            errors.append(f"Markdown omits asset link: {relative}")
        destination = (package / relative).resolve()
        try:
            destination.relative_to(package)
        except ValueError:
            errors.append(f"asset escapes package: {relative}")
            continue
        if not destination.is_file():
            errors.append(f"asset is absent: {relative}")
            continue
        copied = copied_by_relative.get(relative) or {}
        destination_hash = sha256_file(destination)
        if destination_hash != asset.get("source_sha256"):
            errors.append(f"asset differs from source hash: {relative}")
        if destination_hash != copied.get("destination_sha256"):
            errors.append(f"asset differs from copied hash: {relative}")
        detection = detect_asset_media_signature(destination)
        if detection["detected_media_type"] != asset.get("detected_media_type"):
            errors.append(f"destination media signature differs: {relative}")
        if detection["signature_family"] != asset.get("signature_family"):
            errors.append(f"destination signature family differs: {relative}")
        if asset.get("signature_validation_status") != "MATCH":
            errors.append(f"asset signature status is not MATCH: {relative}")
        else:
            validated_signatures += 1
        source = Path(str(asset.get("source_path") or "")).resolve()
        if not any(source == root or root in source.parents for root in ALLOWED_EXPORTS):
            errors.append(f"asset source escapes official exports: {relative}")
        elif not source.is_file() or sha256_file(source) != asset.get("source_sha256"):
            errors.append(f"source asset is absent or changed: {relative}")
        if copied.get("source_sha256_before") != copied.get("source_sha256_after"):
            errors.append(f"source asset changed during copy: {relative}")
        if copied.get("signature_validation_status") != "MATCH":
            errors.append(f"copied record lacks signature match: {relative}")

    expected_status = (
        "QUARANTINE"
        if manifest.get("citation_quarantine", {}).get("items")
        or manifest.get("asset_summary", {}).get("asset_validation_failure_count")
        else "READY"
    )
    if package_meta.get("package_status") != expected_status:
        errors.append("package status is inconsistent with quarantine evidence")
    return {
        "name": row["name"],
        "conversation_id": row["conversation_id"],
        "export_label": row["export_label"],
        "package_status": package_meta.get("package_status"),
        "copied_assets": len(copied_assets),
        "validated_media_signatures": validated_signatures,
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
                    "export_label": row["export_label"],
                    "partial_package_exists": exists,
                    "errors": ["strict refusal left a package"] if exists else [],
                    "passed": not exists,
                }
            )
    source_checks = {
        "JULY_6": {
            "sha256": sha256_file(PRIOR_EXPORT_ZIP),
            "expected": EXPECTED_PRIOR_ZIP_SHA256,
        },
        "JULY_21": {
            "sha256": sha256_file(DEFAULT_EXPORT_ZIP),
            "expected": EXPECTED_EXPORT_ZIP_SHA256,
        },
    }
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
            "media_signatures_verified": sum(
                int(case.get("validated_media_signatures", 0)) for case in cases
            ),
            "source_zip_checksums_match": all(
                value["sha256"] == value["expected"]
                for value in source_checks.values()
            ),
            "authorized_for_gc_text_files": False,
        },
        "source_zip_checks": source_checks,
    }
    write_json(OUTPUT, result)
    print(json.dumps(result["summary"], indent=2))
    return 0 if result["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
