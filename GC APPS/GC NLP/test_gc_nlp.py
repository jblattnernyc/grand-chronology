#!/usr/bin/env python3
"""Focused regression tests for Grand Chronology NLP."""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import gc_nlp


class FixedIndex:
    def __init__(self, backend: str, results):
        self.backend = backend
        self.results = list(results)

    def query(self, _query: str, k: int):
        return self.results[:k]


def sample_passage(
    text: str = (
        "Artificial intelligence is the field concerned with building computer systems "
        "that perform tasks commonly associated with human intelligence."
    ),
    prompt: str = "What is AI?",
    exchange: int = 1,
) -> gc_nlp.Passage:
    return gc_nlp.Passage(
        text=text,
        role=gc_nlp.ROLE_ASSISTANT,
        section="Definition",
        line_start=10,
        file_path="sample.md",
        exchange_index=exchange,
        prompt_text=prompt,
    )


class ParserTests(unittest.TestCase):
    def parse_fixture(self, name: str, text: str):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / name
            path.write_text(text, encoding="utf-8")
            return gc_nlp.parse_gc_transcript(path)

    def test_markdown_roles_require_exact_headings(self):
        paragraphs = self.parse_fixture(
            "current.md",
            """# Sample

## USER
What is the fourth generation of computers?

## ASSISTANT
Fourth-generation computers use microprocessors.

## User-Friendly Operation

They made interactive computing more accessible to individuals.

## USER
When did the fourth generation begin?

## ASSISTANT
It began during the 1970s.
""",
        )

        assistant_paragraphs = [
            paragraph for paragraph in paragraphs if paragraph.role == gc_nlp.ROLE_ASSISTANT
        ]
        self.assertTrue(
            any("interactive computing" in paragraph.text for paragraph in assistant_paragraphs)
        )
        self.assertTrue(
            any("User-Friendly Operation" in paragraph.section for paragraph in assistant_paragraphs)
        )
        self.assertEqual({paragraph.exchange_index for paragraph in assistant_paragraphs}, {1, 2})

    def test_thoughts_are_excluded_without_breaking_exchange_link(self):
        paragraphs = self.parse_fixture(
            "thoughts.md",
            """## USER
What is AI?

## ASSISTANT
I will answer directly.

## Thoughts
Private analysis that must not be indexed.

## ASSISTANT
Artificial intelligence is a field of computer science.
""",
        )

        assistant_text = " ".join(
            paragraph.text
            for paragraph in paragraphs
            if paragraph.role == gc_nlp.ROLE_ASSISTANT
        )
        self.assertNotIn("Private analysis", assistant_text)
        assistant_paragraphs = [
            paragraph for paragraph in paragraphs if paragraph.role == gc_nlp.ROLE_ASSISTANT
        ]
        self.assertTrue(assistant_paragraphs)
        self.assertTrue(all(paragraph.prompt_text == "What is AI?" for paragraph in assistant_paragraphs))
        self.assertTrue(all(paragraph.exchange_index == 1 for paragraph in assistant_paragraphs))

    def test_legacy_inline_role_markers_and_multiline_prompt(self):
        paragraphs = self.parse_fixture(
            "legacy.txt",
            """>> USER: What is the Gas Giant Era?

Description: Rapid formation of Jupiter and Saturn.

>> ASSISTANT: The Gas Giant Era was an early period of rapid gas accretion.

It occurred in the protoplanetary disk around the young Sun.

>> USER: Where did the Gas Giant Era occur?

>> ASSISTANT: It occurred throughout the giant-planet region of the disk.
""",
        )
        passages = gc_nlp.build_passages(
            paragraphs,
            [gc_nlp.ROLE_ASSISTANT],
            max_chars=1200,
        )

        self.assertEqual({passage.exchange_index for passage in passages}, {1, 2})
        first_exchange = [passage for passage in passages if passage.exchange_index == 1]
        self.assertTrue(first_exchange)
        self.assertTrue(
            all("Description: Rapid formation" in passage.prompt_text for passage in first_exchange)
        )
        self.assertTrue(
            all("What is the Gas Giant Era?" in passage.prompt_text for passage in first_exchange)
        )

    def test_passages_do_not_cross_exchange_boundaries(self):
        paragraphs = [
            gc_nlp.Paragraph("First answer.", "assistant", "", 3, "x.md", 1, "First prompt?"),
            gc_nlp.Paragraph("Second answer.", "assistant", "", 7, "x.md", 2, "Second prompt?"),
        ]
        passages = gc_nlp.build_passages(paragraphs, [gc_nlp.ROLE_ASSISTANT], 1200)
        self.assertEqual(len(passages), 2)
        self.assertEqual([passage.prompt_text for passage in passages], ["First prompt?", "Second prompt?"])

    def test_mark_zhao_messages_preserve_links_unicode_and_fragment_adjacency(self):
        paragraphs = self.parse_fixture(
            "mark.md",
            """# Synthetic Session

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

Second fragment with Unicode: Ω.

## Prompt:
7/31/2026, 9:01:00 AM

Could you please explain a synthetic topic in depth?

## Response:
7/31/2026, 9:01:01 AM

Second answer.

---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)
""",
        )
        assistant = [paragraph for paragraph in paragraphs if paragraph.role == gc_nlp.ROLE_ASSISTANT]
        self.assertEqual({paragraph.exchange_index for paragraph in assistant}, {1, 2})
        self.assertTrue(all("7/31/2026" not in paragraph.text for paragraph in paragraphs))
        self.assertTrue(any("https://example.org/é" in paragraph.text for paragraph in assistant))
        self.assertTrue(any("Ω" in paragraph.text for paragraph in assistant))
        self.assertNotIn("Powered by", " ".join(paragraph.text for paragraph in paragraphs))
        first_exchange = [paragraph for paragraph in assistant if paragraph.exchange_index == 1]
        self.assertTrue(all(paragraph.prompt_text == "What is a synthetic topic?" for paragraph in first_exchange))

    def test_mark_zhao_inactive_branch_and_thoughts_are_excluded(self):
        paragraphs = self.parse_fixture(
            "mark-hidden.md",
            """# Synthetic Session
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

<details>
<summary>Alternative branch: Response: inactive</summary>
## Response:
7/31/2026, 9:00:03 AM
Inactive branch response.
</details>
""",
        )
        combined = " ".join(paragraph.text for paragraph in paragraphs)
        self.assertIn("Visible response", combined)
        self.assertNotIn("Hidden process", combined)
        self.assertNotIn("Inactive branch", combined)

    def test_mark_zhao_malformed_and_ambiguous_structures_fail_explicitly(self):
        with self.assertRaisesRegex(gc_nlp.TranscriptFormatError, "no preceding Prompt"):
            self.parse_fixture(
                "orphan.md",
                """# Synthetic Session
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)
## Response:
7/31/2026, 9:00:00 AM
Orphan response.
""",
            )
        with self.assertRaisesRegex(gc_nlp.TranscriptFormatError, "mixed Mark Zhao"):
            self.parse_fixture(
                "mixed.md",
                """## USER
Legacy prompt.
## Prompt:
7/31/2026, 9:00:00 AM
Mark prompt.
                """,
            )
        with self.assertRaisesRegex(gc_nlp.TranscriptFormatError, "content is empty"):
            self.parse_fixture(
                "empty-response.md",
                """# Synthetic Session
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)
## Prompt:
7/31/2026, 9:00:00 AM
Synthetic prompt.
## Response:
7/31/2026, 9:00:01 AM
""",
            )
        with self.assertRaisesRegex(gc_nlp.TranscriptFormatError, "Thoughts heading"):
            self.parse_fixture(
                "malformed-thoughts.md",
                """# Synthetic Session
**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555](https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)
## Prompt:
7/31/2026, 9:00:00 AM
Synthetic prompt.
## Thoughts:
Missing timestamp.
## Response:
7/31/2026, 9:00:01 AM
Synthetic response.
""",
            )


