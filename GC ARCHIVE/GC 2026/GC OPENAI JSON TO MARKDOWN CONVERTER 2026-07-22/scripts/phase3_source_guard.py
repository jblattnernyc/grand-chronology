#!/usr/bin/env python3
"""Extend the preservation guard to cover the July 6 official export."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from converter_core import WORKSPACE_ROOT, sha256_file, utc_now, write_json, write_text
from source_guard import compare, snapshot


PRIOR_EXPORT_DIR = Path(
    "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
    "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
    "2026-07-06-14-53-30-0520ecb14eec4c2f8d92bd088c67c15b"
)
PRIOR_EXPORT_ZIP = Path(str(PRIOR_EXPORT_DIR) + ".zip")


def phase3_snapshot() -> dict:
    result = snapshot()
    files = result["files"]
    paths = [PRIOR_EXPORT_ZIP, *sorted(PRIOR_EXPORT_DIR.rglob("*"))]
    for path in paths:
        if path.is_file() and not path.is_symlink():
            stat = path.stat()
            files[str(path.resolve())] = {
                "size_bytes": stat.st_size,
                "sha256": sha256_file(path),
            }
    result["created_at_utc"] = utc_now()
    result["protected_file_count"] = len(files)
    result["phase3_additional_sources"] = {
        "prior_export_directory": str(PRIOR_EXPORT_DIR),
        "prior_export_zip": str(PRIOR_EXPORT_ZIP),
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["baseline", "check"])
    parser.add_argument(
        "--baseline",
        type=Path,
        default=WORKSPACE_ROOT / "results/phase3_source_preservation_baseline.json",
    )
    parser.add_argument(
        "--result",
        type=Path,
        default=WORKSPACE_ROOT / "results/phase3_source_preservation_check.json",
    )
    parser.add_argument(
        "--git-status",
        type=Path,
        default=WORKSPACE_ROOT / "results/phase3_git_status_baseline.txt",
    )
    args = parser.parse_args()
    current = phase3_snapshot()
    if args.command == "baseline":
        write_json(args.baseline, current)
        write_text(args.git_status, current["git_status"])
        print(
            json.dumps(
                {
                    "baseline_file_count": current["protected_file_count"],
                    "baseline": str(args.baseline.resolve()),
                },
                indent=2,
            )
        )
        return 0
    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    result = compare(baseline, current)
    result["phase3_prior_export_included"] = True
    write_json(args.result, result)
    print(json.dumps(result, indent=2))
    return 0 if result["preservation_check_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
