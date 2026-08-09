from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path


APP_DIR = Path(__file__).resolve().parents[1]
SOURCE_DIR = APP_DIR / "src"
REPOSITORY_LAUNCHER = APP_DIR / "run_gc_mcp_server.py"


class EntryPointTests(unittest.TestCase):
    def _run_help(self, command: list[str]) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["PYTHONPATH"] = str(SOURCE_DIR)
        return subprocess.run(
            command,
            cwd=APP_DIR,
            env=env,
            check=False,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def test_repository_launcher_help(self) -> None:
        result = self._run_help([sys.executable, str(REPOSITORY_LAUNCHER), "--help"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--transport {stdio,streamable-http,sse}", result.stdout)
        self.assertIn("Default: stdio", result.stdout)

    def test_package_module_help(self) -> None:
        result = self._run_help([sys.executable, "-m", "gc_mcp_server", "--help"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--transport {stdio,streamable-http,sse}", result.stdout)
        self.assertIn("Default: stdio", result.stdout)

    def test_console_script_declaration_is_unchanged(self) -> None:
        pyproject = (APP_DIR / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn(
            'gc-mcp-server = "gc_mcp_server.server:main"',
            pyproject,
        )


if __name__ == "__main__":
    unittest.main()
