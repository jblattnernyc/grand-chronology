#!/usr/bin/env python3
"""Phase 4 tests for read-only response-completion probes."""

from __future__ import annotations

import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import gc_desktop_autorunner
from gc_desktop_control import (
    DesktopReadResult,
    classify_completion_signals,
    get_target_descriptor,
    make_completion_probe_result,
    normalize_completion_probe_state,
    probe_completion,
)
from gc_desktop_state import load_state, save_state


def foreground_reader(name: str):
    return lambda _target: DesktopReadResult(True, "read-frontmost-application", name, "ok")


def accessibility_reader(text: str):
    return lambda _target: DesktopReadResult(True, "read-accessibility-snapshot", text, "ok")


def failing_accessibility_reader(_target):
    raise AssertionError("Accessibility reader should not be called.")


class Phase4ProbeNormalizationTests(unittest.TestCase):
    def test_probe_result_state_and_confidence_are_normalized(self) -> None:
        target = get_target_descriptor("chatgpt-app")
        result = make_completion_probe_result(
            target,
            "not-a-state",
            4.2,
            "  ambiguous   result  ",
            foreground_application="  ChatGPT  ",
            signals=("  send control appears detectable  ", ""),
            checked_at_utc="2026-04-17T12:00:00.000000Z",
        )

        self.assertEqual(normalize_completion_probe_state("possibly_complete"), "possibly_complete")
        self.assertEqual(result.state, "unknown")
        self.assertEqual(result.confidence, 1.0)
        self.assertEqual(result.reason, "ambiguous result")
        self.assertEqual(result.foreground_application, "ChatGPT")
        self.assertEqual(result.signals, ("send control appears detectable",))
        self.assertTrue(result.read_only)
        self.assertFalse(result.auto_advance_allowed)

    def test_accessibility_signal_classification(self) -> None:
        state, confidence, reason, signals = classify_completion_signals(
            "Stop generating\nSend message",
            local_prompt_status="submitted",
        )
        self.assertEqual(state, "possibly_streaming")
        self.assertGreaterEqual(confidence, 0.7)
        self.assertIn("stop", signals[0])

        state, _confidence, reason, _signals = classify_completion_signals(
            "Stopped reasoning",
            local_prompt_status="submitted",
        )
        self.assertEqual(state, "stopped_or_interrupted")
        self.assertIn("stopped", reason.lower())

        state, confidence, _reason, signals = classify_completion_signals(
            "Send message",
            local_prompt_status="submitted",
        )
        self.assertEqual(state, "possibly_complete")
        self.assertGreater(confidence, 0.5)
        self.assertIn("send control", signals[0])


class Phase4ProbeBehaviorTests(unittest.TestCase):
    def test_target_not_foreground_returns_structured_result(self) -> None:
        target = get_target_descriptor("chatgpt-app")
        result = probe_completion(
            target,
            local_prompt_status="submitted",
            foreground_reader=foreground_reader("Safari"),
            accessibility_reader=failing_accessibility_reader,
            now="2026-04-17T12:00:00.000000Z",
        )

        self.assertEqual(result.state, "target_not_foreground")
        self.assertEqual(result.foreground_application, "Safari")
        self.assertFalse(result.accessibility_checked)
        self.assertFalse(result.auto_advance_allowed)

    def test_unsupported_foreground_environment_returns_unsupported(self) -> None:
        target = get_target_descriptor("chrome")

        def unsupported_foreground(_target):
            return DesktopReadResult(False, "read-frontmost-application", "", "System Events unavailable.")

        result = probe_completion(
            target,
            local_prompt_status="submitted",
            foreground_reader=unsupported_foreground,
            accessibility_reader=failing_accessibility_reader,
            now="2026-04-17T12:00:00.000000Z",
        )

        self.assertEqual(result.state, "unsupported")
        self.assertIn("unavailable", result.reason)

    def test_local_pending_prompt_is_not_ready_and_does_not_probe_accessibility(self) -> None:
        target = get_target_descriptor("chatgpt-app")
        result = probe_completion(
            target,
            local_prompt_status="pending",
            foreground_reader=foreground_reader("ChatGPT"),
            accessibility_reader=failing_accessibility_reader,
            now="2026-04-17T12:00:00.000000Z",
        )

        self.assertEqual(result.state, "not_ready")
        self.assertIn("pending", result.reason)
        self.assertFalse(result.accessibility_checked)

    def test_accessibility_completion_result_is_advisory_only(self) -> None:
        target = get_target_descriptor("chatgpt-app")
        result = probe_completion(
            target,
            local_prompt_status="submitted",
            foreground_reader=foreground_reader("ChatGPT"),
            accessibility_reader=accessibility_reader("Send message"),
            now="2026-04-17T12:00:00.000000Z",
        )

        self.assertEqual(result.state, "possibly_complete")
        self.assertTrue(result.accessibility_checked)
        self.assertTrue(result.accessibility_supported)
        self.assertTrue(result.read_only)
        self.assertFalse(result.auto_advance_allowed)


