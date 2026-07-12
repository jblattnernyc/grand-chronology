from __future__ import annotations

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from gc_autorunner import main
from gc_autorunner_core import SessionState, load_session_state, save_session_state


TRANSCRIPT_SNIPPET = """
## User

[BIG BANG]

AI-GENERATED TITLE: "Big Bang Explained"

ASSISTANT: ChatGPT (GPT-5.4 Thinking - Extended Thinking)

DEVELOPER: OpenAI

USER: John Blattner

TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 UTC (+00:00) - RFC 2822: Thu, 01 Jan 2026 04:12:29 +0000 - ISO 8601: 2026-01-01T04:12:29.940000Z - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?

## Assistant

Summary placeholder.
"""


def run_cli(args: list[str]) -> tuple[int, str, str]:
    stdout = io.StringIO()
    stderr = io.StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        code = main(args)
    return code, stdout.getvalue(), stderr.getvalue()


class GrandChronologyAutorunnerCliTests(unittest.TestCase):
    def test_no_save_avoids_writing_state_file(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--state-path",
                    str(state_path),
                    "--no-save",
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Prompt 1/35", stdout)
            self.assertFalse(state_path.exists())

    def test_metadata_options_populate_saved_state(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, _stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--conversation-title",
                    "BIG BANG",
                    "--ai-generated-title",
                    "Big Bang Explained",
                    "--assistant-name",
                    "ChatGPT",
                    "--developer-name",
                    "OpenAI",
                    "--state-path",
                    str(state_path),
                ]
            )
            self.assertEqual(code, 0, stderr)

            state = load_session_state(state_path)
            self.assertEqual(state.topic, "the Big Bang")
            self.assertEqual(state.conversation_title, "BIG BANG")
            self.assertEqual(state.ai_generated_title, "Big Bang Explained")
            self.assertEqual(state.developer_name, "OpenAI")

    def test_set_index_35_renders_prompt35_warning_for_incomplete_metadata(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--set-index",
                    "35",
                    "--state-path",
                    str(state_path),
                    "--no-save",
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Prompt 35/35: Metadata Block", stdout)
            self.assertIn("Prompt #35 metadata validation: WARNING", stdout)
            self.assertIn("AI-GENERATED TITLE", stdout)

    def test_validate_prompt35_reports_pass_for_complete_metadata(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--conversation-title",
                    "BIG BANG",
                    "--ai-generated-title",
                    "Big Bang Explained",
                    "--set-index",
                    "35",
                    "--validate-prompt35",
                    "--state-path",
                    str(state_path),
                    "--no-save",
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Prompt #35 metadata validation: PASS", stdout)

    def test_mark_complete_advances_and_saves_progress(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, _stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--state-path",
                    str(state_path),
                ]
            )
            self.assertEqual(code, 0, stderr)

            code, stdout, stderr = run_cli(["--state-path", str(state_path), "--mark-complete"])
            self.assertEqual(code, 0, stderr)
            self.assertIn("Marked prompt 1 complete.", stdout)

            state = load_session_state(state_path)
            self.assertTrue(state.asked[0])
            self.assertEqual(state.current_index, 1)

    def test_list_checklist_items_does_not_write_state_file(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, stdout, stderr = run_cli(
                ["--state-path", str(state_path), "--list-checklist-items"]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("prompt_35_completed", stdout)
            self.assertIn("verifier_result_reviewed", stdout)
            self.assertFalse(state_path.exists())

    def test_show_checklist_renders_archival_items(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--show-checklist",
                    "--state-path",
                    str(state_path),
                    "--no-save",
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Post-Session Archival Checklist", stdout)
            self.assertIn("Chat exported as Markdown", stdout)
            self.assertIn("This checklist is advisory", stdout)

    def test_check_and_uncheck_checklist_item_persist(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--check",
                    "markdown_exported",
                    "--state-path",
                    str(state_path),
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Checked: Chat exported as Markdown", stdout)
            state = load_session_state(state_path)
            self.assertTrue(state.checklist["markdown_exported"])

            code, stdout, stderr = run_cli(
                ["--state-path", str(state_path), "--uncheck", "markdown-exported"]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Unchecked: Chat exported as Markdown", stdout)
            state = load_session_state(state_path)
            self.assertFalse(state.checklist["markdown_exported"])

    def test_reset_checklist_clears_persisted_items(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            state = SessionState(topic="the Big Bang")
            state.checklist["markdown_exported"] = True
            save_session_state(state, state_path)

            code, stdout, stderr = run_cli(["--state-path", str(state_path), "--reset-checklist"])
            self.assertEqual(code, 0, stderr)
            self.assertIn("Completion checklist reset.", stdout)
            state = load_session_state(state_path)
            self.assertFalse(any(state.checklist.values()))

    def test_completed_prompt_state_auto_displays_checklist(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            state = SessionState(topic="the Big Bang", asked=[True] * 35, current_index=34)
            save_session_state(state, state_path)

            code, stdout, stderr = run_cli(["--state-path", str(state_path), "--no-save"])
            self.assertEqual(code, 0, stderr)
            self.assertIn("Progress: 35/35 complete", stdout)
            self.assertIn("Post-Session Archival Checklist", stdout)

    def test_invalid_checklist_item_returns_error_without_saving(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            code, _stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--check",
                    "not_a_checklist_item",
                    "--state-path",
                    str(state_path),
                ]
            )
            self.assertEqual(code, 2)
            self.assertIn("Unknown checklist item", stderr)
            self.assertFalse(state_path.exists())

    def test_status_reports_archived_assisted_workflow(self) -> None:
        code, stdout, stderr = run_cli(["--status"])
        self.assertEqual(code, 0, stderr)
        self.assertIn("Archived assisted-workflow Autorunner", stdout)
        self.assertIn("preserved under docs", stdout)
        self.assertIn("Chrome ChatGPT web sessions or ChatGPT.app", stdout)
        self.assertIn(".grand_chronology_autorunner_state.json", stdout)
        self.assertIn(".grand_chronology_state.json", stdout)
        self.assertIn("No automatic legacy-state import", stdout)
        self.assertIn("--gui", stdout)
        self.assertIn("--run-verifier", stdout)

    def test_gui_smoke_test_is_non_blocking(self) -> None:
        code, stdout, stderr = run_cli(["--gui-smoke-test"])
        self.assertEqual(code, 0, stderr)
        self.assertIn("GUI module import:", stdout)

    def test_validate_archive_reports_guidance_and_updates_checklist(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            transcript = Path(tmpdir) / "2026-1-1 4-12-29-Big_Bang.md"
            transcript.write_text(TRANSCRIPT_SNIPPET, encoding="utf-8")

            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--transcript-path",
                    str(transcript),
                    "--validate-archive",
                    "--state-path",
                    str(state_path),
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Archival and Verifier Guidance", stdout)
            self.assertIn("Filename valid: YES", stdout)
            state = load_session_state(state_path)
            self.assertTrue(state.checklist["markdown_exported"])
            self.assertTrue(state.checklist["filename_timestamped"])

    def test_show_spreadsheet_metadata_renders_tsv(self) -> None:
        with TemporaryDirectory() as tmpdir:
            transcript = Path(tmpdir) / "2026-1-1 4-12-29-Big_Bang.md"
            transcript.write_text(TRANSCRIPT_SNIPPET, encoding="utf-8")

            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--transcript-path",
                    str(transcript),
                    "--show-spreadsheet-metadata",
                    "--no-save",
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Spreadsheet Metadata", stdout)
            self.assertIn("Conversation Title\tDate/Time", stdout)
            self.assertIn("BIG BANG", stdout)

    def test_run_verifier_requires_transcript_path(self) -> None:
        code, _stdout, stderr = run_cli(["--run-verifier", "--no-save"])
        self.assertEqual(code, 2)
        self.assertIn("requires --transcript-path", stderr)

    def test_run_verifier_reports_result_for_selected_transcript(self) -> None:
        with TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "state.json"
            transcript = Path(tmpdir) / "2026-1-1 4-12-29-Big_Bang.md"
            transcript.write_text(TRANSCRIPT_SNIPPET, encoding="utf-8")

            code, stdout, stderr = run_cli(
                [
                    "--new-session",
                    "--topic",
                    "the Big Bang",
                    "--transcript-path",
                    str(transcript),
                    "--run-verifier",
                    "--state-path",
                    str(state_path),
                ]
            )
            self.assertEqual(code, 0, stderr)
            self.assertIn("Verifier Result", stdout)
            self.assertIn("Status: FAIL", stdout)
            state = load_session_state(state_path)
            self.assertTrue(state.checklist["verifier_run"])


if __name__ == "__main__":
    unittest.main()
