#!/usr/bin/env python3
"""Phase 6 tests for Prompt #35 pause and manual handoff."""

from __future__ import annotations

import re
import tempfile
import unittest
from contextlib import ExitStack, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import gc_desktop_autorunner
from gc_desktop_autorunner_core import (
    AUTOMATED_PROMPT_COUNT,
    PROMPT_35_SUMMARY_REQUEST_PHRASE,
    prompt_35_required_metadata_fields,
    prompt_35_required_timestamp_formats,
    render_prompt_35_metadata_skeleton,
)
from gc_desktop_state import MANUAL_PROMPT_INDEX, load_state, save_state


MUTATION_OR_DESKTOP_FUNCTIONS = (
    "copy_prompt_1_to_clipboard",
    "activate_and_paste_prompt",
    "activate_and_paste_prompt_1",
    "activate_and_submit_prompt",
    "activate_and_submit_prompt_1",
    "probe_completion",
    "mark_current_prompt_complete",
    "save_state",
)


def run_with_phase6_guards(args: list[str]) -> tuple[int, str]:
    def fail_action(*_args, **_kwargs):
        raise AssertionError("Phase 6 reporting and preview commands must remain read-only.")

    with ExitStack() as stack:
        for function_name in MUTATION_OR_DESKTOP_FUNCTIONS:
            stack.enter_context(patch.object(gc_desktop_autorunner, function_name, side_effect=fail_action))
        output = StringIO()
        with redirect_stdout(output):
            result = gc_desktop_autorunner.main(args)
    return result, output.getvalue()


def write_incomplete_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chatgpt-app")
    save_state(state, path)


def write_handoff_state(path: Path) -> None:
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
    for prompt in state.per_prompt:
        prompt.status = "completed"
        prompt.completed_at_utc = "2026-04-17T12:00:00.000000Z"
    state.current_prompt_index = MANUAL_PROMPT_INDEX
    state.run_status = "prompt_35_handoff"
    state.paused = True
    state.pause_reason = "Prompt #34 complete. Prompt #35 manual handoff required."
    save_state(state, path)


class Phase6Prompt35CoreTests(unittest.TestCase):
    def test_required_contract_helpers_include_metadata_timestamp_and_summary(self) -> None:
        fields = prompt_35_required_metadata_fields()
        timestamp_formats = prompt_35_required_timestamp_formats()

        self.assertIn("[TOPIC OF CONVERSATION]", fields)
        self.assertIn('AI-GENERATED TITLE: "..."', fields)
        self.assertIn("ASSISTANT: ...", fields)
        self.assertIn("DEVELOPER: ...", fields)
        self.assertIn("USER: ...", fields)
        self.assertIn(PROMPT_35_SUMMARY_REQUEST_PHRASE, fields)
        self.assertTrue(any("RFC 2822" in item for item in timestamp_formats))
        self.assertTrue(any("ISO 8601" in item for item in timestamp_formats))

    def test_prompt_35_skeleton_contains_required_fields_without_fabricated_title_or_live_timestamp(self) -> None:
        skeleton = render_prompt_35_metadata_skeleton("the Big Bang")

        self.assertIn("[the Big Bang]", skeleton)
        self.assertIn('AI-GENERATED TITLE: "(ENTER AI-GENERATED CONVERSATION TITLE HERE)"', skeleton)
        self.assertIn("ASSISTANT: (ENTER ASSISTANT AND MODEL HERE)", skeleton)
        self.assertIn("DEVELOPER: (ENTER DEVELOPER HERE)", skeleton)
        self.assertIn("USER: (ENTER USER NAME HERE)", skeleton)
        self.assertIn("SETTINGS", skeleton)
        self.assertIn("TIMESTAMP:", skeleton)
        self.assertIn("RFC 2822:", skeleton)
        self.assertIn("ISO 8601:", skeleton)
        self.assertIn("UNIX TIMESTAMP:", skeleton)
        self.assertIn("<EST/EDT>", skeleton)
        self.assertIn(PROMPT_35_SUMMARY_REQUEST_PHRASE, skeleton)
        self.assertNotIn("Big Bang Explained", skeleton)
        self.assertNotRegex(skeleton, r"\b20\d{2}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")
        self.assertNotIn(".ffffffZ", skeleton)
        self.assertNotRegex(skeleton, r"\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun),\s+\d{1,2}\s+[A-Z][a-z]{2}\s+20\d{2}\b")


