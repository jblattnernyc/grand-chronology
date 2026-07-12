#!/usr/bin/env python3
"""Repository-local launcher for the Grand Chronology MCP server."""

from __future__ import annotations

import sys
from pathlib import Path


APP_DIR = Path(__file__).resolve().parent
SRC_DIR = APP_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from gc_mcp_server.server import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
