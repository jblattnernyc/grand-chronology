#!/usr/bin/env python3
"""Assemble all 50 effective Phase 5 acceptance outcomes."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = APP_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from gc_openai_export_stager.stager import (  # noqa: E402
    EVIDENCE_ROOT,
    STAGER_VERSION,
    load_json,
    require_output_path,
    sha256_file,
    utc_now,
    write_new_json,
)


PHASE4B_IDS = {
    "AT-036",
    "AT-037",
    "AT-038",
    "AT-039",
    "AT-040",
    "AT-043",
    "AT-046",
}


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--automated-evidence", type=Path, required=True)
    parser.add_argument("--preservation-comparison", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = arguments()
    output = require_output_path(args.output, must_not_exist=True)
    automated = load_json(args.automated_evidence)
    preservation = load_json(args.preservation_comparison)
    by_id = {
        row["acceptance_id"]: row
        for row in automated["results"]
        if row.get("acceptance_id")
    }
    final_surface_inventory = (
        EVIDENCE_ROOT / "manual-review-surfaces-final-v2/SURFACE_INVENTORY.json"
    )
    final_manual_inspection = EVIDENCE_ROOT / "MANUAL_SURFACE_INSPECTION_FINAL_V2.md"
    phase4b_manual_ids = {
        "AT-036",
        "AT-037",
        "AT-038",
        "AT-039",
        "AT-040",
        "AT-041",
        "AT-042",
        "AT-043",
        "AT-046",
    }
    rows = []
    for index in range(1, 50):
        identifier = f"AT-{index:03d}"
        source = by_id.get(identifier)
        supplemental = []
        if identifier in phase4b_manual_ids:
            for path in (final_surface_inventory, final_manual_inspection):
                if path.is_file():
                    supplemental.append(
                        {
                            "path": str(path),
                            "sha256": sha256_file(path),
                        }
                    )
        evidence_complete = source is not None and source["outcome"] == "PASS"
        if identifier in phase4b_manual_ids:
            evidence_complete = evidence_complete and len(supplemental) == 2
        rows.append(
            {
                "acceptance_id": identifier,
                "effective_authority": (
                    "PHASE_4B_DELTA"
                    if identifier in PHASE4B_IDS
                    else "UNCHANGED_PHASE_4_OUTCOME"
                ),
                "outcome": source["outcome"] if source else "MISSING",
                "test_method": source["method"] if source else None,
                "duration_seconds": source["duration_seconds"] if source else None,
                "evidence": {
                    "automated_test_record": str(
                        args.automated_evidence.resolve()
                    ),
                    "automated_test_record_sha256": sha256_file(
                        args.automated_evidence
                    ),
                    "test_id": source["test_id"] if source else None,
                    "supplemental_records": supplemental,
                },
                "evidence_sufficiency_status": (
                    "VERIFIED_IDENTIFIER_SPECIFIC_EVIDENCE"
                    if evidence_complete
                    else "INSUFFICIENT_OR_MISSING_EVIDENCE"
                ),
                "skipped": source is not None and source["outcome"] == "SKIP",
            }
        )
    preservation_pass = (
        preservation.get("overall_outcome") == "PASS"
        and preservation.get("protected_entries_changed") == 0
        and preservation.get("protected_entries_missing") == 0
        and preservation.get("protected_entries_added_unexpectedly") == 0
    )
    rows.append(
        {
            "acceptance_id": "AT-050",
            "effective_authority": "UNCHANGED_PHASE_4_OUTCOME",
            "outcome": "PASS" if preservation_pass else "FAIL",
            "test_method": "final_protected_source_hash_comparison",
            "duration_seconds": None,
            "evidence": {
                "preservation_comparison": str(
                    args.preservation_comparison.resolve()
                ),
                "preservation_comparison_sha256": sha256_file(
                    args.preservation_comparison
                ),
            },
            "evidence_sufficiency_status": (
                "VERIFIED_IDENTIFIER_SPECIFIC_EVIDENCE"
                if preservation_pass
                else "INSUFFICIENT_OR_MISSING_EVIDENCE"
            ),
            "skipped": False,
        }
    )
    payload = {
        "record_type": "phase5_fifty_outcome_effective_acceptance_report",
        "schema_version": "1.0",
        "recorded_at_utc": utc_now(),
        "stager_version": STAGER_VERSION,
        "authority": "SUPERSEDING_PHASE5_AUTHORIZATION_APPROVED_AS_WRITTEN",
        "phase4b_delta_applied_only_to": sorted(PHASE4B_IDS),
        "phase4_outcomes_retained_unchanged_count": 43,
        "summary": {
            "effective_acceptance_outcomes": len(rows),
            "passed": sum(row["outcome"] == "PASS" for row in rows),
            "failed": sum(row["outcome"] == "FAIL" for row in rows),
            "missing": sum(row["outcome"] == "MISSING" for row in rows),
            "skipped": sum(row["skipped"] for row in rows),
            "production_go_for_phase5_implementation": (
                len(rows) == 50
                and all(
                    row["outcome"] == "PASS"
                    and row["evidence_sufficiency_status"]
                    == "VERIFIED_IDENTIFIER_SPECIFIC_EVIDENCE"
                    for row in rows
                )
            ),
            "operational_adoption_authorized": False,
            "live_pilot_authorized": False,
            "archive_placement_authorized": False,
        },
        "effective_acceptance_outcomes": rows,
        "verifier_invoked": False,
    }
    write_new_json(output, payload)
    print(json.dumps(payload["summary"], indent=2, sort_keys=True))
    return 0 if payload["summary"]["production_go_for_phase5_implementation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
