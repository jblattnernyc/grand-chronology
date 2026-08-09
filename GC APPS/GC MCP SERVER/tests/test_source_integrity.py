from __future__ import annotations

import hashlib
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest import mock

from gc_mcp_server.errors import SessionNotFoundError, UnsupportedTranscriptError
from gc_mcp_server.source_integrity import SourceIntegrityChecker


class SourceIntegrityCheckerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.text_root = self.root / "GC TEXT FILES"
        self.transcript = self.text_root / "GC GPT-5.6" / "GC TEST" / "sample.md"
        self.transcript.parent.mkdir(parents=True)
        self.transcript.write_text("Synthetic transcript.\n", encoding="utf-8")
        self.checker = SourceIntegrityChecker(self.text_root)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def _metadata(self, **overrides: Any) -> dict[str, Any]:
        modified = datetime.fromtimestamp(self.transcript.stat().st_mtime, timezone.utc)
        values: dict[str, Any] = {
            "absolute_path": str(self.transcript),
            "relative_path": "GC GPT-5.6/GC TEST/sample.md",
            "indexed_at": "2026-08-09T12:00:00Z",
            "sha256": hashlib.sha256(self.transcript.read_bytes()).hexdigest(),
            "file_size_bytes": self.transcript.stat().st_size,
            "file_modified_at": modified.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        }
        values.update(overrides)
        return values

    def test_current(self) -> None:
        result = self.checker.check(self._metadata())
        self.assertEqual(result["status"], "current")
        self.assertTrue(result["content_current"])
        self.assertTrue(result["index_record_current"])

    def test_metadata_changed(self) -> None:
        result = self.checker.check(self._metadata(file_size_bytes=-1))
        self.assertEqual(result["status"], "metadata_changed")
        self.assertTrue(result["content_current"])
        self.assertFalse(result["index_record_current"])
        self.assertEqual(result["size_status"], "mismatch")

    def test_content_changed(self) -> None:
        result = self.checker.check(self._metadata(sha256="0" * 64))
        self.assertEqual(result["status"], "content_changed")
        self.assertEqual(result["checksum_status"], "mismatch")
        self.assertFalse(result["content_current"])

    def test_checksum_unavailable(self) -> None:
        result = self.checker.check(self._metadata(sha256=None))
        self.assertEqual(result["status"], "checksum_unavailable")
        self.assertEqual(result["checksum_status"], "indexed_checksum_missing")

    def test_missing(self) -> None:
        missing = self.text_root / "GC GPT-5.6" / "GC TEST" / "missing.md"
        result = self.checker.check(self._metadata(absolute_path=str(missing)))
        self.assertEqual(result["status"], "missing")

    def test_unreadable(self) -> None:
        with mock.patch(
            "gc_mcp_server.source_integrity._sha256_file",
            side_effect=OSError("synthetic unreadable source"),
        ):
            result = self.checker.check(self._metadata())
        self.assertEqual(result["status"], "unreadable")

    def test_outside_text_root(self) -> None:
        outside = self.root / "outside.md"
        outside.write_text("outside", encoding="utf-8")
        result = self.checker.check(self._metadata(absolute_path=str(outside)))
        self.assertEqual(result["status"], "outside_text_root")

    def test_safe_resolution_and_rejections(self) -> None:
        self.assertEqual(
            self.checker.resolve_session_path(self._metadata()),
            self.transcript.resolve(),
        )

        outside = self.root / "outside.md"
        outside.write_text("outside", encoding="utf-8")
        with self.assertRaisesRegex(UnsupportedTranscriptError, "outside GC TEXT FILES"):
            self.checker.resolve_session_path(self._metadata(absolute_path=str(outside)))

        missing = self.text_root / "GC GPT-5.6" / "GC TEST" / "missing.md"
        with self.assertRaisesRegex(SessionNotFoundError, "not found on disk"):
            self.checker.resolve_session_path(self._metadata(absolute_path=str(missing)))


if __name__ == "__main__":
    unittest.main()
