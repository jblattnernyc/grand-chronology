#!/usr/bin/env python3
"""Phase 7 tests for production readiness review reporting."""

from __future__ import annotations

import tempfile
import unittest
from contextlib import ExitStack, redirect_stdout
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


def run_with_phase7_guards(args: list[str]) -> tuple[int, str]:
    def fail_action(*_args, **_kwargs):
        raise AssertionError("Phase 7 production readiness reporting must remain read-only.")

    with ExitStack() as stack:
        for function_name in MUTATION_OR_DESKTOP_FUNCTIONS:
            stack.enter_context(patch.object(gc_desktop_autorunner, function_name, side_effect=fail_action))
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


def write_stopped_big_bang_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
    state.per_prompt[0].status = "completed"
    gc_desktop_autorunner.stop_run(state, "Archived smoke-test run.")
    save_state(state, path)


class Phase7RecommendationTests(unittest.TestCase):
    def test_recommendation_is_conservative_and_deterministic(self) -> None:
        recommendation, category, reasons = gc_desktop_autorunner.phase7_production_recommendation()

        self.assertEqual(recommendation, "experimental supervised use only")
        self.assertEqual(category, "experimental only")
        self.assertTrue(any("manual" in reason.lower() for reason in reasons))
        self.assertTrue(any("Chrome is not readiness-approved" in reason for reason in reasons))
        self.assertTrue(any("ChatGPT.app is not readiness-approved" in reason for reason in reasons))
        self.assertTrue(any("Automatic advancement is disabled" in reason for reason in reasons))


class Phase7ReportReadOnlyTests(unittest.TestCase):
    def test_phase7_report_without_existing_state_creates_no_state_and_requires_no_live_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing-state.json"

            result, output = run_with_phase7_guards(
                ["--phase7-production-readiness-report", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertFalse(path.exists())
            self.assertIn("Read-only Phase 7 production readiness report", output)
            self.assertIn("Current recommendation: experimental supervised use only", output)
            self.assertIn("Recommendation category: experimental only", output)
            self.assertIn("Chrome required for this report: no", output)
            self.assertIn("ChatGPT.app required for this report: no", output)
            self.assertIn("macOS Accessibility permission required for this report: no", output)
            self.assertIn("Network access or live ChatGPT session required for this report: no", output)
            self.assertIn("State mutated: no", output)
            self.assertIn("Desktop action executed: no", output)
            self.assertIn("Clipboard written: no", output)
            self.assertIn("Computer Use invoked: no", output)

    def test_phase7_report_does_not_mutate_saved_state_or_call_action_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_stopped_big_bang_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_phase7_guards(
                ["--phase7-production-readiness-report", "--state-path", str(path)]
            )

            after = path.read_text(encoding="utf-8")
            state = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertEqual(state.run_status, "stopped")
            self.assertEqual(state.topic, "the Big Bang")
            self.assertIn("Existing saved run suitable for production use: no", output)
            self.assertIn("Big Bang smoke-test topic", output)
            self.assertIn("The saved run is stopped", output)

    def test_phase7_report_preserves_readiness_prompt35_and_computer_use_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_stopped_big_bang_state(path)

            result, output = run_with_phase7_guards(
                ["--phase7-production-readiness-report", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())
            self.assertFalse(gc_desktop_autorunner.PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED)
            self.assertIn("Readiness-approved targets: none", output)
            self.assertIn("Chrome readiness status: not approved", output)
            self.assertIn("ChatGPT.app readiness status: not approved", output)
            self.assertIn("Automatic advancement status: disabled", output)
            self.assertIn("possibly_complete probe results are insufficient", output)
            self.assertIn("Prompt #35 remains manual", output)
            self.assertIn("Prompt #35 automated: no", output)
            self.assertIn("Computer Use imported or invoked: no", output)
            self.assertNotIn("computer_use", gc_desktop_autorunner.sys.modules)

    def test_phase7_report_includes_failure_modes_recovery_permissions_and_verification(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_stopped_big_bang_state(path)

            result, output = run_with_phase7_guards(
                ["--phase7-production-readiness-report", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertIn("Required manual operator responsibilities", output)
            self.assertIn("Known failure modes", output)
            self.assertIn("Recovery procedures", output)
            self.assertIn("Required local permissions for guarded desktop actions", output)
            self.assertIn("Verification commands", output)
            self.assertIn("Chrome and ChatGPT.app did not expose reliable completion signals", output)
            self.assertIn("use --retry-current before resubmitting", output)
            self.assertIn("macOS Accessibility permission", output)
            self.assertIn("--phase7-production-readiness-report", output)


if __name__ == "__main__":
    unittest.main()
