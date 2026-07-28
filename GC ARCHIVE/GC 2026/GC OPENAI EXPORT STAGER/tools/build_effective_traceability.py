#!/usr/bin/env python3
"""Build the 50-requirement effective Phase 5 traceability report."""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path
from typing import Any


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


PHASE_ROOT = EVIDENCE_ROOT.parent
BASE_REQUIREMENTS = PHASE_ROOT / "PHASE 4 INTEGRATION DESIGN/requirements.json"
DELTA_REQUIREMENTS = (
    PHASE_ROOT
    / "PHASE 4B VERIFIER OPTIONALITY ALIGNMENT/REQUIREMENTS_DELTA.json"
)

TEST_MAP = {
    "REQ-ID-001": ["AT-001", "AT-002", "AT-003"],
    "REQ-ID-002": ["AT-001", "AT-036", "AT-039", "AT-043"],
    "REQ-EXP-001": ["AT-004", "AT-049"],
    "REQ-EXP-002": ["AT-004", "AT-005", "AT-006", "AT-050"],
    "REQ-EXP-003": ["AT-006", "AT-050"],
    "REQ-SEL-001": ["AT-001", "AT-002", "AT-003"],
    "REQ-PKG-001": ["AT-031", "AT-032"],
    "REQ-PKG-002": ["AT-007", "AT-010", "AT-018"],
    "REQ-PKG-003": ["AT-004", "AT-006", "AT-017", "AT-046"],
    "REQ-CIT-001": ["AT-010", "AT-011", "AT-012", "AT-013", "AT-014", "AT-015"],
    "REQ-CIT-002": ["AT-010", "AT-011", "AT-012", "AT-013", "AT-014", "AT-015"],
    "REQ-CIT-003": ["AT-010", "AT-011", "AT-012", "AT-013", "AT-014", "AT-015"],
    "REQ-CIT-004": ["AT-016"],
    "REQ-CIT-005": ["AT-010", "AT-015", "AT-044"],
    "REQ-AST-001": ["AT-018"],
    "REQ-AST-002": ["AT-019"],
    "REQ-AST-003": ["AT-020"],
    "REQ-AST-004": ["AT-021"],
    "REQ-AST-005": ["AT-022"],
    "REQ-AST-006": ["AT-017", "AT-023", "AT-024", "AT-025", "AT-026", "AT-027"],
    "REQ-AST-007": ["AT-017", "AT-018", "AT-027"],
    "REQ-FID-001": ["AT-007", "AT-008", "AT-009", "AT-028", "AT-030"],
    "REQ-VER-001": ["AT-036", "AT-037", "AT-038"],
    "REQ-VER-002": ["AT-036", "AT-037"],
    "REQ-VER-003": ["AT-039", "AT-040"],
    "REQ-QLT-001": ["AT-037", "AT-039", "AT-040"],
    "REQ-REV-001": ["AT-036", "AT-039", "AT-040", "AT-041", "AT-042", "AT-043"],
    "REQ-NAME-001": ["AT-041"],
    "REQ-CLASS-001": ["AT-040", "AT-042"],
    "REQ-AUTH-001": ["AT-044"],
    "REQ-AUTH-002": ["AT-045"],
    "REQ-ARC-001": ["AT-031", "AT-044"],
    "REQ-ARC-002": ["AT-047", "AT-048", "AT-050"],
    "REQ-RET-001": ["AT-004", "AT-006", "AT-046"],
    "REQ-RET-002": ["AT-036", "AT-037", "AT-038", "AT-046"],
    "REQ-RET-003": ["AT-006"],
    "REQ-RET-004": ["AT-007", "AT-046"],
    "REQ-COR-001": ["AT-047", "AT-048"],
    "REQ-COR-002": ["AT-048"],
    "REQ-SCH-001": ["AT-029"],
    "REQ-GRD-001": ["AT-033", "AT-034", "AT-035", "AT-044", "AT-045"],
    "REQ-APP-001": ["AT-036", "AT-037", "AT-038", "AT-043"],
    "REQ-APP-002": ["AT-050"],
    "REQ-APP-003": ["AT-036", "AT-037", "AT-038", "AT-050"],
    "REQ-OPS-001": ["AT-044", "AT-049"],
    "REQ-RBK-001": ["AT-031", "AT-032", "AT-050"],
    "REQ-RBK-002": ["AT-047", "AT-048"],
    "REQ-TST-001": [f"AT-{index:03d}" for index in range(1, 51)],
    "REQ-AUD-001": ["AT-004", "AT-031", "AT-032", "AT-046"],
    "REQ-EXT-001": ["AT-049"],
}

