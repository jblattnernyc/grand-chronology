#!/usr/bin/env python3
"""Create bounded Phase 2 atomic-package and refusal evidence."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    WORKSPACE_ROOT,
    ConverterError,
    convert_package_atomic,
    sha256_file,
    utc_now,
    write_json,
)


CASES = [
    {
        "name": "lexington_control_ready",
        "conversation_id": "6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908",
        "mode": "STRICT_READY",
        "purpose": "Known Superpower omission control",
    },
    {
        "name": "bunker_hill_control_ready",
        "conversation_id": "6a5fb132-a034-83ea-ba7e-5dd245f14940",
        "mode": "STRICT_READY",
        "purpose": "Known Superpower omission control",
    },
    {
        "name": "single_asset_ready",
        "conversation_id": "68db32a5-8d30-832c-a34b-e35faac3e0da",
        "mode": "STRICT_READY",
        "purpose": "One small checksum-backed image sidecar",
    },
    {
        "name": "maximum_asset_ready",
        "conversation_id": "68a9f390-9208-8330-a03a-323ba9f200a3",
        "mode": "STRICT_READY",
        "purpose": "Thirty-two-asset package stress case",
    },
    {
        "name": "asset_and_citation_quarantine",
        "conversation_id": "683f4766-3790-8006-9657-bb375f0cae0e",
        "mode": "REVIEW_PACKAGE",
        "purpose": "Resolved assets with raw internal-reference quarantine",
    },
    {
        "name": "invalid_url_quarantine",
        "conversation_id": "6a592882-c6d4-83ea-8f4e-9676cbe94212",
        "mode": "REVIEW_PACKAGE",
        "purpose": "Official invalid-URL citation placeholder",
    },
    {
        "name": "missing_asset_refusal",
        "conversation_id": "67d25de1-0334-8006-b13d-2b0f1c6a8b7d",
        "mode": "STRICT_REFUSAL",
        "purpose": "Visible pointer with no corresponding exported file",
    },
    {
        "name": "unresolved_wrapper_refusal",
        "conversation_id": "69e91501-c058-83ea-aece-9aef15e6d77c",
        "mode": "STRICT_REFUSAL",
        "purpose": "Largest unresolved-wrapper case",
    },
]


def package_tree_digest(package: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(package.rglob("*")):
        if not path.is_file():
            continue
        relative = str(path.relative_to(package)).encode("utf-8")
        digest.update(len(relative).to_bytes(8, "big"))
        digest.update(relative)
        digest.update(bytes.fromhex(sha256_file(path)))
    return digest.hexdigest()


def main() -> int:
    package_root = WORKSPACE_ROOT / "staging/phase2_pilot_packages"
    results: list[dict[str, Any]] = []
    zip_hash_before = sha256_file(DEFAULT_EXPORT_ZIP)
    for case in CASES:
        destination = package_root / case["name"]
        record: dict[str, Any] = {
            **case,
            "package_path": str(destination.resolve()),
            "outcome": "",
            "package_status": "",
            "copied_asset_count": 0,
            "citation_quarantine_category_counts": {},
            "package_tree_sha256": "",
            "exception_type": "",
            "exception_message": "",
            "partial_package_exists": False,
            "authorized_for_gc_text_files": False,
        }
        try:
            manifest = convert_package_atomic(
                DEFAULT_EXPORT_DIR,
                case["conversation_id"],
                destination,
                source_zip=DEFAULT_EXPORT_ZIP,
                strict=case["mode"] != "REVIEW_PACKAGE",
            )
            if case["mode"] == "STRICT_REFUSAL":
                raise RuntimeError("Expected strict refusal, but a package was created")
            record.update(
                {
                    "outcome": "PACKAGE_CREATED",
                    "package_status": manifest["package"]["package_status"],
                    "copied_asset_count": manifest["package"]["copied_asset_count"],
                    "citation_quarantine_category_counts": manifest[
                        "citation_quarantine"
                    ]["category_counts"],
                    "package_tree_sha256": package_tree_digest(destination),
                    "partial_package_exists": False,
                }
            )
        except ConverterError as exc:
            if case["mode"] != "STRICT_REFUSAL":
                raise
            record.update(
                {
                    "outcome": "STRICT_REFUSAL_CONFIRMED",
                    "exception_type": type(exc).__name__,
                    "exception_message": str(exc),
                    "partial_package_exists": destination.exists(),
                }
            )
            if destination.exists():
                raise RuntimeError(f"Strict refusal left a partial package: {destination}")
        results.append(record)

    zip_hash_after = sha256_file(DEFAULT_EXPORT_ZIP)
    summary = {
        "run_at_utc": utc_now(),
        "cases": len(results),
        "ready_packages": sum(
            row["package_status"] == "READY" for row in results
        ),
        "quarantine_packages": sum(
            row["package_status"] == "QUARANTINE" for row in results
        ),
        "strict_refusals": sum(
            row["outcome"] == "STRICT_REFUSAL_CONFIRMED" for row in results
        ),
        "copied_assets": sum(row["copied_asset_count"] for row in results),
        "partial_packages": sum(row["partial_package_exists"] for row in results),
        "source_zip_sha256_before": zip_hash_before,
        "source_zip_sha256_after": zip_hash_after,
        "source_zip_unchanged": zip_hash_before == zip_hash_after,
        "authorized_for_gc_text_files": False,
    }
    write_json(
        WORKSPACE_ROOT / "results/phase2_pilot_results.json",
        {"summary": summary, "rows": results},
    )
    csv_path = WORKSPACE_ROOT / "results/phase2_pilot_results.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]))
        writer.writeheader()
        for row in results:
            writer.writerow(
                {
                    **row,
                    "citation_quarantine_category_counts": json.dumps(
                        row["citation_quarantine_category_counts"],
                        sort_keys=True,
                        separators=(",", ":"),
                    ),
                }
            )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
