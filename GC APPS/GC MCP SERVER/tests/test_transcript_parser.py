from __future__ import annotations

import unittest

from gc_mcp_server.transcript_parser import (
    TranscriptParseError,
    extract_chatgpt_identity,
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
        self.assertIsNotNone(pair.user_prompt)
        self.assertIsNotNone(pair.assistant_response)
        assert pair.user_prompt is not None
        assert pair.assistant_response is not None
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
        self.assertIsNotNone(third.assistant_response)
        assert third.assistant_response is not None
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

    def test_mark_zhao_structure_preserves_fragments_links_and_unicode(self) -> None:
        text = """# Synthetic Session
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)

## Prompt:
7/31/2026, 9:00:00 AM
What is a synthetic topic?

## Response:
7/31/2026, 9:00:01 AM
First response with [citation](https://example.org/é).

## Response:
7/31/2026, 9:00:02 AM
Continuation with Ω.

<details>
<summary>Alternative branch: Response: inactive</summary>
## Response:
7/31/2026, 9:00:03 AM
Inactive response.
</details>

## Prompt:
7/31/2026, 9:01:00 AM
Could you please explain a synthetic topic in depth?

## Response:
7/31/2026, 9:01:01 AM
Second response.

---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)
"""
        messages = parse_transcript_messages(text)
        self.assertEqual([message.role for message in messages], ["user", "assistant", "user", "assistant"])
        self.assertIn("https://example.org/é", messages[1].content)
        self.assertIn("Ω", messages[1].content)
        self.assertNotIn("Inactive response", messages[1].content)
        self.assertNotIn("Powered by", messages[-1].content)
        self.assertTrue(get_pairing_diagnostics(messages)["adjacency_valid"])
        identity = extract_chatgpt_identity(text)
        self.assertEqual(identity.conversation_uuid, "11111111-2222-4333-8444-555555555555")

    def test_mark_zhao_response_timestamp_suffixes(self) -> None:
        url = "https://chatgpt.com/c/11111111-2222-4333-8444-555555555555"
        text = (
            f"**Link:** [{url}]({url})\n"
            "## Prompt:\n12/1/2026, 10:43 PM\nQuestion.\n"
            "## Response:\n12/1/2026, 10:43:10 pm{suffix}\nAnswer."
        )
        for suffix in ("", " · gpt-6-thinking", " · gpt-6-2-thinking"):
            with self.subTest(suffix=suffix):
                messages = parse_transcript_messages(text.format(suffix=suffix))
                self.assertEqual([m.content for m in messages], ["Question.", "Answer."])
        for suffix in (" · GPT-6-2-thinking", " · gpt-6.2-thinking", " - gpt-6-thinking",
                       " ·gpt-6-2-thinking", " · gpt-6-thinking extra", " · "):
            with self.subTest(suffix=suffix):
                with self.assertRaisesRegex(TranscriptParseError, "recognized timestamp"):
                    parse_transcript_messages(text.format(suffix=suffix))

    def test_mark_zhao_thoughts_are_excluded(self) -> None:
        text = """# Synthetic Session
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)
## Prompt:
7/31/2026, 9:00:00 AM
What is a synthetic topic?
## Thoughts:
7/31/2026, 9:00:01 AM
Hidden process.
## Response:
7/31/2026, 9:00:02 AM
Visible response.
"""
        messages = parse_transcript_messages(text)
        self.assertEqual(len(messages), 2)
        self.assertNotIn("Hidden process", messages[-1].content)

    def test_mark_zhao_malformed_and_mixed_structures_fail(self) -> None:
        orphan = """# Synthetic Session
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)
## Response:
7/31/2026, 9:00:00 AM
Orphan response.
"""
        with self.assertRaisesRegex(TranscriptParseError, "no preceding Prompt"):
            parse_transcript_messages(orphan)

        mixed = """## USER
Legacy prompt.
## Prompt:
7/31/2026, 9:00:00 AM
Mark prompt.
"""
        with self.assertRaisesRegex(TranscriptParseError, "mixed Mark Zhao"):
            parse_transcript_messages(mixed)


if __name__ == "__main__":
    unittest.main()
