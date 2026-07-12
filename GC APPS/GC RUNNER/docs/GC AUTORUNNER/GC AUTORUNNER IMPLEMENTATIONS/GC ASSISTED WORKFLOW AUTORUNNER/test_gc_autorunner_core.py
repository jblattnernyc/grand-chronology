from __future__ import annotations

import unittest
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from gc_autorunner_core import (
    COMPLETION_CHECKLIST_DEFAULTS,
    GC_QUESTIONS_BASE,
    SUMMARY_REQUEST_PHRASE,
    SessionState,
    all_prompts_completed,
    build_prompt35_block,
    build_prompt_sequence,
    checklist_rows,
    completed_checklist_count,
    completed_prompt_count,
    current_prompt_label,
    current_prompt_text,
    format_utc_timestamp,
    load_session_state,
    mark_current_prompt_complete,
    move_next,
    move_previous,
    normalize_checklist_key,
    replace_x_with_topic,
    reset_completion_checklist,
    reset_prompt_progress,
    reset_session_progress,
    save_session_state,
    set_checklist_item,
    validate_base_prompt_count,
    validate_prompt35_metadata,
    validate_prompt_sequence,
    validate_timestamp_line,
)


FIXED_TIMESTAMP = datetime(2026, 1, 1, 4, 12, 29, 940000, tzinfo=timezone.utc)

EXPECTED_BIG_BANG_PROMPTS = [
    "What is the Big Bang?",
    "Could you please explain the Big Bang in depth?",
    "Are there any other terms for the Big Bang?",
    "Why is it known as the Big Bang?",
    "What is the history of the Big Bang?",
    "Could you please provide a timeline of the history of the Big Bang?",
    "Where did the Big Bang occur?",
    "Why did the Big Bang occur?",
    "How did the Big Bang occur?",
    "When did the Big Bang occur?",
    "When did the Big Bang begin?",
    "When did the Big Bang end?",
    "What was the duration of the Big Bang?",
    "Could you please provide a timeline of the Big Bang?",
    "What occurred before the Big Bang?",
    "What occurred during the Big Bang?",
    "What occurred after the Big Bang?",
    "What were the causes of the Big Bang?",
    "What were the main events of the Big Bang?",
    "What were the effects of the Big Bang?",
    "What forms our understanding of the Big Bang?",
    "What are the main concepts of the Big Bang?",
    "What are the main theories of the Big Bang?",
    "When was the Big Bang proposed?",
    "Who proposed the Big Bang?",
    "When was the Big Bang named?",
    "What developments contributed to the naming of the Big Bang?",
    "What is the history of the concept of the Big Bang?",
    "Could you please provide a timeline of the history of the concept of the Big Bang?",
    "What is the historiography of the Big Bang?",
    "Could you please provide a timeline of the historiography of the Big Bang?",
    "What is the significance of the Big Bang?",
    "What is the importance of the Big Bang?",
    "Could you please provide a detailed alphanumeric outline of the topics of this conversation?",
]


def complete_state() -> SessionState:
    return SessionState(
        conversation_title="BIG BANG",
        topic="the Big Bang",
        ai_generated_title="Big Bang Explained",
        assistant_name="ChatGPT",
        assistant_model="GPT-5.4 Thinking - Extended Thinking",
        developer_name="OpenAI",
        user_name="John Blattner",
    )


