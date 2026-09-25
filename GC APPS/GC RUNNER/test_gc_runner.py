import json
import re
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import gc_runner

SYNTHETIC_CONVERSATION_ID = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"


class RunnerPromptTests(unittest.TestCase):
    def test_writing_metadata_order_and_values(self):
        self.assertEqual(gc_runner.RunnerState().reference_my_writing_style, "OFF")
        for value in ("OFF", "ON"):
            with self.subTest(value=value):
                state = gc_runner.RunnerState(reference_my_writing_style=value)
                lines = gc_runner.build_q35_block(state).splitlines()
                start = lines.index("MEMORY")
                self.assertEqual(lines[start : start + 9], [
                    "MEMORY", "ENABLE MEMORY: OFF", "",
                    "WRITING", f"REFERENCE MY WRITING STYLE: {value}", "",
                    "RECORD MODE", "REFERENCE RECORD HISTORY: OFF", "",
                ])
                self.assertEqual(lines.count("WRITING"), 1)
                self.assertEqual(
                    gc_runner.build_questions(state)[:34],
                    gc_runner.build_questions(gc_runner.RunnerState())[:34],
                )

    def test_writing_legacy_state_and_round_trip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            original = {"topic": "the Big Bang", "current_index": 12,
                        "enable_memory": "ON", "record_history": "ON"}
            path.write_text(json.dumps(original), encoding="utf-8")
            state = gc_runner.RunnerState.load(path)
            self.assertIsNotNone(state)
            self.assertEqual(state.reference_my_writing_style, "OFF")
            self.assertEqual(json.loads(path.read_text()), original)
            for value in ("ON", "OFF"):
                with self.subTest(value=value):
                    state.reference_my_writing_style = value
                    state.save(path)
                    state = gc_runner.RunnerState.load(path)
                    self.assertIsNotNone(state)
                    self.assertEqual(state.reference_my_writing_style, value)
                    self.assertEqual(state.topic, "the Big Bang")
                    self.assertEqual(state.current_index, 12)
                    self.assertEqual(state.enable_memory, "ON")
                    self.assertEqual(state.record_history, "ON")
                    self.assertIn(f"REFERENCE MY WRITING STYLE: {value}",
                                  gc_runner.build_q35_block(state))

    def test_single_topic_drives_all_applicable_prompts(self):
        state = gc_runner.RunnerState(topic="the November Revolution")

        prompts = gc_runner.build_questions(state)

        self.assertEqual(prompts[0], "What is the November Revolution?")
        self.assertEqual(
            prompts[1],
            "Could you please explain the November Revolution in depth?",
        )
        self.assertEqual(
            prompts[32], "What is the importance of the November Revolution?"
        )
        self.assertEqual(
            prompts[33],
            "Could you please provide a detailed alphanumeric outline of the topics of this conversation?",
        )

    def test_prompt_35_is_chatgpt_metadata_with_current_settings(self):
        state = gc_runner.RunnerState(
            topic="the Big Bang",
            conversation_title="THE BIG BANG",
            ai_generated_title="The Big Bang",
            conversation_id=SYNTHETIC_CONVERSATION_ID,
            assistant_name="ChatGPT",
            developer_name="OpenAI",
            user_name="John Blattner",
        )

        block = gc_runner.build_q35_block(state)

        self.assertIn('AI-GENERATED TITLE: "The Big Bang"', block)
        self.assertIn(f"CONVERSATION ID: {SYNTHETIC_CONVERSATION_ID}", block)
        self.assertIn("ASSISTANT: ChatGPT (GPT-5.6 Sol)", block)
        self.assertIn("GENERAL", block)
        self.assertIn("APPEARANCE: SYSTEM", block)
        self.assertIn("CONTRAST: SYSTEM", block)
        self.assertIn("ACCENT COLOR: DEFAULT", block)
        self.assertNotIn("ICON COLOR:", block)
        self.assertIn("HIGHER INTELLIGENCE: ON", block)
        self.assertIn("ENABLE DICTATION: OFF", block)
        self.assertIn("INTELLIGENCE", block)
        self.assertIn("MODEL: GPT-5.6 Sol", block)
        self.assertIn("LEVEL: HIGH", block)
        self.assertIn("PET: DEFAULT", block)
        self.assertNotIn("ADVANCED VOICE:", block)
        self.assertIn(gc_runner.TIMESTAMP_PLACEHOLDER, block)
        self.assertNotIn("SESSION PROFILE:", block)
        self.assertNotIn("LOCAL RUNTIME", block)
        self.assertNotIn("Ollama", block)

    def test_conversation_id_placement_placeholder_and_exact_validation(self):
        state = gc_runner.RunnerState(
            ai_generated_title="Synthetic Title",
            conversation_id=SYNTHETIC_CONVERSATION_ID,
        )
        lines = gc_runner.build_q35_block(state).splitlines()
        nonempty = [line for line in lines if line]
        title_index = nonempty.index('AI-GENERATED TITLE: "Synthetic Title"')
        self.assertEqual(
            nonempty[title_index + 1],
            f"CONVERSATION ID: {SYNTHETIC_CONVERSATION_ID}",
        )
        self.assertEqual(nonempty[title_index + 2], "ASSISTANT: ChatGPT (GPT-5.6 Sol)")

        placeholder = gc_runner.build_q35_block(gc_runner.RunnerState())
        self.assertIn(
            f"CONVERSATION ID: {gc_runner.CONVERSATION_ID_PLACEHOLDER}",
            placeholder,
        )
        self.assertTrue(gc_runner.is_canonical_conversation_id(SYNTHETIC_CONVERSATION_ID))
        self.assertFalse(gc_runner.is_canonical_conversation_id(SYNTHETIC_CONVERSATION_ID.upper()))
        self.assertFalse(gc_runner.is_canonical_conversation_id(f" {SYNTHETIC_CONVERSATION_ID}"))

        supplied = "NOT-A-UUID"
        invalid_block = gc_runner.build_q35_block(
            gc_runner.RunnerState(conversation_id=supplied)
        )
        self.assertIn(f"CONVERSATION ID: {supplied}", invalid_block)
        self.assertFalse(gc_runner.is_canonical_conversation_id(supplied))

    def test_invalid_supplied_conversation_id_blocks_prompt_35_copy(self):
        copied = []
        state = gc_runner.RunnerState(conversation_id="NOT-A-UUID", current_index=34)
        fake = SimpleNamespace(
            state_data=state,
            questions_cache=gc_runner.build_questions(state),
            clipboard_clear=lambda: copied.clear(),
            clipboard_append=copied.append,
            update=lambda: None,
            toast=lambda _message: None,
        )
        with patch.object(gc_runner.messagebox, "showwarning") as warning:
            gc_runner.App.copy_current(fake)
        self.assertEqual(copied, [])
        warning.assert_called_once()

    def test_copy_and_mark_next_are_permissive(self):
        copied = []
        state = gc_runner.RunnerState()
        fake = SimpleNamespace(
            state_data=state,
            questions_cache=gc_runner.build_questions(state),
            clipboard_clear=lambda: copied.clear(),
            clipboard_append=copied.append,
            update=lambda: None,
            toast=lambda _message: None,
            _save_now=lambda: None,
            render_all=lambda: None,
        )

        gc_runner.App.copy_current(fake)
        gc_runner.App.mark_asked_next(fake)

        self.assertEqual(copied, ["What is x?"])
        self.assertTrue(state.asked[0])
        self.assertEqual(state.current_index, 1)


