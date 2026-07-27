#!/usr/bin/env python3
"""Create bounded Phase 3 cross-export and media-signature package evidence."""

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
from run_cross_export_validation import PRIOR_EXPORT_DIR, PRIOR_EXPORT_ZIP


CASES = [
    {
        "name": "july21_single_asset_ready",
        "export_label": "JULY_21",
        "export_dir": DEFAULT_EXPORT_DIR,
        "source_zip": DEFAULT_EXPORT_ZIP,
        "conversation_id": "68db32a5-8d30-832c-a34b-e35faac3e0da",
        "mode": "STRICT_READY",
        "purpose": "Current-export PNG signature and package control",
    },
    {
        "name": "july6_single_asset_ready",
        "export_label": "JULY_6",
        "export_dir": PRIOR_EXPORT_DIR,
        "source_zip": PRIOR_EXPORT_ZIP,
        "conversation_id": "68db32a5-8d30-832c-a34b-e35faac3e0da",
        "mode": "STRICT_READY",
        "purpose": "Prior-export equivalent conversion control",
    },
    {
        "name": "july21_maximum_asset_ready",
        "export_label": "JULY_21",
        "export_dir": DEFAULT_EXPORT_DIR,
        "source_zip": DEFAULT_EXPORT_ZIP,
        "conversation_id": "68a9f390-9208-8330-a03a-323ba9f200a3",
        "mode": "STRICT_READY",
        "purpose": "Thirty-two-asset media-signature stress case",
    },
    {
        "name": "july21_invalid_url_quarantine",
        "export_label": "JULY_21",
        "export_dir": DEFAULT_EXPORT_DIR,
        "source_zip": DEFAULT_EXPORT_ZIP,
        "conversation_id": "6a592882-c6d4-83ea-8f4e-9676cbe94212",
        "mode": "REVIEW_PACKAGE",
        "purpose": "Citation quarantine remains distinct from media validation",
    },
    {
        "name": "july21_missing_asset_refusal",
        "export_label": "JULY_21",
        "export_dir": DEFAULT_EXPORT_DIR,
        "source_zip": DEFAULT_EXPORT_ZIP,
        "conversation_id": "67d25de1-0334-8006-b13d-2b0f1c6a8b7d",
        "mode": "STRICT_REFUSAL",
        "purpose": "Missing official asset still fails before package commit",
    },
]


def package_tree_digest(package: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(package.rglob("*")):
        if path.is_file():
            relative = str(path.relative_to(package)).encode("utf-8")
            digest.update(len(relative).to_bytes(8, "big"))
            digest.update(relative)
            digest.update(bytes.fromhex(sha256_file(path)))
    return digest.hexdigest()


def main() -> int:
    package_root = WORKSPACE_ROOT / "staging/phase3_pilot_packages"
    results: list[dict[str, Any]] = []
    zip_before = {
        "JULY_6": sha256_file(PRIOR_EXPORT_ZIP),
        "JULY_21": sha256_file(DEFAULT_EXPORT_ZIP),
    }
    for case in CASES:
        destination = package_root / case["name"]
        record: dict[str, Any] = {
            key: value
            for key, value in case.items()
            if key not in {"export_dir", "source_zip"}
        }
        record.update(
            {
                "package_path": str(destination.resolve()),
                "outcome": "",
                "package_status": "",
                "package_format_version": "",
                "copied_asset_count": 0,
                "signature_validated_asset_count": 0,
                "citation_quarantine_category_counts": {},
                "package_tree_sha256": "",
                "transcript_sha256": "",
                "exception_type": "",
                "exception_message": "",
                "partial_package_exists": False,
                "authorized_for_gc_text_files": False,
            }
        )
        try:
            manifest = convert_package_atomic(
                case["export_dir"],
                case["conversation_id"],
                destination,
                source_zip=case["source_zip"],
                strict=case["mode"] != "REVIEW_PACKAGE",
            )
            if case["mode"] == "STRICT_REFUSAL":
                raise RuntimeError("Expected strict refusal, but a package was created")
            record.update(
                {
                    "outcome": "PACKAGE_CREATED",
                    "package_status": manifest["package"]["package_status"],
                    "package_format_version": manifest["package"]["format_version"],
                    "copied_asset_count": manifest["package"]["copied_asset_count"],
                    "signature_validated_asset_count": manifest["asset_summary"][
                        "signature_validated_asset_count"
                    ],
                    "citation_quarantine_category_counts": manifest[
                        "citation_quarantine"
                    ]["category_counts"],
                    "package_tree_sha256": package_tree_digest(destination),
                    "transcript_sha256": manifest["package"]["markdown_sha256"],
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

    zip_after = {
        "JULY_6": sha256_file(PRIOR_EXPORT_ZIP),
        "JULY_21": sha256_file(DEFAULT_EXPORT_ZIP),
    }
    by_name = {row["name"]: row for row in results}
    equivalent_transcripts = (
        by_name["july6_single_asset_ready"]["transcript_sha256"]
        == by_name["july21_single_asset_ready"]["transcript_sha256"]
    )
    summary = {
        "run_at_utc": utc_now(),
        "cases": len(results),
        "ready_packages": sum(row["package_status"] == "READY" for row in results),
        "quarantine_packages": sum(
            row["package_status"] == "QUARANTINE" for row in results
        ),
        "strict_refusals": sum(
            row["outcome"] == "STRICT_REFUSAL_CONFIRMED" for row in results
        ),
        "copied_assets": sum(row["copied_asset_count"] for row in results),
        "signature_validated_assets": sum(
            row["signature_validated_asset_count"] for row in results
        ),
        "partial_packages": sum(row["partial_package_exists"] for row in results),
        "equivalent_retained_conversation_transcripts_identical": equivalent_transcripts,
        "source_zip_hashes_before": zip_before,
        "source_zip_hashes_after": zip_after,
        "source_zips_unchanged": zip_before == zip_after,
        "authorized_for_gc_text_files": False,
    }
    write_json(
        WORKSPACE_ROOT / "results/phase3_pilot_results.json",
        {"summary": summary, "rows": results},
    )
    csv_path = WORKSPACE_ROOT / "results/phase3_pilot_results.csv"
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
