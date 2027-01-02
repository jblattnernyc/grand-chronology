import json
import os
import sys
import re
import tempfile
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import gc_draft_runner as draft

SYNTHETIC_CONVERSATION_ID = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"

class RunnerTimestampTests(unittest.TestCase):
    def line_at(self, value):
        with patch.object(draft, "datetime", wraps=datetime) as clock:
            clock.now.return_value = value
            line = draft.build_timestamp_line()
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
        state = draft.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", current_index=draft.LAST_INDEX, conversation_id=SYNTHETIC_CONVERSATION_ID)
        state.notes_mode = "CUSTOM"
        state.notes_text = "First paragraph.\n\nSecond paragraph."
        copied = []
        fake = SimpleNamespace(state_data=state, prompts_cache=draft.build_prompts(state),
                               clipboard_clear=lambda: None, clipboard_append=copied.append,
                               update=lambda: None, toast=lambda _message: None)
        original = draft.asdict(state)
        cache = list(fake.prompts_cache)
        instants = [datetime(2026, 9, 24, 12, 0, second, tzinfo=timezone.utc) for second in (0, 1, 1)]
        with patch.object(draft, "datetime", wraps=datetime) as clock:
            clock.now.side_effect = instants
            for _ in instants:
                draft.App.copy_current(fake)
            self.assertEqual(clock.now.call_count, 3)
        self.assertNotEqual(copied[0], copied[1])
        self.assertEqual(copied[1], copied[2])  # Fresh readings in one second legitimately agree.
        for text, instant in zip(copied, instants):
            self.assertIn(draft.DRAFT_NOTES + "\n\n" + state.notes_text + "\n\nTIMESTAMP:", text)
            self.assertEqual(text, draft.build_q35_block(state, timestamp_line=self.line_at(instant)))
        self.assertEqual(fake.prompts_cache, cache)
        self.assertEqual(draft.asdict(state), original)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            state.save(path)
            self.assertEqual(json.loads(path.read_text()),
                             {key: value for key, value in original.items() if key != "extra_state"})
            self.assertTrue(draft.build_q35_block(draft.RunnerState.load(path)).endswith(draft.TIMESTAMP_PLACEHOLDER))

    def test_other_prompts_and_preview_do_not_read_clock(self):
        state = draft.RunnerState(include_numbering=True)
        copied = []
        with patch.object(draft, "build_timestamp_line") as timestamp:
            fake = SimpleNamespace(state_data=state, prompts_cache=draft.build_prompts(state),
                                   clipboard_clear=lambda: None, clipboard_append=copied.append,
                                   update=lambda: None, toast=lambda _message: None)
            for index in range(draft.LAST_INDEX):
                state.current_index = index
                draft.App.copy_current(fake)
            timestamp.assert_not_called()
        self.assertEqual(copied, [f"{prompt.canonical_id}. {prompt.text}" for prompt in fake.prompts_cache[:-1]])

    def test_clock_failure_does_not_clear_clipboard(self):
        state = draft.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", current_index=draft.LAST_INDEX)
        fake = SimpleNamespace(state_data=state, prompts_cache=draft.build_prompts(state))
        with patch.object(draft, "build_timestamp_line", side_effect=RuntimeError("clock unavailable")), \
             patch.object(draft.messagebox, "showwarning") as warning:
            draft.App.copy_current(fake)
        warning.assert_called_once_with("Copy failed", "clock unavailable")


