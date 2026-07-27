#!/usr/bin/env python3
"""Run the audit test suite and record a machine-readable result."""

from __future__ import annotations

import io
import sys
import unittest
from datetime import datetime, timezone

from fidelity_core import AUDIT_ROOT, write_json


def main() -> None:
    stream = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(AUDIT_ROOT / "tests"))
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    artifact = {
        "run_at_utc": datetime.now(timezone.utc).isoformat(),
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "skipped": len(result.skipped),
        "successful": result.wasSuccessful(),
        "output": stream.getvalue(),
    }
    write_json(AUDIT_ROOT / "results/TEST_RESULTS.json", artifact)
    print(stream.getvalue())
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()

