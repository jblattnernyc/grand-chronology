#!/usr/bin/env python3
"""Phase 14 tests for the official Codex Chrome Extension feasibility scaffold."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import gc_desktop_autorunner
from gc_desktop_state import save_state
from gc_phase13_backend import (
    PHASE14_CODEX_CHROME_EXTENSION_BACKEND,
    normalize_phase13_backend,
)


def write_pending_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
    save_state(state, path)


def write_state_at_prompt(path: Path, prompt_index: int) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
    state.current_prompt_index = prompt_index
    save_state(state, path)


def load_phase14_stage2e_bridge_module():
    module_path = Path(__file__).with_name("dev") / "phase14_stage2e_prompt_presence_bridge.py"
    spec = importlib.util.spec_from_file_location("phase14_stage2e_prompt_presence_bridge_for_tests", module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load the Phase 14 Stage 2E bridge module for tests.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_phase14_stage2e_observer_module():
    module_path = Path(__file__).with_name("dev") / "phase14_stage2e_official_extension_observer.py"
    spec = importlib.util.spec_from_file_location(
        "phase14_stage2e_official_extension_observer_for_tests",
        module_path,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load the Phase 14 Stage 2E observer module for tests.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Phase14CodexChromeExtensionFeasibilityTests(unittest.TestCase):
    def test_phase14_command_has_dedicated_help_entry(self) -> None:
        with redirect_stdout(StringIO()) as output:
            with self.assertRaises(SystemExit) as cm:
                gc_desktop_autorunner.main(["--help"])

        self.assertEqual(cm.exception.code, 0)
        self.assertIn(gc_desktop_autorunner.PHASE14_CODEX_CHROME_EXTENSION_COMMAND, output.getvalue())
        self.assertIn(gc_desktop_autorunner.PHASE14_LIVE_READONLY_OBSERVATION_COMMAND, output.getvalue())
        self.assertIn(gc_desktop_autorunner.PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND, output.getvalue())
        self.assertIn("--phase14-test-prompt-index", output.getvalue())

        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as multiple:
                gc_desktop_autorunner.main(
                    ["--status", gc_desktop_autorunner.PHASE14_LIVE_READONLY_OBSERVATION_COMMAND]
                )
        self.assertNotEqual(multiple.exception.code, 0)

    def test_phase14_feasibility_report_is_read_only_and_does_not_resolve_phase13_bridge(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase13_cli_bridge",
                side_effect=AssertionError("Phase 14 report must not resolve the Phase 13 bridge."),
            ), patch.object(
                gc_desktop_autorunner,
                "resolve_phase14_cli_bridge",
                side_effect=AssertionError("Static Phase 14 report must not resolve the live Phase 14 bridge."),
            ), patch.object(
                gc_desktop_autorunner,
                "resolve_phase14_prompt_presence_cli_bridge",
                side_effect=AssertionError("Static Phase 14 report must not resolve the Stage 2 bridge."),
            ):
                output = StringIO()
                with redirect_stdout(output):
                    result = gc_desktop_autorunner.main(
                        [
                            gc_desktop_autorunner.PHASE14_CODEX_CHROME_EXTENSION_COMMAND,
                            "--state-path",
                            str(path),
                        ]
                    )

            after = path.read_text(encoding="utf-8")
            report = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("Phase 14", report)
            self.assertIn("official Codex Chrome Extension", report)
            self.assertIn("Narrow browser-control exception", report)
            self.assertIn("Codex Chrome Extension invoked: no", report)
            self.assertIn("Prompt #35 automated: no", report)
            self.assertIn("Local autorunner state mutated: no", report)

    def test_phase14_live_readonly_observation_is_unavailable_without_bridge_and_does_not_mutate_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            output = StringIO()
            with redirect_stdout(output):
                result = gc_desktop_autorunner.main(
                    [
                        gc_desktop_autorunner.PHASE14_LIVE_READONLY_OBSERVATION_COMMAND,
                        "--state-path",
                        str(path),
                    ]
                )

            after = path.read_text(encoding="utf-8")
            report = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("Live read-only Phase 14 official Codex Chrome Extension observation report.", report)
            self.assertIn("Observation status: unavailable", report)
            self.assertIn("Bridge invoked: no", report)
            self.assertIn("Codex Chrome Extension invoked by bridge summary: no", report)
            self.assertIn("Prompt submitted: no", report)
            self.assertIn("Local autorunner state mutated: no", report)

    def test_phase14_prompt_presence_verification_is_unavailable_without_bridge_and_does_not_mutate_state(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            output = StringIO()
            with redirect_stdout(output):
                result = gc_desktop_autorunner.main(
                    [
                        gc_desktop_autorunner.PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND,
                        "--state-path",
                        str(path),
                    ]
                )

            after = path.read_text(encoding="utf-8")
            report = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("Phase 14 non-submitting prompt-presence verification report.", report)
            self.assertIn("Verification status: unavailable", report)
            self.assertIn("Bridge invoked: no", report)
            self.assertIn("Prompt submitted: no", report)
            self.assertIn("Local autorunner state mutated: no", report)

    def test_phase14_prompt_presence_verification_passes_current_prompt_to_bridge(self) -> None:
        captured = {}

        def bridge(requested_target: str, **kwargs: object) -> dict[str, object]:
            captured["requested_target"] = requested_target
            captured.update(kwargs)
            return {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "send_button_visible": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_method": "click_type",
                "prompt_entry_attempted": True,
                "prompt_entry_initial_method": "click_type",
                "prompt_entry_fallback_method": "dom_cua_type",
                "prompt_entry_fallback_attempted": False,
                "prompt_entry_error_classification": "none",
                "prompt_input_selector": "#prompt-textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_focus_verified": True,
                "prompt_input_focus_method": "active_element_check",
                "prompt_input_focus_error_classification": "none",
                "prompt_input_active_selector": "#prompt-textarea",
                "prompt_input_active_matches_expected": True,
                "prompt_submitted": False,
                "confidence": 0.92,
                "reason": "Current canonical prompt was verified in a disposable ChatGPT input.",
                "codex_chrome_extension_invoked": True,
                "live_observation_performed": True,
                "tab_created": True,
                "tab_finalized": True,
            }

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase14_prompt_presence_cli_bridge",
                return_value=(bridge, "loaded test Stage 2 bridge"),
            ):
                output = StringIO()
                with redirect_stdout(output):
                    result = gc_desktop_autorunner.main(
                        [
                            gc_desktop_autorunner.PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND,
                            "--state-path",
                            str(path),
                        ]
                    )

            after = path.read_text(encoding="utf-8")
            report = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertEqual(captured["requested_target"], "chrome")
            self.assertEqual(captured["stage"], "prompt_presence_verification")
            self.assertEqual(captured["prompt_index"], 1)
            self.assertEqual(captured["topic"], "the Big Bang")
            self.assertEqual(captured["prompt_text"], gc_desktop_autorunner.get_prompt("the Big Bang", 1))
            self.assertFalse(captured["submit"])
            self.assertIn("Verification status: verified", report)
            self.assertIn("Prompt input contains current prompt: yes", report)
            self.assertIn("Prompt entry method: click_type", report)
            self.assertIn("Prompt entry attempted: yes", report)
            self.assertIn("Prompt entry initial method: click_type", report)
            self.assertIn("Prompt entry fallback method: dom_cua_type", report)
            self.assertIn("Prompt entry fallback attempted: no", report)
            self.assertIn("Prompt entry error classification: none", report)
            self.assertIn("Prompt input selector: #prompt-textarea", report)
            self.assertIn("Prompt input selector count: 1", report)
            self.assertIn("Prompt input visible count: 1", report)
            self.assertIn("Prompt input focus verified: yes", report)
            self.assertIn("Prompt input focus method: active_element_check", report)
            self.assertIn("Prompt input focus error classification: none", report)
            self.assertIn("Prompt input active selector: #prompt-textarea", report)
            self.assertIn("Prompt input active matches expected: yes", report)
            self.assertIn("Prompt typed: yes", report)
            self.assertIn("Prompt submitted: no", report)
            self.assertIn("Non-submitting result: yes", report)
            self.assertIn("Prompt #35 involved: no", report)

    def test_phase14_prompt_presence_verification_defaults_to_prompt_1_without_mutating_saved_index(self) -> None:
        captured = {}

        def bridge(requested_target: str, **kwargs: object) -> dict[str, object]:
            captured["requested_target"] = requested_target
            captured.update(kwargs)
            return {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "send_button_visible": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_method": "click_type",
                "prompt_submitted": False,
                "confidence": 0.92,
                "reason": "Prompt #1 was verified in a disposable ChatGPT input.",
                "codex_chrome_extension_invoked": True,
                "live_observation_performed": True,
                "tab_created": True,
                "tab_finalized": True,
            }

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_state_at_prompt(path, 5)
            before = path.read_text(encoding="utf-8")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase14_prompt_presence_cli_bridge",
                return_value=(bridge, "loaded test Stage 2 bridge"),
            ):
                output = StringIO()
                with redirect_stdout(output):
                    result = gc_desktop_autorunner.main(
                        [
                            gc_desktop_autorunner.PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND,
                            "--state-path",
                            str(path),
                        ]
                    )

            after = path.read_text(encoding="utf-8")
            report = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertEqual(captured["prompt_index"], 1)
            self.assertEqual(captured["prompt_text"], gc_desktop_autorunner.get_prompt("the Big Bang", 1))
            self.assertIn("Prompt index: 1", report)
            self.assertIn("Prompt text: What is the Big Bang?", report)
            self.assertIn("Saved current prompt index: 5", report)
            self.assertIn("Phase 14 test prompt index: 1", report)
            self.assertIn("Phase 14 test prompt text: What is the Big Bang?", report)

    def test_phase14_prompt_presence_verification_accepts_phase14_test_prompt_index_override(self) -> None:
        captured = {}

        def bridge(requested_target: str, **kwargs: object) -> dict[str, object]:
            captured["requested_target"] = requested_target
            captured.update(kwargs)
            return {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "send_button_visible": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_method": "focus_type",
                "prompt_submitted": False,
                "confidence": 0.92,
            }

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_state_at_prompt(path, 5)
            before = path.read_text(encoding="utf-8")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase14_prompt_presence_cli_bridge",
                return_value=(bridge, "loaded test Stage 2 bridge"),
            ):
                output = StringIO()
                with redirect_stdout(output):
                    result = gc_desktop_autorunner.main(
                        [
                            gc_desktop_autorunner.PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND,
                            "--phase14-test-prompt-index",
                            "2",
                            "--state-path",
                            str(path),
                        ]
                    )

            after = path.read_text(encoding="utf-8")
            report = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertEqual(captured["prompt_index"], 2)
            self.assertEqual(
                captured["prompt_text"],
                gc_desktop_autorunner.get_prompt("the Big Bang", 2),
            )
            self.assertIn("Prompt index: 2", report)
            self.assertIn("Phase 14 test prompt index: 2", report)
            self.assertIn("Saved current prompt index: 5", report)

    def test_phase14_prompt_presence_verification_rejects_prompt_35_test_override(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_state_at_prompt(path, 5)
            before = path.read_text(encoding="utf-8")

            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase14_prompt_presence_cli_bridge",
                side_effect=AssertionError("Prompt #35 rejection must occur before bridge resolution."),
            ):
                stderr = StringIO()
                with redirect_stderr(stderr):
                    with self.assertRaises(SystemExit) as cm:
                        gc_desktop_autorunner.main(
                            [
                                gc_desktop_autorunner.PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND,
                                "--phase14-test-prompt-index",
                                "35",
                                "--state-path",
                                str(path),
                            ]
                        )

            after = path.read_text(encoding="utf-8")
            self.assertNotEqual(cm.exception.code, 0)
            self.assertEqual(before, after)
            self.assertIn("Prompt #35 is excluded", stderr.getvalue())

    def test_phase14_prompt_presence_verification_rejects_general_prompt_index(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_state_at_prompt(path, 5)

            stderr = StringIO()
            with redirect_stderr(stderr):
                with self.assertRaises(SystemExit) as cm:
                    gc_desktop_autorunner.main(
                        [
                            gc_desktop_autorunner.PHASE14_PROMPT_PRESENCE_VERIFICATION_COMMAND,
                            "--prompt-index",
                            "1",
                            "--state-path",
                            str(path),
                        ]
                    )

            self.assertNotEqual(cm.exception.code, 0)
            self.assertIn("--phase14-test-prompt-index", stderr.getvalue())

    def test_phase14_prompt_presence_verification_refuses_submission_signal(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_submitted": True,
                "confidence": 0.95,
            },
        )

        self.assertEqual(result.observation_status, "refused")
        self.assertIn("bridge_prompt_submitted", result.reason)
        self.assertTrue(result.prompt_submitted)
        self.assertFalse(result.read_only)

    def test_phase14_prompt_presence_verification_normalizes_prompt_entry_method(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_method": "focus type",
                "prompt_submitted": False,
                "confidence": 0.95,
            },
        )

        self.assertEqual(result.observation_status, "verified")
        self.assertEqual(result.prompt_entry_method, "focus_type")
        self.assertEqual(result.to_dict()["prompt_entry_method"], "focus_type")

    def test_phase14_prompt_presence_verification_records_composer_readiness_metadata(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": False,
                "prompt_input_visible_count": 1,
                "prompt_input_selector": '[data-testid="prompt-textarea"]',
                "prompt_input_selector_count": 1,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_method": "click_type",
                "prompt_submitted": False,
                "confidence": 0.95,
            },
        )

        self.assertEqual(result.observation_status, "verified")
        self.assertTrue(result.prompt_input_visible)
        self.assertEqual(result.prompt_input_selector, "[data-testid='prompt-textarea']")
        self.assertEqual(result.prompt_input_selector_count, 1)
        self.assertEqual(result.prompt_input_visible_count, 1)
        self.assertEqual(result.to_dict()["prompt_input_visible_count"], 1)

    def test_phase14_prompt_presence_verification_records_focus_verified_with_confirmed_presence(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_focus_verified": True,
                "prompt_input_focus_method": "active element check",
                "prompt_input_focus_error_classification": "none",
                "prompt_input_active_selector": "textarea",
                "prompt_input_active_matches_expected": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_attempted": True,
                "prompt_entry_method": "focus_and_type",
                "prompt_submitted": False,
                "confidence": 0.95,
            },
        )

        self.assertEqual(result.observation_status, "verified")
        self.assertTrue(result.prompt_input_focus_verified)
        self.assertEqual(result.prompt_input_focus_method, "active_element_check")
        self.assertEqual(result.prompt_input_focus_error_classification, "none")
        self.assertEqual(result.prompt_input_active_selector, "textarea")
        self.assertTrue(result.prompt_input_active_matches_expected)
        self.assertEqual(result.prompt_entry_method, "focus_and_type")
        self.assertTrue(result.prompt_input_contains_current_prompt)
        self.assertTrue(result.prompt_presence_checked)
        self.assertFalse(result.prompt_submitted)
        self.assertEqual(result.to_dict()["prompt_input_focus_verified"], True)

    def test_phase14_prompt_presence_verification_reports_focus_verified_but_readback_failed(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input missing current prompt",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_focus_verified": True,
                "prompt_input_focus_method": "locator_focus",
                "prompt_input_focus_error_classification": "none",
                "prompt_input_active_selector": "textarea",
                "prompt_input_active_matches_expected": True,
                "prompt_input_contains_current_prompt": False,
                "prompt_presence_checked": True,
                "prompt_typed": False,
                "prompt_entry_attempted": True,
                "prompt_entry_method": "focus_and_type",
                "prompt_entry_error_classification": "focus_and_type_failed",
                "prompt_submitted": False,
                "confidence": 0.35,
                "reason": "Focus was verified, but bounded readback did not confirm Prompt #1 text.",
            },
        )

        self.assertEqual(result.observation_status, "missing")
        self.assertEqual(result.safety_result, "missing_phase14_prompt_presence_no_submission")
        self.assertTrue(result.prompt_input_focus_verified)
        self.assertTrue(result.prompt_input_active_matches_expected)
        self.assertFalse(result.prompt_input_contains_current_prompt)
        self.assertTrue(result.prompt_presence_checked)
        self.assertFalse(result.prompt_typed)
        self.assertEqual(result.prompt_entry_error_classification, "focus_and_type_failed")
        self.assertFalse(result.prompt_submitted)

    def test_phase14_prompt_presence_verification_treats_focus_contradiction_as_unknown(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_focus_verified": True,
                "prompt_input_focus_method": "active_element_check",
                "prompt_input_focus_error_classification": "none",
                "prompt_input_active_selector": "body",
                "prompt_input_active_matches_expected": False,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_method": "focus_and_type",
                "prompt_submitted": False,
                "confidence": 0.95,
                "reason": "The active element did not match the expected prompt input.",
            },
        )

        self.assertEqual(result.observation_status, "unknown")
        self.assertEqual(result.ui_state_classification, "ambiguous_input_focus")
        self.assertEqual(result.safety_result, "unknown_phase14_prompt_input_focus_contradiction")
        self.assertTrue(result.prompt_input_focus_verified)
        self.assertEqual(result.prompt_input_active_selector, "body")
        self.assertFalse(result.prompt_input_active_matches_expected)
        self.assertFalse(result.prompt_input_contains_current_prompt)
        self.assertFalse(result.prompt_presence_checked)
        self.assertFalse(result.prompt_submitted)

    def test_phase14_prompt_presence_verification_records_focus_and_type_fallback_as_nonsubmitting(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_focus_verified": True,
                "prompt_input_focus_method": "locator_focus",
                "prompt_input_focus_error_classification": "none",
                "prompt_input_active_selector": "textarea",
                "prompt_input_active_matches_expected": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_attempted": True,
                "prompt_entry_method": "focus_and_type",
                "prompt_entry_initial_method": "click_type",
                "prompt_entry_fallback_method": "focus_and_type",
                "prompt_entry_fallback_attempted": True,
                "prompt_entry_error_classification": "locator_type_failed",
                "prompt_submitted": False,
                "prompt_marked_complete": False,
                "prompt_advanced": False,
                "prompt_35_involved": False,
                "confidence": 0.95,
            },
        )

        self.assertEqual(result.observation_status, "verified")
        self.assertEqual(result.prompt_entry_method, "focus_and_type")
        self.assertEqual(result.prompt_entry_fallback_method, "focus_and_type")
        self.assertTrue(result.prompt_entry_fallback_attempted)
        self.assertEqual(result.prompt_entry_error_classification, "locator_type_failed")
        self.assertFalse(result.prompt_submitted)
        self.assertFalse(result.prompt_marked_complete)
        self.assertFalse(result.prompt_advanced)
        self.assertFalse(result.prompt_35_involved)

    def test_phase14_stage2e_bridge_is_unavailable_without_explicit_observer(self) -> None:
        bridge = load_phase14_stage2e_bridge_module()
        summary = bridge.build_bridge(
            "chrome",
            prompt_index=1,
            topic="the Big Bang",
            prompt_text=gc_desktop_autorunner.get_prompt("the Big Bang", 1),
        )
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary("chrome", summary)

        self.assertEqual(result.observation_status, "unavailable")
        self.assertIn("prompt-presence observer is configured", result.reason)
        self.assertTrue(result.bridge_invoked)
        self.assertFalse(result.codex_chrome_extension_invoked)
        self.assertFalse(result.prompt_typed)
        self.assertFalse(result.prompt_submitted)
        self.assertFalse(result.prompt_35_involved)

    def test_phase14_stage2e_bridge_accepts_bounded_observer_metadata(self) -> None:
        bridge = load_phase14_stage2e_bridge_module()
        captured = {}

        def observer(requested_target: str, **kwargs: object) -> dict[str, object]:
            captured["requested_target"] = requested_target
            captured.update(kwargs)
            return {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_focus_verified": True,
                "prompt_input_focus_method": "active_element_check",
                "prompt_input_focus_error_classification": "none",
                "prompt_input_active_selector": "textarea",
                "prompt_input_active_matches_expected": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_attempted": True,
                "prompt_entry_method": "focus_and_type",
                "prompt_entry_initial_method": "locator_focus",
                "prompt_entry_fallback_method": "focus_and_type",
                "prompt_entry_fallback_attempted": True,
                "prompt_entry_error_classification": "locator_type_failed",
                "prompt_submitted": False,
                "prompt_marked_complete": False,
                "prompt_advanced": False,
                "prompt_35_involved": False,
                "confidence": 0.94,
            }

        summary = bridge.build_bridge(
            "chrome",
            prompt_index=1,
            topic="the Big Bang",
            prompt_text=gc_desktop_autorunner.get_prompt("the Big Bang", 1),
            live_prompt_presence_observer=observer,
        )
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary("chrome", summary)

        self.assertEqual(captured["requested_target"], "chrome")
        self.assertEqual(captured["stage"], "prompt_presence_verification")
        self.assertEqual(captured["prompt_index"], 1)
        self.assertFalse(captured["submit"])
        self.assertEqual(result.observation_status, "verified")
        self.assertTrue(result.prompt_input_focus_verified)
        self.assertTrue(result.prompt_input_active_matches_expected)
        self.assertEqual(result.prompt_entry_method, "focus_and_type")
        self.assertFalse(result.prompt_submitted)
        self.assertFalse(result.prompt_marked_complete)
        self.assertFalse(result.prompt_advanced)
        self.assertFalse(result.prompt_35_involved)

    def test_phase14_stage2e_bridge_preserves_prohibited_observer_submission_signal(self) -> None:
        bridge = load_phase14_stage2e_bridge_module()

        def observer(_requested_target: str, **_kwargs: object) -> dict[str, object]:
            return {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_visible_count": 1,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_submitted": True,
                "confidence": 0.99,
            }

        summary = bridge.build_bridge("chrome", live_prompt_presence_observer=observer)
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary("chrome", summary)

        self.assertEqual(result.observation_status, "refused")
        self.assertIn("bridge_prompt_submitted", result.reason)
        self.assertTrue(result.prompt_submitted)

    def test_phase14_stage2e_official_extension_observer_is_unavailable_without_provider(self) -> None:
        observer = load_phase14_stage2e_observer_module()
        summary = observer.observe_prompt_presence(
            "chrome",
            prompt_index=1,
            topic="the Big Bang",
            prompt_text=gc_desktop_autorunner.get_prompt("the Big Bang", 1),
        )
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary("chrome", summary)

        self.assertEqual(result.observation_status, "unavailable")
        self.assertIn("No official Codex Chrome Extension provider is configured", result.reason)
        self.assertTrue(result.bridge_invoked)
        self.assertFalse(result.codex_chrome_extension_invoked)
        self.assertFalse(result.prompt_typed)
        self.assertFalse(result.prompt_submitted)

    def test_phase14_stage2e_official_extension_observer_accepts_bounded_provider_metadata(self) -> None:
        observer = load_phase14_stage2e_observer_module()
        captured = {}

        def provider(requested_target: str, **kwargs: object) -> dict[str, object]:
            captured["requested_target"] = requested_target
            captured.update(kwargs)
            return {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_focus_verified": True,
                "prompt_input_focus_method": "active_element_check",
                "prompt_input_focus_error_classification": "none",
                "prompt_input_active_selector": "textarea",
                "prompt_input_active_matches_expected": True,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_attempted": True,
                "prompt_entry_method": "focus_and_type",
                "prompt_submitted": False,
                "confidence": 0.96,
                "reason": "Official-extension provider returned bounded prompt-presence metadata.",
            }

        summary = observer.observe_prompt_presence(
            "chrome",
            prompt_index=1,
            topic="the Big Bang",
            prompt_text=gc_desktop_autorunner.get_prompt("the Big Bang", 1),
            official_extension_provider=provider,
        )
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary("chrome", summary)

        self.assertEqual(captured["requested_target"], "chrome")
        self.assertEqual(captured["stage"], "prompt_presence_verification")
        self.assertEqual(captured["prompt_index"], 1)
        self.assertFalse(captured["submit"])
        self.assertEqual(result.observation_status, "verified")
        self.assertTrue(result.codex_chrome_extension_invoked)
        self.assertTrue(result.prompt_input_focus_verified)
        self.assertEqual(result.prompt_entry_method, "focus_and_type")
        self.assertTrue(result.prompt_input_contains_current_prompt)
        self.assertFalse(result.prompt_submitted)

    def test_phase14_stage2e_official_extension_observer_flags_raw_provider_content(self) -> None:
        observer = load_phase14_stage2e_observer_module()

        def provider(_requested_target: str, **_kwargs: object) -> dict[str, object]:
            return {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input visible",
                "prompt_input_visible": True,
                "raw_dom_snapshot": "<html>not stored by the observer adapter</html>",
                "confidence": 0.9,
            }

        summary = observer.observe_prompt_presence("chrome", official_extension_provider=provider)
        self.assertNotIn("raw_dom_snapshot", summary)

        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary("chrome", summary)
        self.assertEqual(result.observation_status, "refused")
        self.assertTrue(result.raw_dom_snapshots_stored)
        self.assertIn("bridge_raw_dom_snapshots_stored", result.reason)

    def test_phase14_prompt_presence_verification_records_successful_entry_fallback(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": True,
                "prompt_entry_attempted": True,
                "prompt_entry_method": "dom_cua_type",
                "prompt_entry_initial_method": "click_type",
                "prompt_entry_fallback_method": "dom_cua_type",
                "prompt_entry_fallback_attempted": True,
                "prompt_entry_error_classification": "locator type failed",
                "prompt_submitted": False,
                "confidence": 0.95,
            },
        )

        self.assertEqual(result.observation_status, "verified")
        self.assertTrue(result.prompt_entry_attempted)
        self.assertEqual(result.prompt_entry_method, "dom_cua_type")
        self.assertEqual(result.prompt_entry_initial_method, "click_type")
        self.assertEqual(result.prompt_entry_fallback_method, "dom_cua_type")
        self.assertTrue(result.prompt_entry_fallback_attempted)
        self.assertEqual(result.prompt_entry_error_classification, "locator_type_failed")
        self.assertTrue(result.prompt_typed)
        self.assertFalse(result.prompt_submitted)

    def test_phase14_prompt_presence_verification_reports_failed_entry_without_verification(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "unknown",
                "prompt_input_visible": True,
                "prompt_input_selector": "textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_visible_count": 1,
                "send_button_visible": True,
                "prompt_presence_checked": False,
                "prompt_input_contains_current_prompt": False,
                "prompt_typed": False,
                "prompt_entry_attempted": True,
                "prompt_entry_method": "click_type",
                "prompt_entry_initial_method": "click_type",
                "prompt_entry_fallback_method": "dom_cua_type",
                "prompt_entry_fallback_attempted": False,
                "prompt_entry_error_classification": "locator_type_failed",
                "prompt_submitted": False,
                "confidence": 0.0,
                "reason": "Composer was visible, but the first typed-entry method failed before text entry.",
            },
        )

        self.assertEqual(result.observation_status, "unknown")
        self.assertEqual(result.safety_result, "unknown_phase14_prompt_presence_not_checked")
        self.assertTrue(result.prompt_input_visible)
        self.assertFalse(result.prompt_typed)
        self.assertFalse(result.prompt_input_contains_current_prompt)
        self.assertFalse(result.prompt_presence_checked)
        self.assertTrue(result.prompt_entry_attempted)
        self.assertEqual(result.prompt_entry_initial_method, "click_type")
        self.assertEqual(result.prompt_entry_fallback_method, "dom_cua_type")
        self.assertFalse(result.prompt_entry_fallback_attempted)
        self.assertEqual(result.prompt_entry_error_classification, "locator_type_failed")

    def test_phase14_prompt_presence_verification_treats_visibility_contradiction_as_unknown(self) -> None:
        result = gc_desktop_autorunner.phase14_prompt_presence_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt input contains current prompt",
                "prompt_input_visible": False,
                "prompt_input_visible_count": 0,
                "prompt_input_selector": "#prompt-textarea",
                "prompt_input_selector_count": 1,
                "prompt_input_contains_current_prompt": True,
                "prompt_presence_checked": True,
                "prompt_typed": False,
                "prompt_entry_method": "click_type",
                "prompt_submitted": False,
                "confidence": 0.95,
                "reason": "Prompt input selector was present but not visibly confirmed.",
            },
        )

        self.assertEqual(result.observation_status, "unknown")
        self.assertEqual(result.ui_state_classification, "ambiguous_input_focus")
        self.assertFalse(result.prompt_input_visible)
        self.assertFalse(result.prompt_input_contains_current_prompt)
        self.assertFalse(result.prompt_presence_checked)
        self.assertEqual(result.safety_result, "unknown_phase14_prompt_input_visibility_contradiction")
        self.assertEqual(result.prompt_input_selector, "#prompt-textarea")
        self.assertEqual(result.prompt_input_selector_count, 1)
        self.assertEqual(result.prompt_input_visible_count, 0)

    def test_phase14_live_readonly_observation_accepts_bounded_prompt_surface_summary(self) -> None:
        summary = {
            "observed_target_classification": "chatgpt-web",
            "ui_state_classification": "prompt_input_visible",
            "prompt_input_visible": True,
            "send_button_visible": True,
            "confidence": 0.9,
            "reason": "Disposable ChatGPT tab showed prompt input and send button.",
            "bridge_available": True,
            "bridge_invoked": True,
            "codex_chrome_extension_invoked": True,
            "live_observation_performed": True,
            "tab_created": True,
            "tab_finalized": True,
            "prompt_submitted": False,
            "prompt_35_involved": False,
            "user_tabs_claimed_or_inspected": False,
            "cookies_storage_profiles_passwords_history_inspected": False,
        }

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            bridge = lambda _requested_target: summary
            with patch.object(
                gc_desktop_autorunner,
                "resolve_phase14_cli_bridge",
                return_value=(bridge, "loaded test Phase 14 bridge"),
            ):
                output = StringIO()
                with redirect_stdout(output):
                    result = gc_desktop_autorunner.main(
                        [
                            gc_desktop_autorunner.PHASE14_LIVE_READONLY_OBSERVATION_COMMAND,
                            "--state-path",
                            str(path),
                        ]
                    )

            after = path.read_text(encoding="utf-8")
            report = output.getvalue()
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("Observation status: observed", report)
            self.assertIn("Observed target classification: chatgpt-web", report)
            self.assertIn("UI state classification: prompt_input_and_send_button_visible", report)
            self.assertIn("Prompt input visible: yes", report)
            self.assertIn("Send button visible: yes", report)
            self.assertIn("Codex Chrome Extension invoked by bridge summary: yes", report)
            self.assertIn("Tab finalized or closed/released: yes", report)
            self.assertIn("Prompt submitted: no", report)
            self.assertIn("Prompt #35 involved: no", report)
            self.assertIn("Automatic advancement enabled: no", report)

    def test_phase14_live_readonly_observation_refuses_prohibited_bridge_summary(self) -> None:
        result = gc_desktop_autorunner.phase14_result_from_bridge_summary(
            "chrome",
            {
                "observed_target_classification": "chatgpt-web",
                "ui_state_classification": "prompt_input_visible",
                "prompt_input_visible": True,
                "send_button_visible": True,
                "prompt_submitted": True,
                "confidence": 0.95,
            },
        )

        self.assertEqual(result.observation_status, "refused")
        self.assertIn("bridge_prompt_submitted", result.reason)
        self.assertTrue(result.prompt_submitted)
        self.assertFalse(result.read_only)

    def test_phase14_backend_identifier_is_recognized_without_becoming_phase13_choice(self) -> None:
        self.assertEqual(
            normalize_phase13_backend(PHASE14_CODEX_CHROME_EXTENSION_BACKEND),
            PHASE14_CODEX_CHROME_EXTENSION_BACKEND,
        )
        self.assertNotIn(
            PHASE14_CODEX_CHROME_EXTENSION_BACKEND,
            gc_desktop_autorunner.PHASE13_BACKEND_IDS,
        )


if __name__ == "__main__":
    unittest.main()
