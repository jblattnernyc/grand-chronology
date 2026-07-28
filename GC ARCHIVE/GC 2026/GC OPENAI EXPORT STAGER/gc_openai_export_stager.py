#!/usr/bin/env python3
"""Local launcher for the Grand Chronology OpenAI Export Stager."""

from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "src"
if str(SOURCE) not in sys.path:
    sys.path.insert(0, str(SOURCE))

from gc_openai_export_stager.cli import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())