class Phase4CliSafetyTests(unittest.TestCase):
    def write_submitted_state(self, path: Path) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
        state.per_prompt[0].status = "submitted"
        state.per_prompt[0].submitted_at_utc = "2026-04-17T12:00:00.000000Z"
        state.run_status = "paused"
        state.paused = True
        state.pause_reason = "Prompt #1 submitted; manual review pending."
        save_state(state, path)

    def test_probe_command_is_read_only_and_does_not_mutate_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            self.write_submitted_state(path)
            before = path.read_text(encoding="utf-8")
            target = get_target_descriptor("chatgpt-app")
            fake_result = make_completion_probe_result(
                target,
                "possibly_complete",
                0.55,
                "Fake advisory completion signal.",
                foreground_application="ChatGPT",
                signals=("send control appears detectable",),
                accessibility_checked=True,
                accessibility_supported=True,
                checked_at_utc="2026-04-17T12:00:00.000000Z",
            )

            def fail_action(*_args, **_kwargs):
                raise AssertionError("Probe command must not call desktop write actions.")

            with patch.object(gc_desktop_autorunner, "probe_completion", return_value=fake_result):
                with patch.object(gc_desktop_autorunner, "copy_prompt_1_to_clipboard", side_effect=fail_action):
                    with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", side_effect=fail_action):
                        with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt_1", side_effect=fail_action):
                            with patch.object(gc_desktop_autorunner, "activate_and_submit_prompt", side_effect=fail_action):
                                with patch.object(gc_desktop_autorunner, "activate_and_submit_prompt_1", side_effect=fail_action):
                                    with redirect_stdout(StringIO()) as output:
                                        result = gc_desktop_autorunner.main(
                                            [
                                                "--probe-completion",
                                                "--target",
                                                "chatgpt-app",
                                                "--state-path",
                                                str(path),
                                            ]
                                        )

            after = path.read_text(encoding="utf-8")
            loaded = load_state(path).state

            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("State mutated: no", output.getvalue())
            self.assertEqual(loaded.current_prompt_index, 1)
            self.assertEqual(loaded.per_prompt[0].status, "submitted")
            self.assertIsNone(loaded.per_prompt[0].completed_at_utc)

    def test_probe_result_never_marks_complete_or_advances(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            self.write_submitted_state(path)
            target = get_target_descriptor("chatgpt-app")
            fake_result = make_completion_probe_result(
                target,
                "possibly_complete",
                0.99,
                "Even a high-confidence Phase 4 probe is advisory.",
                foreground_application="ChatGPT",
                checked_at_utc="2026-04-17T12:00:00.000000Z",
            )

            with patch.object(gc_desktop_autorunner, "probe_completion", return_value=fake_result):
                with redirect_stdout(StringIO()):
                    self.assertEqual(
                        gc_desktop_autorunner.main(
                            [
                                "--probe-completion",
                                "--target",
                                "chatgpt-app",
                                "--state-path",
                                str(path),
                            ]
                        ),
                        0,
                    )

            state = load_state(path).state
            self.assertEqual(state.current_prompt_index, 1)
            self.assertEqual(state.per_prompt[0].status, "submitted")
            self.assertIsNone(state.per_prompt[0].completed_at_utc)

    def test_saved_target_mismatch_is_reported_without_desktop_probe(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            self.write_submitted_state(path)

            with patch.object(
                gc_desktop_autorunner,
                "probe_completion",
                side_effect=AssertionError("Target mismatch should stop before desktop probing."),
            ):
                with redirect_stdout(StringIO()) as output:
                    result = gc_desktop_autorunner.main(
                        [
                            "--probe-completion",
                            "--target",
                            "chrome",
                            "--state-path",
                            str(path),
                        ]
                    )

            self.assertEqual(result, 0)
            self.assertIn("Saved run target is chatgpt-app", output.getvalue())
            self.assertEqual(load_state(path).state.selected_target, "chatgpt-app")

    def test_phase4_smoke_test_initializes_fresh_run_without_desktop_actions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            archived_state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
            archived_state.run_status = "stopped"
            archived_state.paused = True
            archived_state.pause_reason = "Archived smoke-test run."
            save_state(archived_state, path)

            def fail_action(*_args, **_kwargs):
                raise AssertionError("Smoke-test scaffold must not call desktop write actions.")

            with patch.object(gc_desktop_autorunner, "copy_prompt_1_to_clipboard", side_effect=fail_action):
                with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", side_effect=fail_action):
                    with patch.object(gc_desktop_autorunner, "activate_and_submit_prompt", side_effect=fail_action):
                        with patch.object(gc_desktop_autorunner, "probe_completion", side_effect=fail_action):
                            with redirect_stdout(StringIO()) as output:
                                result = gc_desktop_autorunner.main(
                                    [
                                        "--phase4-smoke-test",
                                        "--topic",
                                        "the Big Bang",
                                        "--target",
                                        "chatgpt-app",
                                        "--state-path",
                                        str(path),
                                    ]
                                )

            state = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(state.phase, "phase-3")
            self.assertEqual(state.run_status, "active")
            self.assertFalse(state.paused)
            self.assertEqual(state.topic, "the Big Bang")
            self.assertEqual(state.selected_target, "chatgpt-app")
            self.assertEqual(state.current_prompt_index, 1)
            self.assertEqual(state.per_prompt[0].status, "pending")
            self.assertEqual(state.last_planned_action, "phase4-smoke-test-new-run")
            self.assertIn("Phase 4 smoke-test checklist", output.getvalue())
            self.assertIn("Desktop action executed: no", output.getvalue())

    def test_phase4_smoke_test_rejects_missing_or_both_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            with redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as missing_target:
                    gc_desktop_autorunner.main(
                        [
                            "--phase4-smoke-test",
                            "--topic",
                            "the Big Bang",
                            "--state-path",
                            str(path),
                        ]
                    )
            self.assertNotEqual(missing_target.exception.code, 0)

            with redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as both_target:
                    gc_desktop_autorunner.main(
                        [
                            "--phase4-smoke-test",
                            "--topic",
                            "the Big Bang",
                            "--target",
                            "both",
                            "--state-path",
                            str(path),
                        ]
                    )
            self.assertNotEqual(both_target.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
