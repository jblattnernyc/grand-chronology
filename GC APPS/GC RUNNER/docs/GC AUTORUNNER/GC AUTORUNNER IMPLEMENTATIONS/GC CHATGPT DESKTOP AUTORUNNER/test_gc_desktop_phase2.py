#!/usr/bin/env python3
"""Phase 2 tests for guarded single-prompt desktop actions."""

from __future__ import annotations

import subprocess
import unittest
from contextlib import redirect_stderr
from io import StringIO

import gc_desktop_autorunner
from gc_desktop_control import (
    CONFIRM_PASTE_TEXT,
    CONFIRM_SUBMIT_TEXT,
    activate_target,
    activate_and_paste_prompt_1,
    activate_and_submit_prompt_1,
    copy_prompt_1_to_clipboard,
    get_target_descriptor,
    require_single_target,
)
from gc_desktop_state import default_state


class FakeRunner:
    def __init__(self, *, frontmost_application: str = "Google Chrome") -> None:
        self.calls: list[tuple[list[str], dict]] = []
        self.frontmost_application = frontmost_application

    def __call__(self, args: list[str], **kwargs):
        self.calls.append((args, kwargs))
        stdout = ""
        if (
            len(args) == 3
            and args[0] == "osascript"
            and args[1] == "-e"
            and "frontmost is true" in str(args[2])
        ):
            stdout = self.frontmost_application
        return subprocess.CompletedProcess(args=args, returncode=0, stdout=stdout, stderr="")


class FailsFirstRunner:
    def __init__(self) -> None:
        self.calls: list[tuple[list[str], dict]] = []

    def __call__(self, args: list[str], **kwargs):
        self.calls.append((args, kwargs))
        if len(self.calls) == 1:
            raise subprocess.CalledProcessError(returncode=1, cmd=args, stderr="activation failed")
        return subprocess.CompletedProcess(args=args, returncode=0, stdout="", stderr="")