class DraftSettingsMigrationTests(unittest.TestCase):
    def test_revised_prompt_order_preserves_draft_notes(self):
        block = draft.build_q35_block(draft.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF")).splitlines()
        expected = [
            "MODEL: GPT-6.2 Sol",
            "THINKING EFFORT: EXTRA HIGH",
            "SETTINGS",
            "GENERAL",
            "LANGUAGE: ENGLISH",
            "AUTOMATIC HIGHER INTELLIGENCE: ON",
            "PERSONALIZATION",
            "CHATGPT MEMORY",
            "ENABLE MEMORY: OFF",
            "WRITING",
            "REFERENCE MY WRITING STYLE: OFF",
            "CHATGPT CHARACTERISTICS",
            "BASE STYLE AND TONE: PROFESSIONAL",
            "WARMTH: LESS",
            "ENTHUSIASM: LESS",
            "EMOJI: LESS",
            "VISUAL ANSWERS: SIMPLE",
            "HEADERS AND LISTS: MORE",
            "CUSTOM INSTRUCTIONS",
            "CHATGPT CUSTOM INSTRUCTIONS: NONE",
            "NICKNAME: NONE",
            "OCCUPATION: NONE",
            "MORE ABOUT YOU: NONE",
            "ADDITIONAL CHATGPT SETTINGS",
            "FAST ANSWERS: OFF",
            "PERSONALIZED SUGGESTIONS: OFF",
            "REFERENCE RECORD HISTORY: OFF",
            "WEB SEARCH: ON",
            "CHATGPT VOICE: OFF",
            "SPACE SEARCH: OFF",
            "CONNECTOR SEARCH: OFF",
            f"NOTES: {draft.DRAFT_NOTES}",
            draft.TIMESTAMP_PLACEHOLDER,
        ]
        self.assertEqual([line for line in block if line][6:], expected)
        self.assertEqual(draft.CANONICAL_PROMPT_IDS, (1, 2, 14, 30, 31, 35))

    def test_legacy_state_migrates_without_losing_unfamiliar_values(self):
        legacy = {
            "schema_version": 6,
            "profile_id": draft.PROFILE_ID,
            "topic": "synthetic topic",
            "language": "English (US)",
            "assistant_model": "Unlisted model",
            "intelligence_level": "Custom effort",
            "appearance": "DARK",
            "pet": "CODEX",
            "higher_intelligence": "ON",
            "adv_canvas": "ON",
            "icon_color": "PURPLE",
            "future_key": {"value": 42},
            "memory_saved": "ON",
            "custom_instructions_mode": "NONE",
            "custom_instructions_text": "Retained synthetic text",
            "asked": [True, False, True, False, False, False],
            "current_index": 2,
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            path.write_text(json.dumps(legacy))
            loaded = draft.RunnerState.load(path)
            self.assertEqual(json.loads(path.read_text()), legacy)
            self.assertEqual(loaded.language, "English")
            self.assertEqual(loaded.enable_memory, "ON")
            self.assertEqual((loaded.assistant_model, loaded.intelligence_level),
                             ("Unlisted model", "Custom effort"))
            self.assertFalse(draft.session_selections_supported(loaded))
            self.assertEqual((loaded.asked, loaded.current_index),
                             (legacy["asked"], 2))
            loaded.save(path)
            saved = json.loads(path.read_text())
            for key in ("appearance", "pet", "higher_intelligence", "adv_canvas",
                        "icon_color", "future_key", "memory_saved", "custom_instructions_text"):
                self.assertEqual(saved[key], legacy[key])
            self.assertEqual(saved["language"], "English")
            self.assertEqual(saved["schema_version"], 11)
            self.assertEqual(saved["assistant_model"], "Unlisted model")
            self.assertEqual(saved["intelligence_level"], "Custom effort")

    def test_earlier_personal_schemas_and_explicit_memory_precedence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            for schema in range(1, draft.STATE_SCHEMA_VERSION):
                with self.subTest(schema=schema):
                    payload = {
                        "schema_version": schema,
                        "profile_id": draft.PROFILE_ID,
                        "language": "ENGLISH (US)",
                        "memory_browser": "ON",
                        "asked": [True, False, False, False, False, False],
                        "current_index": 1,
                    }
                    path.write_text(json.dumps(payload))
                    loaded = draft.RunnerState.load(path)
                    self.assertEqual(loaded.schema_version, 11)
                    self.assertEqual(loaded.language, "English")
                    self.assertEqual(loaded.enable_memory, "ON")
                    self.assertEqual(loaded.reference_my_writing_style, "OFF")
                    self.assertEqual(loaded.asked, payload["asked"])
                    self.assertEqual(loaded.current_index, 1)
                    loaded.save(path)
                    saved = json.loads(path.read_text())
                    self.assertEqual(saved["memory_browser"], "ON")
                    self.assertEqual(saved["schema_version"], 11)
            payload["enable_memory"] = "OFF"
            path.write_text(json.dumps(payload))
            self.assertEqual(draft.RunnerState.load(path).enable_memory, "OFF")

    def test_unknown_language_stays_unknown(self):
        state = draft.RunnerState(language="Unlisted language")
        self.assertEqual(draft.normalize_state(state).language, "Unlisted language")
        self.assertIn("LANGUAGE: Unlisted language", draft.build_q35_block(state))

    def test_different_profile_does_not_import_progress(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            path.write_text(json.dumps({
                "profile_id": "different-profile", "asked": [True] * 35,
                "current_index": 34, "topic": "synthetic topic",
            }))
            loaded = draft.RunnerState.load(path)
            self.assertEqual(loaded.asked, [False] * draft.PROMPT_COUNT)
            self.assertEqual(loaded.current_index, 0)
            self.assertEqual(loaded.topic, "synthetic topic")

    def test_unsupported_session_values_block_only_prompt_35(self):
        state = draft.RunnerState(assistant_model="Unlisted model",
                                  intelligence_level="Custom effort", current_index=draft.LAST_INDEX)
        fake = SimpleNamespace(state_data=state, prompts_cache=draft.build_prompts(state))
        with patch.object(draft.messagebox, "showwarning") as warning:
            draft.App.copy_current(fake)
            draft.App.mark_asked_next(fake)
        self.assertEqual(warning.call_count, 2)
        self.assertFalse(state.asked[draft.LAST_INDEX])
        self.assertIn("MODEL: GPT-6.2 Sol", fake.prompts_cache[-1].text)
        self.assertIn("THINKING EFFORT: Custom effort", fake.prompts_cache[-1].text)
        self.assertEqual(fake.prompts_cache[0].text, "What is x?")

    def test_invalid_conversation_id_still_blocks_prompt_35(self):
        state = draft.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", conversation_id="NOT-A-UUID", current_index=draft.LAST_INDEX)
        fake = SimpleNamespace(state_data=state, prompts_cache=draft.build_prompts(state))
        with patch.object(draft.messagebox, "showwarning") as warning:
            draft.App.copy_current(fake)
            draft.App.mark_asked_next(fake)
        self.assertEqual(warning.call_count, 2)
        self.assertFalse(state.asked[draft.LAST_INDEX])
        self.assertIn("CONVERSATION ID: NOT-A-UUID", fake.prompts_cache[-1].text)
        self.assertIn(draft.CONVERSATION_ID_PLACEHOLDER,
                      draft.build_q35_block(draft.RunnerState()))

    def test_malformed_state_fails_without_replacement(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            path.write_text('{"schema_version":')
            with self.assertRaises(ValueError):
                draft.RunnerState.load(path)
            self.assertEqual(path.read_text(), '{"schema_version":')
            wrong_type = '{"assistant_model": 42}'
            path.write_text(wrong_type)
            with self.assertRaises(ValueError):
                draft.RunnerState.load(path)
            self.assertEqual(path.read_text(), wrong_type)




class SolCompatibilityTests(unittest.TestCase):
    def test_fixed_model_ignores_saved_label_and_validates_effort_independently(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            path.write_text("{}")
            empty = draft.RunnerState.load(path)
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
                    state = draft.RunnerState(topic="Example", custom_instructions_text="Retain me")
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
                    state = draft.RunnerState.load(path)
                    app = Mock(state_data=state)
                    app.prompts_cache = draft.build_prompts(state)
                    with patch.object(draft.messagebox, "showwarning") as warning:
                        draft.App.copy_current(app)
                        draft.App.mark_asked_next(app)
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
                    draft.App.reset_progress(app)
                    state.save(path)
                    reopened = draft.RunnerState.load(path)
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
                state = draft.RunnerState.load(path)
                self.assertEqual(json.loads(path.read_text()), payload)
                self.assertTrue(draft.session_selections_supported(state))
                text = draft.build_q35_block(state)
                self.assertIn("MODEL: GPT-6.2 Sol\nTHINKING EFFORT: EXTRA HIGH", text)
                self.assertIn("AUTOMATIC HIGHER INTELLIGENCE: OFF", text)

    def test_automatic_preference_label_and_order(self):
        for value in ("ON", "OFF"):
            state = draft.RunnerState(observed_higher_intelligence=value)
            lines = draft.build_q35_block(state).splitlines()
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
            state = draft.RunnerState.load(path)
            self.assertEqual(state.observed_higher_intelligence, "ON")
            self.assertEqual(state.personalized_suggestions, "OFF")
            state.current_index = len(state.asked) - 1
            app = Mock(state_data=state)
            app.prompts_cache = draft.build_prompts(state)
            for field, label in (("observed_higher_intelligence", "AUTOMATIC HIGHER INTELLIGENCE"),
                                 ("personalized_suggestions", "PERSONALIZED SUGGESTIONS")):
                state.observed_higher_intelligence = state.personalized_suggestions = "ON"
                for value in ("", "Future value", "UNAVAILABLE", "OFF", "ON"):
                    with self.subTest(field=field, value=value):
                        setattr(state, field, value)
                        state.save(path)
                        reopened = draft.RunnerState.load(path)
                        preset = "ON" if field == "observed_higher_intelligence" else "OFF"
                        stored = preset if value in ("", "UNAVAILABLE") else value
                        self.assertEqual(getattr(reopened, field), stored)
                        self.assertEqual(reopened.higher_intelligence, "OFF")
                        self.assertEqual(reopened.suggested_prompts, "on")
                        block = draft.build_q35_block(reopened)
                        self.assertNotIn("SUGGESTED PROMPTS:", block)
                        if stored in {"OFF", "ON"}:
                            self.assertIn(f"{label}: {stored}\n", block)
                        else:
                            self.assertNotIn(f"{label}:", block)
                        app.reset_mock()
                        state.asked[-1] = False
                        with patch.object(draft.messagebox, "showwarning") as warning:
                            draft.App.copy_current(app)
                            draft.App.mark_asked_next(app)
                        confirmed = value in {"OFF", "ON"}
                        self.assertEqual(app.clipboard_append.called, confirmed)
                        self.assertEqual(state.asked[-1], confirmed)
                        self.assertEqual(warning.call_count, 0 if confirmed else 2)

    def test_missing_model_always_uses_sol_with_saved_effort(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            defaults = draft.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF")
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
                    state = draft.RunnerState.load(path)
                    self.assertEqual(state.assistant_model, "GPT-6.2 Sol")
                    self.assertTrue(draft.session_selections_supported(state))
                    self.assertEqual(state.adv_space_search, "OFF")
                    state.save(path)
                    self.assertEqual(draft.RunnerState.load(path).assistant_model, state.assistant_model)
                    self.assertEqual(json.loads(path.read_text())["adv_library_search"], "ON")

    def test_model_effort_pairs_reach_final_actions(self):
        model = "GPT-6.2 Sol"
        for effort in ("INSTANT", "MEDIUM", "HIGH", "EXTRA HIGH"):
            with self.subTest(model=model, effort=effort):
                state = draft.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF",
                                           assistant_model=model, intelligence_level=effort,
                                           topic="Example", ai_generated_title="Example",
                                           conversation_id=SYNTHETIC_CONVERSATION_ID,
                                           adv_space_search="ON")
                state.current_index = len(state.asked) - 1
                app = Mock(state_data=state)
                app.prompts_cache = draft.build_prompts(state)
                draft.App.copy_current(app)
                block = app.clipboard_append.call_args.args[0]
                self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", block)
                self.assertIn(f"MODEL: {model}\nTHINKING EFFORT: {effort}\n", block)
                self.assertIn("VISUAL ANSWERS: SIMPLE", block)
                self.assertIn("SPACE SEARCH: ON", block)
                self.assertNotIn("LIBRARY SEARCH:", block)
                draft.App.mark_asked_next(app)
                self.assertTrue(state.asked[-1])


class GPT6ActivationTests(unittest.TestCase):
    def test_presets_and_nondefault_layout_metadata(self):
        state = draft.RunnerState()
        expected = {"assistant_model": "GPT-6.2 Sol", "intelligence_level": "EXTRA HIGH",
                    "language": "English", "enable_memory": "OFF",
                    "reference_my_writing_style": "OFF", "base_style_tone": "PROFESSIONAL",
                    "warm": "LESS", "enthusiastic": "LESS", "emoji": "LESS",
                    "layout_visuals": "SIMPLE", "headers_lists": "MORE", "adv_web_search": "ON"}
        for key, value in expected.items():
            self.assertEqual(getattr(state, key), value, key)
        self.assertEqual([v for v, _ in draft.ASSISTANT_MODEL_OPTIONS], ["GPT-6.2 Sol"])
        self.assertEqual([v for v, _ in draft.LAYOUT_VISUALS_OPTIONS], ["DEFAULT", "SIMPLE"])
        self.assertNotIn("NERDY", [v for v, _ in draft.BASE_STYLE_OPTIONS])
        state.layout_visuals = "DEFAULT"
        self.assertIn("VISUAL ANSWERS: DEFAULT", draft.build_q35_block(state))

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
                state = draft.RunnerState.load(path)
                self.assertEqual(path.read_bytes(), before)
                self.assertEqual(state.layout_visuals, "SIMPLE")
                self.assertFalse(draft.session_selections_supported(state))
                state.save(path)
                saved = json.loads(path.read_text())
                for key, value in original.items():
                    self.assertEqual(saved[key], value, key)
                block = draft.build_q35_block(state)
                self.assertIn("ASSISTANT: ChatGPT (GPT-6.2 Sol)", block)
                self.assertIn("DEVELOPER: OpenAI", block)
                self.assertNotIn("ENABLE DICTATION:", block)
                state.base_style_tone = "PROFESSIONAL"
                state.observed_higher_intelligence = "ON"
                state.personalized_suggestions = "OFF"
                self.assertFalse(draft.session_selections_supported(state))

    def test_unsupported_tone_or_layout_blocks_copy_and_completion(self):
        for key, value in (("base_style_tone", "NERDY"), ("layout_visuals", "Unlisted layout")):
            state = draft.RunnerState(observed_higher_intelligence="ON", personalized_suggestions="OFF", **{key: value}, current_index=draft.LAST_INDEX)
            fake = SimpleNamespace(state_data=state, prompts_cache=draft.build_prompts(state))
            with patch.object(draft.messagebox, "showwarning") as warning:
                draft.App.copy_current(fake)
                draft.App.mark_asked_next(fake)
            self.assertEqual(warning.call_count, 2)
            self.assertFalse(state.asked[draft.LAST_INDEX])
            self.assertEqual(getattr(state, key), value)


class DraftNotesTests(unittest.TestCase):
    def test_declaration_and_optional_paragraphs(self):
        state = draft.RunnerState()
        baseline = draft.build_prompts(state)
        self.assertEqual([p.canonical_id for p in baseline], [1, 2, 14, 30, 31, 35])
        declaration = ("NOTES: This intentional Grand Chronology draft uses canonical Prompts #1, #2, "
                       "#14, #30, #31, and #35; it is not an official 35-prompt session.")
        self.assertTrue(baseline[-1].text.endswith(declaration + "\n\n" + draft.TIMESTAMP_PLACEHOLDER))
        body = "Résumé — α\nContinuation\n\n  Indented paragraph."
        for mode, value in (("NONE", body), ("CUSTOM", ""), ("CUSTOM", " \t\n")):
            state.notes_mode, state.notes_text = mode, value
            self.assertEqual(draft.build_prompts(state), baseline)
        state.notes_text = "\n " + body + "\n\n"
        prompts = draft.build_prompts(state)
        self.assertEqual(prompts[:-1], baseline[:-1])
        self.assertEqual(prompts[-1].text.count("NOTES:"), 1)
        self.assertEqual(prompts[-1].text, baseline[-1].text.replace(declaration, declaration + "\n\n" + body))

    def test_one_blank_line_around_experiment_notes(self):
        body = "EXPERIMENT: Trial A.\n\nEXPERIMENT DESCRIPTION: First line.\nSecond line."
        for padding in ("", "  ", "\n\n", "\r\n \t\r\n"):
            with self.subTest(padding=padding):
                state = draft.RunnerState(notes_mode="CUSTOM", notes_text=padding + body + padding)
                block = draft.build_q35_block(state)
                self.assertEqual(block.count("NOTES:"), 1)
                expected = f"NOTES: {draft.DRAFT_NOTES}\n\n{body}\n\n{draft.TIMESTAMP_PLACEHOLDER}"
                self.assertTrue(block.endswith(expected))
                self.assertEqual(state.notes_text, padding + body + padding)

    def test_upgrade_and_private_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.json"
            path.write_text(json.dumps({"schema_version": 10, "future": 17}))
            state = draft.RunnerState.load(path)
            self.assertEqual((state.notes_mode, state.notes_text), ("NONE", ""))
            state.notes_text = "A\n\nB"
            for mode in ("CUSTOM", "NONE"):
                state.notes_mode = mode
                state.save(path)
                saved = json.loads(path.read_text())
                self.assertEqual((saved["schema_version"], saved["future"]), (11, 17))
                state = draft.RunnerState.load(path)
                self.assertEqual((state.notes_mode, state.notes_text), (mode, "A\n\nB"))


@unittest.skipUnless(os.environ.get("GC_RUNNER_GUI_TESTS") == "1", "Opt-in shared-interface parity check")
class SharedInterfaceTests(unittest.TestCase):
    def test_notes_edit_disable_reopen_and_reset(self):
        body = "A\n\nB"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.json"
            for phase in ("edit", "restore", "clear"):
                app = draft.App(state_path=path)
                errors = []
                app.report_callback_exception = lambda *error: errors.append(error)
                try:
                    app.update()
                    buttons = {str(w.cget("text")): w for w in app.notes_text.master.winfo_children()
                               if isinstance(w, draft.ttk.Radiobutton)}
                    self.assertEqual(set(buttons), {"None", "Custom"})
                    if phase == "edit":
                        app.jump_to(draft.LAST_INDEX)
                        buttons["Custom"].invoke()
                        app.update()
                        self.assertEqual(str(app.notes_text["state"]), "normal")
                        app.notes_text.insert("1.0", body)
                        app.update()
                        self.assertIn(draft.DRAFT_NOTES + "\n\n" + body, app.content_text.get("1.0", "end-1c"))
                        buttons["None"].invoke()
                    elif phase == "restore":
                        self.assertTrue(buttons["None"].instate(["selected"]))
                        self.assertEqual(app.notes_text.get("1.0", "end-1c"), body)
                        buttons["Custom"].invoke()
                        app.vars["conversation_id"].set(SYNTHETIC_CONVERSATION_ID)
                        app.update()
                        app.jump_to(0)
                        for _ in range(draft.PROMPT_COUNT):
                            app.mark_asked_next()
                        self.assertTrue(all(app.state_data.asked))
                        self.assertEqual(draft.RunnerState.load(path).notes_text, body)
                        for action in (app.reset_progress, app.start_new_run_keep_details):
                            action()
                            self.assertIn(draft.DRAFT_NOTES + "\n\n" + body, app.prompts_cache[-1].text)
                    else:
                        self.assertTrue(buttons["Custom"].instate(["selected"]))
                        self.assertIn(body, app.prompts_cache[-1].text)
                        app.hard_reset()
                    app.update()
                    if phase != "restore":
                        self.assertEqual(str(app.notes_text["state"]), "disabled")
                        self.assertEqual(app.notes_text["foreground"], app.more_about_text["foreground"])
                        self.assertNotIn(body, app.prompts_cache[-1].text)
                        self.assertIn(draft.DRAFT_NOTES, app.prompts_cache[-1].text)
                    if phase == "edit":
                        saved = draft.tk.BooleanVar(app, False)
                        app.after(550, saved.set, True)
                        app.wait_variable(saved)
                        self.assertEqual(draft.RunnerState.load(path).notes_mode, "NONE")
                    self.assertFalse(errors, errors)
                finally:
                    app._cancel_scheduled_save()
                    for timer in app.tk.splitlist(app.tk.call("after", "info")):
                        app.after_cancel(timer)
                    app.destroy()
            saved = draft.RunnerState.load(path)
            self.assertEqual((saved.notes_mode, saved.notes_text), ("NONE", ""))

    def test_legacy_model_does_not_create_a_warning_or_unchecked_radio(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.json"
            draft.RunnerState(assistant_model="GPT-6.2", intelligence_level="HIGH").save(path)
            app = draft.App(state_path=path)
            try:
                app.update()
                radios = [w for w in draft.walk_widgets(app.left) if isinstance(w, draft.ttk.Radiobutton)
                          and str(w.cget("variable")) == str(app.model_var)]
                self.assertEqual(len(radios), 1)
                self.assertTrue(radios[0].instate(["selected"]))
                self.assertEqual(app.model_var.get(), "GPT-6.2 Sol")
                self.assertFalse(app.selection_notice.winfo_ismapped())
                self.assertIn("MODEL: GPT-6.2 Sol\nTHINKING EFFORT: HIGH", app.prompts_cache[-1].text)
                radios[0].invoke()
                app._save_now()
                self.assertEqual(draft.RunnerState.load(path).assistant_model, "GPT-6.2")
            finally:
                app._cancel_scheduled_save()
                app.destroy()

    def test_shared_controls_fit_and_match_at_supported_sizes(self):
        runner_dir = str(Path(__file__).resolve().parents[2])
        sys.path.insert(0, runner_dir)
        try:
            import gc_runner as official
        finally:
            sys.path.remove(runner_dir)
        snapshots = []
        with tempfile.TemporaryDirectory() as directory:
            for component in (official, draft):
                with patch.object(official, "STATE_PATH", Path(directory) / "official.json"):
                    app = (official.App() if component is official else
                           draft.App(state_path=Path(directory) / "draft.json", persist=False))
                callback_errors = []
                app.report_callback_exception = lambda *error: callback_errors.append(error)
                records = []
                try:
                    for width, height in ((950, 620), (1100, 900), (1400, 900), (1920, 1050), (950, 620)):
                        app.geometry(f"{width}x{height}")
                        app.state_data.current_index = 34 if component is official else draft.LAST_INDEX
                        app.render_all()
                        app.update()
                        # The viewer and all form choices/editors must fit horizontally.
                        viewer_right = app.content_text.winfo_rootx() + app.content_text.winfo_width()
                        self.assertLessEqual(viewer_right, app.winfo_rootx() + app.winfo_width())
                        controls = list(draft.walk_widgets(app.left))
                        for widget in controls:
                            if isinstance(widget, (draft.ttk.Radiobutton, draft.ttk.Entry, draft.tk.Text, draft.ttk.Checkbutton)):
                                self.assertLessEqual(widget.winfo_rootx() + widget.winfo_width(),
                                                     app.left.winfo_rootx() + app.left.winfo_width(), str(widget))
                        radios = []
                        for widget in controls:
                            if isinstance(widget, draft.ttk.Radiobutton):
                                grid = widget.grid_info()
                                radios.append((str(widget.cget("text")), int(grid["row"]), int(grid["column"]),
                                               widget.winfo_width(), widget.winfo_height()))
                        efforts = [r for r in radios if r[0] in ("Instant", "Medium", "High", "Extra High")]
                        self.assertEqual([r[0] for r in efforts], ["Instant", "Medium", "High", "Extra High"])
                        y, x = efforts[0][1:3]
                        self.assertEqual([r[1:3] for r in efforts],
                                         [(y, x), (y, x+1), (y+1, x), (y+1, x+1)])
                        caption = next(w for w in controls if isinstance(w, draft.ttk.Label)
                                       and str(w.cget("text")) == "AUTOMATIC HIGHER INTELLIGENCE")
                        self.assertGreaterEqual(caption.winfo_width(), caption.winfo_reqwidth())
                        self.assertEqual(next(r for r in radios if r[0] == "OpenAI")[1], 0)
                        notes = app.explanatory_notes[-4:]
                        self.assertIn("Conversation ID.\nCopy adds", str(notes[-1].cget("text")))
                        for note in notes:
                            self.assertEqual(note.winfo_width(), app.left.winfo_width() - 20)
                        navigation = [w for w in draft.walk_widgets(app.right)
                                      if isinstance(w, draft.ttk.Button) and str(w.cget("text")) in
                                      ("Copy", "Mark asked & Next", "◀︎ Prev", "Next ▶︎")]
                        self.assertEqual(len(navigation), 4)
                        for button in navigation:
                            self.assertLessEqual(button.winfo_rooty() + button.winfo_height(),
                                                 app.winfo_rooty() + app.winfo_height())
                        editor = app.notes_text
                        # Draft has an extra profile notice at the top of the form.
                        numbering = next(w for w in app.left.winfo_children()
                                         if isinstance(w, draft.ttk.Checkbutton)
                                         and str(w["text"]).startswith("Include numbering"))
                        self.assertEqual(editor.master.grid_info()["row"] + 1, numbering.grid_info()["row"])
                        appearance = (editor.winfo_x(), editor.winfo_width(), editor.winfo_height(),
                                      tuple(str(editor[key]) for key in
                                            ("foreground", "background", "state", "font", "wrap", "height")))
                        records.append((radios, appearance, str(app.content_text.cget("font")),
                                        [(str(n.cget("text")), n.winfo_width()) for n in notes],
                                        [(str(b.cget("text")), b.winfo_x(), b.winfo_width()) for b in navigation]))
                    self.assertFalse(callback_errors, callback_errors)
                    snapshots.append(records)
                finally:
                    app._cancel_scheduled_save()
                    app.destroy()
        self.assertEqual(snapshots[0], snapshots[1])
        # Wide windows retain four tone columns; narrow windows reflow without clipping.
        wide = [r for r in snapshots[0][3][0] if r[0] in ("Professional", "Friendly", "Candid")]
        self.assertTrue(all(r[1] == 0 for r in wide))
        identity = next(r for r in snapshots[0][3][0] if r[0] == "OpenAI")
        self.assertEqual(identity[1], 0)

if __name__ == "__main__":
    unittest.main()