IMPLEMENTATION_MAP = {
    "conversation_identity": ["stager.py:select_exact_conversation", "prepare-review"],
    "official_export": ["stager.py:extracted_export", "stager.py:source_record"],
    "selection": ["stager.py:select_exact_conversation"],
    "atomic_packaging": ["stager.py:stage_export", "stager.py:_rename_noreplace"],
    "status_model": ["stager.py:_status_from_conversion", "status-separation specification"],
    "manifest": ["stager.py:stage_export manifest construction", "versioned manifest schema"],
    "citations": ["converter_core.py:render_citations", "stager.py:_status_from_conversion"],
    "assets": ["stager.py:_copy_and_validate_assets", "stager.py:decode_image_fully"],
    "content_fidelity": ["converter_core.py:validate_rendered_markdown", "stager.py:_status_from_conversion"],
    "verifier": ["generic optional-advisory separation; no Verifier interface"],
    "verifier_handoff": ["generic optional-advisory separation; no Verifier interface"],
    "scholarly_quality": ["USER_GUIDE.md: status separation"],
    "manual_review": ["stager.py:prepare_review", "stager.py:review_completeness"],
    "timestamp": ["method-neutral human-review fields and AT-039/AT-040"],
    "filename": ["prepare-review human field; no automatic approval"],
    "topic_classification": ["prepare-review human field; UNDECIDED default"],
    "authorization": ["stager.py:require_output_path", "prepare-review acceptance template"],
    "archive_placement": ["prohibited Phase 5 boundary; additive simulation only"],
    "archive_immutability": ["immutable packages; additive reconciliation and correction"],
    "retention": ["manifest.json contract", "PACKAGE_CHECKSUMS.sha256 contract"],
    "corrections": ["stager.py:build_additive_correction_relationship"],
    "schema_regression": ["stager.py:compare_schema_profile"],
    "write_guards": ["stager.py:require_output_path"],
    "application_architecture": ["cli.py four-command surface", "AGENTS.md"],
    "runner": ["Runner protected and unchanged; Phase 5 owns no Runner changes"],
    "superpower_retirement": ["Phase 5 non-adoption boundary"],
    "rollback": ["atomic no-overwrite package construction", "additive reconciliation"],
    "recovery": ["additive reconciliation; protected sources unchanged"],
    "acceptance_testing": ["tests/test_acceptance.py", "tests/test_unit.py", "tests/test_cli.py"],
    "audit_record": ["lifecycle.ndjson", "manifest and refusal records"],
    "external_actions": ["local-only implementation and AT-049 static scan"],
}