class Phase6Prompt35CliReadOnlyTests(unittest.TestCase):
    def test_prompt_35_status_without_existing_state_is_read_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing-state.json"

            result, output = run_with_phase6_guards(["--prompt-35-status", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertFalse(path.exists())
            self.assertIn("Read-only Prompt #35 handoff status", output)
            self.assertIn("Phase 3 run exists: no", output)
            self.assertIn("Prompt #35 handoff state: no_run", output)
            self.assertIn("State mutated: no", output)
            self.assertIn("Clipboard written: no", output)

    def test_prompt_35_preview_is_read_only_and_manual_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_handoff_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_phase6_guards(["--prompt-35-preview", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertEqual(before, path.read_text(encoding="utf-8"))
            self.assertIn("PROMPT #35 MANUAL PREVIEW ONLY", output)
            self.assertIn("Live timestamp values included: no", output)
            self.assertIn("AI-generated title inferred or fabricated: no", output)
            self.assertIn("Automatic Prompt #35 submission: disabled", output)
            self.assertIn("Clipboard written: no", output)
            self.assertIn(PROMPT_35_SUMMARY_REQUEST_PHRASE, output)
            state = load_state(path).state
            self.assertEqual(state.current_prompt_index, MANUAL_PROMPT_INDEX)
            self.assertEqual(state.run_status, "prompt_35_handoff")
            self.assertTrue(all(prompt.status == "completed" for prompt in state.per_prompt))

    def test_prompt_35_status_reports_incomplete_prompts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_incomplete_state(path)
            before = path.read_text(encoding="utf-8")

            result, output = run_with_phase6_guards(["--prompt-35-status", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertEqual(before, path.read_text(encoding="utf-8"))
            self.assertIn("Phase 3 run exists: yes", output)
            self.assertIn("Prompts #1-#34 complete: no", output)
            self.assertIn("At Prompt #35 handoff: no", output)
            self.assertIn("Prompt #35 handoff state: prompts_1_34_incomplete", output)
            self.assertIn("Continue the supervised prompt workflow", output)
            self.assertIn("Prompt #35 preview available: yes", output)

    def test_prompt_35_status_reports_stopped_run_before_handoff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
            state.per_prompt[0].status = "completed"
            gc_desktop_autorunner.stop_run(state, "Stopped before Prompt #35.")
            save_state(state, path)

            result, output = run_with_phase6_guards(["--prompt-35-status", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertIn("Prompt #35 handoff state: stopped_before_prompt_35", output)
            self.assertIn("run is stopped before Prompt #35", output)
            self.assertEqual(load_state(path).state.current_prompt_index, 1)

    def test_prompt_35_status_reports_failed_run_before_handoff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            state = gc_desktop_autorunner.create_new_run_state("the Big Bang", "chrome")
            state.failure_reason = "Desktop action failed."
            state.run_status = "paused"
            state.paused = True
            state.per_prompt[0].status = "failed"
            save_state(state, path)

            result, output = run_with_phase6_guards(["--prompt-35-status", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertIn("Prompt #35 handoff state: failed_before_prompt_35", output)
            self.assertIn("Failure recorded before Prompt #35", output)
            self.assertIn("--retry-current", output)
            self.assertEqual(load_state(path).state.per_prompt[0].status, "failed")

    def test_prompt_35_status_reports_handoff_ready_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_handoff_state(path)

            result, output = run_with_phase6_guards(["--prompt-35-status", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertIn("Run id: phase-3-", output)
            self.assertIn("Topic: the Big Bang", output)
            self.assertIn("Selected target: chrome", output)
            self.assertIn("Current prompt index: 35", output)
            self.assertIn("Run status: prompt_35_handoff", output)
            self.assertIn("Prompts #1-#34 complete: yes", output)
            self.assertIn("At Prompt #35 handoff: yes", output)
            self.assertIn("Prompt #35 handoff state: handoff_ready", output)
            self.assertIn("--prompt-35-preview", output)

    def test_status_and_run_report_include_prompt_35_handoff_guidance(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_handoff_state(path)

            status_result, status_output = run_with_phase6_guards(["--status", "--state-path", str(path)])
            report_result, report_output = run_with_phase6_guards(["--run-report", "--state-path", str(path)])

            self.assertEqual(status_result, 0)
            self.assertEqual(report_result, 0)
            self.assertIn("Prompt #35 status: handoff_ready", status_output)
            self.assertIn("Prompt #35 preview: available", status_output)
            self.assertIn("Prompt #35 status: handoff_ready", report_output)
            self.assertIn("Prompt #35 preview available: yes", report_output)
            self.assertEqual(load_state(path).state.current_prompt_index, MANUAL_PROMPT_INDEX)

    def test_phase5_readiness_approved_targets_remain_empty(self) -> None:
        self.assertEqual(gc_desktop_autorunner.PHASE5_READY_TARGETS, ())

    def test_prompt_35_preview_does_not_emit_numbered_prompt_or_live_submission_instruction(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            write_handoff_state(path)

            result, output = run_with_phase6_guards(["--prompt-35-preview", "--state-path", str(path)])

            self.assertEqual(result, 0)
            self.assertNotIn("35. ", output)
            self.assertNotIn("click Send", output.lower())
            self.assertNotIn("press Return", output)
            self.assertFalse(re.search(r"Prompt #35 state: submitted|Prompt #35 state: completed", output))


if __name__ == "__main__":
    unittest.main()
