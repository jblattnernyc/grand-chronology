import json
import re
import tempfile
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch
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
        state = draft.RunnerState(current_index=draft.LAST_INDEX, conversation_id=SYNTHETIC_CONVERSATION_ID)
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
            self.assertEqual(text, draft.build_q35_block(state, timestamp_line=self.line_at(instant)))
        self.assertEqual(fake.prompts_cache, cache)
        self.assertEqual(draft.asdict(state), original)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            state.save(path)
            self.assertEqual(json.loads(path.read_text()), original)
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
        state = draft.RunnerState(current_index=draft.LAST_INDEX)
        fake = SimpleNamespace(state_data=state, prompts_cache=draft.build_prompts(state))
        with patch.object(draft, "build_timestamp_line", side_effect=RuntimeError("clock unavailable")), \
             patch.object(draft.messagebox, "showwarning") as warning:
            draft.App.copy_current(fake)
        warning.assert_called_once_with("Copy failed", "clock unavailable")



if __name__ == "__main__":
    unittest.main()