def effective_requirements() -> list[dict[str, Any]]:
    base = load_json(BASE_REQUIREMENTS)["requirements"]
    deltas = {
        row["requirement_id"]: row
        for row in load_json(DELTA_REQUIREMENTS)["requirement_deltas"]
    }
    result: list[dict[str, Any]] = []
    for item in base:
        effective = copy.deepcopy(item)
        delta = deltas.get(item["requirement_id"])
        if delta:
            for field in (
                "statement",
                "responsible_component_or_role",
                "acceptance_criterion",
                "failure_or_quarantine_behavior",
                "authorization_stage",
            ):
                effective_value = delta.get(f"effective_{field}")
                if effective_value is not None:
                    effective[field] = effective_value
            effective["phase4b_treatment"] = delta["treatment"]
            effective["phase4b_applied"] = True
        else:
            effective["phase4b_treatment"] = "UNCHANGED"
            effective["phase4b_applied"] = False
        result.append(effective)
    return result


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--acceptance-report", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = arguments()
    output = require_output_path(args.output, must_not_exist=True)
    acceptance = load_json(args.acceptance_report)
    outcomes = {
        row["acceptance_id"]: {
            "outcome": row["outcome"],
            "evidence_sufficiency_status": row.get(
                "evidence_sufficiency_status", "MISSING"
            ),
        }
        for row in acceptance["effective_acceptance_outcomes"]
    }
    requirements = effective_requirements()
    rows: list[dict[str, Any]] = []
    for requirement in requirements:
        identifier = requirement["requirement_id"]
        tests = TEST_MAP[identifier]
        test_outcomes = {
            test: outcomes.get(
                test,
                {
                    "outcome": "MISSING",
                    "evidence_sufficiency_status": "MISSING",
                },
            )
            for test in tests
        }
        passed = all(
            value["outcome"] == "PASS"
            and value["evidence_sufficiency_status"]
            == "VERIFIED_IDENTIFIER_SPECIFIC_EVIDENCE"
            for value in test_outcomes.values()
        )
        policy_area = requirement["policy_area"]
        rows.append(
            {
                "requirement_id": identifier,
                "policy_area": policy_area,
                "effective_statement": requirement["statement"],
                "effective_acceptance_criterion": requirement["acceptance_criterion"],
                "phase4b_applied": requirement["phase4b_applied"],
                "phase4b_treatment": requirement["phase4b_treatment"],
                "implementation_surfaces": IMPLEMENTATION_MAP.get(
                    policy_area, ["documented Phase 5 boundary and acceptance evidence"]
                ),
                "acceptance_tests": tests,
                "acceptance_test_outcomes": test_outcomes,
                "phase5_status": (
                    "SATISFIED_WITHIN_AUTHORIZED_PHASE5_SCOPE"
                    if passed
                    else "NOT_SATISFIED"
                ),
                "separate_authorization_still_required": requirement[
                    "separate_authorization_required"
                ],
                "authorization_stage": requirement["authorization_stage"],
            }
        )
    payload = {
        "record_type": "phase5_effective_requirement_traceability_report",
        "schema_version": "1.0",
        "recorded_at_utc": utc_now(),
        "stager_version": STAGER_VERSION,
        "authority": "SUPERSEDING_PHASE5_AUTHORIZATION_APPROVED_AS_WRITTEN",
        "base_requirements": {
            "path": str(BASE_REQUIREMENTS),
            "sha256": sha256_file(BASE_REQUIREMENTS),
        },
        "phase4b_delta": {
            "path": str(DELTA_REQUIREMENTS),
            "sha256": sha256_file(DELTA_REQUIREMENTS),
            "applied_only_to_nine_identified_requirements": True,
        },
        "acceptance_report": {
            "path": str(args.acceptance_report.resolve()),
            "sha256": sha256_file(args.acceptance_report),
        },
        "summary": {
            "effective_requirement_count": len(rows),
            "satisfied_within_phase5_scope": sum(
                row["phase5_status"]
                == "SATISFIED_WITHIN_AUTHORIZED_PHASE5_SCOPE"
                for row in rows
            ),
            "not_satisfied": sum(
                row["phase5_status"] == "NOT_SATISFIED" for row in rows
            ),
            "phase4b_modified_requirements": sum(
                row["phase4b_applied"] for row in rows
            ),
            "unchanged_requirements": sum(
                not row["phase4b_applied"] for row in rows
            ),
            "operational_adoption_claimed": False,
            "archive_authorization_claimed": False,
        },
        "requirements": rows,
        "verifier_invoked": False,
    }
    write_new_json(output, payload)
    print(json.dumps(payload["summary"], indent=2, sort_keys=True))
    return 0 if len(rows) == 50 and payload["summary"]["not_satisfied"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
