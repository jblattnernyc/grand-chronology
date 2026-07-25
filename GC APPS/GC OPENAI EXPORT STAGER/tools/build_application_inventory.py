#!/usr/bin/env python3
"""Write a deterministic checksum inventory of the Phase 5 application."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = APP_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from gc_openai_export_stager.stager import (  # noqa: E402
    STAGER_VERSION,
    canonical_json_bytes,
    require_output_path,
    sha256_file,
    utc_now,
    write_new_json,
)


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = arguments()
    output = require_output_path(args.output, must_not_exist=True)
    files = []
    symlinks = []
    for path in sorted(APP_ROOT.rglob("*"), key=lambda item: item.relative_to(APP_ROOT).as_posix()):
        relative = path.relative_to(APP_ROOT).as_posix()
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        if path.is_symlink():
            symlinks.append({"path": relative, "target": str(path.readlink())})
        elif path.is_file():
            files.append(
                {
                    "path": relative,
                    "size_bytes": path.stat().st_size,
                    "sha256": sha256_file(path),
                }
            )
    digest = hashlib.sha256(canonical_json_bytes(files)).hexdigest()
    payload = {
        "record_type": "phase5_stager_application_source_inventory",
        "schema_version": "1.0",
        "created_at_utc": utc_now(),
        "stager_version": STAGER_VERSION,
        "application_root": str(APP_ROOT),
        "file_count": len(files),
        "symlink_count": len(symlinks),
        "application_inventory_sha256": digest,
        "files": files,
        "symlinks": symlinks,
    }
    write_new_json(output, payload)
    print(
        json.dumps(
            {
                "file_count": len(files),
                "symlink_count": len(symlinks),
                "application_inventory_sha256": digest,
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
