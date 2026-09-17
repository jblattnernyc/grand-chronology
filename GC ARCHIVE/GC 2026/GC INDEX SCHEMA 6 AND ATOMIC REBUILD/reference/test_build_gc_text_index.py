from pathlib import Path
import tempfile
import unittest

import build_gc_text_index


TIMESTAMP_LINE = (
    "TIMESTAMP: Monday, June 29th, 2026 at 11:49:03 EDT (-04:00) - "
    "RFC 2822: Mon, 29 Jun 2026 11:49:03 -0400 - "
    "ISO 8601: 2026-06-29T15:49:03Z - UNIX TIMESTAMP: 1782748143 - "
    "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
    "Could you please provide a summary of this conversation?"
)
HEADER_UUID = "11111111-2222-4333-8444-555555555555"
PROMPT_UUID = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"


def build_mark_zhao_sample(conversation_id_line: str | None) -> str:
    field = f"\n\n{conversation_id_line}" if conversation_id_line is not None else ""
    return f"""# Synthetic Session

**Link:** [https://chatgpt.com/c/{HEADER_UUID}](https://chatgpt.com/c/{HEADER_UUID})

## Prompt:
8/3/2026, 9:00:00 AM

[SYNTHETIC TOPIC]

AI-GENERATED TITLE: "Synthetic Title"{field}

ASSISTANT: ChatGPT (GPT-5.6 Sol)

DEVELOPER: OpenAI

USER: Test Researcher

{TIMESTAMP_LINE}

## Response:
8/3/2026, 9:00:01 AM

Synthetic summary.

---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)
"""


class MarkdownTurnCountTests(unittest.TestCase):
    def test_heading_depths_and_inactive_alternative_branches_are_handled(self):
        text = """# Test

### USER
Active user one.

### ASSISTANT
Active assistant one.

<details>
<summary>Alternative branch: ASSISTANT: Inactive answer.</summary>

### ASSISTANT
Inactive assistant answer.

</details>

#### USER
Active user two.

#### ASSISTANT
Active assistant two.
"""
        self.assertEqual(build_gc_text_index.count_markdown_role_turns(text), (2, 2))

    def test_mark_zhao_turns_fragments_identity_and_inactive_branch(self):
        text = """# Synthetic Session

**User:** Test Researcher
**Created:** 7/31/2026 09:00:00
**Updated:** 7/31/2026 09:30:00
**Exported:** 7/31/2026 09:31:00
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)

## Prompt:
7/31/2026, 9:00:00 AM

What is a synthetic topic?

## Response:
7/31/2026, 9:00:01 AM

First fragment with [a citation](https://example.org/é).

## Response:
7/31/2026, 9:00:02 AM

Second fragment.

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

Second answer.

---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)
"""
        self.assertEqual(build_gc_text_index.count_markdown_role_turns(text), (2, 2))
        identity = build_gc_text_index.extract_chatgpt_identity(text)
        self.assertEqual(identity.conversation_uuid, "11111111-2222-4333-8444-555555555555")
        self.assertEqual(identity.url, "https://chatgpt.com/c/11111111-2222-4333-8444-555555555555")

    def test_mark_zhao_malformed_or_ambiguous_structure_fails(self):
        header = """# Synthetic Session
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)
"""
        with self.assertRaisesRegex(ValueError, "no preceding Prompt"):
            build_gc_text_index.count_markdown_role_turns(
                header + "\n## Response:\n7/31/2026, 9:00:00 AM\n\nOrphan.\n"
            )
        with self.assertRaisesRegex(ValueError, "mixed Mark Zhao"):
            build_gc_text_index.count_markdown_role_turns(
                header
                + "\n## USER\nLegacy.\n## Prompt:\n7/31/2026, 9:00:00 AM\n\nMark.\n"
            )
        with self.assertRaisesRegex(ValueError, "multiple distinct ChatGPT"):
            build_gc_text_index.extract_chatgpt_identity(
                header
                + "\n**Link:** [https://chatgpt.com/c/aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee]"
                "(https://chatgpt.com/c/aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee)\n"
            )

    def test_conversation_id_prefers_prompt_field_and_uses_bounded_header_fallback(self):
        cases = (
            (f"CONVERSATION ID: {PROMPT_UUID}", PROMPT_UUID),
            (None, HEADER_UUID),
            ("CONVERSATION ID: NOT-A-UUID", None),
            ("CONVERSATION ID: (ENTER FULL CHATGPT CONVERSATION UUID HERE)", None),
        )
        for conversation_id_line, expected in cases:
            with self.subTest(conversation_id_line=conversation_id_line):
                with tempfile.TemporaryDirectory() as tmpdir:
                    text_root = Path(tmpdir)
                    path = text_root / "GC GPT-5.6" / "GC TEST" / "synthetic.md"
                    path.parent.mkdir(parents=True)
                    path.write_text(
                        build_mark_zhao_sample(conversation_id_line),
                        encoding="utf-8",
                    )
                    record = build_gc_text_index.build_record(
                        path,
                        text_root,
                        "2026-08-03T13:00:00Z",
                    )

                self.assertEqual(record.conversation_id, expected)

    def test_conversation_id_label_outside_prompt_35_is_not_extracted(self):
        text = f"""# Synthetic Session

## USER
CONVERSATION ID: {PROMPT_UUID}

## ASSISTANT
This is ordinary conversation content rather than Prompt #35 metadata.
"""
        evidence = build_gc_text_index.extract_prompt_35_conversation_id(text)
        self.assertFalse(evidence.field_present)
        self.assertIsNone(evidence.conversation_id)


class MetadataQualityTests(unittest.TestCase):
    def test_absent_conversation_id_does_not_change_legacy_metadata_quality(self):
        fields = {
            "metadata_profile": "chatgpt",
            "topic": "SYNTHETIC TOPIC",
            "ai_generated_title": "Synthetic Title",
            "assistant": "ChatGPT",
            "developer": "OpenAI",
            "user_name": "Test Researcher",
            "timestamp_iso8601": "2026-08-03T13:00:00Z",
        }
        without_id = build_gc_text_index.metadata_quality_and_notes(fields, "markdown")
        with_id = build_gc_text_index.metadata_quality_and_notes(
            {**fields, "conversation_id": PROMPT_UUID},
            "markdown",
        )
        self.assertEqual(without_id, ("complete", None))
        self.assertEqual(with_id, without_id)

    def test_local_ollama_record_does_not_require_ai_generated_title(self):
        session_text = f"""# The Big Bang

## USER
[THE BIG BANG]

ASSISTANT: gpt-oss:20b via Ollama

DEVELOPER: OpenAI

USER: John Blattner

LOCAL RUNTIME
RUNTIME: Ollama
LOCAL API ENDPOINT: http://localhost:11434/api
MODEL: gpt-oss:20b

{TIMESTAMP_LINE}

## ASSISTANT
Summary.
"""
        with tempfile.TemporaryDirectory() as tmpdir:
            text_root = Path(tmpdir)
            path = text_root / "GC GPT-OSS-20B" / "GC EXTRA CHATS" / "2026-6-29 11-49-3-The_Big_Bang.md"
            path.parent.mkdir(parents=True)
            path.write_text(session_text, encoding="utf-8")

            record = build_gc_text_index.build_record(path, text_root, "2026-07-07T00:00:00Z")

        self.assertEqual(record.metadata_quality, "complete")
        self.assertIsNone(record.notes)
        self.assertIsNone(record.ai_generated_title)
        self.assertEqual(record.assistant, "gpt-oss:20b via Ollama")


if __name__ == "__main__":
    unittest.main()
