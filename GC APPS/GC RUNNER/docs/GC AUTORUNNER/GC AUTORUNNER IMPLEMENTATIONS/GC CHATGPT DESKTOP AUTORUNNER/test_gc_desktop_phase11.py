#!/usr/bin/env python3
"""Phase 11 tests for development-only / Codex-session-only bridge validation."""

from __future__ import annotations

import importlib
import os
import sys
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

PASSIVE_REPORT_AND_EXISTING_PHASE_COMMANDS = (
    "--status",
    "--run-report",
    "--phase5-readiness-status",
    "--prompt-35-status",
    "--prompt-35-preview",
    "--phase7-production-readiness-report",
    "--phase8-computer-use-feasibility-report",
    "--phase9-live-readonly-computer-use-observation",
    "--phase10-authorized-computer-use-adapter-session-test",
)


def write_pending_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
    save_state(state, path)


def write_submitted_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
    gc_desktop_autorunner.update_state_for_current_submission(state, "chatgpt-app")
    save_state(state, path)


def run_with_phase11_guards(args: list[str]) -> tuple[int, str]:
    def fail_action(*_args, **_kwargs):
        raise AssertionError("Phase 11 bridge validation must not call mutation or desktop action paths.")

    with ExitStack() as stack:
        for function_name in MUTATION_OR_DESKTOP_FUNCTIONS:
            stack.enter_context(patch.object(gc_desktop_autorunner, function_name, side_effect=fail_action))
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


