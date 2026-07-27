#!/usr/bin/env python3
"""Automated tests for matching, parsing, comparison, and write confinement."""

from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

AUDIT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AUDIT_ROOT / "scripts"))

from fidelity_core import (  # noqa: E402
    INTERNAL_REF_RE,
    active_branch,
    build_official_indexes,
    compare_transcript,
    match_markdown,
    normalize_surface,
    parse_markdown,
    parse_derived_filename_time,
    protocol_assessment,
    require_output_path,
    semantic_text,
    user_sequence_signature,
    visible_messages,
)


class FidelityCoreTests(unittest.TestCase):
    def make_markdown(self, body: str) -> Path:
        temporary = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".md",
            dir=AUDIT_ROOT / "tests",
            delete=False,
        )
        self.addCleanup(Path(temporary.name).unlink, missing_ok=True)
        temporary.write(body)
        temporary.close()
        return Path(temporary.name)

    def test_output_boundary_rejects_external_path(self) -> None:
        with self.assertRaises(ValueError):
            require_output_path(Path("/tmp/not-authorized.txt"))
        self.assertEqual(
            require_output_path(AUDIT_ROOT / "results/authorized.json"),
            (AUDIT_ROOT / "results/authorized.json").resolve(),
        )

    def test_active_branch_excludes_inactive_sibling(self) -> None:
        conversation = {
            "id": "synthetic",
            "current_node": "a2",
            "mapping": {
                "root": {"parent": None, "children": ["u"]},
                "u": {
                    "parent": "root",
                    "children": ["a1", "a2"],
                    "message": {"author": {"role": "user"}, "content": {"content_type": "text", "parts": ["Question"]}},
                },
                "a1": {
                    "parent": "u",
                    "children": [],
                    "message": {"author": {"role": "assistant"}, "content": {"content_type": "text", "parts": ["Inactive"]}},
                },
                "a2": {
                    "parent": "u",
                    "children": [],
                    "message": {"author": {"role": "assistant"}, "content": {"content_type": "text", "parts": ["Active"]}},
                },
            },
        }
        self.assertEqual([node_id for node_id, _ in active_branch(conversation)], ["root", "u", "a2"])
        self.assertEqual([(row["role"], row["text"]) for row in visible_messages(conversation)], [("user", "Question"), ("assistant", "Active")])

    def test_visible_messages_keep_preamble_and_exclude_tool_recipient(self) -> None:
        conversation = {
            "id": "synthetic",
            "current_node": "answer",
            "mapping": {
                "root": {"parent": None},
                "user": {"parent": "root", "message": {"author": {"role": "user"}, "content": {"content_type": "text", "parts": ["Q"]}}},
                "preamble": {"parent": "user", "message": {"author": {"role": "assistant"}, "recipient": "all", "content": {"content_type": "text", "parts": ["Preamble"]}}},
                "tool": {"parent": "preamble", "message": {"author": {"role": "assistant"}, "recipient": "web.run", "content": {"content_type": "code", "parts": ["hidden"]}}},
                "answer": {"parent": "tool", "message": {"author": {"role": "assistant"}, "recipient": "all", "content": {"content_type": "text", "parts": ["Answer"]}}},
            },
        }
        self.assertEqual(
            [(row["role"], row["text"]) for row in visible_messages(conversation)],
            [("user", "Q"), ("assistant", "Preamble"), ("assistant", "Answer")],
        )

    def test_markdown_parser_preserves_consecutive_assistant_messages(self) -> None:
        path = self.make_markdown(
            "# Example\n\nhttps://chat.openai.com/c/11111111-1111-1111-1111-111111111111\n\n"
            "## USER\nQuestion\n\n## ASSISTANT\nPreamble\n\n## USER\n"
            "ISO 8601: 2025-06-08T12:05:16.147000Z\n\n## ASSISTANT\n# Answer\n"
        )
        parsed = parse_markdown(path)
        self.assertEqual(parsed["title"], "Example")
        self.assertEqual(parsed["conversation_id"], "11111111-1111-1111-1111-111111111111")
        self.assertEqual([row["role"] for row in parsed["messages"]], ["user", "assistant", "user", "assistant"])
        self.assertIsNotNone(parsed["terminal_time"])

    def test_semantic_normalization_is_presentational_only(self) -> None:
        self.assertEqual(semantic_text("## Heading\n\n- **Item**"), "Heading Item")
        self.assertEqual(semantic_text("Claim. citeturn0search0"), "Claim.")
        self.assertEqual(semantic_text("Claim. turn152079search1cite"), "Claim.")
        self.assertEqual(
            semantic_text("Claim. turn728990search1citeturn431964search2"),
            "Claim.",
        )
        self.assertEqual(semantic_text("Image. iturn0image0"), "Image.")
        self.assertEqual(semantic_text("Paper. turn943970academia35"), "Paper.")
        self.assertEqual(semantic_text("Claim. 【6:0†source】"), "Claim.")
        self.assertNotEqual(semantic_text("The date was 1775."), semantic_text("The date was 1776."))
        self.assertTrue(INTERNAL_REF_RE.search("turn273373view2"))

    def test_legacy_filename_clock_uses_human_date_as_explicit_match_signal(self) -> None:
        raw = "TIMESTAMP: Sunday, June 8th, 2025 at 12:05:16 - ISO 8601: 2025-06-08T12:05:16Z"
        epoch = parse_derived_filename_time(Path("11-5-33-Example.md"), raw)
        self.assertIsNotNone(epoch)
        self.assertEqual(datetime.fromtimestamp(epoch, timezone.utc).isoformat(), "2025-06-08T15:05:33+00:00")

    def test_content_omission_is_not_normalized_away(self) -> None:
        path = self.make_markdown(
            "# Example\n\n## USER\nQuestion\n\n## ASSISTANT\nFirst paragraph.\n"
        )
        parsed = parse_markdown(path)
        official = {
            "conversation_id": "synthetic",
            "messages": [
                {"role": "user", "text": "Question", "citation_marker_count": 0, "source_urls": []},
                {"role": "assistant", "text": "First paragraph.\n\nSubstantive omitted paragraph.", "citation_marker_count": 0, "source_urls": []},
            ],
        }
        result, evidence = compare_transcript(parsed, official)
        self.assertEqual(result["content_fidelity"], "DEFECTIVE")
        self.assertIn("CONTENT_OMISSION", result["findings"])
        self.assertGreater(evidence["total_deleted_tokens"], 0)

    def test_unique_content_fingerprint_match(self) -> None:
        messages = [{"role": "user", "text": "What is the example?"}, {"role": "assistant", "text": "Answer"}]
        record = {
            "conversation_id": "aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa",
            "title": "Example",
            "title_key": "example",
            "create_time": 100.0,
            "messages": messages,
            "first_user": "What is the example?",
            "user_signature": user_sequence_signature(messages),
        }
        indexes = build_official_indexes([record])
        parsed = {
            "conversation_id": "",
            "messages": messages,
            "title": "Example",
            "ai_generated_title": "",
            "filename_time": None,
            "model_generation": "GC GPT-4.1",
        }
        match = match_markdown(parsed, [record], indexes, 200.0)
        self.assertEqual(match["status"], "MATCHED")
        self.assertEqual(match["conversation_id"], record["conversation_id"])
        self.assertEqual(match["confidence"], "HIGH")

    def test_ambiguous_match_is_not_forced(self) -> None:
        messages = [{"role": "user", "text": "Repeated prompt"}]
        records = []
        for suffix in ("1", "2"):
            records.append(
                {
                    "conversation_id": suffix * 8 + "-1111-1111-1111-111111111111",
                    "title": "Same",
                    "title_key": "same",
                    "create_time": 100.0,
                    "messages": messages,
                    "first_user": "Repeated prompt",
                    "user_signature": user_sequence_signature(messages),
                }
            )
        parsed = {
            "conversation_id": "",
            "messages": messages,
            "title": "Same",
            "ai_generated_title": "",
            "filename_time": None,
            "model_generation": "GC GPT-4.1",
        }
        match = match_markdown(parsed, records, build_official_indexes(records), 200.0)
        self.assertEqual(match["status"], "AMBIGUOUS")
        self.assertEqual(match["conversation_id"], "")

    def test_incomplete_protocol_fails_separately_from_fidelity(self) -> None:
        path = self.make_markdown("# Draft\n\n## USER\nWhat is a draft?\n\n## ASSISTANT\nA draft.\n")
        parsed = parse_markdown(path)
        protocol = protocol_assessment(parsed)
        self.assertEqual(protocol["protocol_conformance"], "FAIL")
        self.assertEqual(protocol["metadata_quality"], "ABSENT")


if __name__ == "__main__":
    unittest.main()
