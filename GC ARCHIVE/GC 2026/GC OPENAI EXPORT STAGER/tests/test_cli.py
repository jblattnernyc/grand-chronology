"""End-to-end tests for the reduced four-command local CLI."""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
for entry in (APP_ROOT / "src", Path(__file__).resolve().parent):
    if str(entry) not in sys.path:
        sys.path.insert(0, str(entry))

from fixture_factory import DEFAULT_ID, simple_zip  # noqa: E402
from gc_openai_export_stager.cli import build_parser  # noqa: E402
from gc_openai_export_stager import stager as stager_module  # noqa: E402
from gc_openai_export_stager.stager import EVIDENCE_ROOT, StagerError  # noqa: E402


CLI_ROOT = EVIDENCE_ROOT / "test-runs" / "cli"
LAUNCHER = APP_ROOT / "gc_openai_export_stager.py"


def remove_owned_tree(root: Path) -> None:
    if not root.exists():
        return
    for path in [root, *root.rglob("*")]:
        if not path.is_symlink():
            try:
                stager_module._clear_acl(path)
            except StagerError:
                pass
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if not path.is_symlink():
            if (
                path.is_file()
                and hasattr(os, "chflags")
                and hasattr(stat, "UF_IMMUTABLE")
            ):
                os.chflags(path, path.stat().st_flags & ~stat.UF_IMMUTABLE)
            path.chmod(0o700 if path.is_dir() else 0o600)
    root.chmod(0o700)
    shutil.rmtree(root)


class StagerCliTests(unittest.TestCase):
    def setUp(self) -> None:
        CLI_ROOT.mkdir(parents=True, exist_ok=True)
        self.root = Path(tempfile.mkdtemp(prefix="case-", dir=CLI_ROOT)).resolve()
        self.environment = os.environ.copy()
        self.environment["PYTHONDONTWRITEBYTECODE"] = "1"

    def tearDown(self) -> None:
        remove_owned_tree(self.root)

    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-B", str(LAUNCHER), *arguments],
            cwd=APP_ROOT,
            env=self.environment,
            text=True,
            capture_output=True,
            check=False,
            timeout=30,
        )

    def test_parser_exposes_exact_reduced_command_set(self) -> None:
        parser = build_parser()
        subparsers = next(
            action
            for action in parser._actions
            if action.__class__.__name__ == "_SubParsersAction"
        )
        self.assertEqual(
            set(subparsers.choices),
            {"inspect", "stage", "verify-package", "prepare-review"},
        )

    def test_cli_full_local_evidence_flow(self) -> None:
        source = simple_zip(self.root / "source.zip")
        inspection = self.root / "inspection.json"
        package = self.root / "package"
        verification = self.root / "verification.json"
        review = self.root / "review.json"

        commands = [
            (
                "inspect",
                "--source-zip",
                str(source),
                "--conversation-id",
                DEFAULT_ID,
                "--record",
                str(inspection),
            ),
            (
                "stage",
                "--source-zip",
                str(source),
                "--conversation-id",
                DEFAULT_ID,
                "--package-dir",
                str(package),
            ),
            (
                "verify-package",
                "--package-dir",
                str(package),
                "--record",
                str(verification),
            ),
            (
                "prepare-review",
                "--package-dir",
                str(package),
                "--record",
                str(review),
            ),
        ]
        for command in commands:
            with self.subTest(command=command[0]):
                completed = self.run_cli(*command)
                self.assertEqual(completed.returncode, 0, completed.stderr)
                json.loads(completed.stdout)

        self.assertEqual(
            json.loads(inspection.read_text(encoding="utf-8"))["stager_status"],
            "NOT_STAGED",
        )
        self.assertEqual(
            json.loads((package / "manifest.json").read_text(encoding="utf-8"))[
                "stager_status"
            ],
            "READY",
        )
        self.assertEqual(
            json.loads(verification.read_text(encoding="utf-8"))["status"], "PASS"
        )
        review_record = json.loads(review.read_text(encoding="utf-8"))
        self.assertEqual(
            review_record["manual_review_completeness"]["status"],
            "REVIEW_INCOMPLETE",
        )
        self.assertFalse(review_record["acceptance_request"]["requested"])

    def test_cli_refusal_returns_nonzero_without_package(self) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        completed = self.run_cli(
            "stage",
            "--source-zip",
            str(source),
            "--conversation-id",
            "absent",
            "--package-dir",
            str(package),
        )
        self.assertEqual(completed.returncode, 2)
        self.assertFalse(package.exists())
        summary = json.loads(completed.stdout)
        self.assertEqual(summary["stager_status"], "REFUSED")


if __name__ == "__main__":
    unittest.main(verbosity=2)
