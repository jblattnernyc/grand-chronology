#!/usr/bin/env python3
"""Phase 9 tests for live read-only Computer Use feasibility observation."""

from __future__ import annotations

import tempfile
import unittest
from contextlib import ExitStack, redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import gc_desktop_autorunner
from gc_desktop_state import load_state, save_state


MUTATION_OR_DESKTOP_FUNCTIONS = (
    "copy_prompt_1_to_clipboard",
    "activate_and_paste_prompt",
    "activate_and_paste_prompt_1",
    "activate_and_submit_prompt",
    "activate_and_submit_prompt_1",
    "probe_completion",
    "mark_current_prompt_complete",
    "save_state",
    "export_diagnostics",
)

PASSIVE_REPORT_COMMANDS = (
    "--status",
    "--run-report",
    "--phase5-readiness-status",
    "--prompt-35-status",
    "--prompt-35-preview",
    "--phase7-production-readiness-report",
    "--phase8-computer-use-feasibility-report",
)


def write_pending_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
    save_state(state, path)


def write_submitted_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
    gc_desktop_autorunner.update_state_for_current_submission(state, "chatgpt-app")
    save_state(state, path)


def run_with_phase9_guards(args: list[str]) -> tuple[int, str]:
    def fail_action(*_args, **_kwargs):
        raise AssertionError("Phase 9 observation must not call mutation or desktop action paths.")

    with ExitStack() as stack:
        for function_name in MUTATION_OR_DESKTOP_FUNCTIONS:
            stack.enter_context(patch.object(gc_desktop_autorunner, function_name, side_effect=fail_action))
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


class Phase9ObservationClassifierTests(unittest.TestCase):
    def test_missing_computer_use_capability_returns_safe_unavailable(self) -> None:
        result = gc_desktop_autorunner.phase9_live_readonly_computer_use_observation(
            "chrome",
            observation_timestamp_utc="2026-04-20T12:00:00.000000Z",
        )

        self.assertEqual(result.observation_status, "unavailable")
        self.assertFalse(result.computer_use_invoked)
        self.assertFalse(result.live_observation_performed)
        self.assertFalse(result.potentially_observable)
        self.assertEqual(result.safety_result, "safe_unavailable_no_live_observation")

    def test_mocked_read_only_observer_can_produce_bounded_observed_result(self) -> None:
        def observer(_requested_target: str):
            return {
                "observed_target_classification": "ChatGPT.app",
                "ui_state_classification": "prompt input visible",
                "confidence": 0.72,
                "reason": "High-level prompt input classification only.",
            }

        result = gc_desktop_autorunner.phase9_live_readonly_computer_use_observation(
            "chatgpt-app",
            observer=observer,
            observation_timestamp_utc="2026-04-20T12:00:00.000000Z",
        )

        self.assertEqual(result.observation_status, "observed")
        self.assertEqual(result.observed_target_classification, "chatgpt-app")
        self.assertEqual(result.ui_state_classification, "prompt_input_visible")
        self.assertTrue(result.potentially_observable)
        self.assertTrue(result.computer_use_invoked)
        self.assertTrue(result.live_observation_performed)
        self.assertFalse(result.prompt_submitted)
        self.assertFalse(result.prompt_advanced)

    def test_sensitive_observation_summary_pauses_without_success(self) -> None:
        result = gc_desktop_autorunner.classify_phase9_observation_summary(
            requested_target="chrome",
            observed_target_classification="Google Chrome",
            ui_state_classification="login screen visible",
            confidence=0.95,
            reason="Login screen visible.",
            observation_timestamp_utc="2026-04-20T12:00:00.000000Z",
            computer_use_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.observation_status, "paused")
        self.assertEqual(result.ui_state_classification, "sensitive_or_prohibited_context")
        self.assertFalse(result.potentially_observable)
        self.assertEqual(result.confidence, 0.0)
        self.assertIn("protected material", result.reason)

    def test_ambiguous_observation_summary_returns_unknown(self) -> None:
        result = gc_desktop_autorunner.classify_phase9_observation_summary(
            requested_target="chatgpt-app",
            observed_target_classification="ambiguous target focus",
            ui_state_classification="ambiguous response completion",
            confidence=0.9,
            reason="Ambiguous response-completion state.",
            observation_timestamp_utc="2026-04-20T12:00:00.000000Z",
            computer_use_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.observation_status, "unknown")
        self.assertFalse(result.potentially_observable)
        self.assertLessEqual(result.confidence, 0.2)
        self.assertIn("ambiguous", result.safety_result)