class GrandChronologyAutorunnerCoreTests(unittest.TestCase):
    def test_exactly_34_base_topical_prompts_exist(self) -> None:
        self.assertEqual(len(GC_QUESTIONS_BASE), 34)

    def test_full_prompt_generation_returns_exactly_35_prompts(self) -> None:
        prompts = build_prompt_sequence(complete_state(), timestamp=FIXED_TIMESTAMP)
        self.assertEqual(len(prompts), 35)

    def test_prompts_1_to_34_match_canonical_sequence_after_topic_substitution(self) -> None:
        prompts = build_prompt_sequence(complete_state(), timestamp=FIXED_TIMESTAMP)
        self.assertEqual(prompts[:34], EXPECTED_BIG_BANG_PROMPTS)

    def test_topic_substitution_replaces_standalone_x_only(self) -> None:
        substituted = replace_x_with_topic(
            "What is x in the index of x?",
            "the Big Bang",
        )
        self.assertEqual(
            substituted,
            "What is the Big Bang in the index of the Big Bang?",
        )

    def test_prompt_35_includes_required_metadata_fields(self) -> None:
        block = build_prompt35_block(complete_state(), timestamp=FIXED_TIMESTAMP)
        self.assertIn("[BIG BANG]", block)
        self.assertIn('AI-GENERATED TITLE: "Big Bang Explained"', block)
        self.assertIn("ASSISTANT: ChatGPT (GPT-5.4 Thinking - Extended Thinking)", block)
        self.assertIn("DEVELOPER: OpenAI", block)
        self.assertIn("USER: John Blattner", block)
        self.assertIn("SETTINGS", block)
        self.assertIn("TIMESTAMP:", block)

    def test_prompt_35_includes_required_summary_request_phrase(self) -> None:
        block = build_prompt35_block(complete_state(), timestamp=FIXED_TIMESTAMP)
        self.assertIn(SUMMARY_REQUEST_PHRASE, block)

    def test_timestamp_formatting_includes_all_required_utc_formats(self) -> None:
        timestamp = format_utc_timestamp(FIXED_TIMESTAMP)
        self.assertEqual(
            timestamp.human_readable,
            "Thursday, January 1st, 2026 at 04:12:29 UTC (+00:00)",
        )
        self.assertEqual(timestamp.rfc_2822, "Thu, 01 Jan 2026 04:12:29 +0000")
        self.assertEqual(timestamp.iso_8601, "2026-01-01T04:12:29.940000Z")
        self.assertIn(timestamp.human_readable, timestamp.timestamp_line)
        self.assertIn(f"RFC 2822: {timestamp.rfc_2822}", timestamp.timestamp_line)
        self.assertIn(f"ISO 8601: {timestamp.iso_8601}", timestamp.timestamp_line)

    def test_prompt_35_validation_identifies_complete_metadata(self) -> None:
        block = build_prompt35_block(complete_state(), timestamp=FIXED_TIMESTAMP)
        result = validate_prompt35_metadata(block)
        self.assertTrue(result.is_complete, result)
        self.assertEqual(result.missing_fields, [])
        self.assertEqual(result.errors, [])

    def test_prompt_35_validation_identifies_incomplete_metadata(self) -> None:
        block = build_prompt35_block(complete_state(), timestamp=FIXED_TIMESTAMP)
        incomplete = block.replace("USER: John Blattner\n\n", "")
        result = validate_prompt35_metadata(incomplete)
        self.assertFalse(result.is_complete)
        self.assertIn("USER", result.missing_fields)

    def test_prompt_sequence_validation_identifies_complete_sequence(self) -> None:
        prompts = build_prompt_sequence(complete_state(), timestamp=FIXED_TIMESTAMP)
        result = validate_prompt_sequence(prompts, topic="the Big Bang")
        self.assertTrue(result.is_complete, result)

    def test_session_state_save_and_load_round_trip(self) -> None:
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            state = complete_state()
            state.current_index = 12
            state.asked[0] = True
            save_session_state(state, path)

            loaded = load_session_state(path)
            self.assertEqual(loaded.topic, "the Big Bang")
            self.assertEqual(loaded.current_index, 12)
            self.assertTrue(loaded.asked[0])
            self.assertEqual(len(loaded.asked), 35)

    def test_current_prompt_text_honors_numbering_preference(self) -> None:
        state = complete_state()
        state.current_index = 0
        state.include_numbering = True
        self.assertEqual(current_prompt_text(state), "1. What is the Big Bang?")

        state.include_numbering = False
        self.assertEqual(current_prompt_text(state), "What is the Big Bang?")

    def test_current_prompt_label_identifies_prompt_35_metadata_block(self) -> None:
        state = complete_state()
        state.current_index = 34
        self.assertEqual(current_prompt_label(state), "Prompt 35/35: Metadata Block")

    def test_mark_current_prompt_complete_advances_progress(self) -> None:
        state = complete_state()
        state.current_index = 4
        completed_index = mark_current_prompt_complete(state)
        self.assertEqual(completed_index, 4)
        self.assertTrue(state.asked[4])
        self.assertEqual(state.current_index, 5)
        self.assertEqual(completed_prompt_count(state), 1)

    def test_navigation_clamps_to_prompt_bounds(self) -> None:
        state = complete_state()
        state.current_index = 0
        move_previous(state)
        self.assertEqual(state.current_index, 0)

        state.current_index = 34
        move_next(state)
        self.assertEqual(state.current_index, 34)

    def test_reset_session_progress_clears_completion_state(self) -> None:
        state = complete_state()
        state.asked[0] = True
        state.asked[34] = True
        state.current_index = 20

        reset_session_progress(state)
        self.assertEqual(completed_prompt_count(state), 0)
        self.assertEqual(state.current_index, 0)

    def test_reset_prompt_progress_preserves_checklist_state(self) -> None:
        state = complete_state()
        state.asked[0] = True
        state.current_index = 20
        state.checklist["markdown_exported"] = True

        reset_prompt_progress(state)
        self.assertEqual(completed_prompt_count(state), 0)
        self.assertEqual(state.current_index, 0)
        self.assertTrue(state.checklist["markdown_exported"])

    def test_checklist_defaults_are_present_and_ordered(self) -> None:
        state = complete_state()
        rows = checklist_rows(state)
        self.assertEqual([row[0] for row in rows], list(COMPLETION_CHECKLIST_DEFAULTS))
        self.assertEqual(len(rows), 8)
        self.assertEqual(completed_checklist_count(state), 0)

    def test_checklist_keys_accept_numbers_and_hyphen_variants(self) -> None:
        self.assertEqual(normalize_checklist_key("1"), "prompt_35_completed")
        self.assertEqual(normalize_checklist_key("markdown-exported"), "markdown_exported")

    def test_checklist_set_reset_and_persist(self) -> None:
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            state = complete_state()
            key = set_checklist_item(state, "markdown_exported", True)
            self.assertEqual(key, "markdown_exported")
            self.assertEqual(completed_checklist_count(state), 1)
            save_session_state(state, path)

            loaded = load_session_state(path)
            self.assertTrue(loaded.checklist["markdown_exported"])
            reset_completion_checklist(loaded)
            self.assertEqual(completed_checklist_count(loaded), 0)

    def test_all_prompts_completed_detects_completion(self) -> None:
        state = complete_state()
        self.assertFalse(all_prompts_completed(state))
        state.asked = [True] * 35
        self.assertTrue(all_prompts_completed(state))

    def test_corrupted_state_file_loads_fresh_state(self) -> None:
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            path.write_text("{invalid json", encoding="utf-8")

            state = load_session_state(path)
            self.assertEqual(state.topic, "")
            self.assertEqual(state.current_index, 0)
            self.assertEqual(len(state.asked), 35)

    def test_malformed_timestamp_line_is_rejected(self) -> None:
        malformed = (
            "TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 UTC (+00:00) - "
            "RFC 2822: Thu, 01 Jan 2026 04:12:29 +0000 - "
            "ISO 8601: 2026-01-01T04:12:29Z - "
            "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
            "Could you please provide a summary of this conversation?"
        )
        result = validate_timestamp_line(malformed)
        self.assertFalse(result.is_complete)
        self.assertIn("Timestamp line does not match", result.errors[0])

    def test_prompt_sequence_validation_rejects_wrong_length(self) -> None:
        prompts = build_prompt_sequence(complete_state(), timestamp=FIXED_TIMESTAMP)
        result = validate_prompt_sequence(prompts[:-1], topic="the Big Bang")
        self.assertFalse(result.is_complete)
        self.assertIn("Expected 35 prompts", result.errors[0])

    def test_prompt_sequence_validation_rejects_prompt_drift(self) -> None:
        prompts = build_prompt_sequence(complete_state(), timestamp=FIXED_TIMESTAMP)
        prompts[0] = "What are the Big Bang?"
        result = validate_prompt_sequence(prompts, topic="the Big Bang")
        self.assertFalse(result.is_complete)
        self.assertIn("Prompt 1 does not match", result.errors[0])

    def test_base_prompt_count_validation_passes(self) -> None:
        result = validate_base_prompt_count()
        self.assertTrue(result.is_complete, result)

    def test_unknown_checklist_key_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            normalize_checklist_key("not_a_checklist_item")


if __name__ == "__main__":
    unittest.main()