class RunnerTimestampTests(unittest.TestCase):
    def line_at(self, value):
        with patch.object(gc_runner, "datetime", wraps=datetime) as clock:
            clock.now.return_value = value
            line = gc_runner.build_timestamp_line()
            clock.now.assert_called_once_with(timezone.utc)
        return line

    def test_exact_canonical_format(self):
        self.assertEqual(
            self.line_at(datetime(2026, 1, 1, 9, 12, 29, 987654, tzinfo=timezone.utc)),
            "TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 EST (-05:00) - "
            "RFC 2822: Thu, 01 Jan 2026 04:12:29 -0500 - "
            "ISO 8601: 2026-01-01T09:12:29Z - UNIX TIMESTAMP: 1767258749 - "
            "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
            "Could you please provide a summary of this conversation?",
        )

    def test_fields_agree_across_dst_and_rollovers(self):
        cases = [
            ("2026-03-08T06:59:59+00:00", "March 8th, 2026 at 01:59:59 EST (-05:00)"),
            ("2026-03-08T07:00:00+00:00", "March 8th, 2026 at 03:00:00 EDT (-04:00)"),
            ("2026-11-01T05:59:59+00:00", "November 1st, 2026 at 01:59:59 EDT (-04:00)"),
            ("2026-11-01T06:00:00+00:00", "November 1st, 2026 at 01:00:00 EST (-05:00)"),
            ("2027-01-01T04:59:59+00:00", "December 31st, 2026 at 23:59:59 EST (-05:00)"),
            ("2027-01-01T05:00:00+00:00", "January 1st, 2027 at 00:00:00 EST (-05:00)"),
            ("2026-07-01T03:59:59+00:00", "June 30th, 2026 at 23:59:59 EDT (-04:00)"),
            ("2026-07-01T04:00:00+00:00", "July 1st, 2026 at 00:00:00 EDT (-04:00)"),
        ]
        for value, human in cases:
            with self.subTest(value=value):
                instant = datetime.fromisoformat(value)
                parts = self.line_at(instant).split(" - ")
                self.assertIn(human, parts[0])
                rfc = parsedate_to_datetime(parts[1].removeprefix("RFC 2822: "))
                iso = datetime.strptime(parts[2], "ISO 8601: %Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
                epoch = int(parts[3].removeprefix("UNIX TIMESTAMP: "))
                # Independently parse human date, time, and numeric offset.
                human_text = re.sub(r"(\d+)(st|nd|rd|th),", r"\1,", parts[0])
                human_text = re.sub(r" (EST|EDT) ", " ", human_text)
                parsed_human = datetime.strptime(human_text, "TIMESTAMP: %A, %B %d, %Y at %H:%M:%S (%z)")
                self.assertEqual(parsed_human, instant)
                self.assertEqual(rfc, instant)
                self.assertEqual(iso, instant)
                self.assertEqual(epoch, int(instant.timestamp()))

    def test_ordinal_suffixes(self):
        for day, suffix in [(2, "nd"), (3, "rd"), (4, "th"), (11, "th"), (12, "th"),
                            (13, "th"), (21, "st"), (22, "nd"), (23, "rd"), (31, "st")]:
            with self.subTest(day=day):
                self.assertIn(f"January {day}{suffix},", self.line_at(
                    datetime(2026, 1, day, 12, tzinfo=timezone.utc)))

    def test_copy_refreshes_without_mutating_preview_or_saved_state(self):
        state = gc_runner.RunnerState(current_index=34, conversation_id=SYNTHETIC_CONVERSATION_ID)
        copied = []
        fake = SimpleNamespace(state_data=state, questions_cache=gc_runner.build_questions(state),
                               clipboard_clear=lambda: None, clipboard_append=copied.append,
                               update=lambda: None, toast=lambda _message: None)
        original = gc_runner.asdict(state)
        cache = list(fake.questions_cache)
        instants = [datetime(2026, 9, 24, 12, 0, second, tzinfo=timezone.utc) for second in (0, 1, 1)]
        with patch.object(gc_runner, "datetime", wraps=datetime) as clock:
            clock.now.side_effect = instants
            for _ in instants:
                gc_runner.App.copy_current(fake)
            self.assertEqual(clock.now.call_count, 3)
        self.assertNotEqual(copied[0], copied[1])
        self.assertEqual(copied[1], copied[2])  # Fresh readings in one second legitimately agree.
        for text, instant in zip(copied, instants):
            self.assertEqual(text, gc_runner.build_q35_block(state, timestamp_line=self.line_at(instant)))
        self.assertEqual(fake.questions_cache, cache)
        self.assertEqual(gc_runner.asdict(state), original)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            state.save(path)
            self.assertEqual(json.loads(path.read_text()), original)
            self.assertTrue(gc_runner.build_q35_block(gc_runner.RunnerState.load(path)).endswith(gc_runner.TIMESTAMP_PLACEHOLDER))

    def test_other_prompts_and_preview_do_not_read_clock(self):
        state = gc_runner.RunnerState(include_numbering=True)
        copied = []
        with patch.object(gc_runner, "build_timestamp_line") as timestamp:
            fake = SimpleNamespace(state_data=state, questions_cache=gc_runner.build_questions(state),
                                   clipboard_clear=lambda: None, clipboard_append=copied.append,
                                   update=lambda: None, toast=lambda _message: None)
            for index in range(34):
                state.current_index = index
                gc_runner.App.copy_current(fake)
            timestamp.assert_not_called()
        self.assertEqual(copied, [f"{i + 1}. {text}" for i, text in enumerate(fake.questions_cache[:34])])

    def test_clock_failure_does_not_clear_clipboard(self):
        fake = SimpleNamespace(state_data=gc_runner.RunnerState(current_index=34))
        with patch.object(gc_runner, "build_timestamp_line", side_effect=RuntimeError("clock unavailable")), \
             patch.object(gc_runner.messagebox, "showwarning") as warning:
            gc_runner.App.copy_current(fake)
        warning.assert_called_once_with("Copy failed", "clock unavailable")


class RunnerStatePersistenceTests(unittest.TestCase):
    def test_current_defaults_and_option_sets(self):
        state = gc_runner.RunnerState()

        self.assertEqual(state.assistant_model, "GPT-5.6 Sol")
        self.assertEqual(state.intelligence_level, "HIGH")
        self.assertEqual(state.appearance, "SYSTEM")
        self.assertEqual(state.contrast, "SYSTEM")
        self.assertEqual(state.accent_color, "DEFAULT")
        self.assertEqual(state.pet, "DEFAULT")
        self.assertEqual(state.suggested_prompts, "OFF")
        self.assertEqual(state.enable_memory, "OFF")
        self.assertEqual(state.adv_library_search, "OFF")
        self.assertEqual(
            [label for _value, label in gc_runner.ASSISTANT_MODEL_OPTIONS],
            ["GPT-5.5", "GPT-5.6 Sol"],
        )
        self.assertEqual(
            [label for _value, label in gc_runner.INTELLIGENCE_LEVEL_OPTIONS],
            ["Instant", "Medium", "High"],
        )
        self.assertEqual(
            [label for _value, label in gc_runner.APPEARANCE_OPTIONS],
            ["System", "Dark", "Light"],
        )
        self.assertEqual(
            [label for _value, label in gc_runner.CONTRAST_OPTIONS],
            ["System", "Medium", "Increased"],
        )
        self.assertEqual(
            [label for _value, label in gc_runner.ACCENT_COLOR_OPTIONS],
            ["Default", "Blue", "Green", "Yellow", "Pink", "Orange", "Purple"],
        )
        self.assertEqual(
            [label for _value, label in gc_runner.PET_OPTIONS],
            [
                "Default",
                "Codex",
                "Dewey",
                "Fireball",
                "Hoots",
                "Rocky",
                "Seedy",
                "Stacky",
                "BSOD",
                "Null Signal",
            ],
        )

    def test_prompt_35_current_field_order(self):
        lines = gc_runner.build_q35_block(gc_runner.RunnerState()).splitlines()

        expected_general = [
            "APPEARANCE: SYSTEM",
            "CONTRAST: SYSTEM",
            "ACCENT COLOR: DEFAULT",
            "LANGUAGE: ENGLISH (US)",
            "HIGHER INTELLIGENCE: ON",
            "ENABLE DICTATION: OFF",
        ]
        general_index = lines.index("GENERAL")
        self.assertEqual(lines[general_index + 1 : general_index + 7], expected_general)
        self.assertFalse(any(line.startswith("ICON COLOR:") for line in lines))
        characteristics_index = lines.index("CHARACTERISTICS")
        self.assertEqual(
            lines[characteristics_index + 1 : characteristics_index + 7],
            [
                "WARM: DEFAULT",
                "ENTHUSIASTIC: DEFAULT",
                "HEADERS & LISTS: DEFAULT",
                "EMOJI: DEFAULT",
                "FAST ANSWERS: OFF",
                "SUGGESTED PROMPTS: OFF",
            ],
        )
        self.assertLess(lines.index("CUSTOM INSTRUCTIONS: NONE"), lines.index("PET: DEFAULT"))
        self.assertLess(lines.index("PET: DEFAULT"), lines.index("ABOUT YOU"))
        memory_index = lines.index("MEMORY")
        self.assertEqual(lines[memory_index + 1 : memory_index + 2], ["ENABLE MEMORY: OFF"])
        self.assertNotIn("REFERENCE SAVED MEMORIES: OFF", lines)
        self.assertNotIn("REFERENCE BROWSER MEMORIES: OFF", lines)
        self.assertNotIn("REFERENCE CHAT HISTORY: OFF", lines)
        self.assertEqual(
            lines[lines.index("ADVANCED") + 1 : lines.index("ADVANCED") + 6],
            [
                "WEB SEARCH: OFF",
                "CANVAS: OFF",
                "CHATGPT VOICE: OFF",
                "LIBRARY SEARCH: OFF",
                "CONNECTOR SEARCH: OFF",
            ],
        )

    def test_state_save_is_atomic_and_leaves_no_temporary_file(self):
        state = gc_runner.RunnerState(topic="the Big Bang")
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            state.save(path)

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.topic, state.topic)
            self.assertEqual(list(Path(tmpdir).iterdir()), [path])

    def test_non_durable_save_skips_fsync(self):
        state = gc_runner.RunnerState(topic="the Big Bang")
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            with patch.object(gc_runner.os, "fsync") as fsync:
                state.save(path, durable=False)
                fsync.assert_not_called()

    def test_new_settings_round_trip(self):
        state = gc_runner.RunnerState(
            conversation_id=SYNTHETIC_CONVERSATION_ID,
            suggested_prompts="ON",
            enable_memory="ON",
            adv_library_search="ON",
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            state.save(path)

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.suggested_prompts, "ON")
            self.assertEqual(loaded.enable_memory, "ON")
            self.assertEqual(loaded.conversation_id, SYNTHETIC_CONVERSATION_ID)
            self.assertEqual(loaded.adv_library_search, "ON")

    def test_ordinary_edits_are_debounced(self):
        scheduled = []
        cancelled = []

        class FakeScheduler:
            _save_after_id = "old-save"
            _cancel_scheduled_save = gc_runner.App._cancel_scheduled_save
            _flush_scheduled_save = gc_runner.App._flush_scheduled_save

            def after_cancel(self, after_id):
                cancelled.append(after_id)

            def after(self, delay, callback):
                scheduled.append((delay, callback))
                return "new-save"

        fake = FakeScheduler()

        gc_runner.App._schedule_save(fake)

        self.assertEqual(cancelled, ["old-save"])
        self.assertEqual(scheduled[0][0], 400)
        self.assertEqual(fake._save_after_id, "new-save")

    def test_legacy_state_migrates_removed_settings_and_ignores_removed_fields(self):
        payload = {
            "topic": "the Big Bang",
            "assistant_name": "ChatGPT",
            "assistant_model": "5.4",
            "current_index": 12,
            "initial_query_subject": "the Big Bang in cosmology",
            "session_profile": "LOCAL_OLLAMA",
            "ollama_runtime": "Ollama",
            "ollama_model": "experimental-model",
            "ollama_api_endpoint": "http://localhost:11434/api",
            "timestamp_inserted_confirmed": True,
            "adv_advanced_voice": "ON",
            "icon_color": "PURPLE",
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            path.write_text(json.dumps(payload), encoding="utf-8")

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.topic, "the Big Bang")
            self.assertEqual(loaded.assistant_name, "ChatGPT")
            self.assertEqual(loaded.assistant_model, "GPT-5.6 Sol")
            self.assertEqual(loaded.appearance, "SYSTEM")
            self.assertEqual(loaded.contrast, "SYSTEM")
            self.assertEqual(loaded.accent_color, "DEFAULT")
            self.assertEqual(loaded.pet, "DEFAULT")
            self.assertEqual(loaded.suggested_prompts, "OFF")
            self.assertEqual(loaded.enable_memory, "OFF")
            self.assertEqual(loaded.adv_library_search, "OFF")
            self.assertEqual(loaded.current_index, 12)
            self.assertFalse(hasattr(loaded, "initial_query_subject"))
            self.assertFalse(hasattr(loaded, "session_profile"))
            self.assertFalse(hasattr(loaded, "timestamp_inserted_confirmed"))
            self.assertFalse(hasattr(loaded, "adv_advanced_voice"))
            self.assertFalse(hasattr(loaded, "icon_color"))

            loaded.save(path)
            migrated = json.loads(path.read_text(encoding="utf-8"))
            self.assertNotIn("icon_color", migrated)
            self.assertEqual(migrated["adv_library_search"], "OFF")

    def test_legacy_memory_state_migrates_to_consolidated_toggle(self):
        payload = {
            "memory_saved": "OFF",
            "memory_browser": "ON",
            "memory_chat": "OFF",
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            path.write_text(json.dumps(payload), encoding="utf-8")

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.enable_memory, "ON")
            self.assertFalse(hasattr(loaded, "memory_saved"))
            self.assertFalse(hasattr(loaded, "memory_browser"))
            self.assertFalse(hasattr(loaded, "memory_chat"))

            loaded.save(path)
            resaved = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(resaved["enable_memory"], "ON")
            self.assertNotIn("memory_saved", resaved)
            self.assertNotIn("memory_browser", resaved)
            self.assertNotIn("memory_chat", resaved)

    def test_explicit_enable_memory_takes_precedence_over_legacy_state(self):
        payload = {
            "enable_memory": "OFF",
            "memory_saved": "ON",
            "memory_browser": "ON",
            "memory_chat": "ON",
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            path.write_text(json.dumps(payload), encoding="utf-8")

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.enable_memory, "OFF")

    def test_saved_gpt_55_selection_is_preserved(self):
        payload = {"assistant_model": "5.5"}
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            path.write_text(json.dumps(payload), encoding="utf-8")

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.assistant_model, "GPT-5.5")


if __name__ == "__main__":
    unittest.main()
