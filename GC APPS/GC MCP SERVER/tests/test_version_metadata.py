from __future__ import annotations

import re
import unittest
from pathlib import Path

from gc_mcp_server import __version__


APP_DIR = Path(__file__).resolve().parents[1]


class VersionMetadataTests(unittest.TestCase):
    def test_component_version_and_runtime_pin_are_synchronized(self) -> None:
        pyproject = (APP_DIR / "pyproject.toml").read_text(encoding="utf-8")
        requirements = (APP_DIR / "requirements.txt").read_text(encoding="utf-8")

        project_version = re.search(r'^version = "([^"]+)"$', pyproject, re.MULTILINE)
        self.assertIsNotNone(project_version)
        assert project_version is not None
        self.assertEqual(project_version.group(1), __version__)
        self.assertEqual(__version__, "0.4.0")
        self.assertIn('dependencies = ["mcp==1.28.1"]', pyproject)
        self.assertEqual(requirements.strip(), "mcp==1.28.1")


if __name__ == "__main__":
    unittest.main()
