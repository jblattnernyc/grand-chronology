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


class MetadataQualityTests(unittest.TestCase):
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
