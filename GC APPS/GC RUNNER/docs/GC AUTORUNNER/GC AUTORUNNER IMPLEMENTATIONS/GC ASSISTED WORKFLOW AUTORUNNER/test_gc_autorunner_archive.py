from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from gc_autorunner_archive import (
    build_archive_report,
    build_spreadsheet_metadata,
    build_verifier_command,
    extract_transcript_metadata,
    format_command,
    validate_timestamp_filename,
)
from gc_autorunner_core import SessionState


TRANSCRIPT_SNIPPET = """
## User

[BIG BANG]

AI-GENERATED TITLE: "Big Bang Explained"

ASSISTANT: ChatGPT (GPT-5.4 Thinking - Extended Thinking)

DEVELOPER: OpenAI

USER: John Blattner

TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 UTC (+00:00) - RFC 2822: Thu, 01 Jan 2026 04:12:29 +0000 - ISO 8601: 2026-01-01T04:12:29.940000Z - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?
"""


class GrandChronologyAutorunnerArchiveTests(unittest.TestCase):
    def test_timestamp_filename_validation_accepts_project_convention(self) -> None:
        result = validate_timestamp_filename("2026-1-1 4-12-29-Big_Bang.md")
        self.assertTrue(result.is_valid, result)
        self.assertEqual(result.timestamp_prefix, "2026-1-1 4-12-29")
        self.assertEqual(result.topic_slug, "Big_Bang")

    def test_timestamp_filename_validation_rejects_non_timestamp_name(self) -> None:
        result = validate_timestamp_filename("Big Bang.md")
        self.assertFalse(result.is_valid)
        self.assertIn("YYYY-M-D", result.errors[0])

    def test_timestamp_filename_validation_rejects_invalid_datetime(self) -> None:
        result = validate_timestamp_filename("2026-13-1 4-12-29-Big_Bang.md")
        self.assertFalse(result.is_valid)
        self.assertIn("not a valid date/time", result.errors[0])

    def test_extract_transcript_metadata_from_prompt35_block(self) -> None:
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "2026-1-1 4-12-29-Big_Bang.md"
            path.write_text(TRANSCRIPT_SNIPPET, encoding="utf-8")

            metadata = extract_transcript_metadata(path)
            self.assertEqual(metadata.conversation_title, "BIG BANG")
            self.assertEqual(metadata.ai_generated_title, "Big Bang Explained")
            self.assertEqual(metadata.timestamp_iso_8601, "2026-01-01T04:12:29.940000Z")

    def test_spreadsheet_metadata_prefers_transcript_metadata(self) -> None:
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "2026-1-1 4-12-29-Big_Bang.md"
            path.write_text(TRANSCRIPT_SNIPPET, encoding="utf-8")
            state = SessionState(
                conversation_title="STATE TITLE",
                topic="the Big Bang",
                ai_generated_title="State Title",
            )

            metadata = build_spreadsheet_metadata(state, path)
            self.assertEqual(metadata.conversation_title, "BIG BANG")
            self.assertEqual(metadata.ai_generated_title, "Big Bang Explained")
            self.assertEqual(metadata.filename, path.name)
            self.assertIn("Conversation Title\tDate/Time", metadata.to_tsv())

    def test_archive_report_identifies_transcript_under_topic_directory(self) -> None:
        with TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            topic_dir = root / "GC TEXT FILES" / "GC GPT-5.2" / "GC COSMOLOGY"
            topic_dir.mkdir(parents=True)
            transcript = topic_dir / "2026-1-1 4-12-29-Big_Bang.md"
            transcript.write_text(TRANSCRIPT_SNIPPET, encoding="utf-8")

            report = build_archive_report(
                SessionState(topic="the Big Bang"),
                transcript_path=transcript,
                topic_directory=topic_dir,
                project_root=root,
            )
            self.assertFalse(report.errors)
            self.assertTrue(report.transcript_under_gc_text_files)
            self.assertTrue(report.transcript_under_topic_directory)
            self.assertTrue(report.checklist_updates["markdown_exported"])
            self.assertTrue(report.checklist_updates["filename_timestamped"])
            self.assertTrue(report.checklist_updates["transcript_moved"])

    def test_archive_report_flags_topic_directory_outside_gc_text_files(self) -> None:
        with TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            topic_dir = root / "outside"
            topic_dir.mkdir()
            transcript = topic_dir / "2026-1-1 4-12-29-Big_Bang.md"
            transcript.write_text(TRANSCRIPT_SNIPPET, encoding="utf-8")

            report = build_archive_report(
                SessionState(topic="the Big Bang"),
                transcript_path=transcript,
                topic_directory=topic_dir,
                project_root=root,
            )
            self.assertIn("Topic directory must be under GC TEXT FILES.", report.errors)

    def test_verifier_command_points_to_verifier_script(self) -> None:
        command = build_verifier_command(project_root=Path("/tmp/example"))
        self.assertEqual(command[0], "python3")
        self.assertEqual(command[1], "/tmp/example/GC APPS/GC VERIFIER/gc_verify_v2.py")
        self.assertIn("'/tmp/example/GC APPS/GC VERIFIER/gc_verify_v2.py'", format_command(command))


if __name__ == "__main__":
    unittest.main()
