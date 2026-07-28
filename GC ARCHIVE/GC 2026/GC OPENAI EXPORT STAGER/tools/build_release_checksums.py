#!/usr/bin/env python3
"""Create the declared no-overwrite application release checksum inventory."""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = APP_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from gc_openai_export_stager.stager import sha256_file  # noqa: E402


DESTINATION = APP_ROOT / "RELEASE_CHECKSUMS.sha256"


def main() -> int:
    if DESTINATION.exists() or DESTINATION.is_symlink():
        raise FileExistsError(f"Refusing to overwrite release inventory: {DESTINATION}")
    rows = []
    for path in sorted(
        APP_ROOT.rglob("*"), key=lambda item: item.relative_to(APP_ROOT).as_posix()
    ):
        if (
            not path.is_file()
            or path.is_symlink()
            or "__pycache__" in path.parts
            or path.suffix == ".pyc"
            or path == DESTINATION
        ):
            continue
        rows.append(
            f"{sha256_file(path)}  {path.relative_to(APP_ROOT).as_posix()}"
        )
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=".RELEASE_CHECKSUMS.", suffix=".tmp", dir=APP_ROOT
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("\n".join(rows) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.link(temporary_name, DESTINATION)
    finally:
        Path(temporary_name).unlink(missing_ok=True)
    print(f"created {DESTINATION} with {len(rows)} entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