class RelevanceAndCitationTests(unittest.TestCase):
    def test_embedding_relevance_requires_topical_support_or_strong_similarity(self):
        passages = [sample_passage()]
        relevant = gc_nlp.assess_relevance("What is AI?", passages, [(0, 0.30)], "embedding")
        unrelated = gc_nlp.assess_relevance(
            "What is Mesopotamian pottery?", passages, [(0, 0.30)], "embedding"
        )
        semantic = gc_nlp.assess_relevance(
            "Define machine cognition.", passages, [(0, 0.52)], "embedding"
        )
        self.assertTrue(relevant.is_relevant)
        self.assertFalse(unrelated.is_relevant)
        self.assertTrue(semantic.is_relevant)

    def test_tfidf_and_overlap_require_topical_overlap(self):
        passages = [sample_passage()]
        for backend, score in (("tfidf", 0.02), ("overlap", 0.20)):
            with self.subTest(backend=backend):
                relevant = gc_nlp.assess_relevance("What is AI?", passages, [(0, score)], backend)
                unrelated = gc_nlp.assess_relevance(
                    "What is Mesopotamian pottery?", passages, [(0, score)], backend
                )
                self.assertTrue(relevant.is_relevant)
                self.assertFalse(unrelated.is_relevant)

    def test_run_query_returns_explicit_no_answer_for_unrelated_question(self):
        passages = [
            sample_passage(
                text="Artificial intelligence is used in business, engineering, and computer science."
            )
        ]
        index = FixedIndex("overlap", [(0, 0.20)])
        result = gc_nlp.run_query(
            "What pottery styles were used in ancient Mesopotamia?",
            passages,
            index,
            top_k=5,
            max_answer_sentences=3,
        )
        self.assertEqual(result["status"], "insufficient_evidence")
        self.assertEqual(result["answer"], gc_nlp.NO_EVIDENCE_MESSAGE)
        self.assertEqual(result["sources"], [])

    def test_overlap_query_answers_and_cites_associated_prompt(self):
        passages = [sample_passage()]
        index = gc_nlp.OverlapIndex(passages)
        result = gc_nlp.run_query(
            "What is AI?",
            passages,
            index,
            top_k=5,
            max_answer_sentences=3,
        )
        self.assertEqual(result["status"], "answered")
        self.assertEqual(len(result["sources"]), 1)
        self.assertEqual(result["sources"][0]["prompt"], "What is AI?")
        self.assertEqual(result["sources"][0]["exchange"], 1)

    def test_every_used_passage_is_cited_without_five_source_cap(self):
        passages = [
            sample_passage(
                text=f"Evidence passage {index} contains a distinct relevant statement for the answer.",
                exchange=index + 1,
            )
            for index in range(7)
        ]
        results = [(index, 1.0 - index / 20.0) for index in range(7)]
        sources = gc_nlp.format_sources(passages, results, list(range(7)))
        self.assertEqual(len(sources), 7)
        self.assertEqual([source["exchange"] for source in sources], list(range(1, 8)))


class ModelModeTests(unittest.TestCase):
    def test_model_mode_defaults_to_local_only(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(gc_nlp.get_model_mode(), "local")

    def test_explicit_model_modes_and_aliases(self):
        for value, expected in (
            ("local", "local"),
            ("offline", "local"),
            ("download", "download"),
            ("fallback", "fallback"),
            ("tfidf", "fallback"),
        ):
            with self.subTest(value=value), patch.dict(
                os.environ, {"GC_NLP_MODEL_MODE": value}, clear=True
            ):
                self.assertEqual(gc_nlp.get_model_mode(), expected)

    def test_local_mode_sets_offline_library_guards(self):
        with patch.dict(os.environ, {}, clear=True):
            gc_nlp.configure_model_environment("local")
            self.assertEqual(os.environ["HF_HUB_OFFLINE"], "1")
            self.assertEqual(os.environ["TRANSFORMERS_OFFLINE"], "1")


if __name__ == "__main__":
    unittest.main()
