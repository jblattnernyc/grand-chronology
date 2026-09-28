"""Synthetic tests only; no production application or archive access."""
import tempfile
import unittest
from pathlib import Path
from check_docs import check, REFERENCES


class DocumentationChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="gc-skill-docs-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / "skills/grand-chronology"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "agents").mkdir()
        links = "\n".join(f"[{name}](references/{name}#topic)" for name in REFERENCES)
        (self.skill / "SKILL.md").write_text('---\nname: grand-chronology\ndescription: "Project guidance"\n---\n'+links)
        (self.skill / "agents/openai.yaml").write_text('interface:\n  display_name: "Grand Chronology"\n  short_description: "Project guidance"\n  default_prompt: "Use $grand-chronology for this task."\n')
        for name in REFERENCES:
            (self.skill / "references" / name).write_text("# Topic\n")
        (self.root / "GC_GUIDELINES.md").write_text("# Canonical Rules\n")

    def errors(self):
        return check(self.root, self.skill)

    def test_valid_fixture(self):
        self.assertEqual(self.errors(), [])

    def test_missing_reference(self):
        (self.skill / "references/session-review.md").unlink()
        self.assertTrue(any("Missing" in e for e in self.errors()))

    def test_bad_heading(self):
        (self.skill / "references/session-review.md").write_text("# Different\n")
        self.assertTrue(any("heading fragment" in e for e in self.errors()))

    def test_reference_must_be_discoverable(self):
        p = self.skill / "SKILL.md"
        p.write_text(p.read_text().replace("[maintenance.md](references/maintenance.md#topic)", ""))
        self.assertTrue(any("not linked" in e for e in self.errors()))

    def test_out_of_scope_link(self):
        p = self.skill / "references/session-review.md"
        p.write_text("# Topic\n[Other](../../../private.txt)\n")
        self.assertTrue(any("outside the fixed" in e for e in self.errors()))

    def test_symlink_rejected(self):
        p = self.skill / "references/session-review.md"
        p.unlink()
        p.symlink_to(self.skill / "references/maintenance.md")
        self.assertTrue(any("symbolic-link" in e for e in self.errors()))

    def test_bad_interface(self):
        p = self.skill / "agents/openai.yaml"
        p.write_text(p.read_text().replace('"Use $grand-chronology for this task."', '"Use another tool."'))
        self.assertTrue(any("default_prompt" in e for e in self.errors()))

    def test_stale_path(self):
        p = self.skill / "references/session-review.md"
        p.write_text("# Topic\nDocuments/AI/GRAND CHRONOLOGY\n")
        self.assertTrue(any("stale" in e for e in self.errors()))

    def test_fenced_and_inline_examples_ignored(self):
        p = self.skill / "references/session-review.md"
        p.write_text("# Topic\n```md\n[example](missing.md)\n```\n`[example](missing.md)`\n")
        self.assertEqual(self.errors(), [])

    def test_canonical_fragment(self):
        p = self.skill / "references/session-review.md"
        p.write_text("# Topic\n[Rules](../../../GC_GUIDELINES.md#canonical-rules)\n")
        self.assertEqual(self.errors(), [])

    def test_external_links_not_fetched(self):
        p = self.skill / "references/session-review.md"
        p.write_text("# Topic\n[Reference](https://example.invalid/no-network)\n")
        self.assertEqual(self.errors(), [])


if __name__ == "__main__":
    unittest.main()
