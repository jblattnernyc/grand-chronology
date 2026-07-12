from __future__ import annotations

import unittest

from gc_mcp_server.transcript_parser import (
    get_pairing_diagnostics,
    get_prompt_pair,
    parse_transcript_messages,
)


class TranscriptParserTests(unittest.TestCase):
    def test_parses_markdown_roles_and_ignores_thoughts(self) -> None:
        text = """
## USER
What is x?

## ASSISTANT
First response.

## Thoughts
Internal material.

## ASSISTANT
Continuation.

## USER
Could you please explain x in depth?

## ASSISTANT
Second response.
"""
        messages = parse_transcript_messages(text)
        self.assertEqual([m.role for m in messages], ["user", "assistant", "user", "assistant"])
        self.assertIn("Continuation.", messages[1].content)

    def test_returns_prompt_pair(self) -> None:
        text = """
## USER
Prompt one.
## ASSISTANT
Answer one.
## USER
Prompt two.
## ASSISTANT
Answer two.
"""
        pair = get_prompt_pair(parse_transcript_messages(text), 2)
        self.assertEqual(pair.user_prompt.content, "Prompt two.")
        self.assertEqual(pair.assistant_response.content, "Answer two.")
        self.assertEqual(pair.pairing_status, "paired")

    def test_missing_response_does_not_shift_later_assistant(self) -> None:
        text = """
## USER
Prompt one.
## ASSISTANT
Answer one.
## USER
Prompt two.
## USER
Prompt three.
## ASSISTANT
Answer three.
"""
        messages = parse_transcript_messages(text)
        second = get_prompt_pair(messages, 2)
        third = get_prompt_pair(messages, 3)

        self.assertEqual([message.role for message in messages], ["user", "assistant", "user", "user", "assistant"])
        self.assertEqual(second.pairing_status, "missing_adjacent_assistant")
        self.assertIsNone(second.assistant_response)
        self.assertEqual(third.assistant_response.content, "Answer three.")

        diagnostics = get_pairing_diagnostics(messages)
        self.assertFalse(diagnostics["adjacency_valid"])
        self.assertEqual(diagnostics["missing_assistant_prompt_numbers"], [2])

    def test_consecutive_assistant_export_fragments_form_one_response(self) -> None:
        text = """
## USER
Prompt one.
## ASSISTANT
Short preface.
## ASSISTANT
Full response.
## USER
Prompt two.
## ASSISTANT
Answer two.
"""
        messages = parse_transcript_messages(text)
        self.assertEqual([message.role for message in messages], ["user", "assistant", "user", "assistant"])
        self.assertIn("Short preface.", messages[1].content)
        self.assertIn("Full response.", messages[1].content)
        self.assertTrue(get_pairing_diagnostics(messages)["adjacency_valid"])

    def test_orphan_assistant_is_reported(self) -> None:
        text = """
## ASSISTANT
Orphan response.
## USER
Prompt one.
## ASSISTANT
Answer one.
"""
        diagnostics = get_pairing_diagnostics(parse_transcript_messages(text))
        self.assertFalse(diagnostics["adjacency_valid"])
        self.assertEqual(len(diagnostics["orphan_assistant_line_starts"]), 1)

    def test_prompt_pair_rejects_numbers_outside_protocol_range(self) -> None:
        with self.assertRaisesRegex(ValueError, "1 through 35"):
            get_prompt_pair([], 36)


if __name__ == "__main__":
    unittest.main()
