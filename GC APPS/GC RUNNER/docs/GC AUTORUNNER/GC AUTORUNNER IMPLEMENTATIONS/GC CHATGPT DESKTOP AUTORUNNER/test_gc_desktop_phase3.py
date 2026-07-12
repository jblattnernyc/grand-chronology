#!/usr/bin/env python3
"""Phase 3 tests for supervised sequential desktop submission."""

from __future__ import annotations

import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import gc_desktop_autorunner
from gc_desktop_autorunner_core import AUTOMATED_PROMPT_COUNT, get_prompt
from gc_desktop_control import CONFIRM_PASTE_CURRENT_TEXT, CONFIRM_SUBMIT_CURRENT_TEXT
from gc_desktop_state import MANUAL_PROMPT_INDEX, load_state, save_state


class Phase3StateTests(unittest.TestCase):
    def test_new_run_state_initialization(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state(
            "the Big Bang",
            "chatgpt-app",
            now="2026-04-17T12:00:00.000000Z",
        )
        self.assertEqual(state.phase, "phase-3")
        self.assertEqual(state.run_status, "active")
        self.assertTrue(state.run_id.startswith("phase-3-"))
        self.assertEqual(state.topic, "the Big Bang")
        self.assertEqual(state.selected_target, "chatgpt-app")
        self.assertEqual(state.current_prompt_index, 1)
        self.assertEqual(state.per_prompt[0].status, "pending")
        self.assertTrue(all(prompt.status == "pending" for prompt in state.per_prompt))

    def test_current_prompt_selection_and_unnumbered_text(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
        state.current_prompt_index = 2
        state.per_prompt[0].status = "completed"
        allowed, reason = gc_desktop_autorunner.current_submission_allowed(state)
        self.assertTrue(allowed, reason)
        self.assertEqual(
            get_prompt(state.topic, state.current_prompt_index),
            "Could you please explain the Big Bang in depth?",
        )
        self.assertNotIn("2. ", get_prompt(state.topic, state.current_prompt_index))

    def test_manual_mark_complete_advances_only_after_completion(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
        state.per_prompt[0].status = "submitted"
        state.per_prompt[0].submitted_at_utc = "2026-04-17T12:00:00.000000Z"
        gc_desktop_autorunner.mark_current_prompt_complete(state)
        self.assertEqual(state.per_prompt[0].status, "completed")
        self.assertIsNotNone(state.per_prompt[0].completed_at_utc)
        self.assertEqual(state.current_prompt_index, 2)
        self.assertEqual(state.run_status, "active")

    def test_submitted_not_completed_pauses_without_advancing(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
        gc_desktop_autorunner.update_state_for_current_submission(state, "chatgpt-app")
        self.assertEqual(state.current_prompt_index, 1)
        self.assertEqual(state.per_prompt[0].status, "submitted")
        self.assertIsNotNone(state.per_prompt[0].submitted_at_utc)
        self.assertIsNone(state.per_prompt[0].completed_at_utc)
        self.assertTrue(state.paused)
        self.assertEqual(state.run_status, "paused")
        allowed, reason = gc_desktop_autorunner.current_submission_allowed(state)
        self.assertFalse(allowed)
        self.assertIn("submitted", reason)

    def test_stop_before_prompt_35_after_prompt_34_completion(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
        for prompt in state.per_prompt[: AUTOMATED_PROMPT_COUNT - 1]:
            prompt.status = "completed"
        state.current_prompt_index = AUTOMATED_PROMPT_COUNT
        state.per_prompt[AUTOMATED_PROMPT_COUNT - 1].status = "submitted"

        gc_desktop_autorunner.mark_current_prompt_complete(state)

        self.assertEqual(state.per_prompt[AUTOMATED_PROMPT_COUNT - 1].status, "completed")
        self.assertEqual(state.current_prompt_index, MANUAL_PROMPT_INDEX)
        self.assertEqual(state.run_status, "prompt_35_handoff")
        self.assertTrue(state.paused)
        self.assertIn("Prompt #35", state.pause_reason)
        allowed, reason = gc_desktop_autorunner.current_submission_allowed(state)
        self.assertFalse(allowed)
        self.assertIn("manual handoff", reason)

    def test_phase3_state_serialization_and_normalization(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            state = gc_desktop_autorunner.create_new_run_state(
                "the Big Bang",
                "chrome",
                now="2026-04-17T12:00:00.000000Z",
            )
            state.current_prompt_index = MANUAL_PROMPT_INDEX
            state.run_status = "prompt_35_handoff"
            save_state(state, path)

            loaded = load_state(path)

            self.assertTrue(loaded.loaded)
            self.assertEqual(loaded.state.schema_version, 4)
            self.assertEqual(loaded.state.phase, "phase-3")
            self.assertEqual(loaded.state.run_status, "prompt_35_handoff")
            self.assertEqual(loaded.state.current_prompt_index, MANUAL_PROMPT_INDEX)
            self.assertEqual(loaded.state.created_at_utc, "2026-04-17T12:00:00.000000Z")


class Phase3CliSafetyTests(unittest.TestCase):
    def write_state(self, path: Path) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
        save_state(state, path)

    def test_new_run_accepts_target_both_for_phase13_ready_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            output = StringIO()
            with redirect_stdout(output):
                result = gc_desktop_autorunner.main(
                    [
                        "--new-run",
                        "--topic",
                        "the Big Bang",
                        "--target",
                        "both",
                        "--state-path",
                        str(path),
                    ]
                )

            loaded = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(loaded.selected_target, "both")
            self.assertEqual(loaded.target_fallback_order, ["chrome", "chatgpt-app"])
            self.assertIn("Ordered fallback before submission", output.getvalue())

    def test_cli_rejects_target_both_for_desktop_actions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            self.write_state(path)
            with redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as cm:
                    gc_desktop_autorunner.main(
                        [
                            "--paste-current",
                            "--target",
                            "both",
                            "--confirm-input-focused",
                            "--confirm-paste",
                            CONFIRM_PASTE_CURRENT_TEXT,
                            "--state-path",
                            str(path),
                        ]
                    )
            self.assertNotEqual(cm.exception.code, 0)

    def test_cli_requires_paste_and_submit_confirmation_gates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            self.write_state(path)
            with redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit):
                    gc_desktop_autorunner.main(["--paste-current", "--state-path", str(path)])
            with redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit):
                    gc_desktop_autorunner.main(["--submit-current", "--state-path", str(path)])

    def test_status_dry_run_new_run_mark_complete_pause_stop_do_not_call_desktop_actions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
            state.per_prompt[0].status = "submitted"
            save_state(state, path)

            def fail_action(*_args, **_kwargs):
                raise AssertionError("Desktop action should not be called.")

            with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", side_effect=fail_action):
                with patch.object(gc_desktop_autorunner, "activate_and_submit_prompt", side_effect=fail_action):
                    with redirect_stdout(StringIO()):
                        self.assertEqual(gc_desktop_autorunner.main(["--status", "--state-path", str(path)]), 0)
                        self.assertEqual(
                            gc_desktop_autorunner.main(
                                [
                                    "--dry-run",
                                    "--topic",
                                    "the Big Bang",
                                    "--target",
                                    "chatgpt-app",
                                    "--state-path",
                                    str(path),
                                ]
                            ),
                            0,
                        )
                        self.assertEqual(
                            gc_desktop_autorunner.main(
                                [
                                    "--new-run",
                                    "--topic",
                                    "the Big Bang",
                                    "--target",
                                    "chatgpt-app",
                                    "--state-path",
                                    str(path),
                                ]
                            ),
                            0,
                        )

                    state = load_state(path).state
                    state.per_prompt[0].status = "submitted"
                    save_state(state, path)
                    with redirect_stdout(StringIO()):
                        self.assertEqual(gc_desktop_autorunner.main(["--mark-complete", "--state-path", str(path)]), 0)
                        self.assertEqual(gc_desktop_autorunner.main(["--pause", "--state-path", str(path)]), 0)

                    state = load_state(path).state
                    gc_desktop_autorunner.retry_current_prompt(state)
                    save_state(state, path)
                    with redirect_stdout(StringIO()):
                        self.assertEqual(gc_desktop_autorunner.main(["--stop", "--state-path", str(path)]), 0)

    def test_imports_and_status_require_no_computer_use_or_apps(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            with redirect_stdout(StringIO()):
                result = gc_desktop_autorunner.main(["--status", "--state-path", str(path)])
        self.assertEqual(result, 0)
        self.assertNotIn("computer_use", gc_desktop_autorunner.sys.modules)


if __name__ == "__main__":
    unittest.main()
