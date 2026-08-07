import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import gc_runner

SYNTHETIC_CONVERSATION_ID = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"


class RunnerPromptTests(unittest.TestCase):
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
        self.assertIn("ICON COLOR: BLACK", block)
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


class RunnerStatePersistenceTests(unittest.TestCase):
    def test_current_defaults_and_option_sets(self):
        state = gc_runner.RunnerState()

        self.assertEqual(state.assistant_model, "GPT-5.6 Sol")
        self.assertEqual(state.intelligence_level, "HIGH")
        self.assertEqual(state.appearance, "SYSTEM")
        self.assertEqual(state.contrast, "SYSTEM")
        self.assertEqual(state.accent_color, "DEFAULT")
        self.assertEqual(state.icon_color, "BLACK")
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
            [label for _value, label in gc_runner.ICON_COLOR_OPTIONS],
            ["Blue", "Green", "Yellow", "Pink", "Orange", "Purple", "Black"],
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
            "ICON COLOR: BLACK",
            "LANGUAGE: ENGLISH (US)",
            "HIGHER INTELLIGENCE: ON",
            "ENABLE DICTATION: OFF",
        ]
        general_index = lines.index("GENERAL")
        self.assertEqual(lines[general_index + 1 : general_index + 8], expected_general)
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
            icon_color="PURPLE",
            suggested_prompts="ON",
            enable_memory="ON",
            adv_library_search="ON",
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            state.save(path)

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.icon_color, "PURPLE")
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
            self.assertEqual(loaded.icon_color, "BLACK")
            self.assertEqual(loaded.pet, "DEFAULT")
            self.assertEqual(loaded.suggested_prompts, "OFF")
            self.assertEqual(loaded.enable_memory, "OFF")
            self.assertEqual(loaded.adv_library_search, "OFF")
            self.assertEqual(loaded.current_index, 12)
            self.assertFalse(hasattr(loaded, "initial_query_subject"))
            self.assertFalse(hasattr(loaded, "session_profile"))
            self.assertFalse(hasattr(loaded, "timestamp_inserted_confirmed"))
            self.assertFalse(hasattr(loaded, "adv_advanced_voice"))

            loaded.save(path)
            migrated = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(migrated["icon_color"], "BLACK")
            self.assertEqual(migrated["adv_library_search"], "OFF")

    def test_invalid_icon_color_falls_back_to_black(self):
        payload = {"icon_color": "RED"}
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "state.json"
            path.write_text(json.dumps(payload), encoding="utf-8")

            loaded = gc_runner.RunnerState.load(path)

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.icon_color, "BLACK")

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
