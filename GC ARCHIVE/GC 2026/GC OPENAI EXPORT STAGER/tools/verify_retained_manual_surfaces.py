#!/usr/bin/env python3
"""Reverify retained synthetic packages in their current filesystem state."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
if str(APP_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(APP_ROOT / "src"))

from gc_openai_export_stager.stager import (  # noqa: E402
    EVIDENCE_ROOT,
    require_output_path,
    utc_now,
    verify_package_data,
    write_new_json,
)


SURFACE_ROOT = EVIDENCE_ROOT / "manual-review-surfaces-final-v2"


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    return parser.parse_args()


def main() -> int:
    args = arguments()
    output = require_output_path(args.output, must_not_exist=True)
    packages = sorted(
        path for path in (SURFACE_ROOT / "packages").iterdir() if path.is_dir()
    )
    results = []
    for package in packages:
        results.append(
            {
                "label": package.name,
                "status": "PASS",
                **verify_package_data(package),
            }
        )
    record = {
        "record_type": "phase5_retained_manual_surface_current_state_verification",
        "schema_version": "1.0",
        "verified_at_utc": utc_now(),
        "surface_root": str(SURFACE_ROOT),
        "package_count": len(results),
        "pass_count": sum(row["status"] == "PASS" for row in results),
        "source_bound_reconstruction_required": True,
        "deny_acl_current_state_required": True,
        "results": results,
        "verifier_invoked": False,
    }
    write_new_json(output, record)
    print(
        json.dumps(
            {
                "package_count": record["package_count"],
                "pass_count": record["pass_count"],
                "status": "PASS",
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
