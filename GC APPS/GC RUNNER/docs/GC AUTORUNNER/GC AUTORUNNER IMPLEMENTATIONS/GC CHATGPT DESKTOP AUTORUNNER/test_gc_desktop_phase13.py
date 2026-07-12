#!/usr/bin/env python3
"""Phase 13 tests for full automation testing."""

from __future__ import annotations

import importlib.util
import json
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
from gc_desktop_state import MANUAL_PROMPT_INDEX, load_state, save_state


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
    "--phase12-development-only-codex-session-only-supervised-automation-test",
)


def write_pending_state(path: Path, target: str = "both") -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", target)
    save_state(state, path)


def make_truthful_live_full_automation_bridge():
    completion_polls: dict[tuple[str, int | None], int] = {}

    def bridge(requested_target: str, *, stage: str = "pre_action", prompt_index: int | None = None, **_kwargs):
        if stage == "completion_observation":
            key = (requested_target, prompt_index)
            poll_count = completion_polls.get(key, 0)
            completion_polls[key] = poll_count + 1
            if poll_count == 0:
                return {
                    "observed_target_classification": requested_target,
                    "ui_state_classification": "response_still_streaming",
                    "confidence": 0.91,
                    "reason": "Response is still streaming.",
                    "live_observation_performed": True,
                    "evidence_source": "truthful_live_observation",
                }
            return {
                "observed_target_classification": requested_target,
                "ui_state_classification": "response_complete_visible",
                "confidence": 0.95,
                "reason": "Completed response visible.",
                "live_observation_performed": True,
                "evidence_source": "truthful_live_observation",
            }
        if stage == "post_paste_verification":
            return {
                "observed_target_classification": requested_target,
                "ui_state_classification": "prompt_input_contains_current_prompt",
                "confidence": 0.91,
                "reason": "Current prompt visible in intended input.",
                "live_observation_performed": True,
                "evidence_source": "truthful_live_observation",
            }
        return {
            "observed_target_classification": requested_target,
            "ui_state_classification": "prompt_input_visible",
            "confidence": 0.9,
            "reason": "Prompt input visible for bounded automation.",
            "live_observation_performed": True,
            "evidence_source": "truthful_live_observation",
        }

    return bridge


