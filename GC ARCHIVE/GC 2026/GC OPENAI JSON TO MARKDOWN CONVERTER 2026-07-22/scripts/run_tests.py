#!/usr/bin/env python3
"""Run converter tests and save a machine-readable result."""

from __future__ import annotations

import io
import sys
import unittest
from pathlib import Path

from converter_core import WORKSPACE_ROOT, utc_now, write_json


def main() -> int:
    tests_dir = WORKSPACE_ROOT / "tests"
    stream = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(tests_dir), pattern="test_*.py")
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    record = {
        "run_at_utc": utc_now(),
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "skipped": len(result.skipped),
        "successful": result.wasSuccessful(),
        "output": stream.getvalue(),
    }
    write_json(WORKSPACE_ROOT / "results/test_results.json", record)
    print(stream.getvalue(), end="")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
