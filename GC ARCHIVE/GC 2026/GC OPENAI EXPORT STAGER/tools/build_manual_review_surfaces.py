#!/usr/bin/env python3
"""Create retained synthetic packages for the required manual review surfaces."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
for entry in (APP_ROOT / "src", APP_ROOT / "tests"):
    if str(entry) not in sys.path:
        sys.path.insert(0, str(entry))

from fixture_factory import (  # noqa: E402
    DEFAULT_ID,
    asset_conversation,
    citation_conversation,
    conversation,
    image_bytes,
    simple_zip,
    zip_export,
)
from gc_openai_export_stager.stager import (  # noqa: E402
    EVIDENCE_ROOT,
    sha256_file,
    stage_export,
    utc_now,
    verify_package_data,
    write_new_json,
)


SURFACE_ROOT = EVIDENCE_ROOT / "manual-review-surfaces-final-v2"


def main() -> int:
    if SURFACE_ROOT.exists():
        raise FileExistsError(f"Refusing to replace manual surfaces: {SURFACE_ROOT}")
    inputs = SURFACE_ROOT / "synthetic-inputs"
    packages = SURFACE_ROOT / "packages"
    inputs.mkdir(parents=True)
    packages.mkdir()
    records: list[dict] = []

    no_asset_zip = simple_zip(inputs / "ready-no-asset.zip")
    cases: list[tuple[str, Path]] = [("ready-no-asset", no_asset_zip)]

    for format_name, suffix in (
        ("PNG", "png"),
        ("JPEG", "jpg"),
        ("GIF", "gif"),
        ("WEBP", "webp"),
    ):
        export_name = f"file-{format_name.lower()}.dat"
        source = zip_export(
            inputs / f"ready-{format_name.lower()}.zip",
            [
                asset_conversation(
                    pointer=f"file-service://file-{format_name.lower()}"
                )
            ],
            assets={export_name: image_bytes(format_name, size=(8, 6))},
            original_names={export_name: f"control.{suffix}"},
        )
        cases.append((f"ready-{format_name.lower()}", source))

    multi = conversation(
        assistant_parts=[
            "Two authoritative synthetic assets:",
            {
                "content_type": "image_asset_pointer",
                "asset_pointer": "file-service://file-multi-png",
                "width": 8,
                "height": 6,
            },
            {
                "content_type": "image_asset_pointer",
                "asset_pointer": "file-service://file-multi-jpeg",
                "width": 8,
                "height": 6,
            },
        ]
    )
    multi_zip = zip_export(
        inputs / "ready-multi-asset.zip",
        [multi],
        assets={
            "file-multi-png.dat": image_bytes("PNG", size=(8, 6)),
            "file-multi-jpeg.dat": image_bytes("JPEG", size=(8, 6)),
        },
        original_names={
            "file-multi-png.dat": "multi-one.png",
            "file-multi-jpeg.dat": "multi-two.jpg",
        },
    )
    cases.append(("ready-multi-asset", multi_zip))

    citation_zip = zip_export(
        inputs / "citation-quarantine.zip",
        [citation_conversation("UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES")],
    )
    cases.append(("citation-quarantine", citation_zip))

    for label, source in cases:
        package = packages / label
        result = stage_export(source, DEFAULT_ID, package)
        if result["stager_status"] not in {"READY", "QUARANTINE"}:
            raise RuntimeError(f"Unexpected manual-surface outcome for {label}: {result}")
        records.append(
            {
                "label": label,
                "source_zip": str(source),
                "source_zip_sha256": sha256_file(source),
                "package": str(package),
                "manifest_sha256": sha256_file(package / "manifest.json"),
                "transcript_sha256": sha256_file(package / "transcript.md"),
                "stager_status": result["stager_status"],
                "asset_count": result["assets"]["copied_asset_count"],
                "citation_quarantine_count": len(
                    result["conversion"]["citation_quarantine"]["items"]
                ),
            }
        )

    missing_zip = zip_export(
        inputs / "missing-asset.zip",
        [asset_conversation()],
        original_names={"file-test.dat": "missing.png"},
    )
    missing_package = packages / "missing-asset"
    missing = stage_export(missing_zip, DEFAULT_ID, missing_package)
    if missing["stager_status"] != "REFUSED" or missing_package.exists():
        raise RuntimeError("Missing-asset manual surface did not fail closed")
    refusal_path = Path(str(missing_package) + ".refusal.json")
    records.append(
        {
            "label": "missing-asset-refusal",
            "source_zip": str(missing_zip),
            "source_zip_sha256": sha256_file(missing_zip),
            "refusal_record": str(refusal_path),
            "refusal_record_sha256": sha256_file(refusal_path),
            "stager_status": missing["stager_status"],
            "failure_categories": missing["failure_categories"],
            "transcript_package_created": missing["transcript_package_created"],
        }
    )

    human_fixtures = SURFACE_ROOT / "human-review-fixtures"
    human_fixtures.mkdir()
    optional_record = {
        "record_type": "safe_generic_optional_advisory_record",
        "schema_version": "1.0",
        "declared_result": "FAIL",
        "execution_performed": False,
        "technical_status_change_authorized": False,
    }
    optional_record_path = human_fixtures / "generic-advisory-record.json"
    write_new_json(optional_record_path, optional_record)
    optional_fixture = {
        "record_type": "safe_generic_optional_advisory_link_fixture",
        "schema_version": "1.0",
        "evidence_type": "generic_optional_advisory",
        "label": "Synthetic declared-fail separation fixture",
        "record_path": str(optional_record_path),
        "record_sha256": sha256_file(optional_record_path),
        "analyzed_source_sha256": records[0]["transcript_sha256"],
        "declared_result": "FAIL",
        "execution_performed": False,
        "technical_status_change_authorized": False,
    }
    optional_fixture_path = human_fixtures / "generic-optional-advisory-link.json"
    write_new_json(optional_fixture_path, optional_fixture)
    mismatch_fixture = {
        **optional_fixture,
        "label": "Synthetic mismatched-source advisory link",
        "analyzed_source_sha256": "f" * 64,
    }
    mismatch_fixture_path = (
        human_fixtures / "generic-optional-advisory-source-mismatch.json"
    )
    write_new_json(mismatch_fixture_path, mismatch_fixture)

    current_timestamp_fixture = {
        "record_type": "method_neutral_direct_session_record_review_fixture",
        "schema_version": "1.0",
        "review_method": "DIRECT_SESSION_RECORD_REVIEW",
        "timestamp_evidence": (
            "TIMESTAMP: Friday, July 24th, 2026 at 15:00:00 EDT (-04:00) - "
            "RFC 2822: Fri, 24 Jul 2026 15:00:00 -0400 - "
            "ISO 8601: 2026-07-24T19:00:00Z - UNIX TIMESTAMP: 1784919600"
        ),
        "representations_identify_same_instant": (
            int(datetime(2026, 7, 24, 19, 0, 0, tzinfo=timezone.utc).timestamp())
            == 1784919600
        ),
        "timestamp_convention_status": "CURRENT_BY_DIRECT_SESSION_RECORD_REVIEW",
        "application_prerequisite": False,
        "stager_status_change": False,
    }
    current_path = human_fixtures / "current-timestamp-review.json"
    write_new_json(current_path, current_timestamp_fixture)
    historical_timestamp_fixture = {
        **current_timestamp_fixture,
        "timestamp_evidence": (
            "TIMESTAMP: Friday, July 24th, 2026 at 15:00:00 EDT - "
            "RFC 2822: Fri, 24 Jul 2026 15:00:00 -0400 - "
            "ISO 8601: 2026-07-24T19:00:00Z - UNIX TIMESTAMP: 1784919600"
        ),
        "timestamp_convention_status": "NONCURRENT_FOR_NEW_OFFICIAL_CANDIDATE",
        "archive_acceptance_requested": False,
        "archive_block_reason": "NONCURRENT_TIMESTAMP_FOR_NEW_OFFICIAL_CANDIDATE",
    }
    historical_path = human_fixtures / "historical-timestamp-review.json"
    write_new_json(historical_path, historical_timestamp_fixture)
    draft_fixture = {
        "record_type": "method_neutral_incomplete_draft_review_fixture",
        "schema_version": "1.0",
        "technical_stager_status": "READY",
        "session_classification": "DRAFT",
        "protocol_review_status": "NOT_REVIEWED",
        "human_review_completeness": "REVIEW_INCOMPLETE",
        "archive_authorization_status": "NOT_AUTHORIZED",
    }
    draft_path = human_fixtures / "ready-but-draft-incomplete.json"
    write_new_json(draft_path, draft_fixture)

    existing_name_scope = human_fixtures / "existing-filename-scope"
    existing_name_scope.mkdir()
    collision_name = "2026-7-24 15-00-01-Synthetic_Phase_5_Fixture.md"
    (existing_name_scope / collision_name).write_text(
        "Synthetic existing-name collision fixture.\n", encoding="utf-8"
    )
    filename_fixture = {
        "record_type": "method_neutral_filename_derivation_and_uniqueness_fixture",
        "schema_version": "1.0",
        "source": "DIRECT_PROMPT_35_EASTERN_TIME_REVIEW",
        "month_name_reviewed": "July",
        "month_number_derived": datetime.strptime("July", "%B").month,
        "unique_case": {
            "prompt_35_eastern_timestamp": (
                "Friday, July 24th, 2026 at 15:00:00 EDT (-04:00)"
            ),
            "derived_candidate": (
                "2026-7-24 15-00-00-Synthetic_Phase_5_Fixture.md"
            ),
            "collision_detected": False,
            "uniqueness_status": "UNIQUE_WITHIN_SYNTHETIC_REVIEW_SCOPE",
            "automatic_filename_approval": False,
        },
        "collision_case": {
            "prompt_35_eastern_timestamp": (
                "Friday, July 24th, 2026 at 15:00:01 EDT (-04:00)"
            ),
            "derived_candidate": collision_name,
            "existing_replica_path": str(existing_name_scope / collision_name),
            "collision_detected": True,
            "archive_acceptance_requested": False,
            "block_reason": "FILENAME_COLLISION",
            "automatic_filename_approval": False,
        },
    }
    filename_path = human_fixtures / "filename-derivation-and-uniqueness.json"
    write_new_json(filename_path, filename_fixture)

    package_verifications = []
    for record in records:
        if "package" not in record:
            continue
        verified = verify_package_data(Path(record["package"]))
        package_verifications.append(
            {
                "label": record["label"],
                "package": record["package"],
                "status": "PASS",
                **verified,
            }
        )
    verification_record = {
        "record_type": "phase5_manual_surface_package_verification",
        "schema_version": "2.0",
        "verified_at_utc": utc_now(),
        "package_count": len(package_verifications),
        "pass_count": sum(
            row["status"] == "PASS" for row in package_verifications
        ),
        "source_bound_reconstruction_required": True,
        "deny_acl_required": True,
        "packages": package_verifications,
        "verifier_invoked": False,
    }
    write_new_json(SURFACE_ROOT / "PACKAGE_VERIFICATION.json", verification_record)

    summary = {
        "record_type": "phase5_manual_review_surface_inventory",
        "schema_version": "1.0",
        "created_at_utc": utc_now(),
        "fixture_authority": "SYNTHETIC_ONLY",
        "surface_count": len(records),
        "surfaces": records,
        "generic_optional_advisory_fixture": {
            "path": str(optional_fixture_path),
            "sha256": sha256_file(optional_fixture_path),
            "executed": False,
        },
        "method_neutral_human_review_fixtures": [
            {
                "path": str(path),
                "sha256": sha256_file(path),
            }
            for path in (
                current_path,
                historical_path,
                draft_path,
                mismatch_fixture_path,
                filename_path,
            )
        ],
        "package_verification": {
            "path": str(SURFACE_ROOT / "PACKAGE_VERIFICATION.json"),
            "sha256": sha256_file(SURFACE_ROOT / "PACKAGE_VERIFICATION.json"),
            "pass_count": verification_record["pass_count"],
            "package_count": verification_record["package_count"],
        },
        "official_export_used": False,
        "real_transcript_used": False,
        "spreadsheet_used": False,
        "network_used": False,
        "verifier_invoked": False,
    }
    write_new_json(SURFACE_ROOT / "SURFACE_INVENTORY.json", summary)
    print(json.dumps({"surface_count": len(records), "status": "PASS"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