class Phase11BridgeValidationClassifierTests(unittest.TestCase):
    def test_missing_bridge_returns_safe_unavailable(self) -> None:
        result = gc_desktop_autorunner.phase11_development_only_codex_session_only_bridge_validation(
            "chrome",
            observation_timestamp_utc="2026-04-21T12:30:00.000000Z",
        )

        self.assertEqual(result.validation_status, "unavailable")
        self.assertFalse(result.bridge_available)
        self.assertFalse(result.bridge_invoked)
        self.assertFalse(result.live_observation_performed)
        self.assertEqual(result.safety_result, "safe_unavailable_no_phase11_bridge")
        self.assertEqual(result.production_readiness_result, "unchanged_experimental_supervised_use_only")
        self.assertIn("Ordinary local Python runtime access", result.reason)

    def test_mocked_bridge_can_produce_bounded_validated_result(self) -> None:
        def bridge(_requested_target: str):
            return {
                "observed_target_classification": "ChatGPT.app",
                "ui_state_classification": "prompt input visible",
                "confidence": 0.76,
                "reason": "High-level bridge summary only.",
            }

        result = gc_desktop_autorunner.phase11_development_only_codex_session_only_bridge_validation(
            "chatgpt-app",
            bridge=bridge,
            observation_timestamp_utc="2026-04-21T12:30:00.000000Z",
        )

        self.assertEqual(result.validation_status, "validated")
        self.assertTrue(result.bridge_available)
        self.assertTrue(result.bridge_invoked)
        self.assertTrue(result.live_observation_performed)
        self.assertFalse(result.prompt_submitted)
        self.assertFalse(result.prompt_advanced)
        self.assertEqual(result.observed_target_classification, "chatgpt-app")
        self.assertEqual(result.ui_state_classification, "prompt_input_visible")
        self.assertEqual(result.state_mutation_result, "not_attempted_no_state_mutation")
        self.assertEqual(result.production_readiness_result, "unchanged_experimental_supervised_use_only")

    def test_sensitive_bridge_summary_pauses_without_success(self) -> None:
        result = gc_desktop_autorunner.classify_phase11_bridge_summary(
            requested_target="chrome",
            observed_target_classification="Google Chrome",
            ui_state_classification="login screen visible",
            confidence=0.94,
            reason="Login screen visible.",
            observation_timestamp_utc="2026-04-21T12:30:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.validation_status, "paused")
        self.assertEqual(result.ui_state_classification, "sensitive_or_prohibited_context")
        self.assertEqual(result.prohibited_material_result, "protected_or_sensitive_material_detected")
        self.assertEqual(result.confidence, 0.0)

    def test_ambiguous_bridge_summary_returns_unknown(self) -> None:
        result = gc_desktop_autorunner.classify_phase11_bridge_summary(
            requested_target="chatgpt-app",
            observed_target_classification="ambiguous target focus",
            ui_state_classification="ambiguous response completion",
            confidence=0.9,
            reason="Ambiguous response completion.",
            observation_timestamp_utc="2026-04-21T12:30:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.validation_status, "unknown")
        self.assertLessEqual(result.confidence, 0.2)
        self.assertIn("ambiguous", result.safety_result)

    def test_action_requiring_modal_state_pauses(self) -> None:
        result = gc_desktop_autorunner.classify_phase11_bridge_summary(
            requested_target="chrome",
            observed_target_classification="chrome",
            ui_state_classification="modal visible",
            confidence=0.77,
            reason="Modal visible.",
            observation_timestamp_utc="2026-04-21T12:30:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.validation_status, "paused")
        self.assertEqual(result.safety_result, "paused_due_to_action_requiring_context")
        self.assertEqual(result.ui_state_classification, "modal_visible")

    def test_prohibited_prompt_or_state_signal_is_refused(self) -> None:
        result = gc_desktop_autorunner.classify_phase11_bridge_summary(
            requested_target="chrome",
            observed_target_classification="chrome",
            ui_state_classification="prompt input visible",
            confidence=0.88,
            reason="Bridge attempted to submit a prompt.",
            observation_timestamp_utc="2026-04-21T12:30:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
            prompt_submitted=True,
            state_mutated=True,
        )

        self.assertEqual(result.validation_status, "refused")
        self.assertTrue(result.prompt_submitted)
        self.assertEqual(result.state_mutation_result, "refused_due_to_state_mutation_signal")
        self.assertIn("prohibited behavior", result.reason)


class Phase11CliReadOnlyTests(unittest.TestCase):
    def test_phase11_command_has_dedicated_path_and_help_entry(self) -> None:
        with redirect_stdout(StringIO()) as output:
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(["--help"])
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("--phase11-development-only-codex-session-only-bridge-validation", output.getvalue())

        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as multiple:
                gc_desktop_autorunner.main(
                    ["--status", "--phase11-development-only-codex-session-only-bridge-validation"]
                )
        self.assertNotEqual(multiple.exception.code, 0)

    def test_phase11_command_is_read_only_and_does_not_mutate_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_submitted_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_phase11_guards(
                ["--phase11-development-only-codex-session-only-bridge-validation", "--state-path", str(path)]
            )

            after = path.read_text(encoding="utf-8")
            state = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertEqual(state.current_prompt_index, 1)
            self.assertEqual(state.per_prompt[0].status, "submitted")
            self.assertIn("Dedicated development-only / Codex-session-only bridge validation report", output)
            self.assertIn("Validation status: unavailable", output)
            self.assertIn("Bridge available: no", output)
            self.assertIn("Bridge invoked: no", output)
            self.assertIn("Live observation performed: no", output)
            self.assertIn("Local autorunner state mutated: no", output)
            self.assertIn("Existing desktop action paths called: no", output)
            self.assertIn("Clipboard read: no", output)
            self.assertIn("Clipboard written: no", output)
            self.assertIn("Prompt submitted: no", output)
            self.assertIn("Prompt marked complete: no", output)
            self.assertIn("Prompt advanced: no", output)
            self.assertIn("Prompt #35 involved: no", output)

    def test_phase11_report_preserves_readiness_and_prompt35_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            result, output = run_with_phase11_guards(
                [
                    "--phase11-development-only-codex-session-only-bridge-validation",
                    "--target",
                    "chrome",
                    "--state-path",
                    str(path),
                ]
            )

            self.assertEqual(result, 0)
            self.assertIn("Current production recommendation remains: experimental supervised use only", output)
            self.assertIn("Readiness-approved targets: none", output)
            self.assertIn("Chrome readiness status: not approved", output)
            self.assertIn("ChatGPT.app readiness status: not approved", output)
            self.assertIn("Automatic advancement status: disabled", output)
            self.assertIn("Prompt #35 remains manual by default", output)
            self.assertIn("Phase 11 does not approve Chrome or ChatGPT.app for automatic advancement", output)
            self.assertIn("Phase 11 does not enable automatic advancement", output)
            self.assertIn("Phase 11 does not automate Prompt #35", output)
            self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())
            self.assertFalse(gc_desktop_autorunner.PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED)

    def test_phase11_report_lists_safety_boundary_and_prohibited_actions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            result, output = run_with_phase11_guards(
                ["--phase11-development-only-codex-session-only-bridge-validation", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertIn("Safety boundary", output)
            self.assertIn("Prohibited actions", output)
            self.assertIn("Mandatory pause or refusal conditions", output)
            self.assertIn("Testing requirements", output)
            self.assertIn("The local CLI does not claim ordinary Python runtime access", output)
            self.assertIn(gc_desktop_autorunner.PHASE11_CODEX_SESSION_BRIDGE_ENV, output)
            self.assertIn("No paste, typing, Return key", output)
            self.assertIn("No clipboard reads or writes", output)
            self.assertIn("No credential, cookie, browser profile", output)
            self.assertIn("No storage of screenshots, raw page contents, raw Accessibility text", output)
            self.assertIn("Phase 10 remains separate", output)

    def test_passive_reports_existing_phases_and_help_do_not_call_phase11_bridge_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            with patch.object(
                gc_desktop_autorunner,
                "phase11_development_only_codex_session_only_bridge_validation",
                side_effect=AssertionError("Passive reports, Phase 10, and help must not call the Phase 11 bridge."),
            ):
                for command in PASSIVE_REPORT_AND_EXISTING_PHASE_COMMANDS:
                    with self.subTest(command=command):
                        with redirect_stdout(StringIO()):
                            result = gc_desktop_autorunner.main([command, "--state-path", str(path)])
                        self.assertEqual(result, 0)

                with redirect_stdout(StringIO()):
                    with self.assertRaises(SystemExit) as help_exit:
                        gc_desktop_autorunner.main(["--help"])
                self.assertEqual(help_exit.exception.code, 0)

    def test_passive_reports_existing_phases_and_help_do_not_resolve_phase11_bridge(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase11_cli_bridge",
                side_effect=AssertionError("Passive reports, Phase 10, and help must not resolve the Phase 11 bridge."),
            ):
                for command in PASSIVE_REPORT_AND_EXISTING_PHASE_COMMANDS:
                    with self.subTest(command=command):
                        with redirect_stdout(StringIO()):
                            result = gc_desktop_autorunner.main([command, "--state-path", str(path)])
                        self.assertEqual(result, 0)

                with redirect_stdout(StringIO()):
                    with self.assertRaises(SystemExit) as help_exit:
                        gc_desktop_autorunner.main(["--help"])
                self.assertEqual(help_exit.exception.code, 0)

    def test_phase11_command_is_only_cli_path_that_calls_phase11_bridge(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            fake_result = gc_desktop_autorunner.phase11_unavailable_result(
                "chrome",
                observation_timestamp_utc="2026-04-21T12:30:00.000000Z",
            )

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase11_cli_bridge",
                return_value=(None, "phase11 bridge unavailable in test"),
            ) as mocked_resolver:
                with patch.object(
                    gc_desktop_autorunner,
                    "phase11_development_only_codex_session_only_bridge_validation",
                    return_value=fake_result,
                ) as mocked_bridge:
                    with redirect_stdout(StringIO()) as output:
                        result = gc_desktop_autorunner.main(
                            [
                                "--phase11-development-only-codex-session-only-bridge-validation",
                                "--target",
                                "chrome",
                                "--state-path",
                                str(path),
                            ]
                        )

            self.assertEqual(result, 0)
            mocked_resolver.assert_called_once_with()
            mocked_bridge.assert_called_once()
            args, kwargs = mocked_bridge.call_args
            self.assertEqual(args, ("chrome",))
            self.assertIsNone(kwargs["bridge"])
            self.assertEqual(kwargs["unavailable_reason"], "phase11 bridge unavailable in test")
            self.assertIn("Dedicated command", output.getvalue())

    def test_phase11_command_can_load_development_only_bridge_from_env(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            path = tmp_path / "state.json"
            write_pending_state(path)
            bridge_module = tmp_path / "phase11_bridge_fixture.py"
            bridge_module.write_text(
                "\n".join(
                    [
                        "def build_bridge(requested_target):",
                        "    return {",
                        "        'observed_target_classification': requested_target,",
                        "        'ui_state_classification': 'prompt input visible',",
                        "        'confidence': 0.68,",
                        "        'reason': 'Development-only bridge summary only.',",
                        "    }",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )

            module_name = "phase11_bridge_fixture"
            original_path = list(sys.path)
            sys.modules.pop(module_name, None)
            try:
                sys.path.insert(0, str(tmp_path))
                importlib.invalidate_caches()
                with patch.dict(
                    os.environ,
                    {
                        gc_desktop_autorunner.PHASE11_CODEX_SESSION_BRIDGE_ENV: (
                            f"{module_name}:build_bridge"
                        )
                    },
                    clear=False,
                ):
                    result, output = run_with_phase11_guards(
                        [
                            "--phase11-development-only-codex-session-only-bridge-validation",
                            "--target",
                            "chrome",
                            "--state-path",
                            str(path),
                        ]
                    )
            finally:
                sys.path[:] = original_path
                sys.modules.pop(module_name, None)

            self.assertEqual(result, 0)
            self.assertIn("Validation status: validated", output)
            self.assertIn("Bridge available: yes", output)
            self.assertIn("Bridge invoked: yes", output)
            self.assertIn("Observed target classification: chrome", output)
            self.assertIn("High-level UI state classification: prompt_input_visible", output)

    def test_default_phase11_path_does_not_import_computer_use(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing-state.json"
            with redirect_stdout(StringIO()):
                result = gc_desktop_autorunner.main(
                    [
                        "--phase11-development-only-codex-session-only-bridge-validation",
                        "--state-path",
                        str(path),
                    ]
                )

        self.assertEqual(result, 0)
        self.assertNotIn("computer_use", gc_desktop_autorunner.sys.modules)


if __name__ == "__main__":
    unittest.main()
