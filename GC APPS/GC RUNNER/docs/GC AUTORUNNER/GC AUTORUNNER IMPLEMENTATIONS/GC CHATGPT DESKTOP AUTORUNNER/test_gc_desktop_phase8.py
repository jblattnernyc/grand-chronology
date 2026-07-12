#!/usr/bin/env python3
"""Phase 8 tests for the read-only Computer Use feasibility scaffold."""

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


def run_with_phase8_guards(args: list[str]) -> tuple[int, str]:
    def fail_action(*_args, **_kwargs):
        raise AssertionError("Phase 8 feasibility scaffold must remain read-only.")

    with ExitStack() as stack:
        for function_name in MUTATION_OR_DESKTOP_FUNCTIONS:
            stack.enter_context(patch.object(gc_desktop_autorunner, function_name, side_effect=fail_action))
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


def write_pending_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
    save_state(state, path)


class Phase8ComputerUseScopeTests(unittest.TestCase):
    def test_phase8_report_without_existing_state_creates_no_state_and_invokes_no_computer_use(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing-state.json"

            result, output = run_with_phase8_guards(
                ["--phase8-computer-use-feasibility-report", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertFalse(path.exists())
            self.assertIn("Read-only Phase 8 Computer Use feasibility scope report", output)
            self.assertIn("pre-implementation scaffold only", output)
            self.assertIn("Computer Use imported or invoked: no", output)
            self.assertIn("Desktop inspected: no", output)
            self.assertIn("State mutated: no", output)
            self.assertIn("Clipboard written: no", output)
            self.assertIn("Prompt #35 automated: no", output)
            self.assertIn("Live Chrome, ChatGPT.app, macOS Accessibility permission", output)
            self.assertNotIn("computer_use", gc_desktop_autorunner.sys.modules)

    def test_phase8_report_does_not_mutate_saved_state_or_call_action_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_phase8_guards(
                ["--phase8-computer-use-feasibility-report", "--state-path", str(path)]
            )

            after = path.read_text(encoding="utf-8")
            state = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertEqual(state.current_prompt_index, 1)
            self.assertEqual(state.per_prompt[0].status, "pending")
            self.assertIn("Saved state is reported for operator context only", output)

    def test_phase8_scope_preserves_phase7_recommendation_and_readiness_gates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            result, output = run_with_phase8_guards(
                ["--phase8-computer-use-feasibility-report", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertIn("Current production recommendation remains: experimental supervised use only", output)
            self.assertIn("Readiness-approved targets: none", output)
            self.assertIn("Chrome readiness status: not approved", output)
            self.assertIn("ChatGPT.app readiness status: not approved", output)
            self.assertIn("Automatic advancement status: disabled", output)
            self.assertIn("Prompt #35 remains manual by default", output)
            self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())
            self.assertFalse(gc_desktop_autorunner.PHASE7_AUTOMATIC_ADVANCEMENT_ENABLED)

    def test_phase8_report_lists_allowed_surface_prohibitions_and_pause_conditions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            result, output = run_with_phase8_guards(
                ["--phase8-computer-use-feasibility-report", "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertIn("Allowed read-only Computer Use inspection surface", output)
            self.assertIn("Prohibited Computer Use actions", output)
            self.assertIn("Mandatory pause conditions", output)
            self.assertIn("Testing requirements before live observation", output)
            self.assertIn("No paste, typing, Return key", output)
            self.assertIn("No credential, cookie, browser profile", output)
            self.assertIn("login, account-selection, subscription, human-verification", output)

    def test_status_and_phase7_reports_still_do_not_invoke_computer_use(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)

            status_result, status_output = run_with_phase8_guards(["--status", "--state-path", str(path)])
            phase7_result, phase7_output = run_with_phase8_guards(
                ["--phase7-production-readiness-report", "--state-path", str(path)]
            )

            self.assertEqual(status_result, 0)
            self.assertEqual(phase7_result, 0)
            self.assertIn("does not import or invoke Computer Use", status_output)
            self.assertIn("Computer Use imported or invoked: no", phase7_output)
            self.assertNotIn("computer_use", gc_desktop_autorunner.sys.modules)


if __name__ == "__main__":
    unittest.main()
