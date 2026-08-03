from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/run_audit.py"
SPEC = importlib.util.spec_from_file_location("accounting_audit", SCRIPT)
assert SPEC and SPEC.loader
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


class AuditCoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.core = audit.load_prior_core()

    def test_zip_path_safety_accepts_expected_shard(self):
        self.assertTrue(audit.validate_member_name("conversations-024.json"))

    def test_zip_path_safety_rejects_escape_forms(self):
        for value in ("../x", "/absolute", "folder\\name", "a/../../b"):
            with self.subTest(value=value):
                self.assertFalse(audit.validate_member_name(value))

    def test_conversation_identifier_population(self):
        ids = [
            "00000000-0000-0000-0000-000000000001",
            "00000000-0000-0000-0000-000000000002",
        ]
        self.assertEqual(audit.validate_identifier_population(ids, 2)["duplicates"], 0)
        with self.assertRaises(ValueError):
            audit.validate_identifier_population([ids[0], ids[0]], 2)
        with self.assertRaises(ValueError):
            audit.validate_identifier_population([""], 1)

    def test_branch_reconstruction_and_leaf_enumeration(self):
        conversation = {
            "mapping": {
                "root": {"parent": None},
                "a": {"parent": "root"},
                "b": {"parent": "root"},
            },
            "current_node": "a",
        }
        self.assertEqual([node for node, _ in audit.branch_nodes(conversation, "a")], ["root", "a"])
        self.assertEqual(audit.leaf_nodes(conversation), ["a", "b"])

    def test_branch_cycle_refusal(self):
        conversation = {
            "mapping": {"a": {"parent": "b"}, "b": {"parent": "a"}},
            "current_node": "a",
        }
        with self.assertRaises(ValueError):
            audit.branch_nodes(conversation, "a")

    def test_superpower_markdown_parser(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.md"
            path.write_text(
                "# Sample\n\n## USER\n\nWhat is x?\n\n## ASSISTANT\n\nAnswer.\n",
                encoding="utf-8",
            )
            parsed = self.core.parse_markdown(path)
        self.assertEqual([row["role"] for row in parsed["messages"]], ["user", "assistant"])
        self.assertEqual(parsed["title"], "Sample")

    def test_conservative_matching_refuses_tie(self):
        messages = [{"role": "user", "text": "What is x?"}]
        signature = self.core.user_sequence_signature(messages)
        records = []
        for suffix in ("1", "2"):
            records.append(
                {
                    "conversation_id": f"00000000-0000-0000-0000-00000000000{suffix}",
                    "title": "Same",
                    "title_key": self.core.title_key("Same"),
                    "create_time": 1.0,
                    "last_user_time": 2.0,
                    "messages": messages,
                    "first_user": self.core.normalized_prompt("What is x?"),
                    "user_signature": signature,
                }
            )
        parsed = {
            "conversation_id": "",
            "model_generation": "GC GPT-4",
            "messages": messages,
            "title": "Same",
            "ai_generated_title": "Same",
            "filename_time": None,
            "derived_filename_time": None,
            "terminal_time": None,
        }
        result = self.core.match_markdown(
            parsed, records, self.core.build_official_indexes(records), 10.0
        )
        self.assertEqual(result["status"], "AMBIGUOUS")

    def test_normalization_preserves_semantic_equivalence(self):
        left = "## Heading\n\n- **Item**"
        right = "Heading\n\nItem"
        self.assertEqual(self.core.semantic_text(left), self.core.semantic_text(right))

    def test_citation_degradation_is_separate(self):
        official = [
            {
                "role": "assistant",
                "text": "Visible answer",
                "citation_marker_count": 1,
                "source_urls": ["https://example.org/source"],
            }
        ]
        parsed = {
            "usable_source_urls": [],
            "unresolved_internal_references": ["turn1search0"],
            "official_citation_wrappers": [],
        }
        result = self.core.citation_assessment(official, parsed)
        self.assertEqual(result["citation_fidelity"], "DEGRADED")
        self.assertIn("source_urls_omitted", result["citation_findings"])

    def test_transition_adjustment(self):
        result = audit.transition_adjusted_paths(
            {"a.md", "b.md"}, {"a.md"}, {"ChatGPT-a.md"}
        )
        self.assertEqual(result, {"ChatGPT-a.md", "b.md"})
        with self.assertRaises(ValueError):
            audit.transition_adjusted_paths({"a.md"}, {"missing.md"}, {"new.md"})

    def test_output_boundary(self):
        inside = audit.AUDIT_ROOT / "results/test.csv"
        self.assertEqual(audit.require_output_path(inside), inside.resolve(strict=False))
        with self.assertRaises(ValueError):
            audit.require_output_path(audit.GC_ROOT / "outside.csv")

    def test_workbook_relationship_parser(self):
        parsed = audit.parse_workbook_relationship(
            "EXACT_SAME_DIRECTORY_FILENAME_MATCH|GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx|Sheet 1|ROW=3"
        )
        self.assertEqual(parsed["row"], "3")
        self.assertEqual(parsed["sheet"], "Sheet 1")


if __name__ == "__main__":
    unittest.main()
