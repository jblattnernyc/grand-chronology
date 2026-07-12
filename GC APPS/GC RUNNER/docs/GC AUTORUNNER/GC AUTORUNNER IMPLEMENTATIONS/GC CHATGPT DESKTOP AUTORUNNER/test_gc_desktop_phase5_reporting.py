#!/usr/bin/env python3
"""Phase 5 tests for conservative read-only reporting."""

from __future__ import annotations

import json
import tempfile
import unittest
from contextlib import ExitStack, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import gc_desktop_autorunner
from gc_desktop_autorunner_core import AUTOMATED_PROMPT_COUNT
from gc_desktop_control import get_target_descriptor, make_completion_probe_result
from gc_desktop_state import MANUAL_PROMPT_INDEX, load_state, save_state


DESKTOP_OR_STATE_MUTATION_FUNCTIONS = (
    "copy_prompt_1_to_clipboard",
    "activate_and_paste_prompt",
    "activate_and_paste_prompt_1",
    "activate_and_submit_prompt",
    "activate_and_submit_prompt_1",
    "probe_completion",
    "mark_current_prompt_complete",
    "save_state",
)


def write_pending_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
    save_state(state, path)


def write_submitted_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
    gc_desktop_autorunner.update_state_for_current_submission(state, "chatgpt-app")
    save_state(state, path)


def run_with_mutation_guards(args: list[str]) -> tuple[int, str]:
    def fail_action(*_args, **_kwargs):
        raise AssertionError("Phase 5 reporting command must not call mutation or desktop action paths.")

    with ExitStack() as stack:
        for function_name in DESKTOP_OR_STATE_MUTATION_FUNCTIONS:
            stack.enter_context(patch.object(gc_desktop_autorunner, function_name, side_effect=fail_action))
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


