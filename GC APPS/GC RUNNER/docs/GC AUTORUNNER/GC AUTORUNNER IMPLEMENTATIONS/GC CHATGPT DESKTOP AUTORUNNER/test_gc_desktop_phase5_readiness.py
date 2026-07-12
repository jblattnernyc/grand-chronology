#!/usr/bin/env python3
"""Pre-Phase 5 readiness-gate tests.

These tests do not implement automatic advancement. They prove that future
Phase 5 automation remains blocked unless a target has passed a documented
readiness gate and the local/probe state is narrowly acceptable.
"""

from __future__ import annotations

import copy
import unittest

import gc_desktop_autorunner
from gc_desktop_control import get_target_descriptor, make_completion_probe_result
from gc_desktop_state import MANUAL_PROMPT_INDEX


def submitted_active_state(target_id: str = "chatgpt-app"):
    state = gc_desktop_autorunner.create_new_run_state("the Big Bang", target_id)
    state.run_status = "active"
    state.paused = False
    state.pause_reason = ""
    state.failure_reason = ""
    state.per_prompt[0].status = "response_waiting"
    state.per_prompt[0].submitted_at_utc = "2026-04-17T12:00:00.000000Z"
    return state


def probe_result(target_id: str, state: str = "possibly_complete", confidence: float = 0.55):
    target = get_target_descriptor(target_id)
    return make_completion_probe_result(
        target,
        state,
        confidence,
        "Synthetic advisory probe result.",
        foreground_application=target.application_names[0],
        checked_at_utc="2026-04-17T12:00:01.000000Z",
    )


class Phase5ReadinessGateTests(unittest.TestCase):
    def test_all_non_complete_probe_states_block_auto_advance(self) -> None:
        unsafe_states = (
            "unknown",
            "not_ready",
            "possibly_streaming",
            "stopped_or_interrupted",
            "target_not_foreground",
            "unsupported",
        )
        for probe_state in unsafe_states:
            with self.subTest(probe_state=probe_state):
                state = submitted_active_state()
                allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
                    state,
                    probe_result("chatgpt-app", probe_state),
                    ready_targets=("chatgpt-app",),
                )
                self.assertFalse(allowed)
                self.assertIn("not sufficient", reason)
                self.assertEqual(state.current_prompt_index, 1)
                self.assertEqual(state.per_prompt[0].status, "response_waiting")

    def test_possibly_complete_is_blocked_until_target_passes_readiness_gate(self) -> None:
        state = submitted_active_state()
        allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
            state,
            probe_result("chatgpt-app", "possibly_complete"),
        )

        self.assertFalse(allowed)
        self.assertIn("has not passed", reason)
        self.assertEqual(state.current_prompt_index, 1)

    def test_ready_target_and_valid_state_can_pass_without_mutating_state(self) -> None:
        state = submitted_active_state()
        before = copy.deepcopy(state.to_dict())

        allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
            state,
            probe_result("chatgpt-app", "possibly_complete"),
            ready_targets=("chatgpt-app",),
        )

        self.assertTrue(allowed, reason)
        self.assertIn("does not mark complete", reason)
        self.assertEqual(state.to_dict(), before)

    def test_target_mismatch_blocks_auto_advance(self) -> None:
        state = submitted_active_state("chatgpt-app")
        allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
            state,
            probe_result("chrome", "possibly_complete"),
            ready_targets=("chrome",),
        )

        self.assertFalse(allowed)
        self.assertIn("Saved run target", reason)

    def test_pending_prompt_blocks_auto_advance(self) -> None:
        state = submitted_active_state()
        state.per_prompt[0].status = "pending"
        state.per_prompt[0].submitted_at_utc = None

        allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
            state,
            probe_result("chatgpt-app", "possibly_complete"),
            ready_targets=("chatgpt-app",),
        )

        self.assertFalse(allowed)
        self.assertIn("not awaiting completion detection", reason)

    def test_prompt_35_handoff_blocks_auto_advance(self) -> None:
        state = submitted_active_state()
        state.current_prompt_index = MANUAL_PROMPT_INDEX
        state.run_status = "prompt_35_handoff"
        state.paused = True

        allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
            state,
            probe_result("chatgpt-app", "possibly_complete"),
            ready_targets=("chatgpt-app",),
        )

        self.assertFalse(allowed)
        self.assertIn("paused", reason)

    def test_paused_stopped_or_failed_state_blocks_auto_advance(self) -> None:
        cases = (
            ("paused", True, ""),
            ("stopped", True, ""),
            ("active", False, "Desktop action failed."),
        )
        for run_status, paused, failure_reason in cases:
            with self.subTest(run_status=run_status, paused=paused, failure_reason=failure_reason):
                state = submitted_active_state()
                state.run_status = run_status
                state.paused = paused
                state.failure_reason = failure_reason
                allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
                    state,
                    probe_result("chatgpt-app", "possibly_complete"),
                    ready_targets=("chatgpt-app",),
                )
                self.assertFalse(allowed)
                self.assertTrue("blocked" in reason or "failure" in reason.lower())

    def test_low_confidence_possibly_complete_blocks_auto_advance(self) -> None:
        state = submitted_active_state()
        allowed, reason = gc_desktop_autorunner.phase5_auto_advance_gate(
            state,
            probe_result("chatgpt-app", "possibly_complete", confidence=0.2),
            ready_targets=("chatgpt-app",),
        )

        self.assertFalse(allowed)
        self.assertIn("confidence", reason)


if __name__ == "__main__":
    unittest.main()
