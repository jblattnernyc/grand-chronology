import json
import importlib.util
import os
import sys
import re
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import gc_runner

SYNTHETIC_CONVERSATION_ID = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"


class RunnerPromptTests(unittest.TestCase):
    def test_writing_metadata_order_and_values(self):
        for value in ("OFF", "ON"):
            lines = gc_runner.build_q35_block(gc_runner.RunnerState(reference_my_writing_style=value)).splitlines()
            start = lines.index("WRITING")
            self.assertEqual(lines[start:start + 4], ["WRITING", f"REFERENCE MY WRITING STYLE: {value}", "", "CHATGPT CHARACTERISTICS"])
            self.assertLess(lines.index("CHATGPT MEMORY"), lines.index("CUSTOM INSTRUCTIONS"))
            self.assertGreater(lines.index("MORE ABOUT YOU: NONE"), start)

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
        self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", block)
        self.assertIn("GENERAL", block)
        self.assertNotIn("APPEARANCE: SYSTEM", block)
        self.assertNotIn("CONTRAST: SYSTEM", block)
        self.assertNotIn("ACCENT COLOR: DEFAULT", block)
        self.assertNotIn("ICON COLOR:", block)
        self.assertIn("AUTOMATIC HIGHER INTELLIGENCE: ON", block)
        self.assertNotIn("ENABLE DICTATION:", block)
        self.assertNotIn("INTELLIGENCE", block.splitlines())
        self.assertIn("MODEL: GPT-6.2 Sol", block)
        self.assertIn("THINKING EFFORT: EXTRA HIGH", block)
        self.assertNotIn("PET: DEFAULT", block)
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
        self.assertEqual(nonempty[title_index + 2], "ASSISTANT: ChatGPT (GPT-6.2 Sol)")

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
        state = gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", conversation_id="NOT-A-UUID", current_index=34)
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
        state = gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", current_index=34, conversation_id=SYNTHETIC_CONVERSATION_ID)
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
            self.assertEqual(json.loads(path.read_text()), {k: v for k, v in original.items() if k != "extra_state"})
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
        fake = SimpleNamespace(state_data=gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", current_index=34))
        with patch.object(gc_runner, "build_timestamp_line", side_effect=RuntimeError("clock unavailable")), \
             patch.object(gc_runner.messagebox, "showwarning") as warning:
            gc_runner.App.copy_current(fake)
        warning.assert_called_once_with("Copy failed", "clock unavailable")


class RunnerStatePersistenceTests(unittest.TestCase):
    def test_current_defaults_and_option_sets(self):
        state = gc_runner.RunnerState()

        self.assertEqual(state.assistant_model, "GPT-6.2 Sol")
        self.assertEqual(state.intelligence_level, "EXTRA HIGH")
        self.assertEqual(state.appearance, "SYSTEM")
        self.assertEqual(state.contrast, "SYSTEM")
        self.assertEqual(state.accent_color, "DEFAULT")
        self.assertEqual(state.pet, "DEFAULT")
        self.assertEqual(state.suggested_prompts, "OFF")
        self.assertEqual(state.enable_memory, "OFF")
        self.assertEqual(state.adv_library_search, "OFF")
        self.assertEqual(
            [label for _value, label in gc_runner.ASSISTANT_MODEL_OPTIONS],
            ["GPT-6.2 Sol"],
        )
        self.assertEqual(
            [label for _value, label in gc_runner.INTELLIGENCE_LEVEL_OPTIONS],
            ["Instant", "Medium", "High", "Extra High"],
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
        lines = gc_runner.build_q35_block(gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF")).splitlines()
        self.assertEqual(lines[lines.index("GENERAL") + 1:lines.index("PERSONALIZATION")],
                         ["LANGUAGE: ENGLISH", "AUTOMATIC HIGHER INTELLIGENCE: ON", ""])
        expected = [
            "PERSONALIZATION",
            "",
            "CHATGPT MEMORY",
            "ENABLE MEMORY: OFF",
            "",
            "WRITING",
            "REFERENCE MY WRITING STYLE: OFF",
            "",
            "CHATGPT CHARACTERISTICS",
            "BASE STYLE AND TONE: PROFESSIONAL",
            "WARMTH: LESS",
            "ENTHUSIASM: LESS",
            "EMOJI: LESS",
            "VISUAL ANSWERS: SIMPLE",
            "HEADERS AND LISTS: MORE",
            "",
            "CUSTOM INSTRUCTIONS",
            "CHATGPT CUSTOM INSTRUCTIONS: NONE",
            "NICKNAME: NONE",
            "OCCUPATION: NONE",
            "MORE ABOUT YOU: NONE",
            "",
            "ADDITIONAL CHATGPT SETTINGS",
            "FAST ANSWERS: OFF",
            "PERSONALIZED SUGGESTIONS: OFF",
            "REFERENCE RECORD HISTORY: OFF",
            "WEB SEARCH: ON",
            "CHATGPT VOICE: OFF",
            "SPACE SEARCH: OFF",
            "CONNECTOR SEARCH: OFF",
            "",
        ]
        self.assertEqual(lines[lines.index("PERSONALIZATION"):-1], expected)
        self.assertLess(lines.index("MODEL: GPT-6.2 Sol"), lines.index("SETTINGS"))
        self.assertEqual(lines[lines.index("MODEL: GPT-6.2 Sol") + 1], "THINKING EFFORT: EXTRA HIGH")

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

    def test_legacy_state_preserves_retired_and_unknown_fields(self):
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
            self.assertEqual(loaded.assistant_model, "5.4")
            self.assertEqual(loaded.appearance, "SYSTEM")
            self.assertEqual(loaded.contrast, "SYSTEM")
            self.assertEqual(loaded.accent_color, "DEFAULT")
            self.assertEqual(loaded.pet, "DEFAULT")
            self.assertEqual(loaded.suggested_prompts, "OFF")
            self.assertEqual(loaded.enable_memory, "OFF")
            self.assertEqual(loaded.adv_library_search, "OFF")
            self.assertEqual(loaded.current_index, 12)
            self.assertFalse(hasattr(loaded, "initial_query_subject"))
            self.assertEqual(loaded.extra_state["session_profile"], "LOCAL_OLLAMA")
            self.assertFalse(hasattr(loaded, "timestamp_inserted_confirmed"))
            self.assertFalse(hasattr(loaded, "adv_advanced_voice"))
            self.assertFalse(hasattr(loaded, "icon_color"))

            loaded.save(path)
            migrated = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(migrated["icon_color"], "PURPLE")
            for key, value in payload.items():
                self.assertEqual(migrated[key], value)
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
            self.assertEqual(resaved["memory_saved"], payload["memory_saved"])
            self.assertEqual(resaved["memory_browser"], payload["memory_browser"])
            self.assertEqual(resaved["memory_chat"], payload["memory_chat"])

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
            self.assertEqual(loaded.assistant_model, "5.5")


class SettingsRevisionTests(unittest.TestCase):
    def test_fixed_identities_and_retired_dictation_preserve_saved_values(self):
        for legacy in ("", "Synthetic legacy value", "on", "OFF", "Unknown setting"):
            with self.subTest(legacy=legacy), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "state.json"
                original = {"assistant_name": legacy, "developer_name": legacy,
                            "enable_dictation": legacy, "user_name": "Synthetic Researcher",
                            "unknown_key": {"retained": True}}
                path.write_text(json.dumps(original))
                before = path.read_bytes()
                state = gc_runner.RunnerState.load(path)
                self.assertEqual(path.read_bytes(), before)
                for model, _ in gc_runner.ASSISTANT_MODEL_OPTIONS:
                    state.assistant_model = model
                    state.topic = "the Big Bang"
                    block = gc_runner.build_q35_block(state)
                    self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", block)
                    self.assertIn(f"MODEL: {model}", block)
                    self.assertIn("DEVELOPER: OpenAI", block)
                    self.assertIn("USER: Synthetic Researcher", block)
                    self.assertIn("GENERAL\nLANGUAGE: ENGLISH\nAUTOMATIC HIGHER INTELLIGENCE: ON\n\nPERSONALIZATION", block)
                    self.assertNotIn("ENABLE DICTATION:", block)
                    self.assertIn("CHATGPT VOICE: OFF", block)
                    state.save(path)
                    saved = json.loads(path.read_text())
                    for key, value in original.items():
                        self.assertEqual(saved[key], value)
                    state = gc_runner.RunnerState.load(path)

    def test_all_retired_and_unknown_values_survive_two_saves(self):
        original = {"assistant_model": "Unlisted Model / revision B", "intelligence_level": "Extended Thinking",
                    "language": "Français", "appearance": "CUSTOM", "contrast": "73",
                    "accent_color": "#123456", "pet": "Custom pet", "higher_intelligence": "ON",
                    "adv_canvas": "ON", "icon_color": "BLUE", "unknown_future_key": {"nested": [1, True]}, "extra_state": {"original": "Synthetic value"},
                    "custom_instructions_mode": "CUSTOM", "custom_instructions_text": "Synthetic line one\nSynthetic line two",
                    "asked": [True] * 12 + [False] * 23, "current_index": 12}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            path.write_text(json.dumps(original))
            before = path.read_bytes()
            state = gc_runner.RunnerState.load(path)
            self.assertEqual(path.read_bytes(), before)
            for _ in range(2):
                state.save(path)
                saved = json.loads(path.read_text())
                for key, value in original.items():
                    self.assertEqual(saved[key], value, key)
                state = gc_runner.RunnerState.load(path)
            block = gc_runner.build_q35_block(state)
            for field in ("APPEARANCE", "CONTRAST", "ACCENT COLOR", "PET", "CANVAS", "ICON COLOR"):
                self.assertNotIn(field + ":", block)
            self.assertIn("MODEL: GPT-6.2 Sol", block)
            self.assertIn("THINKING EFFORT: Extended Thinking", block)
            self.assertIn("LANGUAGE: Français", block)
            self.assertIn("CHATGPT CUSTOM INSTRUCTIONS: Synthetic line one\nSynthetic line two", block)

    def test_invalid_state_is_not_silently_replaced(self):
        cases = ['{', '[]', '{"assistant_model": 42}', '{"current_index": 35}',
                 '{"asked": [true]}', '{"custom_instructions_mode": "UNKNOWN"}', '{"memory_chat": "MAYBE"}']
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            for text in cases:
                path.write_text(text)
                with self.assertRaises(ValueError):
                    gc_runner.RunnerState.load(path)
                self.assertEqual(path.read_text(), text)

    def test_language_migration_and_recognized_attempt_values(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            for value, expected in [("English (US)", "English"), ("ENGLISH (US)", "English"),
                                    ("ENGLISH", "English"), ("English", "English"),
                                    ("AUTO-DETECT", "Auto-detect"), ("Français", "Français")]:
                with self.subTest(language=value):
                    path.write_text(json.dumps({"language": value, "intelligence_level": "High",
                                                "base_style_tone": "Professional", "enable_memory": "On"}))
                    before = path.read_bytes()
                    state = gc_runner.RunnerState.load(path)
                    self.assertEqual(path.read_bytes(), before)
                    self.assertEqual(state.language, expected)
                    self.assertEqual(state.intelligence_level, "HIGH")
                    self.assertIn("BASE STYLE AND TONE: PROFESSIONAL", gc_runner.build_q35_block(state))
                    self.assertEqual(state.enable_memory, "ON")
                    state.save(path)
                    self.assertEqual(gc_runner.RunnerState.load(path).language, expected)
        self.assertEqual([label for _, label in gc_runner.LANGUAGE_OPTIONS], ["Auto-detect", "English"])

    def test_legacy_profile_is_inert_and_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            for profile in ("LOCAL_OLLAMA", "UNKNOWN"):
                payload = {"session_profile": profile, "ollama_model": "synthetic-model"}
                path.write_text(json.dumps(payload))
                state = gc_runner.RunnerState.load(path)
                block = gc_runner.build_q35_block(state)
                self.assertNotIn("SESSION PROFILE:", block)
                self.assertNotIn("synthetic-model", block)
                self.assertIn("CONVERSATION ID:", block)
                state.save(path)
                for key, value in payload.items():
                    self.assertEqual(json.loads(path.read_text())[key], value)

    def test_unsupported_session_selections_block_only_prompt_35(self):
        for model, effort in [("5.5", "LIGHT"), ("GPT-5.6 Sol", "Extended Thinking"),
                              ("Future Model", "Future Effort"), ("", "")]:
            with self.subTest(model=model, effort=effort):
                state = gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF",
                                               assistant_model=model, intelligence_level=effort)
                copied = []
                fake = SimpleNamespace(state_data=state, questions_cache=gc_runner.build_questions(state),
                                       clipboard_clear=lambda: None, clipboard_append=copied.append,
                                       update=lambda: None, toast=lambda _: None,
                                       _save_now=lambda: None, render_all=lambda: None)
                with patch.object(gc_runner.messagebox, "showwarning") as warning:
                    gc_runner.App.copy_current(fake)
                    gc_runner.App.mark_asked_next(fake)
                    self.assertEqual(copied, ["What is x?"])
                    warning.assert_not_called()
                    state.current_index = 34
                    gc_runner.App.copy_current(fake)
                    gc_runner.App.mark_asked_next(fake)
                    self.assertEqual(warning.call_count, 2)
                    self.assertFalse(state.asked[34])
                    self.assertEqual(len(copied), 1)
                    self.assertEqual((state.assistant_model, state.intelligence_level), (model, effort))
                    state.assistant_model, state.intelligence_level = "GPT-6.2 Sol", "HIGH"
                    gc_runner.App.copy_current(fake)
                    gc_runner.App.mark_asked_next(fake)
                    self.assertEqual(len(copied), 2)
                    self.assertTrue(state.asked[34])

    def test_verifier_accepts_old_and_revised_synthetic_sessions(self):
        path = Path(__file__).resolve().parents[1] / "GC VERIFIER" / "gc_verifier.py"
        spec = importlib.util.spec_from_file_location("gc_settings_revision_verifier", path)
        verifier = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = verifier
        spec.loader.exec_module(verifier)
        state = gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF",
                                      topic="the Big Bang", ai_generated_title="Synthetic Big Bang",
                                      conversation_id=SYNTHETIC_CONVERSATION_ID, user_name="Synthetic Researcher")
        timestamp = "TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 EST (-05:00) - RFC 2822: Thu, 01 Jan 2026 04:12:29 -0500 - ISO 8601: 2026-01-01T09:12:29Z - UNIX TIMESTAMP: 1767258749 - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?"
        revised = gc_runner.build_q35_block(state, timestamp_line=timestamp)
        old = revised[:revised.index("MODEL:")] + "SETTINGS\n\nGENERAL\nAPPEARANCE: SYSTEM\nCONTRAST: SYSTEM\nACCENT COLOR: DEFAULT\nLANGUAGE: ENGLISH (US)\nHIGHER INTELLIGENCE: ON\nENABLE DICTATION: OFF\n\nINTELLIGENCE\nMODEL: GPT-5.6 Sol\nLEVEL: HIGH\n\nPERSONALIZATION\nBASE STYLE AND TONE: DEFAULT\n\nCHARACTERISTICS\nWARM: DEFAULT\nENTHUSIASTIC: DEFAULT\nHEADERS & LISTS: DEFAULT\nEMOJI: DEFAULT\nFAST ANSWERS: OFF\nSUGGESTED PROMPTS: OFF\n\nCUSTOM INSTRUCTIONS: NONE\n\nPET: DEFAULT\n\nABOUT YOU\nNICKNAME: NONE\nOCCUPATION: NONE\nMORE ABOUT YOU: NONE\n\nMEMORY\nENABLE MEMORY: OFF\n\nWRITING\nREFERENCE MY WRITING STYLE: OFF\n\nRECORD MODE\nREFERENCE RECORD HISTORY: OFF\n\nADVANCED\nWEB SEARCH: OFF\nCANVAS: OFF\nCHATGPT VOICE: OFF\nLIBRARY SEARCH: OFF\nCONNECTOR SEARCH: OFF\n\n" + timestamp
        december = revised.replace("AUTOMATIC HIGHER INTELLIGENCE:", "HIGHER INTELLIGENCE:").replace(
            "GPT-6.2 Sol", "GPT-6.2").replace("EXTRA HIGH", "HIGH")
        november = december.replace("HIGHER INTELLIGENCE: ON\n", "").replace(
            "PERSONALIZED SUGGESTIONS: OFF", "SUGGESTED PROMPTS: OFF")
        previous = november.replace("LANGUAGE: ENGLISH\n", "LANGUAGE: ENGLISH\nENABLE DICTATION: OFF\n", 1)
        for name, block in (("old", old), ("3.1.0", previous), ("3.4.0", november), ("3.5.0", december), ("revised", revised)):
            with self.subTest(schema=name):
                messages = []
                for prompt in gc_runner.build_questions(state)[:34] + [block]:
                    messages += [{"role": "user", "content": prompt},
                                 {"role": "assistant", "content": "Synthetic response containing a complete explanatory sentence."}]
                report = verifier.analyze_messages(messages)
                self.assertTrue(report.pass_status, report.fail_reasons)
                meta, extras, summary = verifier.parse_prompt_35_meta(block)
                self.assertTrue(summary)
                if name == "revised":
                    self.assertEqual(extras["AUTOMATIC HIGHER INTELLIGENCE"], "ON")
                    self.assertEqual(extras["PERSONALIZED SUGGESTIONS"], "OFF")
                    for key in ("THINKING EFFORT", "WARMTH", "ENTHUSIASM", "HEADERS AND LISTS", "VISUAL ANSWERS", "CHATGPT CUSTOM INSTRUCTIONS"):
                        self.assertIn(key, extras)


class RunnerNotesTests(unittest.TestCase):
    def setUp(self):
        self.state = gc_runner.RunnerState(
            topic="the Big Bang", ai_generated_title="Synthetic Big Bang",
            conversation_id=SYNTHETIC_CONVERSATION_ID, current_index=34,
            notes_mode="CUSTOM", notes_text="First paragraph: a comparison.\n\nSecond — café.")

    def test_optional_section_changes_only_prompt_35(self):
        state = self.state
        body = state.notes_text
        state.notes_mode = "NONE"
        baseline = gc_runner.build_questions(state)
        self.assertNotIn("NOTES:", baseline[-1])
        self.assertIn("CONNECTOR SEARCH: OFF\n\n" + gc_runner.TIMESTAMP_PLACEHOLDER, baseline[-1])
        for label in ("CHATGPT CUSTOM INSTRUCTIONS", "NICKNAME", "OCCUPATION", "MORE ABOUT YOU"):
            self.assertIn(label + ": NONE\n", baseline[-1])
        state.notes_mode = "CUSTOM"
        for text in ("", " ", " \n\t\n"):
            state.notes_text = text
            self.assertEqual(gc_runner.build_questions(state), baseline)
        state.notes_text = "  \n" + body + "\n  \n"
        annotated = gc_runner.build_questions(state)
        self.assertEqual(annotated[:34], baseline[:34])
        self.assertEqual(annotated[34], baseline[34].replace(
            gc_runner.TIMESTAMP_PLACEHOLDER, "NOTES: " + body + "\n\n" + gc_runner.TIMESTAMP_PLACEHOLDER))

    def test_saved_state_defaults_and_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.json"
            for previous in ({}, {"notes_enabled": True, "notes_conversation_id": "old",
                                  "notes_text": "Retain me", "future_value": 42}):
                path.write_text(json.dumps(previous))
                state = gc_runner.RunnerState.load(path)
                self.assertEqual(state.notes_mode, "NONE")
                self.assertEqual(state.notes_text, previous.get("notes_text", ""))
                self.assertNotIn("NOTES:", gc_runner.build_q35_block(state))
                for mode in ("CUSTOM", "NONE"):
                    state.notes_mode = mode
                    state.save(path)
                    self.assertEqual(gc_runner.RunnerState.load(path), state)
            for invalid in ({"notes_mode": "unknown"}, {"notes_text": 42}):
                before = json.dumps(invalid)
                path.write_text(before)
                with self.assertRaises(ValueError):
                    gc_runner.RunnerState.load(path)
                self.assertEqual(path.read_text(), before)

    def test_no_note_specific_gate_or_completion_cleanup(self):
        for body in ("   ", "Example\nMODEL: historical wording", "Two paragraphs.\n\nRésumé."):
            state = gc_runner.RunnerState(current_index=34, notes_mode="CUSTOM", notes_text=body)
            app = SimpleNamespace(state_data=state, clipboard_clear=Mock(), clipboard_append=Mock(),
                                  update=Mock(), toast=Mock(), _save_now=Mock(), render_all=Mock())
            with patch.object(gc_runner.messagebox, "showwarning") as warning:
                gc_runner.App.copy_current(app)
                gc_runner.App.mark_asked_next(app)
                warning.assert_not_called()
            copied = app.clipboard_append.call_args.args[0]
            self.assertEqual("NOTES:" in copied, bool(body.strip()))
            if body.strip():
                self.assertIn("NOTES: " + body + "\n\nTIMESTAMP:", copied)
            self.assertTrue(state.asked[34])
            self.assertEqual((state.notes_mode, state.notes_text), ("CUSTOM", body))
            state.conversation_id = "invalid"
            with patch.object(gc_runner.messagebox, "showwarning") as warning:
                gc_runner.App.copy_current(app)
                gc_runner.App.mark_asked_next(app)
                self.assertEqual(warning.call_count, 2)
                app.clipboard_append.assert_called_once()

    def test_verifier_reads_entire_synthetic_transcript(self):
        path = Path(__file__).resolve().parents[1] / "GC VERIFIER" / "gc_verifier.py"
        spec = importlib.util.spec_from_file_location("gc_notes_verifier", path)
        verifier = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {spec.name: verifier}):
            spec.loader.exec_module(verifier)
        state = self.state
        for body in ("Single line.", state.notes_text,
                     "Intentional repeat.\n\nEXPERIMENT: Comparison\n\nEXPERIMENT DESCRIPTION: Synthetic context."):
            state.notes_text = body
            prompts = gc_runner.build_questions(state)
            prompts[-1] = gc_runner.build_q35_block(state, timestamp_line=gc_runner.build_timestamp_line())
            for mark in (False, True):
                with self.subTest(body=body, mark=mark):
                    text = ""
                    user, assistant = "## USER", "## ASSISTANT"
                    if mark:
                        text = f"**Link:** [https://chatgpt.com/c/{state.conversation_id}](https://chatgpt.com/c/{state.conversation_id})\n\n"
                        user = "## Prompt:\n12/20/2026, 1:00:00 PM"
                        assistant = "## Response:\n12/20/2026, 1:00:01 PM · gpt-6-2-thinking-wm"
                    for prompt in prompts:
                        text += f"{user}\n\n{prompt}\n\n{assistant}\n\nA complete synthetic response for the test.\n\n"
                    messages, stats = verifier.parse_transcript_markdown_with_stats(text)
                    self.assertFalse(stats.get("parse_errors"), stats)
                    self.assertEqual(len(messages), 70)
                    report = verifier.analyze_messages(messages)
                    self.assertTrue(report.pass_status, report.fail_reasons)
                    self.assertEqual(report.meta_35_extras["NOTES"], body.splitlines()[0])
                    self.assertIn("NOTES: " + body, report.prompt_35_raw_block)
                    self.assertEqual(report.meta_35["conversation_id"], state.conversation_id)
                    self.assertEqual(report.meta_35["metadata_profile"], "chatgpt")


@unittest.skipUnless(os.environ.get("GC_RUNNER_GUI_TESTS") == "1", "Opt-in Tk GUI test with isolated state")
class RunnerSettingsGuiTests(unittest.TestCase):
    @staticmethod
    def close_window(app):
        # A reset or copy schedules a delayed title restore. Do not let it fire
        # in the next test's Tk event loop after this interpreter is destroyed.
        app._cancel_scheduled_save()
        for timer in app.tk.splitlist(app.tk.call("after", "info")):
            app.after_cancel(timer)
        app.destroy()

    def test_permanent_notes_editor_matches_more_about_you(self):
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(gc_runner, "STATE_PATH", Path(directory) / "state.json"):
            app = gc_runner.App()
            try:
                app.jump_to(34)
                menu = app.nametowidget(app.cget("menu"))
                file_menu = app.nametowidget(menu.entrycget(0, "menu"))
                self.assertNotIn("Include Notes", [file_menu.entrycget(i, "label")
                    for i in range(file_menu.index("end") + 1) if file_menu.type(i) != "separator"])
                frame = app.notes_text.master
                buttons = [w for w in frame.winfo_children() if isinstance(w, gc_runner.ttk.Radiobutton)]
                self.assertEqual([w.cget("text") for w in buttons], ["None", "Custom"])
                self.assertTrue(buttons[0].instate(["selected"]))
                self.assertEqual(frame.winfo_children()[0].cget("text"), "NOTES")
                row = int(frame.grid_info()["row"])
                previous = app.left.grid_slaves(row=row-1)[0]
                self.assertEqual(previous.winfo_children()[0].cget("text"), "CONNECTOR SEARCH")
                self.assertIn("Include numbering", app.left.grid_slaves(row=row+1)[0].cget("text"))
                for width in (950, 1400, 1100):
                    app.geometry(f"{width}x900")
                    for button, mode in zip(buttons, ("NONE", "CUSTOM")):
                        button.invoke()
                        app.more_about_mode_var.set(mode)
                        app.update()
                        self.assertTrue(app.notes_text.winfo_ismapped())
                        for attr in ("width", "height", "font", "wrap", "state", "foreground",
                                     "background", "padx", "pady", "borderwidth"):
                            self.assertEqual(app.notes_text.cget(attr), app.more_about_text.cget(attr))
                        self.assertEqual(app.notes_text.winfo_width(), app.more_about_text.winfo_width())
                        self.assertEqual(app.notes_text.winfo_height(), app.more_about_text.winfo_height())
                before = app.questions_cache[34]
                body = "Synthetic note.\n\nAnother line."
                app.notes_text.insert("1.0", body)
                app.update()
                self.assertIn("NOTES: " + body, app.content_text.get("1.0", "end-1c"))
                buttons[0].invoke()
                self.assertEqual(app.questions_cache[34], before)
                self.assertEqual(app.notes_text.get("1.0", "end-1c"), body)
                buttons[1].invoke()
                self.assertIn(body, app.questions_cache[34])
                app.notes_text.delete("1.0", "end")
                app.notes_text.insert("1.0", "  \n ")
                app.update()
                self.assertEqual(app.questions_cache[34], before)
            finally:
                self.close_window(app)

    def test_all_five_controls_survive_completion_reset_new_run_and_restart(self):
        fields = (("custom_instructions", "custom_instr"), ("nickname", "nickname"),
                  ("occupation", "occupation"), ("more_about", "more_about"), ("notes", "notes"))
        def check(app, mode, cleared=False):
            app.update()
            for key, control in fields:
                value = "" if cleared else "Test " + key
                self.assertEqual(getattr(app.state_data, key + "_mode"), mode)
                self.assertEqual(getattr(app.state_data, key + "_text"), value)
                self.assertEqual(getattr(app, control + "_mode_var").get(), mode)
                if key in ("nickname", "occupation"):
                    widget = getattr(app, control + "_entry")
                    self.assertEqual(widget.get(), value)
                else:
                    widget = getattr(app, control + "_text")
                    self.assertEqual(widget.get("1.0", "end-1c"), value)
                self.assertEqual(str(widget.cget("state")), "normal" if mode == "CUSTOM" else "disabled")
            self.assertEqual("NOTES: Test notes" in app.questions_cache[34], mode == "CUSTOM")

        for mode in ("CUSTOM", "NONE"):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as directory, \
                    patch.object(gc_runner, "STATE_PATH", Path(directory) / "state.json"):
                app = gc_runner.App()
                try:
                    app.update()
                    for key, control in fields:
                        getattr(app, control + "_mode_var").set("CUSTOM")
                        if key in ("nickname", "occupation"):
                            getattr(app, control + "_text_var").set("Test " + key)
                        else:
                            getattr(app, control + "_text").insert("1.0", "Test " + key)
                        app.update()
                        getattr(app, control + "_mode_var").set(mode)
                    app.conversation_id_var.set(SYNTHETIC_CONVERSATION_ID)
                    app.jump_to(34)
                    check(app, mode)
                    with patch.object(app, "clipboard_clear"), patch.object(app, "clipboard_append") as copied, \
                            patch.object(gc_runner.messagebox, "showwarning") as warning:
                        app.copy_current()
                        self.assertEqual("NOTES: Test notes" in copied.call_args.args[0], mode == "CUSTOM")
                        app.mark_asked_next()
                        warning.assert_not_called()
                    self.assertTrue(app.state_data.asked[34])
                    check(app, mode)
                    self.assertEqual(gc_runner.RunnerState.load(gc_runner.STATE_PATH), app.state_data)
                    app.reset_progress()
                    check(app, mode)
                    app.start_new_run_keep_details()
                    app.conversation_id_var.set("b" + SYNTHETIC_CONVERSATION_ID[1:])
                    app.jump_to(1)
                    check(app, mode)
                finally:
                    self.close_window(app)
                app = gc_runner.App()
                try:
                    check(app, mode)
                    app.hard_reset()
                    check(app, "NONE", cleared=True)
                    self.assertEqual(gc_runner.RunnerState.load(gc_runner.STATE_PATH), gc_runner.RunnerState())
                finally:
                    self.close_window(app)

    def test_completed_button_color_preserves_geometry_and_progress(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic-state.json"
            with patch.object(gc_runner, "STATE_PATH", path):
                app = gc_runner.App()
                try:
                    app.update()
                    theme = gc_runner.ttk.Style(app).theme_use()
                    geometry = [(b.winfo_x(), b.winfo_y(), b.winfo_width(), b.winfo_height())
                                for b in app.grid_buttons]
                    app.mark_asked_next()
                    app.update()
                    self.assertEqual(app.grid_buttons[0].cget("text"), "1 ✓")
                    self.assertEqual(app.grid_buttons[0].cget("style"), "GCAsked.TButton")
                    self.assertEqual(app.grid_buttons[1].cget("style"), "TButton")
                    self.assertEqual(geometry, [(b.winfo_x(), b.winfo_y(), b.winfo_width(), b.winfo_height())
                                                for b in app.grid_buttons])
                    app.grid_buttons[0].invoke()
                    self.assertEqual(app.state_data.current_index, 0)
                    self.assertTrue(app.state_data.asked[0])
                    self.assertTrue(gc_runner.RunnerState.load(path).asked[0])
                    app.state_data = gc_runner.RunnerState.load(path)
                    app.render_grid()
                    self.assertEqual(app.grid_buttons[0].cget("style"), "GCAsked.TButton")
                    app.reset_progress()
                    app.update()
                    self.assertTrue(all(b.cget("style") == "TButton" for b in app.grid_buttons))
                    self.assertEqual(theme, gc_runner.ttk.Style(app).theme_use())
                    self.assertEqual(geometry, [(b.winfo_x(), b.winfo_y(), b.winfo_width(), b.winfo_height())
                                                for b in app.grid_buttons])
                finally:
                    self.close_window(app)

    def assert_fixed_identity_radios(self, app):
        def descendants(widget):
            return [item for child in widget.winfo_children() for item in [child, *descendants(child)]]
        widgets = descendants(app.left)
        for var, value in ((app.assistant_var, "ChatGPT"), (app.model_var, "GPT-6.2 Sol"), (app.dev_var, "OpenAI")):
            radios = [w for w in widgets if isinstance(w, gc_runner.ttk.Radiobutton)
                      and str(w.cget("variable")) == str(var)]
            self.assertEqual(len(radios), 1)
            radio = radios[0]
            self.assertEqual(str(radio.cget("text")), value)
            self.assertEqual(str(radio.cget("value")), value)
            self.assertTrue(radio.instate(["selected"]))
            radio.invoke()
            radio.invoke()
            self.assertTrue(radio.instate(["selected"]))
            self.assertEqual(var.get(), value)
            self.assertFalse(any(isinstance(w, gc_runner.ttk.Entry)
                                 and str(w.cget("textvariable")) == str(var) for w in widgets))

    def test_fixed_identity_survives_application_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic-state.json"
            legacy = {"assistant_name": "Earlier assistant", "developer_name": "Earlier developer",
                      "enable_dictation": "Unrecognized legacy value"}
            path.write_text(json.dumps(legacy))
            with patch.object(gc_runner, "STATE_PATH", path):
                for iteration in range(2):
                    app = gc_runner.App()
                    try:
                        app.update_idletasks()
                        self.assert_fixed_identity_radios(app)
                        if iteration:
                            self.assertEqual(app.topic_var.get(), "Synthetic topic")
                            self.assertEqual(app.user_var.get(), "Synthetic User")
                        app.topic_var.set("Synthetic topic")
                        app.user_var.set("Synthetic User")
                        app._save_now()
                        saved = json.loads(path.read_text())
                        for key, value in legacy.items():
                            self.assertEqual(saved[key], value)
                    finally:
                        self.close_window(app)

    def test_radio_layout_copy_reset_and_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic-state.json"
            original = {"assistant_model": "Unlisted model", "intelligence_level": "Unlisted effort",
                        "assistant_name": "Synthetic legacy assistant", "developer_name": "Synthetic legacy developer",
                        "enable_dictation": "on",
                        "adv_canvas": "ON", "appearance": "Custom appearance", "unknown_key": "Synthetic retained value"}
            path.write_text(json.dumps(original))
            with patch.object(gc_runner, "STATE_PATH", path):
                app = gc_runner.App()
                try:
                    app.update_idletasks()
                    self.assertEqual(app.model_var.get(), "GPT-6.2 Sol")
                    self.assertEqual(app.intelligence_level_var.get(), "Unlisted effort")
                    self.assertEqual(app.assistant_var.get(), "ChatGPT")
                    self.assertEqual(app.dev_var.get(), "OpenAI")
                    self.assert_fixed_identity_radios(app)
                    for width in (950, 1400, 1100):
                        app.geometry(f"{width}x900")
                        app.update()
                        app.update_idletasks()
                        note_width = app.left.winfo_width() - 20
                        for note in app.explanatory_notes:
                            self.assertEqual(int(note.cget("wraplength")), note_width)
                            self.assertEqual(note.winfo_width(), note_width)
                            self.assertEqual(str(note.cget("justify")), "left")
                    for name in ("appearance_var", "contrast_var", "pet_var", "higher_intelligence_var", "enable_dictation_var"):
                        self.assertFalse(hasattr(app, name))
                    self.assertNotIn("adv_canvas", app.advanced_vars)
                    def descendants(widget):
                        return [child for parent in [widget] for child in parent.winfo_children()
                                for child in [child, *descendants(child)]]
                    widgets = descendants(app.left)
                    self.assertFalse(any(isinstance(w, gc_runner.ttk.Combobox) for w in widgets))
                    labels = [str(w.cget("text")) for w in widgets if isinstance(w, gc_runner.ttk.Label)]
                    self.assertNotIn("Session profile", labels)
                    self.assertNotIn("INTELLIGENCE", labels)
                    self.assertNotIn("ENABLE DICTATION", labels)
                    expected = [
            "Session Details",
            "Topic (x)",
            "Conversation Title [appears in brackets]",
            "AI-Generated Title (for #35)",
            "Conversation ID (full ChatGPT UUID)",
            "Assistant",
            "Developer",
            "User",
            "MODEL",
            "THINKING EFFORT",
            "SETTINGS",
            "GENERAL",
            "LANGUAGE",
            "AUTOMATIC HIGHER INTELLIGENCE",
            "PERSONALIZATION",
            "CHATGPT MEMORY",
            "ENABLE MEMORY",
            "WRITING",
            "REFERENCE MY WRITING STYLE",
            "CHATGPT CHARACTERISTICS",
            "BASE STYLE AND TONE",
            "WARMTH",
            "ENTHUSIASM",
            "EMOJI",
            "VISUAL ANSWERS",
            "HEADERS AND LISTS",
            "CUSTOM INSTRUCTIONS",
            "CHATGPT CUSTOM INSTRUCTIONS",
            "NICKNAME",
            "OCCUPATION",
            "MORE ABOUT YOU",
            "ADDITIONAL CHATGPT SETTINGS",
            "FAST ANSWERS",
            "PERSONALIZED SUGGESTIONS",
            "REFERENCE RECORD HISTORY",
            "WEB SEARCH",
            "CHATGPT VOICE",
            "SPACE SEARCH",
            "CONNECTOR SEARCH",
            "NOTES",
        ]
                    self.assertEqual([label for label in labels if label in expected], expected)
                    radios = [w for w in widgets if isinstance(w, gc_runner.ttk.Radiobutton)]
                    for variable in (app.observed_higher_intelligence_var, app.personalized_suggestions_var):
                        labels = [w.cget("text") for w in radios if str(w.cget("variable")) == str(variable)]
                        self.assertEqual(labels, ["Off", "On"])
                    model_radios = [w for w in radios if str(w.cget("variable")) == str(app.model_var)]
                    effort_radios = [w for w in radios if str(w.cget("variable")) == str(app.intelligence_level_var)]
                    self.assertEqual([str(w.cget("text")) for w in model_radios], ["GPT-6.2 Sol"])
                    self.assertTrue(model_radios[0].instate(["selected"]))
                    self.assertFalse(any(w.instate(["selected"]) for w in effort_radios))
                    app.jump_to(34)
                    with patch.object(gc_runner.messagebox, "showwarning") as warning, patch.object(app, "clipboard_clear") as cleared:
                        app.copy_current()
                        app.mark_asked_next()
                        self.assertEqual(warning.call_count, 2)
                        cleared.assert_not_called()
                        self.assertFalse(app.state_data.asked[34])
                    self.assertEqual(app.selection_notice.cget("text"), "Saved effort: Unlisted effort (unsupported)")
                    model_radios[0].invoke()
                    effort_radios[2].invoke()
                    self.assertEqual(app.state_data.assistant_model, "Unlisted model")
                    self.assertEqual(app.state_data.intelligence_level, "HIGH")
                    # Original 3.0.0 text and entry geometry is retained.
                    parent = app.custom_instr_text.master
                    self.assertEqual(int(app.custom_instr_text.grid_info()["row"]), 1)
                    self.assertEqual(int(app.nickname_entry.grid_info()["row"]), 0)
                    self.assertEqual(int(app.nickname_entry.grid_info()["column"]), 3)
                    self.assertEqual(app.custom_instr_text.cget("state"), "disabled")
                    app.custom_instr_mode_var.set("CUSTOM")
                    self.assertEqual(app.custom_instr_text.cget("state"), "normal")
                    app.custom_instr_text.insert("1.0", "Synthetic instructions\nSecond line")
                    app.on_details_changed()
                    app.observed_higher_intelligence_var.set("ON")
                    app.personalized_suggestions_var.set("OFF")
                    app.conversation_id_var.set(SYNTHETIC_CONVERSATION_ID)
                    app.state_data.current_index = 34
                    with patch.object(app, "clipboard_clear"), patch.object(app, "clipboard_append") as copied:
                        app.copy_current()
                        self.assertIn("THINKING EFFORT: HIGH", copied.call_args.args[0])
                        self.assertIn("Second line", copied.call_args.args[0])
                        self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", copied.call_args.args[0])
                        self.assertIn("DEVELOPER: OpenAI", copied.call_args.args[0])
                        self.assertNotIn("ENABLE DICTATION:", copied.call_args.args[0])
                    app.layout_visuals_var.set("DEFAULT")
                    self.assertEqual(app.state_data.layout_visuals, "DEFAULT")
                    app.reset_progress()
                    self.assertEqual(app.observed_higher_intelligence_var.get(), "ON")
                    self.assertEqual(app.personalized_suggestions_var.get(), "OFF")
                    self.assertEqual(app.layout_visuals_var.get(), "DEFAULT")
                    self.assertEqual(app.model_var.get(), "GPT-6.2 Sol")
                    app._save_now()
                    saved = json.loads(path.read_text())
                    self.assertEqual(saved["adv_canvas"], "ON")
                    self.assertEqual(saved["appearance"], "Custom appearance")
                    self.assertEqual(saved["unknown_key"], original["unknown_key"])
                    for key in ("assistant_name", "developer_name", "enable_dictation"):
                        self.assertEqual(saved[key], original[key])
                    self.assertNotIn("TIMESTAMP:", path.read_text())
                    restored = gc_runner.RunnerState.load(path)
                    self.assertEqual(restored.intelligence_level, "HIGH")
                    app.state_data = restored
                    app._sync_ui_from_state()
                    self.assertEqual(app.assistant_var.get(), "ChatGPT")
                    self.assertEqual(app.dev_var.get(), "OpenAI")
                    app.on_details_changed()
                    app._save_now()
                    for key in ("assistant_name", "developer_name", "enable_dictation"):
                        self.assertEqual(json.loads(path.read_text())[key], original[key])
                    app.hard_reset()
                    self.assertEqual(app.assistant_var.get(), "ChatGPT")
                    self.assertEqual(app.dev_var.get(), "OpenAI")
                    self.assertEqual(app.state_data.assistant_name, "ChatGPT")
                    self.assertEqual(app.state_data.developer_name, "OpenAI")
                    self.assertEqual(app.state_data.enable_dictation, "OFF")
                    self.assertEqual(app.intelligence_level_var.get(), "EXTRA HIGH")
                    self.assertEqual(app.model_var.get(), gc_runner.DEFAULT_ASSISTANT_MODEL)
                    self.assertEqual(app.observed_higher_intelligence_var.get(), "ON")
                    self.assertEqual(app.personalized_suggestions_var.get(), "OFF")
                    self.assertEqual(app.layout_visuals_var.get(), "SIMPLE")
                    self.assertEqual(app.base_style_var.get(), "PROFESSIONAL")
                    self.assertEqual(app.advanced_vars["adv_web_search"].get(), "ON")
                    self.assertEqual(app.custom_instr_text.get("1.0", "end-1c"), "")
                    self.assertEqual(app.state_data.extra_state, {})
                    self.assertNotIn("unknown_key", json.loads(path.read_text()))
                finally:
                    self.close_window(app)



class SolCompatibilityTests(unittest.TestCase):
    def test_fixed_model_ignores_saved_label_and_validates_effort_independently(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            path.write_text("{}")
            empty = gc_runner.RunnerState.load(path)
            self.assertEqual((empty.assistant_model, empty.intelligence_level),
                             ("GPT-6.2 Sol", "EXTRA HIGH"))
            for model, effort in [
                *((name, level) for name in ("GPT-6", "GPT-6.2")
                  for level in ("INSTANT", "MEDIUM", "HIGH", "EXTRA HIGH")),
                ("", "MEDIUM"), (None, "HIGH"), ("GPT-6.2 Sol", None), (None, None), ("Default", "INSTANT"),
                ("GPT-6.2 Sol", "LIGHT"), ("GPT-6.2 Sol", "MAX"),
                ("GPT-6.2 Sol Work", "HIGH"), ("gpt-6.2 sol", "HIGH"),
            ]:
                with self.subTest(model=model, effort=effort):
                    state = gc_runner.RunnerState(topic="Example", custom_instructions_text="Retain me")
                    state.current_index = len(state.asked) - 1
                    state.asked[0] = True
                    state.save(path)
                    payload = json.loads(path.read_text())
                    for key, value in (("assistant_model", model), ("intelligence_level", effort)):
                        if value is None:
                            del payload[key]
                        else:
                            payload[key] = value
                    path.write_text(json.dumps(payload))
                    state = gc_runner.RunnerState.load(path)
                    app = Mock(state_data=state)
                    with patch.object(gc_runner.messagebox, "showwarning") as warning:
                        gc_runner.App.copy_current(app)
                        gc_runner.App.mark_asked_next(app)
                    supported = effort in ("INSTANT", "MEDIUM", "HIGH", "EXTRA HIGH")
                    if supported:
                        warning.assert_not_called()
                        copied = app.clipboard_append.call_args.args[0]
                        self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", copied.splitlines())
                        self.assertIn(f"MODEL: GPT-6.2 Sol\nTHINKING EFFORT: {effort}\n", copied)
                    else:
                        self.assertEqual(warning.call_count, 2)
                        app.clipboard_clear.assert_not_called()
                    self.assertTrue(state.asked[0])
                    self.assertEqual(state.asked[-1], supported)
                    gc_runner.App.reset_progress(app)
                    state.save(path)
                    reopened = gc_runner.RunnerState.load(path)
                    self.assertEqual((reopened.assistant_model, reopened.intelligence_level),
                                     ("GPT-6.2 Sol" if model is None else model, effort or ""))
                    self.assertEqual(reopened.custom_instructions_text, "Retain me")
                    self.assertFalse(any(reopened.asked))

    def test_model_only_preferences_open_ready_without_rewriting_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "preferences.json"
            for old in ("GPT-6", "GPT-6.2", "Unlisted model", ""):
                payload = {"assistant_model": old, "observed_higher_intelligence": "OFF"}
                path.write_text(json.dumps(payload))
                state = gc_runner.RunnerState.load(path)
                self.assertEqual(json.loads(path.read_text()), payload)
                self.assertTrue(gc_runner.session_selections_supported(state))
                text = gc_runner.build_q35_block(state)
                self.assertIn("MODEL: GPT-6.2 Sol\nTHINKING EFFORT: EXTRA HIGH", text)
                self.assertIn("AUTOMATIC HIGHER INTELLIGENCE: OFF", text)

    def test_automatic_preference_label_and_order(self):
        for value in ("ON", "OFF"):
            state = gc_runner.RunnerState(observed_higher_intelligence=value)
            lines = gc_runner.build_q35_block(state).splitlines()
            start = lines.index("GENERAL")
            self.assertEqual(lines[start:start + 4],
                             ["GENERAL", "LANGUAGE: ENGLISH", "AUTOMATIC HIGHER INTELLIGENCE: " + value, ""])
            self.assertEqual(sum("HIGHER INTELLIGENCE:" in line for line in lines), 1)
            self.assertEqual(sum(": " in line for line in lines[start:] if not line.startswith("NOTES:")), 21)


    def test_december_observations_are_independent_of_historical_state(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic.json"
            original = {"assistant_model": "GPT-6.2 Sol", "intelligence_level": "HIGH", "topic": "Synthetic topic",
                        "higher_intelligence": "OFF", "suggested_prompts": "on"}
            path.write_text(json.dumps(original))
            state = gc_runner.RunnerState.load(path)
            self.assertEqual(state.observed_higher_intelligence, "ON")
            self.assertEqual(state.personalized_suggestions, "OFF")
            state.current_index = len(state.asked) - 1
            app = Mock(state_data=state)
            for field, label in (("observed_higher_intelligence", "AUTOMATIC HIGHER INTELLIGENCE"),
                                 ("personalized_suggestions", "PERSONALIZED SUGGESTIONS")):
                state.observed_higher_intelligence = state.personalized_suggestions = "ON"
                for value in ("", "Future value", "UNAVAILABLE", "OFF", "ON"):
                    with self.subTest(field=field, value=value):
                        setattr(state, field, value)
                        state.save(path)
                        reopened = gc_runner.RunnerState.load(path)
                        preset = "ON" if field == "observed_higher_intelligence" else "OFF"
                        stored = preset if value in ("", "UNAVAILABLE") else value
                        self.assertEqual(getattr(reopened, field), stored)
                        self.assertEqual(reopened.higher_intelligence, "OFF")
                        self.assertEqual(reopened.suggested_prompts, "on")
                        block = gc_runner.build_q35_block(reopened)
                        self.assertNotIn("SUGGESTED PROMPTS:", block)
                        if stored in {"OFF", "ON"}:
                            self.assertIn(f"{label}: {stored}\n", block)
                        else:
                            self.assertNotIn(f"{label}:", block)
                        app.reset_mock()
                        state.asked[-1] = False
                        with patch.object(gc_runner.messagebox, "showwarning") as warning:
                            gc_runner.App.copy_current(app)
                            gc_runner.App.mark_asked_next(app)
                        confirmed = value in {"OFF", "ON"}
                        self.assertEqual(app.clipboard_append.called, confirmed)
                        self.assertEqual(state.asked[-1], confirmed)
                        self.assertEqual(warning.call_count, 0 if confirmed else 2)

    def test_missing_model_always_uses_sol_with_saved_effort(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            defaults = gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF")
            for field in ("topic", "conversation_title", "ai_generated_title", "conversation_id",
                          "asked", "current_index", None):
                with self.subTest(field=field):
                    defaults.save(path)
                    payload = json.loads(path.read_text())
                    del payload["assistant_model"]
                    payload["adv_library_search"] = "ON"
                    del payload["adv_space_search"]
                    if field == "asked":
                        payload[field][0] = True
                    elif field == "current_index":
                        payload[field] = 1
                    elif field:
                        payload[field] = "Sample"
                    path.write_text(json.dumps(payload))
                    state = gc_runner.RunnerState.load(path)
                    self.assertEqual(state.assistant_model, "GPT-6.2 Sol")
                    self.assertTrue(gc_runner.session_selections_supported(state))
                    self.assertEqual(state.adv_space_search, "OFF")
                    state.save(path)
                    self.assertEqual(gc_runner.RunnerState.load(path).assistant_model, state.assistant_model)
                    self.assertEqual(json.loads(path.read_text())["adv_library_search"], "ON")

    def test_model_effort_pairs_reach_final_actions(self):
        model = "GPT-6.2 Sol"
        for effort in ("INSTANT", "MEDIUM", "HIGH", "EXTRA HIGH"):
            with self.subTest(model=model, effort=effort):
                state = gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF",
                                           assistant_model=model, intelligence_level=effort,
                                           topic="Example", ai_generated_title="Example",
                                           conversation_id=SYNTHETIC_CONVERSATION_ID,
                                           adv_space_search="ON")
                state.current_index = len(state.asked) - 1
                app = Mock(state_data=state)
                gc_runner.App.copy_current(app)
                block = app.clipboard_append.call_args.args[0]
                self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", block)
                self.assertIn(f"MODEL: {model}\nTHINKING EFFORT: {effort}\n", block)
                self.assertIn("VISUAL ANSWERS: SIMPLE", block)
                self.assertIn("SPACE SEARCH: ON", block)
                self.assertNotIn("LIBRARY SEARCH:", block)
                gc_runner.App.mark_asked_next(app)
                self.assertTrue(state.asked[-1])


class GPT6ActivationTests(unittest.TestCase):
    def test_presets_and_nondefault_layout_metadata(self):
        state = gc_runner.RunnerState()
        expected = {"assistant_model": "GPT-6.2 Sol", "intelligence_level": "EXTRA HIGH",
                    "language": "English", "enable_memory": "OFF",
                    "reference_my_writing_style": "OFF", "base_style_tone": "PROFESSIONAL",
                    "warm": "LESS", "enthusiastic": "LESS", "emoji": "LESS",
                    "layout_visuals": "SIMPLE", "headers_lists": "MORE", "adv_web_search": "ON"}
        for key, value in expected.items():
            self.assertEqual(getattr(state, key), value, key)
        self.assertEqual([v for v, _ in gc_runner.ASSISTANT_MODEL_OPTIONS], ["GPT-6.2 Sol"])
        self.assertEqual([v for v, _ in gc_runner.LAYOUT_VISUALS_OPTIONS], ["DEFAULT", "SIMPLE"])
        self.assertNotIn("NERDY", [v for v, _ in gc_runner.BASE_STYLE_OPTIONS])
        state.layout_visuals = "DEFAULT"
        self.assertIn("VISUAL ANSWERS: DEFAULT", gc_runner.build_q35_block(state))

    def test_existing_preferences_and_retired_values_survive_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic.json"
            for model in ("GPT-6", "GPT-6.2", "GPT-5.6 Sol", "GPT-5.5"):
                original = {"assistant_model": model, "base_style_tone": "NERDY",
                            "adv_web_search": "OFF", "warm": "MORE", "headers_lists": "LESS",
                            "assistant_name": "Legacy assistant", "developer_name": "Legacy developer",
                            "enable_dictation": "on", "topic": "Synthetic preserved topic",
                            "custom_instructions_text": "Synthetic retained text", "future_key": {"x": 1}}
                path.write_text(json.dumps(original))
                before = path.read_bytes()
                state = gc_runner.RunnerState.load(path)
                self.assertEqual(path.read_bytes(), before)
                self.assertEqual(state.layout_visuals, "SIMPLE")
                self.assertFalse(gc_runner.session_selections_supported(state))
                state.save(path)
                saved = json.loads(path.read_text())
                for key, value in original.items():
                    self.assertEqual(saved[key], value, key)
                block = gc_runner.build_q35_block(state)
                self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", block)
                self.assertIn("DEVELOPER: OpenAI", block)
                self.assertNotIn("ENABLE DICTATION:", block)
                state.base_style_tone = "PROFESSIONAL"
                state.observed_higher_intelligence = "ON"
                state.personalized_suggestions = "OFF"
                self.assertFalse(gc_runner.session_selections_supported(state))

    def test_unsupported_tone_or_layout_blocks_copy_and_completion(self):
        for key, value in (("base_style_tone", "NERDY"), ("layout_visuals", "Unlisted layout")):
            state = gc_runner.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", **{key: value}, current_index=34)
            fake = SimpleNamespace(state_data=state)
            with patch.object(gc_runner.messagebox, "showwarning") as warning:
                gc_runner.App.copy_current(fake)
                gc_runner.App.mark_asked_next(fake)
            self.assertEqual(warning.call_count, 2)
            self.assertFalse(state.asked[34])
            self.assertEqual(getattr(state, key), value)

if __name__ == "__main__":
    unittest.main()