class Phase2ActionTests(unittest.TestCase):
    def test_copy_prompt_1_uses_pbcopy_with_unnumbered_prompt(self) -> None:
        runner = FakeRunner()
        result = copy_prompt_1_to_clipboard("the Big Bang", runner=runner)
        self.assertTrue(result.ok)
        self.assertEqual(runner.calls[0][0], ["pbcopy"])
        self.assertEqual(runner.calls[0][1]["input"], "What is the Big Bang?")

    def test_paste_prompt_1_action_order_is_copy_then_paste_without_reactivation(self) -> None:
        runner = FakeRunner(frontmost_application="Google Chrome")
        target = get_target_descriptor("chrome")
        results = activate_and_paste_prompt_1(target, "the Big Bang", runner=runner)
        self.assertTrue(all(result.ok for result in results))
        self.assertEqual(
            runner.calls[0][0],
            ["osascript", "-e", 'tell application "System Events" to get name of first application process whose frontmost is true'],
        )
        self.assertEqual(runner.calls[1][0], ["pbcopy"])
        self.assertEqual(runner.calls[1][1]["input"], "What is the Big Bang?")
        self.assertEqual(
            runner.calls[2][0],
            ["osascript", "-e", 'tell application "System Events" to keystroke "v" using command down'],
        )
        self.assertEqual(len(runner.calls), 3)

    def test_submit_prompt_1_action_order_is_return_only_without_reactivation(self) -> None:
        runner = FakeRunner(frontmost_application="ChatGPT")
        target = get_target_descriptor("chatgpt-app")
        results = activate_and_submit_prompt_1(target, runner=runner)
        self.assertTrue(all(result.ok for result in results))
        self.assertEqual(
            runner.calls[0][0],
            ["osascript", "-e", 'tell application "System Events" to get name of first application process whose frontmost is true'],
        )
        self.assertEqual(runner.calls[1][0], ["osascript", "-e", 'tell application "System Events" to key code 36'])
        self.assertEqual(len(runner.calls), 2)

    def test_paste_prompt_1_refuses_when_target_is_not_foreground(self) -> None:
        runner = FakeRunner(frontmost_application="Codex")
        target = get_target_descriptor("chrome")
        results = activate_and_paste_prompt_1(target, "the Big Bang", runner=runner)

        self.assertFalse(results[0].ok)
        self.assertEqual(results[0].action_id, "verify-frontmost-target")
        self.assertIn("wrong application", results[0].message)
        self.assertEqual(
            runner.calls[0][0],
            ["osascript", "-e", 'tell application "System Events" to get name of first application process whose frontmost is true'],
        )
        self.assertEqual(len(runner.calls), 1)

    def test_submit_prompt_1_refuses_when_target_is_not_foreground(self) -> None:
        runner = FakeRunner(frontmost_application="Codex")
        target = get_target_descriptor("chatgpt-app")
        results = activate_and_submit_prompt_1(target, runner=runner)

        self.assertFalse(results[0].ok)
        self.assertEqual(results[0].action_id, "verify-frontmost-target")
        self.assertIn("wrong application", results[0].message)
        self.assertEqual(
            runner.calls[0][0],
            ["osascript", "-e", 'tell application "System Events" to get name of first application process whose frontmost is true'],
        )
        self.assertEqual(len(runner.calls), 1)

    def test_activate_target_uses_open_fallback_after_applescript_failure(self) -> None:
        runner = FailsFirstRunner()
        target = get_target_descriptor("chrome")
        result = activate_target(target, runner=runner)

        self.assertTrue(result.ok)
        self.assertIn("fallback", result.message)
        self.assertEqual(runner.calls[0][0], ["osascript", "-e", 'tell application "Google Chrome" to activate'])
        self.assertEqual(runner.calls[1][0], ["open", "-a", "Google Chrome"])

    def test_single_target_required_for_paste_and_submit(self) -> None:
        with self.assertRaises(ValueError):
            require_single_target("both")
        self.assertEqual(require_single_target("chrome").target_id, "chrome")

    def test_submission_state_records_submitted_not_completed(self) -> None:
        state = default_state()
        gc_desktop_autorunner.update_prompt_1_state_for_submission(state, "the Big Bang", "chrome")
        self.assertEqual(state.phase, "phase-2")
        self.assertEqual(state.current_prompt_index, 1)
        self.assertEqual(state.per_prompt[0].status, "submitted")
        self.assertIsNotNone(state.per_prompt[0].submitted_at_utc)
        self.assertIsNone(state.per_prompt[0].completed_at_utc)
        self.assertTrue(state.paused)
        self.assertIn("response completion", state.pause_reason.lower())

    def test_cli_rejects_missing_paste_confirmation_before_action(self) -> None:
        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(["--paste-prompt-1", "--topic", "the Big Bang", "--target", "chrome"])
        self.assertNotEqual(cm.exception.code, 0)

    def test_cli_rejects_missing_paste_focus_confirmation_before_action(self) -> None:
        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(
                    [
                        "--paste-prompt-1",
                        "--topic",
                        "the Big Bang",
                        "--target",
                        "chrome",
                        "--confirm-paste",
                        CONFIRM_PASTE_TEXT,
                    ]
                )
        self.assertNotEqual(cm.exception.code, 0)

    def test_cli_rejects_missing_submit_focus_confirmation_before_action(self) -> None:
        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(
                    [
                        "--submit-prompt-1",
                        "--topic",
                        "the Big Bang",
                        "--target",
                        "chrome",
                        "--confirm-submit",
                        CONFIRM_SUBMIT_TEXT,
                    ]
                )
        self.assertNotEqual(cm.exception.code, 0)

    def test_confirmation_constants_are_exact_and_human_readable(self) -> None:
        self.assertEqual(CONFIRM_PASTE_TEXT, "PASTE PROMPT 1")
        self.assertEqual(CONFIRM_SUBMIT_TEXT, "SUBMIT PROMPT 1")


if __name__ == "__main__":
    unittest.main()