def load_workspace_phase13_bridge_fixture():
    bridge_path = Path(__file__).resolve().parent / "dev" / "phase13_codex_session_bridge.py"
    spec = importlib.util.spec_from_file_location("phase13_bridge_fixture_for_tests", bridge_path)
    if spec is None or spec.loader is None:
        raise AssertionError("Failed to load the workspace Phase 13 bridge fixture.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_workspace_phase13_truthful_live_completion_bridge():
    bridge_path = Path(__file__).resolve().parent / "dev" / "phase13_truthful_live_completion_bridge.py"
    spec = importlib.util.spec_from_file_location("phase13_truthful_live_bridge_for_tests", bridge_path)
    if spec is None or spec.loader is None:
        raise AssertionError("Failed to load the workspace Phase 13 truthful live completion bridge.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def foreground_reader_for(application_name: str):
    def reader(_requested_target: str) -> DesktopReadResult:
        return DesktopReadResult(True, "read-frontmost", application_name, f"{application_name} is foreground.")

    return reader


def run_phase13_with_guards(args: list[str]) -> tuple[int, str]:
    success_activation = DesktopActionResult(True, "activate-target", "Activated target.")
    success_action = [DesktopActionResult(True, "ok", "ok")]
    success_arming = DesktopActionResult(True, "phase12-arm-foreground-ready", "Target ready.")

    with ExitStack() as stack:
        stack.enter_context(patch.object(gc_desktop_autorunner, "activate_target", return_value=success_activation))
        stack.enter_context(patch.object(gc_desktop_autorunner, "paste_prompt_with_backend", return_value=success_action))
        stack.enter_context(patch.object(gc_desktop_autorunner, "submit_prompt_with_backend", return_value=success_action))
        stack.enter_context(
            patch.object(gc_desktop_autorunner, "phase12_wait_for_target_foreground_ready", return_value=success_arming)
        )
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


class Phase13CliTests(unittest.TestCase):
    def test_phase13_command_has_dedicated_path_and_help_entry(self) -> None:
        with redirect_stdout(StringIO()) as output:
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(["--help"])
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("--phase13-development-only-codex-session-only-full-automation-test", output.getvalue())

        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as multiple:
                gc_desktop_autorunner.main(
                    ["--status", "--phase13-development-only-codex-session-only-full-automation-test"]
                )
        self.assertNotEqual(multiple.exception.code, 0)

    def test_phase13_unavailable_path_is_non_mutating(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_phase13_with_guards(
                [
                    "--phase13-development-only-codex-session-only-full-automation-test",
                    "--confirm-phase13-automation",
                    gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                    "--target",
                    "both",
                    "--state-path",
                    str(path),
                    "--phase13-completion-timeout-seconds",
                    "0.01",
                    "--phase13-completion-poll-seconds",
                    "0.001",
                ]
            )

            after = path.read_text(encoding="utf-8")
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("Automation status: unavailable", output)
            self.assertIn("Completed automated prompt count: 0.", output)

    def test_passive_reports_and_existing_phases_do_not_resolve_phase13_bridge(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase13_cli_bridge",
                side_effect=AssertionError("Passive commands and earlier phases must not resolve the Phase 13 bridge."),
            ):
                for command in PASSIVE_REPORT_AND_EXISTING_PHASE_COMMANDS:
                    args = [command, "--state-path", str(path)]
                    if command == "--prompt-35-preview":
                        args.extend(["--topic", "the Big Bang"])
                    if command == "--phase12-development-only-codex-session-only-supervised-automation-test":
                        args.extend(
                            [
                                "--phase12-action",
                                "paste_current",
                                "--confirm-phase12-automation",
                                gc_desktop_autorunner.PHASE12_CONFIRM_TEXT,
                                "--confirm-input-focused",
                                "--confirm-paste",
                                gc_desktop_autorunner.CONFIRM_PASTE_CURRENT_TEXT,
                            ]
                        )
                    with redirect_stdout(StringIO()):
                        with redirect_stderr(StringIO()):
                            try:
                                gc_desktop_autorunner.main(args)
                            except SystemExit:
                                pass

    def test_phase13_full_loop_completes_to_prompt_35_handoff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chrome")
            truthful_bridge = make_truthful_live_full_automation_bridge()

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase13_cli_bridge",
                return_value=(truthful_bridge, "bridge ready"),
            ):
                result, output = run_phase13_with_guards(
                    [
                        "--phase13-development-only-codex-session-only-full-automation-test",
                        "--confirm-phase13-automation",
                        gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                        "--target",
                        "chrome",
                        "--phase13-backend",
                        "development-bridge",
                        "--state-path",
                        str(path),
                        "--phase13-completion-timeout-seconds",
                        "0.01",
                        "--phase13-completion-poll-seconds",
                        "0.001",
                    ]
                )

            loaded = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(loaded.current_prompt_index, MANUAL_PROMPT_INDEX)
            self.assertEqual(loaded.run_status, "prompt_35_handoff")
            self.assertTrue(all(prompt.status == "completed" for prompt in loaded.per_prompt))
            self.assertEqual(loaded.automation_mode, "phase13_full_automation_test")
            self.assertIn("Automation status: executed", output)
            self.assertIn("Completed automated prompt count: 34.", output)

    def test_phase13_refuses_to_automate_prompt_35(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
            state.current_prompt_index = MANUAL_PROMPT_INDEX
            state.run_status = "prompt_35_handoff"
            save_state(state, path)

            with redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as cm:
                    gc_desktop_autorunner.main(
                        [
                            "--phase13-development-only-codex-session-only-full-automation-test",
                            "--confirm-phase13-automation",
                            gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                            "--target",
                            "chrome",
                            "--phase13-backend",
                            "development-bridge",
                            "--state-path",
                            str(path),
                        ]
                    )

            loaded = load_state(path).state
            self.assertNotEqual(cm.exception.code, 0)
            self.assertEqual(loaded.current_prompt_index, MANUAL_PROMPT_INDEX)
            self.assertEqual(loaded.run_status, "prompt_35_handoff")

    def test_phase13_falls_back_to_chatgpt_app_before_submission(self) -> None:
        truthful_bridge = make_truthful_live_full_automation_bridge()

        def fallback_bridge(requested_target: str, *, stage: str = "pre_action", **_kwargs):
            if stage == "pre_action" and requested_target == "chrome":
                return {
                    "observed_target_classification": "chrome",
                    "ui_state_classification": "unknown",
                    "confidence": 0.1,
                    "reason": "Chrome target not ready.",
                }
            return truthful_bridge(requested_target, stage=stage, **_kwargs)

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="both")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase13_cli_bridge",
                return_value=(fallback_bridge, "bridge ready"),
            ):
                result, output = run_phase13_with_guards(
                    [
                        "--phase13-development-only-codex-session-only-full-automation-test",
                        "--confirm-phase13-automation",
                        gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                        "--target",
                        "both",
                        "--phase13-backend",
                        "development-bridge",
                        "--state-path",
                        str(path),
                        "--phase13-completion-timeout-seconds",
                        "0.01",
                        "--phase13-completion-poll-seconds",
                        "0.001",
                    ]
                )

            loaded = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(loaded.selected_target, "chatgpt-app")
            self.assertGreaterEqual(len(loaded.attempt_history), 2)
            self.assertEqual(loaded.attempt_history[0].target_id, "chrome")
            self.assertEqual(loaded.attempt_history[1].target_id, "chatgpt-app")
            self.assertIn("Attempted targets: chrome, chatgpt-app", output)

    def test_phase13_activates_target_before_the_first_arming_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chrome")
            truthful_bridge = make_truthful_live_full_automation_bridge()
            events: list[tuple[str, str]] = []
            success_activation = DesktopActionResult(True, "activate-target", "Activated target.")
            success_action = [DesktopActionResult(True, "ok", "ok")]
            success_arming = DesktopActionResult(True, "phase12-arm-foreground-ready", "Target ready.")

            def record_activation(target, **_kwargs):
                events.append(("activate", target.target_id))
                return success_activation

            def record_arming(target, **_kwargs):
                events.append(("arm", target.target_id))
                return success_arming

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase13_cli_bridge",
                return_value=(truthful_bridge, "bridge ready"),
            ):
                with patch.object(gc_desktop_autorunner, "activate_target", side_effect=record_activation):
                    with patch.object(
                        gc_desktop_autorunner,
                        "phase12_wait_for_target_foreground_ready",
                        side_effect=record_arming,
                    ):
                        with patch.object(
                            gc_desktop_autorunner,
                            "paste_prompt_with_backend",
                            return_value=success_action,
                        ):
                            with patch.object(
                                gc_desktop_autorunner,
                                "submit_prompt_with_backend",
                                return_value=success_action,
                            ):
                                with redirect_stdout(StringIO()):
                                    result = gc_desktop_autorunner.main(
                                        [
                                            "--phase13-development-only-codex-session-only-full-automation-test",
                                            "--confirm-phase13-automation",
                                            gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                                            "--target",
                                            "chrome",
                                            "--phase13-backend",
                                            "development-bridge",
                                            "--state-path",
                                            str(path),
                                            "--phase13-completion-timeout-seconds",
                                            "0.01",
                                            "--phase13-completion-poll-seconds",
                                            "0.001",
                                        ]
                                    )

            self.assertEqual(result, 0)
            self.assertGreaterEqual(len(events), 2)
            self.assertEqual(events[0], ("activate", "chrome"))
            self.assertEqual(events[1], ("arm", "chrome"))

    def test_workspace_phase13_bridge_supports_target_specific_stage_summaries(self) -> None:
        module = load_workspace_phase13_bridge_fixture()

        payload = {
            "target_summaries": {
                "chrome": {
                    "pre_action_summary": {
                        "observed_target_classification": "chrome",
                        "ui_state_classification": "prompt_input_visible",
                        "confidence": 0.9,
                        "reason": "Chrome input ready.",
                    }
                },
                "chatgpt-app": {
                    "pre_action_summary": {
                        "observed_target_classification": "chatgpt-app",
                        "ui_state_classification": "prompt_input_visible",
                        "confidence": 0.9,
                        "reason": "ChatGPT.app input ready.",
                    }
                },
            }
        }

        with patch.dict(os.environ, {module.SUMMARY_ENV: json.dumps(payload)}, clear=False):
            chrome = module.build_bridge("chrome", stage="pre_action", prompt_index=1)
            chatgpt_app = module.build_bridge("chatgpt-app", stage="pre_action", prompt_index=1)

        self.assertEqual(chrome["observed_target_classification"], "chrome")
        self.assertEqual(chatgpt_app["observed_target_classification"], "chatgpt-app")
        self.assertEqual(chrome["requested_target"], "chrome")
        self.assertEqual(chatgpt_app["requested_target"], "chatgpt-app")
        self.assertFalse(chrome["live_observation_performed"])
        self.assertFalse(chatgpt_app["live_observation_performed"])
        self.assertEqual(chrome["evidence_source"], "synthetic_fixture")
        self.assertEqual(chatgpt_app["evidence_source"], "synthetic_fixture")

    def test_workspace_phase13_synthetic_fixture_overrides_static_truth_claims(self) -> None:
        module = load_workspace_phase13_bridge_fixture()
        payload = {
            "completion_summary": {
                "observed_target_classification": "chrome",
                "ui_state_classification": "response_complete_visible",
                "confidence": 0.99,
                "reason": "Static JSON claims that a response is complete.",
                "live_observation_performed": True,
                "evidence_source": "truthful_live_observation",
            }
        }

        with patch.dict(os.environ, {module.SUMMARY_ENV: json.dumps(payload)}, clear=False):
            summary = module.build_bridge("chrome", stage="completion_observation", prompt_index=1)

        completion = gc_desktop_autorunner.phase13_completion_from_bridge_summary("chrome", summary)
        self.assertFalse(summary["live_observation_performed"])
        self.assertEqual(summary["evidence_source"], "synthetic_fixture")
        self.assertEqual(completion.completion_status, "paused")
        self.assertEqual(completion.safety_result, "paused_due_to_untrusted_completion_evidence_source")

    def test_phase13_truthful_live_completion_bridge_resolves_through_environment(self) -> None:
        dev_path = str(Path(__file__).resolve().parent / "dev")
        bridge_spec = "phase13_truthful_live_completion_bridge:build_bridge"

        with patch.object(sys, "path", [dev_path, *sys.path]):
            with patch.dict(
                os.environ,
                {gc_desktop_autorunner.PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV: bridge_spec},
                clear=False,
            ):
                bridge, reason = gc_desktop_autorunner.resolve_phase13_cli_bridge()

        self.assertTrue(callable(bridge))
        self.assertIn(gc_desktop_autorunner.PHASE13_CODEX_SESSION_AUTOMATION_BRIDGE_ENV, reason)

    def test_phase13_truthful_live_completion_bridge_refuses_static_completion_claim(self) -> None:
        module = load_workspace_phase13_truthful_live_completion_bridge()

        def static_completion_observer(*_args, **_kwargs):
            return {
                "observed_target_classification": "chrome",
                "ui_state_classification": "response_complete_visible",
                "confidence": 0.99,
                "reason": "Static or synthetic observer data claims completion.",
                "live_observation_performed": False,
                "evidence_source": "synthetic_fixture",
            }

        summary = module.build_bridge(
            "chrome",
            stage="completion_observation",
            prompt_index=1,
            foreground_reader=foreground_reader_for("Google Chrome"),
            live_completion_observer=static_completion_observer,
        )
        completion = gc_desktop_autorunner.phase13_completion_from_bridge_summary("chrome", summary)

        self.assertEqual(summary["ui_state_classification"], "response_completion_unavailable")
        self.assertFalse(summary["live_observation_performed"])
        self.assertEqual(summary["evidence_source"], "synthetic_fixture")
        self.assertNotEqual(completion.completion_status, "complete")

    def test_phase13_truthful_live_completion_bridge_emits_completion_only_from_trusted_live_observer(self) -> None:
        module = load_workspace_phase13_truthful_live_completion_bridge()

        def trusted_completion_observer(*_args, **_kwargs):
            return {
                "observed_target_classification": "chrome",
                "ui_state_classification": "response_complete_visible",
                "confidence": 0.94,
                "reason": "A trusted high-level live observer reports visible completion.",
                "live_observation_performed": True,
                "evidence_source": "truthful_live_observation",
            }

        summary = module.build_bridge(
            "chrome",
            stage="completion_observation",
            prompt_index=1,
            foreground_reader=foreground_reader_for("Google Chrome"),
            live_completion_observer=trusted_completion_observer,
        )
        completion = gc_desktop_autorunner.phase13_completion_from_bridge_summary("chrome", summary)

        self.assertEqual(summary["ui_state_classification"], "response_complete_visible")
        self.assertTrue(summary["live_observation_performed"])
        self.assertEqual(summary["evidence_source"], "truthful_live_observation")
        self.assertEqual(completion.completion_status, "complete")

    def test_phase13_truthful_live_completion_bridge_unavailable_observation_pauses_safely(self) -> None:
        module = load_workspace_phase13_truthful_live_completion_bridge()

        summary = module.build_bridge(
            "chrome",
            stage="completion_observation",
            prompt_index=1,
            foreground_reader=foreground_reader_for("Google Chrome"),
        )
        completion = gc_desktop_autorunner.phase13_completion_from_bridge_summary("chrome", summary)

        self.assertEqual(summary["ui_state_classification"], "response_completion_unavailable")
        self.assertFalse(summary["live_observation_performed"])
        self.assertEqual(completion.completion_status, "paused")
        self.assertEqual(completion.safety_result, "paused_due_to_non_advanceable_completion_state")

    def test_phase13_truthful_live_completion_bridge_target_mismatch_returns_unknown(self) -> None:
        module = load_workspace_phase13_truthful_live_completion_bridge()

        def trusted_completion_observer(*_args, **_kwargs):
            return {
                "observed_target_classification": "chrome",
                "ui_state_classification": "response_complete_visible",
                "confidence": 0.94,
                "reason": "Observer claims Chrome completion.",
                "live_observation_performed": True,
                "evidence_source": "truthful_live_observation",
            }

        summary = module.build_bridge(
            "chrome",
            stage="completion_observation",
            prompt_index=1,
            foreground_reader=foreground_reader_for("ChatGPT"),
            live_completion_observer=trusted_completion_observer,
        )
        completion = gc_desktop_autorunner.phase13_completion_from_bridge_summary("chrome", summary)

        self.assertEqual(summary["observed_target_classification"], "chatgpt-app")
        self.assertNotEqual(summary["ui_state_classification"], "response_complete_visible")
        self.assertEqual(completion.completion_status, "unknown")
        self.assertEqual(completion.safety_result, "unknown_due_to_completion_target_mismatch")

    def test_phase13_target_specific_fixture_supports_pre_submission_fallback_but_pauses_on_synthetic_completion(
        self,
    ) -> None:
        module = load_workspace_phase13_bridge_fixture()
        payload = {
            "target_summaries": {
                "chrome": {
                    "pre_action_summary": {
                        "observed_target_classification": "chrome",
                        "ui_state_classification": "unknown",
                        "confidence": 0.1,
                        "reason": "Chrome target not ready.",
                    }
                },
                "chatgpt-app": {
                    "pre_action_summary": {
                        "observed_target_classification": "chatgpt-app",
                        "ui_state_classification": "prompt_input_visible",
                        "confidence": 0.9,
                        "reason": "ChatGPT.app input ready.",
                    },
                    "post_paste_summary": {
                        "observed_target_classification": "chatgpt-app",
                        "ui_state_classification": "prompt_input_contains_current_prompt",
                        "confidence": 0.91,
                        "reason": "Current prompt visible in intended ChatGPT.app input.",
                    },
                    "completion_summary": {
                        "observed_target_classification": "chatgpt-app",
                        "ui_state_classification": "response_complete_visible",
                        "confidence": 0.95,
                        "reason": "Completed ChatGPT.app response visible.",
                    },
                },
            }
        }

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="both")

            with patch.dict(os.environ, {module.SUMMARY_ENV: json.dumps(payload)}, clear=False):
                with patch.object(
                    gc_desktop_autorunner,
                    "resolve_phase13_cli_bridge",
                    return_value=(module.build_bridge, "bridge ready"),
                ):
                    result, output = run_phase13_with_guards(
                        [
                            "--phase13-development-only-codex-session-only-full-automation-test",
                            "--confirm-phase13-automation",
                            gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                            "--target",
                            "both",
                            "--phase13-backend",
                            "development-bridge",
                            "--state-path",
                            str(path),
                            "--phase13-completion-timeout-seconds",
                            "0.01",
                            "--phase13-completion-poll-seconds",
                            "0.001",
                        ]
                    )

            loaded = load_state(path).state
            self.assertEqual(result, 1)
            self.assertEqual(loaded.selected_target, "chatgpt-app")
            self.assertGreaterEqual(len(loaded.attempt_history), 3)
            self.assertEqual(loaded.attempt_history[0].prompt_index, 1)
            self.assertEqual(loaded.attempt_history[0].target_id, "chrome")
            self.assertEqual(loaded.attempt_history[0].stage, "pre_action")
            self.assertEqual(loaded.attempt_history[1].prompt_index, 1)
            self.assertEqual(loaded.attempt_history[1].target_id, "chatgpt-app")
            self.assertEqual(loaded.attempt_history[1].stage, "pre_action")
            self.assertEqual(loaded.attempt_history[2].prompt_index, 1)
            self.assertEqual(loaded.attempt_history[2].target_id, "chatgpt-app")
            self.assertEqual(loaded.attempt_history[2].stage, "activation")
            self.assertEqual(loaded.current_prompt_index, 1)
            self.assertEqual(loaded.per_prompt[0].status, "submitted")
            self.assertEqual(loaded.run_status, "paused")
            self.assertIn("Attempted targets: chrome, chatgpt-app", output)
            self.assertIn("Automation status: paused", output)
            self.assertIn("Completion evidence source: synthetic_fixture.", output)

    def test_phase13_does_not_auto_advance_on_immediate_truthful_completion_without_waiting_or_dwell(self) -> None:
        def immediate_completion_bridge(requested_target: str, *, stage: str = "pre_action", **_kwargs):
            if stage == "completion_observation":
                return {
                    "observed_target_classification": requested_target,
                    "ui_state_classification": "response_complete_visible",
                    "confidence": 0.95,
                    "reason": "Completed response visible immediately.",
                    "live_observation_performed": True,
                    "evidence_source": "truthful_live_observation",
                }
            if stage == "post_paste_verification":
                return {
                    "observed_target_classification": requested_target,
                    "ui_state_classification": "prompt_input_contains_current_prompt",
                    "confidence": 0.91,
                    "reason": "Current prompt visible in intended input.",
                    "live_observation_performed": True,
                    "evidence_source": "truthful_live_observation",
                }
            return {
                "observed_target_classification": requested_target,
                "ui_state_classification": "prompt_input_visible",
                "confidence": 0.9,
                "reason": "Prompt input visible for bounded automation.",
                "live_observation_performed": True,
                "evidence_source": "truthful_live_observation",
            }

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chrome")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase13_cli_bridge",
                return_value=(immediate_completion_bridge, "bridge ready"),
            ):
                result, output = run_phase13_with_guards(
                    [
                        "--phase13-development-only-codex-session-only-full-automation-test",
                        "--confirm-phase13-automation",
                        gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                        "--target",
                        "chrome",
                        "--phase13-backend",
                        "development-bridge",
                        "--state-path",
                        str(path),
                        "--phase13-completion-timeout-seconds",
                        "0.01",
                        "--phase13-completion-poll-seconds",
                        "0.001",
                    ]
                )

            loaded = load_state(path).state
            self.assertEqual(result, 1)
            self.assertEqual(loaded.current_prompt_index, 1)
            self.assertEqual(loaded.per_prompt[0].status, "submitted")
            self.assertEqual(loaded.run_status, "paused")
            self.assertIn("Automation status: paused", output)
            self.assertIn("Reason: Phase 13 timed out after 0.01 seconds waiting for explicit completion evidence.", output)

    def test_phase13_pauses_on_completion_uncertainty(self) -> None:
        truthful_bridge = make_truthful_live_full_automation_bridge()

        def uncertain_completion_bridge(requested_target: str, *, stage: str = "pre_action", **_kwargs):
            if stage == "completion_observation":
                return {
                    "observed_target_classification": requested_target,
                    "ui_state_classification": "response completion unavailable",
                    "confidence": 0.0,
                    "reason": "No reliable completion evidence available.",
                    "live_observation_performed": True,
                    "evidence_source": "truthful_live_observation",
                }
            return truthful_bridge(requested_target, stage=stage, **_kwargs)

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path, target="chrome")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase13_cli_bridge",
                return_value=(uncertain_completion_bridge, "bridge ready"),
            ):
                result, output = run_phase13_with_guards(
                    [
                        "--phase13-development-only-codex-session-only-full-automation-test",
                        "--confirm-phase13-automation",
                        gc_desktop_autorunner.PHASE13_CONFIRM_TEXT,
                        "--target",
                        "chrome",
                        "--phase13-backend",
                        "development-bridge",
                        "--state-path",
                        str(path),
                        "--phase13-completion-timeout-seconds",
                        "0.01",
                        "--phase13-completion-poll-seconds",
                        "0.001",
                    ]
                )

            loaded = load_state(path).state
            self.assertEqual(result, 1)
            self.assertEqual(loaded.current_prompt_index, 1)
            self.assertEqual(loaded.per_prompt[0].status, "submitted")
            self.assertEqual(loaded.run_status, "paused")
            self.assertIn("Automation status: paused", output)


if __name__ == "__main__":
    unittest.main()