class Phase5ReportingReadOnlyTests(unittest.TestCase):
    def test_run_report_is_read_only_and_reports_next_action(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_submitted_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_mutation_guards(["--run-report", "--state-path", str(path)])

            after = path.read_text(encoding="utf-8")
            state = load_state(path).state
            self.assertEqual(result, 0)
            self.assertEqual(before, after)
            self.assertIn("Read-only local run report", output)
            self.assertIn("State mutated: no", output)
            self.assertIn("Desktop action executed: no", output)
            self.assertIn("Next required manual action", output)
            self.assertEqual(state.current_prompt_index, 1)
            self.assertEqual(state.per_prompt[0].status, "submitted")
            self.assertIsNone(state.per_prompt[0].completed_at_utc)

    def test_phase5_readiness_status_is_read_only_and_unapproved(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_pending_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_mutation_guards(["--phase5-readiness-status", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertEqual(before, path.read_text(encoding="utf-8"))
            self.assertIn("Readiness-approved targets: none", output)
            self.assertIn("No target is approved by default", output)
            self.assertIn("- chrome: not approved", output)
            self.assertIn("- chatgpt-app: not approved", output)
            self.assertIn("possibly_complete probe result remains insufficient", output)
            self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())

    def test_diagnostics_export_is_state_read_only_and_excludes_prohibited_content(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            output_path = Path(tmp) / "diagnostics.json"
            write_submitted_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_mutation_guards(
                ["--export-diagnostics", str(output_path), "--state-path", str(path)]
            )

            self.assertEqual(result, 0)
            self.assertEqual(before, path.read_text(encoding="utf-8"))
            self.assertTrue(output_path.exists())
            payload_text = output_path.read_text(encoding="utf-8")
            payload = json.loads(payload_text)
            self.assertIn("Phase 5 diagnostic metadata exported", output)
            self.assertEqual(payload["phase"], gc_desktop_autorunner.STATUS_LABEL)
            self.assertEqual(payload["status"], payload["phase"])
            self.assertEqual(payload["run"]["phase"], "phase-3")
            self.assertFalse(payload["prompt_35"]["metadata_contents_included"])
            self.assertFalse(payload["phase5_readiness"]["automatic_advancement_enabled"])
            self.assertEqual(payload["phase5_readiness"]["approved_targets"], [])
            self.assertIn("assistant response content", payload["excluded_material"])
            self.assertNotIn("AI-GENERATED TITLE", payload_text)
            self.assertNotIn("TIMESTAMP:", payload_text)
            self.assertNotIn("access_token", payload_text)
            self.assertNotIn("raw_accessibility_text", payload_text)

    def test_run_report_without_existing_state_does_not_create_state_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing-state.json"

            result, output = run_with_mutation_guards(["--run-report", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertFalse(path.exists())
            self.assertIn("No run exists", output)


class Phase5ReadinessStatusTests(unittest.TestCase):
    def test_possibly_complete_remains_insufficient_for_unapproved_targets(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
        state.run_status = "active"
        state.paused = False
        state.per_prompt[0].status = "response_waiting"
        state.per_prompt[0].submitted_at_utc = "2026-04-17T12:00:00.000000Z"
        target = get_target_descriptor("chrome")
        probe_result = make_completion_probe_result(
            target,
            "possibly_complete",
            0.99,
            "Synthetic possibly complete result.",
            foreground_application="Google Chrome",
            checked_at_utc="2026-04-17T12:00:01.000000Z",
        )

        allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(state, probe_result)

        self.assertFalse(allowed)
        self.assertIn("has not passed", reason)
        self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())


class Phase5NextActionGuidanceTests(unittest.TestCase):
    def test_next_action_guidance_for_no_run(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing_path = Path(tmp) / "missing-state.json"
            loaded = load_state(missing_path)
        guidance = gc_desktop_autorunner.next_required_manual_action(loaded.state, state_loaded=loaded.loaded)
        self.assertIn("No run exists", guidance)
        self.assertIn("--new-run", guidance)

    def test_next_action_guidance_for_pending_prompt(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
        guidance = gc_desktop_autorunner.next_required_manual_action(state)
        self.assertIn("Prompt #1 is pending", guidance)
        self.assertIn("--paste-current", guidance)

    def test_next_action_guidance_for_submitted_prompt(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
        gc_desktop_autorunner.update_state_for_current_submission(state, "chatgpt-app")
        guidance = gc_desktop_autorunner.next_required_manual_action(state)
        self.assertIn("Prompt #1 has been submitted", guidance)
        self.assertIn("--mark-complete", guidance)

    def test_next_action_guidance_for_stopped_run(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
        gc_desktop_autorunner.stop_run(state, "Smoke test stopped.")
        guidance = gc_desktop_autorunner.next_required_manual_action(state)
        self.assertIn("run is stopped", guidance)
        self.assertIn("Smoke test stopped", guidance)

    def test_next_action_guidance_for_failed_run(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
        state.failure_reason = "Desktop action failed."
        state.run_status = "paused"
        state.paused = True
        state.per_prompt[0].status = "failed"
        guidance = gc_desktop_autorunner.next_required_manual_action(state)
        self.assertIn("failure is recorded", guidance)
        self.assertIn("--retry-current", guidance)

    def test_next_action_guidance_for_prompt_35_handoff(self) -> None:
        state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
        for prompt in state.per_prompt[: AUTOMATED_PROMPT_COUNT - 1]:
            prompt.status = "completed"
        state.current_prompt_index = AUTOMATED_PROMPT_COUNT
        state.per_prompt[AUTOMATED_PROMPT_COUNT - 1].status = "submitted"

        gc_desktop_autorunner.mark_current_prompt_complete(state)

        self.assertEqual(state.current_prompt_index, MANUAL_PROMPT_INDEX)
        guidance = gc_desktop_autorunner.next_required_manual_action(state)
        self.assertIn("Prompt #34 is complete", guidance)
        self.assertIn("Prompt #35 manually", guidance)


if __name__ == "__main__":
    unittest.main()
