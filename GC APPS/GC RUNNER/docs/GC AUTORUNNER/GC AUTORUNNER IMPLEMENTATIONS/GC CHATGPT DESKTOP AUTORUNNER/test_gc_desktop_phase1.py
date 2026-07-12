#!/usr/bin/env python3
"""Phase 1 tests for the Grand Chronology desktop Autorunner."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from gc_desktop_autorunner_core import (
    AUTOMATED_PROMPT_COUNT,
    CANONICAL_PROMPT_STEMS,
    generate_prompt_records,
    generate_prompts,
    get_prompt,
    manual_prompt_35_notice,
    protocol_fingerprint,
    replace_x_with_topic,
    validate_phase1_protocol,
    validate_prompt_sequence,
)
from gc_desktop_control import (
    available_target_descriptors,
    create_dry_run_plans,
    validate_non_submission_safety,
)
from gc_desktop_state import (
    MAX_CURRENT_PROMPT_INDEX,
    PROMPT_COUNT,
    DesktopAutorunnerState,
    default_state,
    has_forbidden_state_keys,
    load_state,
    normalize_prompt_states,
    normalize_state_data,
    save_state,
)


class CorePromptTests(unittest.TestCase):
    def test_canonical_prompt_generation_count_and_order(self) -> None:
        prompts = generate_prompts("the Big Bang")
        self.assertEqual(len(prompts), AUTOMATED_PROMPT_COUNT)
        self.assertEqual(len(CANONICAL_PROMPT_STEMS), AUTOMATED_PROMPT_COUNT)
        self.assertEqual(prompts[0], "What is the Big Bang?")
        self.assertEqual(
            prompts[33],
            "Could you please provide a detailed alphanumeric outline of the topics of this conversation?",
        )

    def test_topic_substitution_is_standalone_x_only(self) -> None:
        self.assertEqual(replace_x_with_topic("What is x?", "the Big Bang"), "What is the Big Bang?")
        self.assertEqual(replace_x_with_topic("index", "the Big Bang"), "index")

    def test_numbering_support_and_single_prompt_access(self) -> None:
        records = generate_prompt_records("the Big Bang")
        self.assertEqual(records[0].numbered_text, "1. What is the Big Bang?")
        self.assertEqual(get_prompt("the Big Bang", 2, include_number=True), "2. Could you please explain the Big Bang in depth?")
        with self.assertRaises(ValueError):
            get_prompt("the Big Bang", 35)

    def test_validation_and_prompt_35_manual_policy(self) -> None:
        prompts = generate_prompts("the Big Bang")
        self.assertEqual(validate_prompt_sequence(prompts, "the Big Bang"), [])
        self.assertEqual(validate_phase1_protocol("the Big Bang"), [])
        self.assertIn("Prompt #35 remains manual", manual_prompt_35_notice())
        self.assertNotIn("[TIMESTAMP", "\n".join(prompts))

    def test_fingerprint_is_deterministic(self) -> None:
        first = protocol_fingerprint("the Big Bang")
        second = protocol_fingerprint("the Big Bang")
        self.assertEqual(first, second)
        self.assertNotEqual(first, protocol_fingerprint("the Planck Epoch"))


class StateTests(unittest.TestCase):
    def test_default_state_shape(self) -> None:
        state = default_state()
        self.assertEqual(state.prompt_count, PROMPT_COUNT)
        self.assertEqual(state.current_prompt_index, 1)
        self.assertEqual(state.selected_target, "both")
        self.assertEqual(len(state.per_prompt), PROMPT_COUNT)
        self.assertTrue(all(item.status == "pending" for item in state.per_prompt))

    def test_state_serialization_and_load(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            state = DesktopAutorunnerState(
                topic="the Big Bang",
                selected_target="chrome",
                current_prompt_index=3,
                last_planned_action="prepare-prompt-text-in-memory",
            )
            state.per_prompt[0].status = "completed"
            save_state(state, path)
            loaded = load_state(path)
            self.assertTrue(loaded.loaded)
            self.assertEqual(loaded.state.topic, "the Big Bang")
            self.assertEqual(loaded.state.selected_target, "chrome")
            self.assertEqual(loaded.state.current_prompt_index, 3)
            self.assertEqual(loaded.state.per_prompt[0].status, "completed")

    def test_state_normalization_recovers_invalid_values(self) -> None:
        state = normalize_state_data(
            {
                "topic": "  the Big Bang  ",
                "selected_target": "invalid",
                "current_prompt_index": 200,
                "per_prompt": [{"index": 1, "status": "not-a-status"}, {"index": 2, "status": "failed"}],
            }
        )
        self.assertEqual(state.topic, "the Big Bang")
        self.assertEqual(state.selected_target, "both")
        self.assertEqual(state.current_prompt_index, MAX_CURRENT_PROMPT_INDEX)
        self.assertEqual(state.per_prompt[0].status, "pending")
        self.assertEqual(state.per_prompt[1].status, "failed")
        self.assertEqual(len(state.per_prompt), PROMPT_COUNT)

    def test_corrupt_state_load_uses_defaults(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            path.write_text("{not-json", encoding="utf-8")
            loaded = load_state(path)
            self.assertFalse(loaded.loaded)
            self.assertTrue(loaded.recovered)
            self.assertEqual(loaded.state.current_prompt_index, 1)

    def test_forbidden_key_detection_and_recovery(self) -> None:
        self.assertTrue(has_forbidden_state_keys({"access_token": "secret"}))
        self.assertTrue(has_forbidden_state_keys({"nested": {"browser_profile": "profile"}}))
        self.assertFalse(has_forbidden_state_keys(default_state().to_dict()))

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            path.write_text('{"topic": "x", "api_key": "secret"}', encoding="utf-8")
            loaded = load_state(path)
            self.assertFalse(loaded.loaded)
            self.assertTrue(loaded.recovered)
            self.assertEqual(loaded.state.topic, "")

    def test_prompt_state_normalization_from_scalar_list(self) -> None:
        prompt_states = normalize_prompt_states(["completed"])
        self.assertEqual(len(prompt_states), PROMPT_COUNT)
        self.assertEqual(prompt_states[0].status, "completed")
        self.assertEqual(prompt_states[1].status, "pending")


class ControlPlanTests(unittest.TestCase):
    def test_target_descriptors_exist_without_apps(self) -> None:
        descriptors = available_target_descriptors()
        self.assertEqual([item.target_id for item in descriptors], ["chrome", "chatgpt-app"])
        chrome = descriptors[0]
        app = descriptors[1]
        self.assertTrue(chrome.preserves_time_stamper_workflow)
        self.assertFalse(app.preserves_time_stamper_workflow)

    def test_dry_run_planning_for_both_targets(self) -> None:
        plans = create_dry_run_plans("both", "the Big Bang", 1)
        self.assertEqual(len(plans), 2)
        self.assertEqual(plans[0].prompt_text, "What is the Big Bang?")
        self.assertEqual(plans[1].prompt_text, "What is the Big Bang?")
        self.assertTrue(all(plan.actions for plan in plans))

    def test_non_submission_safety_flags(self) -> None:
        plans = create_dry_run_plans("both", "the Big Bang", 1)
        self.assertEqual(validate_non_submission_safety(plans), [])
        for plan in plans:
            for action in plan.actions:
                self.assertFalse(action.submits_prompt)
                self.assertFalse(action.mutates_clipboard)
                self.assertFalse(action.types_text)
                self.assertFalse(action.clicks_send)
                self.assertFalse(action.presses_return)
                self.assertFalse(action.controls_web_dom)
                self.assertFalse(action.uses_api_submission)


if __name__ == "__main__":
    unittest.main()
