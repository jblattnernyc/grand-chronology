#!/usr/bin/env python3
"""Phase 12 tests for supervised automation action testing."""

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
from gc_desktop_control import DesktopActionResult, DesktopReadResult
from gc_desktop_state import load_state, save_state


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
    "--phase11-development-only-codex-session-only-bridge-validation",
)


def write_pending_state(path: Path, target: str = "chatgpt-app") -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", target)
    save_state(state, path)


def build_stage_aware_bridge(
    *,
    requested_target: str,
    post_paste_ui_state: str = "prompt input contains current prompt",
    post_paste_reason: str = "Current prompt is visible in the intended ChatGPT input after paste.",
):
    def bridge(
        _requested_target: str,
        *,
        stage: str = "pre_action",
        **_kwargs,
    ):
        if stage == "post_paste_verification":
            return {
                "observed_target_classification": requested_target,
                "ui_state_classification": post_paste_ui_state,
                "confidence": 0.87,
                "reason": post_paste_reason,
            }
        return {
            "observed_target_classification": requested_target,
            "ui_state_classification": "prompt input visible",
            "confidence": 0.86,
            "reason": "Bounded supervised automation summary.",
        }

    return bridge


def run_with_phase12_no_action_guards(args: list[str]) -> tuple[int, str]:
    def fail_action(*_args, **_kwargs):
        raise AssertionError("This Phase 12 path must not execute desktop actions.")

    with ExitStack() as stack:
        stack.enter_context(patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", side_effect=fail_action))
        stack.enter_context(patch.object(gc_desktop_autorunner, "activate_and_submit_prompt", side_effect=fail_action))
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


class Phase12AutomationClassifierTests(unittest.TestCase):
    def test_missing_bridge_returns_safe_unavailable(self) -> None:
        result = gc_desktop_autorunner.phase12_development_only_codex_session_only_supervised_automation_test(
            "chatgpt-app",
            "paste_current",
            observation_timestamp_utc="2026-04-21T12:45:00.000000Z",
        )

        self.assertEqual(result.automation_status, "unavailable")
        self.assertFalse(result.bridge_available)
        self.assertFalse(result.bridge_invoked)
        self.assertFalse(result.live_observation_performed)
        self.assertEqual(result.safety_result, "safe_unavailable_no_phase12_bridge")
        self.assertEqual(result.production_readiness_result, "unchanged_experimental_supervised_use_only")

    def test_safe_prompt_input_summary_returns_ready(self) -> None:
        result = gc_desktop_autorunner.classify_phase12_bridge_summary(
            requested_target="chatgpt-app",
            requested_action="paste_and_submit_current",
            observed_target_classification="ChatGPT.app",
            ui_state_classification="prompt input visible",
            confidence=0.82,
            reason="Bounded safe summary.",
            observation_timestamp_utc="2026-04-21T12:45:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.automation_status, "ready")
        self.assertEqual(result.observed_target_classification, "chatgpt-app")
        self.assertEqual(result.ui_state_classification, "prompt_input_visible")
        self.assertEqual(result.state_mutation_result, "not_attempted_no_state_mutation")

    def test_sensitive_summary_pauses(self) -> None:
        result = gc_desktop_autorunner.classify_phase12_bridge_summary(
            requested_target="chatgpt-app",
            requested_action="submit_current",
            observed_target_classification="ChatGPT.app",
            ui_state_classification="login screen visible",
            confidence=0.91,
            reason="Login screen visible.",
            observation_timestamp_utc="2026-04-21T12:45:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.automation_status, "paused")
        self.assertEqual(result.ui_state_classification, "sensitive_or_prohibited_context")
        self.assertEqual(result.prohibited_material_result, "protected_or_sensitive_material_detected")

    def test_prohibited_bridge_action_signal_is_refused(self) -> None:
        result = gc_desktop_autorunner.classify_phase12_bridge_summary(
            requested_target="chatgpt-app",
            requested_action="submit_current",
            observed_target_classification="ChatGPT.app",
            ui_state_classification="prompt input visible",
            confidence=0.8,
            reason="Bridge submitted the prompt itself.",
            observation_timestamp_utc="2026-04-21T12:45:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
            prompt_submitted=True,
            state_mutated=True,
        )

        self.assertEqual(result.automation_status, "refused")
        self.assertEqual(result.state_mutation_result, "refused_due_to_state_mutation_signal")
        self.assertIn("prohibited behavior", result.reason)

    def test_post_paste_verification_accepts_current_prompt_presence(self) -> None:
        result = gc_desktop_autorunner.classify_phase12_post_paste_verification_summary(
            requested_target="chatgpt-app",
            observed_target_classification="ChatGPT.app",
            ui_state_classification="prompt input contains current prompt",
            confidence=0.84,
            reason="Current prompt is visible in the intended ChatGPT input.",
            observation_timestamp_utc="2026-04-21T12:45:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.verification_status, "verified")
        self.assertEqual(result.ui_state_classification, "prompt_input_contains_current_prompt")

    def test_post_paste_verification_rejects_chrome_omnibox_capture(self) -> None:
        result = gc_desktop_autorunner.classify_phase12_post_paste_verification_summary(
            requested_target="chrome",
            observed_target_classification="chrome",
            ui_state_classification="chrome omnibox contains current prompt",
            confidence=0.91,
            reason="The prompt is in the Chrome address bar.",
            observation_timestamp_utc="2026-04-21T12:45:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.verification_status, "failed")
        self.assertEqual(result.ui_state_classification, "chrome_omnibox_contains_current_prompt")
        self.assertIn("address bar", result.reason)

    def test_post_paste_verification_rejects_blank_chatgpt_input(self) -> None:
        result = gc_desktop_autorunner.classify_phase12_post_paste_verification_summary(
            requested_target="chatgpt-app",
            observed_target_classification="chatgpt-app",
            ui_state_classification="prompt input blank",
            confidence=0.88,
            reason="The ChatGPT input is still blank after paste.",
            observation_timestamp_utc="2026-04-21T12:45:00.000000Z",
            bridge_available=True,
            bridge_invoked=True,
            live_observation_performed=True,
        )

        self.assertEqual(result.verification_status, "failed")
        self.assertEqual(result.ui_state_classification, "prompt_input_blank")


class Phase12ForegroundReadyArmingTests(unittest.TestCase):
    def test_phase12_foreground_ready_arming_succeeds_after_stable_match(self) -> None:
        target = gc_desktop_autorunner.require_single_target("chatgpt-app")
        observations = iter(
            (
                DesktopReadResult(True, "read-frontmost", "Codex", "Codex is foreground."),
                DesktopReadResult(True, "read-frontmost", "ChatGPT", "ChatGPT is foreground."),
                DesktopReadResult(True, "read-frontmost", "ChatGPT", "ChatGPT is foreground."),
                DesktopReadResult(True, "read-frontmost", "ChatGPT", "ChatGPT is foreground."),
            )
        )
        clock = {"now": 0.0}

        def read_foreground(_target) -> DesktopReadResult:
            return next(observations)

        def monotonic() -> float:
            return clock["now"]

        def sleep(seconds: float) -> None:
            clock["now"] += seconds

        result = gc_desktop_autorunner.phase12_wait_for_target_foreground_ready(
            target,
            timeout_seconds=1.0,
            stable_seconds=0.2,
            poll_interval_seconds=0.1,
            foreground_reader=read_foreground,
            monotonic_fn=monotonic,
            sleep_fn=sleep,
        )

        self.assertTrue(result.ok)
        self.assertEqual(result.action_id, "phase12-arm-foreground-ready")
        self.assertIn("remained frontmost for at least 0.20 seconds", result.message)

    def test_phase12_foreground_ready_arming_times_out_with_last_foreground_detail(self) -> None:
        target = gc_desktop_autorunner.require_single_target("chrome")
        clock = {"now": 0.0}

        def read_foreground(_target) -> DesktopReadResult:
            return DesktopReadResult(True, "read-frontmost", "Codex", "Codex is foreground.")

        def monotonic() -> float:
            return clock["now"]

        def sleep(seconds: float) -> None:
            clock["now"] += seconds

        result = gc_desktop_autorunner.phase12_wait_for_target_foreground_ready(
            target,
            timeout_seconds=0.3,
            stable_seconds=0.2,
            poll_interval_seconds=0.1,
            foreground_reader=read_foreground,
            monotonic_fn=monotonic,
            sleep_fn=sleep,
        )

        self.assertFalse(result.ok)
        self.assertEqual(result.action_id, "phase12-arm-foreground-ready")
        self.assertIn("Timed out after 0.30 seconds", result.message)
        self.assertIn("Last observed foreground application: Codex", result.message)


class Phase12CliTests(unittest.TestCase):
    def test_phase12_command_has_dedicated_path_and_help_entry(self) -> None:
        with redirect_stdout(StringIO()) as output:
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(["--help"])
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("--phase12-development-only-codex-session-only-supervised-automation-test", output.getvalue())

        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as multiple:
                gc_desktop_autorunner.main(
                    ["--status", "--phase12-development-only-codex-session-only-supervised-automation-test"]
                )
        self.assertNotEqual(multiple.exception.code, 0)

    def test_phase12_unavailable_path_is_non_mutating(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_phase12_no_action_guards(
                [
                    "--phase12-development-only-codex-session-only-supervised-automation-test",
                    "--phase12-action",
                    "paste_current",
                    "--confirm-phase12-automation",
                    gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                    "--confirm-input-focused",
                    "--confirm-paste",
                    gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                    "--state-path",
                    str(path),
                ]
            )

            after = path.read_text(encoding="utf-8")
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("Automation status: unavailable", output)
            self.assertIn("Executed action: none", output)
            self.assertIn("Local autorunner state mutated: no", output)

    def test_passive_reports_and_existing_phases_do_not_resolve_phase12_bridge(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase12_cli_bridge",
                side_effect=AssertionError("Passive reports and older phases must not resolve the Phase 12 bridge."),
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

    def test_phase12_paste_and_submit_executes_requested_action(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chatgpt-app")
            bridge = build_stage_aware_bridge(requested_target="chatgpt-app")

            paste_results = [DesktopActionResult(True, "paste", "Paste succeeded.")]
            submit_results = [DesktopActionResult(True, "submit", "Submit succeeded.")]
            arming_results = [
                DesktopActionResult(True, "phase12-arm-foreground-ready", "Paste arming succeeded."),
                DesktopActionResult(True, "phase12-arm-foreground-ready", "Submit arming succeeded."),
            ]

            with patch.object(gc_desktop_autorunner, "resolve_phase12_cli_bridge", return_value=(bridge, "unused")):
                with patch.object(
                    gc_desktop_autorunner,
                    "phase12_wait_for_target_foreground_ready",
                    side_effect=arming_results,
                ) as arming_loop:
                    with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", return_value=paste_results):
                        with patch.object(gc_desktop_autorunner, "activate_and_submit_prompt", return_value=submit_results):
                            with redirect_stdout(StringIO()) as output:
                                result = gc_desktop_autorunner.main(
                                    [
                                        "--phase12-development-only-codex-session-only-supervised-automation-test",
                                        "--phase12-action",
                                        "paste_and_submit_current",
                                        "--target",
                                        "chatgpt-app",
                                        "--confirm-phase12-automation",
                                        gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                        "--confirm-input-focused",
                                        "--confirm-paste",
                                        gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                                        "--confirm-submit",
                                        gc_desktop_autorunner.CONFIRM_SUBMIT_CURRENT_TEXT,
                                        "--state-path",
                                        str(path),
                                    ]
                                )

            state = load_state(path).state
            text = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(arming_loop.call_count, 2)
            self.assertEqual(state.per_prompt[0].status, "submitted")
            self.assertEqual(state.current_prompt_index, 1)
            self.assertEqual(state.run_status, "paused")
            self.assertIn("Automation status: executed", text)
            self.assertIn("Requested action: paste_and_submit_current", text)
            self.assertIn("Executed action: paste_and_submit_current", text)
            self.assertIn("High-level UI state classification: prompt_input_contains_current_prompt", text)
            self.assertIn("Prompt pasted: yes", text)
            self.assertIn("Prompt submitted: yes", text)
            self.assertIn("Clipboard written: yes", text)
            self.assertIn("Local autorunner state mutated: yes", text)

    def test_phase12_refuses_paste_and_submit_when_frontmost_app_drifted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chrome")
            bridge = build_stage_aware_bridge(requested_target="chrome")
            arming_failure = DesktopActionResult(
                False,
                "phase12-arm-foreground-ready",
                (
                    "Frontmost application is Codex, not Chrome ChatGPT web session; "
                    "the guarded action was refused to avoid pasting or submitting into the wrong application."
                ),
            )

            with patch.object(gc_desktop_autorunner, "resolve_phase12_cli_bridge", return_value=(bridge, "unused")):
                with patch.object(
                    gc_desktop_autorunner,
                    "phase12_wait_for_target_foreground_ready",
                    return_value=arming_failure,
                ):
                    with patch.object(
                        gc_desktop_autorunner,
                        "activate_and_paste_prompt",
                        side_effect=AssertionError("Paste must not occur after foreground-ready arming refusal."),
                    ):
                        with patch.object(
                            gc_desktop_autorunner,
                            "activate_and_submit_prompt",
                            side_effect=AssertionError("Submit must not occur after frontmost-app mismatch refusal."),
                        ):
                            with redirect_stdout(StringIO()) as output:
                                result = gc_desktop_autorunner.main(
                                    [
                                        "--phase12-development-only-codex-session-only-supervised-automation-test",
                                        "--phase12-action",
                                        "paste_and_submit_current",
                                        "--target",
                                        "chrome",
                                        "--confirm-phase12-automation",
                                        gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                        "--confirm-input-focused",
                                        "--confirm-paste",
                                        gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                                        "--confirm-submit",
                                        gc_desktop_autorunner.CONFIRM_SUBMIT_CURRENT_TEXT,
                                        "--state-path",
                                        str(path),
                                    ]
                                )

            state = load_state(path).state
            text = output.getvalue()
            self.assertEqual(result, 1)
            self.assertEqual(state.per_prompt[0].status, "failed")
            self.assertIn("Automation status: failed", text)
            self.assertIn("Frontmost application is Codex", text)
            self.assertIn("Executed action: none", text)
            self.assertIn("Existing desktop action paths called: no", text)
            self.assertIn("Clipboard written: no", text)
            self.assertIn("Prompt pasted: no", text)
            self.assertIn("Prompt submitted: no", text)

    def test_phase12_refuses_submit_stage_after_verified_paste_when_foreground_drifts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chatgpt-app")
            bridge = build_stage_aware_bridge(requested_target="chatgpt-app")
            paste_results = [DesktopActionResult(True, "paste", "Paste succeeded.")]
            arming_results = [
                DesktopActionResult(True, "phase12-arm-foreground-ready", "Paste arming succeeded."),
                DesktopActionResult(
                    False,
                    "phase12-arm-foreground-ready",
                    (
                        "Frontmost application is Codex, not Native ChatGPT macOS application; "
                        "the guarded action was refused to avoid pasting or submitting into the wrong application."
                    ),
                ),
            ]

            with patch.object(gc_desktop_autorunner, "resolve_phase12_cli_bridge", return_value=(bridge, "unused")):
                with patch.object(
                    gc_desktop_autorunner,
                    "phase12_wait_for_target_foreground_ready",
                    side_effect=arming_results,
                ) as arming_loop:
                    with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", return_value=paste_results):
                        with patch.object(
                            gc_desktop_autorunner,
                            "activate_and_submit_prompt",
                            side_effect=AssertionError("Submit must not occur after submit-stage arming refusal."),
                        ):
                            with redirect_stdout(StringIO()) as output:
                                result = gc_desktop_autorunner.main(
                                    [
                                        "--phase12-development-only-codex-session-only-supervised-automation-test",
                                        "--phase12-action",
                                        "paste_and_submit_current",
                                        "--target",
                                        "chatgpt-app",
                                        "--confirm-phase12-automation",
                                        gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                        "--confirm-input-focused",
                                        "--confirm-paste",
                                        gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                                        "--confirm-submit",
                                        gc_desktop_autorunner.CONFIRM_SUBMIT_CURRENT_TEXT,
                                        "--state-path",
                                        str(path),
                                    ]
                                )

            state = load_state(path).state
            text = output.getvalue()
            self.assertEqual(result, 1)
            self.assertEqual(arming_loop.call_count, 2)
            self.assertEqual(state.per_prompt[0].status, "failed")
            self.assertIn("Automation status: failed", text)
            self.assertIn("foreground-ready arming loop did not reach a stable target match", text)
            self.assertIn("High-level UI state classification: prompt_input_contains_current_prompt", text)
            self.assertIn("Executed action: none", text)
            self.assertIn("Existing desktop action paths called: yes", text)
            self.assertIn("Clipboard written: yes", text)
            self.assertIn("Prompt pasted: yes", text)
            self.assertIn("Prompt submitted: no", text)

    def test_phase12_command_can_load_workspace_bridge_fixture_from_env(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chatgpt-app")

            module_name = "phase12_codex_session_bridge"
            bridge_dir = Path(__file__).resolve().parent / "dev"
            original_path = list(sys.path)
            sys.modules.pop(module_name, None)
            try:
                sys.path.insert(0, str(bridge_dir))
                importlib.invalidate_caches()
                with patch.dict(
                    os.environ,
                    {
                        gc_desktop_autorunner.PHASE12_CODEX_SESSION_AUTOMATION_BRIDGE_ENV: (
                            f"{module_name}:build_bridge"
                        ),
                        "GC_AUTORUNNER_PHASE12_CODEX_SESSION_SUMMARY_JSON": (
                            '{"pre_action_summary":{"observed_target_classification":"chatgpt-app",'
                            '"ui_state_classification":"prompt input visible",'
                            '"confidence":0.79,'
                            '"reason":"Workspace-local development bridge pre-action summary only."},'
                            '"post_paste_summary":{"observed_target_classification":"chatgpt-app",'
                            '"ui_state_classification":"prompt input contains current prompt",'
                            '"confidence":0.83,'
                            '"reason":"Workspace-local development bridge post-paste verification summary only."}}'
                        ),
                    },
                    clear=False,
                ):
                    paste_results = [DesktopActionResult(True, "paste", "Paste succeeded.")]
                    submit_results = [DesktopActionResult(True, "submit", "Submit succeeded.")]
                    arming_results = [
                        DesktopActionResult(True, "phase12-arm-foreground-ready", "Paste arming succeeded."),
                        DesktopActionResult(True, "phase12-arm-foreground-ready", "Submit arming succeeded."),
                    ]
                    with patch.object(
                        gc_desktop_autorunner,
                        "phase12_wait_for_target_foreground_ready",
                        side_effect=arming_results,
                    ) as arming_loop:
                        with patch.object(
                            gc_desktop_autorunner, "activate_and_paste_prompt", return_value=paste_results
                        ):
                            with patch.object(
                                gc_desktop_autorunner, "activate_and_submit_prompt", return_value=submit_results
                            ):
                                with redirect_stdout(StringIO()) as output:
                                    result = gc_desktop_autorunner.main(
                                        [
                                            "--phase12-development-only-codex-session-only-supervised-automation-test",
                                            "--phase12-action",
                                            "paste_and_submit_current",
                                            "--target",
                                            "chatgpt-app",
                                            "--confirm-phase12-automation",
                                            gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                            "--confirm-input-focused",
                                            "--confirm-paste",
                                            gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                                            "--confirm-submit",
                                            gc_desktop_autorunner.CONFIRM_SUBMIT_CURRENT_TEXT,
                                            "--state-path",
                                            str(path),
                                        ]
                                    )
            finally:
                sys.path[:] = original_path
                sys.modules.pop(module_name, None)

            state = load_state(path).state
            text = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(arming_loop.call_count, 2)
            self.assertEqual(state.per_prompt[0].status, "submitted")
            self.assertIn("Automation status: executed", text)
            self.assertIn("Bridge available: yes", text)
            self.assertIn("Bridge invoked: yes", text)
            self.assertIn("Observed target classification: chatgpt-app", text)
            self.assertIn("High-level UI state classification: prompt_input_contains_current_prompt", text)
            self.assertIn("Executed action: paste_and_submit_current", text)

    def test_phase12_rejects_chrome_omnibox_capture_after_paste(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chrome")
            bridge = build_stage_aware_bridge(
                requested_target="chrome",
                post_paste_ui_state="chrome omnibox contains current prompt",
                post_paste_reason="The prompt is in the Chrome address bar.",
            )
            paste_results = [DesktopActionResult(True, "paste", "Paste succeeded.")]

            with patch.object(gc_desktop_autorunner, "resolve_phase12_cli_bridge", return_value=(bridge, "unused")):
                with patch.object(
                    gc_desktop_autorunner,
                    "phase12_wait_for_target_foreground_ready",
                    return_value=DesktopActionResult(
                        True,
                        "phase12-arm-foreground-ready",
                        "Paste arming succeeded.",
                    ),
                ):
                    with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", return_value=paste_results):
                        with patch.object(
                            gc_desktop_autorunner,
                            "activate_and_submit_prompt",
                            side_effect=AssertionError("Submit must not occur after wrong-surface paste detection."),
                        ):
                            with redirect_stdout(StringIO()) as output:
                                result = gc_desktop_autorunner.main(
                                    [
                                        "--phase12-development-only-codex-session-only-supervised-automation-test",
                                        "--phase12-action",
                                        "paste_and_submit_current",
                                        "--target",
                                        "chrome",
                                        "--confirm-phase12-automation",
                                        gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                        "--confirm-input-focused",
                                        "--confirm-paste",
                                        gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                                        "--confirm-submit",
                                        gc_desktop_autorunner.CONFIRM_SUBMIT_CURRENT_TEXT,
                                        "--state-path",
                                        str(path),
                                    ]
                                )

            state = load_state(path).state
            text = output.getvalue()
            self.assertEqual(result, 1)
            self.assertEqual(state.per_prompt[0].status, "failed")
            self.assertIn("Automation status: failed", text)
            self.assertIn("High-level UI state classification: chrome_omnibox_contains_current_prompt", text)
            self.assertIn("Executed action: none", text)
            self.assertIn("Prompt submitted: no", text)

    def test_phase12_rejects_blank_chatgpt_input_after_paste(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chatgpt-app")
            bridge = build_stage_aware_bridge(
                requested_target="chatgpt-app",
                post_paste_ui_state="prompt input blank",
                post_paste_reason="The ChatGPT input is still blank after paste.",
            )
            paste_results = [DesktopActionResult(True, "paste", "Paste succeeded.")]

            with patch.object(gc_desktop_autorunner, "resolve_phase12_cli_bridge", return_value=(bridge, "unused")):
                with patch.object(
                    gc_desktop_autorunner,
                    "phase12_wait_for_target_foreground_ready",
                    return_value=DesktopActionResult(
                        True,
                        "phase12-arm-foreground-ready",
                        "Paste arming succeeded.",
                    ),
                ):
                    with patch.object(gc_desktop_autorunner, "activate_and_paste_prompt", return_value=paste_results):
                        with patch.object(
                            gc_desktop_autorunner,
                            "activate_and_submit_prompt",
                            side_effect=AssertionError("Submit must not occur after blank-input paste verification failure."),
                        ):
                            with redirect_stdout(StringIO()) as output:
                                result = gc_desktop_autorunner.main(
                                    [
                                        "--phase12-development-only-codex-session-only-supervised-automation-test",
                                        "--phase12-action",
                                        "paste_and_submit_current",
                                        "--target",
                                        "chatgpt-app",
                                        "--confirm-phase12-automation",
                                        gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                        "--confirm-input-focused",
                                        "--confirm-paste",
                                        gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                                        "--confirm-submit",
                                        gc_desktop_autorunner.CONFIRM_SUBMIT_CURRENT_TEXT,
                                        "--state-path",
                                        str(path),
                                    ]
                                )

            state = load_state(path).state
            text = output.getvalue()
            self.assertEqual(result, 1)
            self.assertEqual(state.per_prompt[0].status, "failed")
            self.assertIn("Automation status: failed", text)
            self.assertIn("High-level UI state classification: prompt_input_blank", text)
            self.assertIn("Prompt submitted: no", text)

    def test_phase12_report_preserves_prompt35_and_readiness_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chatgpt-app")

            def bridge(_requested_target: str):
                return {
                    "observed_target_classification": "chatgpt-app",
                    "ui_state_classification": "prompt input visible",
                    "confidence": 0.8,
                    "reason": "Bounded supervised automation summary.",
                }

            submit_results = [DesktopActionResult(True, "submit", "Submit succeeded.")]

            with patch.object(gc_desktop_autorunner, "resolve_phase12_cli_bridge", return_value=(bridge, "unused")):
                with patch.object(
                    gc_desktop_autorunner,
                    "phase12_wait_for_target_foreground_ready",
                    return_value=DesktopActionResult(
                        True,
                        "phase12-arm-foreground-ready",
                        "Submit arming succeeded.",
                    ),
                ) as arming_loop:
                    with patch.object(gc_desktop_autorunner, "activate_and_submit_prompt", return_value=submit_results):
                        with redirect_stdout(StringIO()) as output:
                            result = gc_desktop_autorunner.main(
                                [
                                    "--phase12-development-only-codex-session-only-supervised-automation-test",
                                    "--phase12-action",
                                    "submit_current",
                                    "--target",
                                    "chatgpt-app",
                                    "--confirm-phase12-automation",
                                    gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                    "--confirm-input-focused",
                                    "--confirm-submit",
                                    gc_desktop_autorunner.CONFIRM_SUBMIT_CURRENT_TEXT,
                                    "--state-path",
                                    str(path),
                                ]
                            )

            self.assertEqual(result, 0)
            self.assertEqual(arming_loop.call_count, 1)
            self.assertIn("Current production recommendation remains: experimental supervised use only", output.getvalue())
            self.assertIn("Readiness-approved targets: none", output.getvalue())
            self.assertIn("Phase 12 does not approve Chrome or ChatGPT.app for automatic advancement", output.getvalue())
            self.assertIn("Phase 12 does not automate Prompt #35", output.getvalue())
            self.assertFalse(gc_desktop_autorunner.PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED)
            self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())


if __name__ == "__main__":
    unittest.main()