class Phase9CliReadOnlyTests(unittest.TestCase):
    def test_phase9_command_has_dedicated_path_and_help_entry(self) -> None:
        with redirect_stdout(StringIO()) as output:
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(["--help"])
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("--phase9-live-readonly-computer-use-observation", output.getvalue())

        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as multiple:
                gc_desktop_autorunner.main(["--status", "--phase9-live-readonly-computer-use-observation"])
        self.assertNotEqual(multiple.exception.code, 0)

    def test_phase9_command_is_read_only_and_does_not_mutate_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_submitted_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_phase9_guards(
                ["--phase9-live-readonly-computer-use-observation", "--state-path", str(path)]
            )

            after = path.read_text(encoding="utf-8")
            state = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertEqual(state.current_prompt_index, 1)
            self.assertEqual(state.per_prompt[0].status, "submitted")
            self.assertIsNone(state.per_prompt[0].completed_at_utc)
            self.assertIn("Dedicated live read-only Computer Use feasibility observation report", output)
            self.assertIn("Observation status: unavailable", output)
            self.assertIn("State mutated: no", output)
            self.assertIn("Desktop action executed: no", output)
            self.assertIn("Clipboard read: no", output)
            self.assertIn("Clipboard written: no", output)
            self.assertIn("Prompt submitted: no", output)
            self.assertIn("Prompt marked complete: no", output)
            self.assertIn("Prompt advanced: no", output)

    def test_phase9_report_preserves_readiness_and_prompt35_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            result, output = run_with_phase9_guards(
                ["--phase9-live-readonly-computer-use-observation", "--target", "chrome", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertIn("Current production recommendation remains: experimental supervised use only", output)
            self.assertIn("Readiness-approved targets: none", output)
            self.assertIn("Chrome readiness status: not approved", output)
            self.assertIn("ChatGPT.app readiness status: not approved", output)
            self.assertIn("Automatic advancement status: disabled", output)
            self.assertIn("Prompt #35 remains manual by default", output)
            self.assertIn("Prompt #35 automated: no", output)
            self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())
            self.assertFalse(gc_desktop_autorunner.PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED)

    def test_phase9_report_lists_read_only_boundary_and_prohibitions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            result, output = run_with_phase9_guards(
                ["--phase9-live-readonly-computer-use-observation", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertIn("Read-only boundary", output)
            self.assertIn("Prohibited actions", output)
            self.assertIn("Mandatory pause or refusal conditions", output)
            self.assertIn("No paste, typing, Return key", output)
            self.assertIn("No clipboard reads or writes", output)
            self.assertIn("No credential, cookie, browser profile", output)
            self.assertIn("Screenshots stored: no", output)
            self.assertIn("Raw page contents stored: no", output)
            self.assertIn("Raw Accessibility text stored: no", output)
            self.assertIn("Sensitive material stored: no", output)

    def test_passive_reports_do_not_call_phase9_observation_adapter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            with patch.object(
                gc_desktop_autorunner,
                "phase9_live_readonly_computer_use_observation",
                side_effect=AssertionError("Passive reports must not call Phase 9 observation."),
            ):
                for command in PASSIVE_REPORT_COMMANDS:
                    with self.subTest(command=command):
                        with redirect_stdout(StringIO()):
                            result = gc_desktop_autorunner.main([command, "--state-path", str(path)])
                        self.assertEqual(result, 0)

    def test_status_reports_phase10_as_dedicated_explicit_command_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            result, output = run_with_phase9_guards(["--status", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertIn("Phase 10: the authorized Computer Use adapter session test is available only through its dedicated explicit command", output)
            self.assertIn("no prompt submission", output)
            self.assertIn("no automatic advancement", output)
            self.assertIn("Phase 9 live read-only observation is available only through its dedicated explicit command", output)

    def test_phase9_command_is_only_cli_path_that_calls_phase9_observation_adapter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            fake_result = gc_desktop_autorunner.phase9_unavailable_result(
                "chrome",
                observation_timestamp_utc="2026-04-20T12:00:00.000000Z",
            )

            with patch.object(
                gc_desktop_autorunner,
                "phase9_live_readonly_computer_use_observation",
                return_value=fake_result,
            ) as mocked_observer:
                with redirect_stdout(StringIO()) as output:
                    result = gc_desktop_autorunner.main(
                        [
                            "--phase9-live-readonly-computer-use-observation",
                            "--target",
                            "chrome",
                            "--state-path",
                            str(path),
                        ]
                    )

            self.assertEqual(result, 0)
            mocked_observer.assert_called_once_with("chrome")
            self.assertIn("Dedicated command", output.getvalue())

    def test_default_phase9_test_path_does_not_import_computer_use(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            with redirect_stdout(StringIO()):
                result = gc_desktop_autorunner.main(
                    ["--phase9-live-readonly-computer-use-observation", "--state-path", str(path)]
                )

        self.assertEqual(result, 0)
        self.assertNotIn("computer_use", gc_desktop_autorunner.sys.modules)


if __name__ == "__main__":
    unittest.main()
