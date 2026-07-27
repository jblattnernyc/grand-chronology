#!/usr/bin/env python3
"""Run Phase 5 tests and write a no-overwrite structured evidence record."""

from __future__ import annotations

import argparse
import io
import json
import os
import platform
import re
import sys
import time
import unittest
from pathlib import Path
from typing import Any


APP_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = APP_ROOT / "src"
TEST_ROOT = APP_ROOT / "tests"
for entry in (SRC_ROOT, TEST_ROOT):
    if str(entry) not in sys.path:
        sys.path.insert(0, str(entry))

from gc_openai_export_stager.stager import (  # noqa: E402
    EVIDENCE_ROOT,
    STAGER_VERSION,
    decoder_identity,
    require_output_path,
    sha256_file,
    utc_now,
    write_new_json,
)


class EvidenceResult(unittest.TextTestResult):
    def __init__(self, *args: Any, **kwargs: Any):
        super().__init__(*args, **kwargs)
        self.records: list[dict[str, Any]] = []
        self._started: dict[str, float] = {}

    def startTest(self, test: unittest.TestCase) -> None:
        self._started[test.id()] = time.monotonic()
        super().startTest(test)

    def _record(
        self, test: unittest.TestCase, outcome: str, detail: str | None = None
    ) -> None:
        method = test.id().rsplit(".", 1)[-1]
        match = re.match(r"test_AT_(\d{3})_", method)
        self.records.append(
            {
                "test_id": test.id(),
                "method": method,
                "acceptance_id": f"AT-{match.group(1)}" if match else None,
                "outcome": outcome,
                "duration_seconds": round(
                    time.monotonic() - self._started.get(test.id(), time.monotonic()),
                    6,
                ),
                "detail": detail,
            }
        )

    def addSuccess(self, test: unittest.TestCase) -> None:
        super().addSuccess(test)
        self._record(test, "PASS")

    def addFailure(self, test: unittest.TestCase, err: Any) -> None:
        super().addFailure(test, err)
        self._record(test, "FAIL", self._exc_info_to_string(err, test))

    def addError(self, test: unittest.TestCase, err: Any) -> None:
        super().addError(test, err)
        self._record(test, "ERROR", self._exc_info_to_string(err, test))

    def addSkip(self, test: unittest.TestCase, reason: str) -> None:
        super().addSkip(test, reason)
        self._record(test, "SKIP", reason)


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser()
    result.add_argument("--output", type=Path, required=True)
    return result


def main() -> int:
    args = parser().parse_args()
    output = require_output_path(args.output, must_not_exist=True)
    stream = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(TEST_ROOT), pattern="test_*.py")
    started = time.monotonic()
    runner = unittest.TextTestRunner(
        stream=stream,
        verbosity=2,
        resultclass=EvidenceResult,
    )
    result: EvidenceResult = runner.run(suite)
    elapsed = round(time.monotonic() - started, 6)
    acceptance = sorted(
        (row for row in result.records if row["acceptance_id"]),
        key=lambda row: row["acceptance_id"],
    )
    observed_ids = [row["acceptance_id"] for row in acceptance]
    expected_ids = [f"AT-{index:03d}" for index in range(1, 50)]
    payload = {
        "record_type": "phase5_automated_test_evidence",
        "schema_version": "1.0",
        "recorded_at_utc": utc_now(),
        "stager_version": STAGER_VERSION,
        "runtime": {
            "python_executable": sys.executable,
            "python_version": platform.python_version(),
            "platform": platform.platform(),
            "pythonhashseed": os.environ.get("PYTHONHASHSEED"),
            "bytecode_disabled": os.environ.get("PYTHONDONTWRITEBYTECODE") == "1",
            "decoder": decoder_identity(),
        },
        "source_files": [
            {
                "path": path.relative_to(APP_ROOT).as_posix(),
                "sha256": sha256_file(path),
                "size_bytes": path.stat().st_size,
            }
            for path in sorted(
                [
                    *TEST_ROOT.glob("*.py"),
                    *(APP_ROOT / "src/gc_openai_export_stager").glob("*.py"),
                    APP_ROOT / "gc_openai_export_stager.py",
                ]
            )
        ],
        "summary": {
            "tests_run": result.testsRun,
            "passed": sum(row["outcome"] == "PASS" for row in result.records),
            "failures": len(result.failures),
            "errors": len(result.errors),
            "skipped": len(result.skipped),
            "elapsed_seconds": elapsed,
            "overall_outcome": "PASS" if result.wasSuccessful() else "FAIL",
            "acceptance_tests_executed": len(acceptance),
            "acceptance_tests_passed": sum(
                row["outcome"] == "PASS" for row in acceptance
            ),
            "at_050_reserved_for_final_preservation_comparison": True,
        },
        "acceptance_id_set_validation": {
            "expected": expected_ids,
            "observed": observed_ids,
            "exact_match": observed_ids == expected_ids,
        },
        "results": result.records,
        "unittest_transcript": stream.getvalue(),
        "verifier_invoked": False,
        "network_used": False,
        "protected_archive_or_spreadsheet_fixture_used": False,
    }
    write_new_json(output, payload)
    print(json.dumps(payload["summary"], indent=2, sort_keys=True))
    return 0 if result.wasSuccessful() and observed_ids == expected_ids else 1


if __name__ == "__main__":
    raise SystemExit(main())
