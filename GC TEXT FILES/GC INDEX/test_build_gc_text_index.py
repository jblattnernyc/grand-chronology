from pathlib import Path
from dataclasses import asdict
from contextlib import closing
import sqlite3
from unittest import mock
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


class ExportTimestampTests(unittest.TestCase):
    def record(self, text):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            path = root / "GC GPT-6" / "GC SUPPLEMENTARY MATERIALS" / "GC DRAFTS" / "synthetic.md"
            path.parent.mkdir(parents=True)
            path.write_text(text, encoding="utf-8")
            return build_gc_text_index.build_record(path, root, "2026-10-18T00:00:00Z")

    def test_bare_timestamp_compatibility_and_exact_suffix(self):
        for stamp in ("8/3/2026, 9:00 AM", "08/03/2026, 09:00:01 pm", " 8/3/2026, 9:00:01 AM  "):
            with self.subTest(stamp=stamp):
                self.assertIsNotNone(build_gc_text_index.MARK_MESSAGE_TIMESTAMP_RE.fullmatch(stamp))
        for stamp in ("8/3/2026, 9:00 AM · gpt-6-thinking", "8/3/2026, 9:00:01 PM · gpt-6-thinking",
                      "12/1/2026, 10:43:10 PM · gpt-6-2-thinking"):
            with self.subTest(stamp=stamp):
                self.assertIsNotNone(build_gc_text_index.MARK_MESSAGE_TIMESTAMP_RE.fullmatch(stamp))

    def test_gpt62_export_labels_preserve_response_and_archival_metadata(self):
        bare = build_mark_zhao_sample(f"CONVERSATION ID: {PROMPT_UUID}")
        original = self.record(bare)
        for label in ("gpt-6-2-thinking-wm", "gpt-6-2"):
            with self.subTest(label=label):
                text = bare.replace("9:00:01 AM", f"9:00:01 AM · {label}")
                record = self.record(text)
                self.assertEqual((record.user_turns, record.assistant_turns), (1, 1))
                self.assertEqual(record.body_text, text)
                self.assertEqual(record.sha256, build_gc_text_index.sha256_hex(text.encode()))
                self.assertEqual(record.conversation_id, PROMPT_UUID)
                self.assertEqual(record.assistant, original.assistant)
                self.assertEqual(record.timestamp_iso8601, original.timestamp_iso8601)
                self.assertEqual(record.timestamp_consistency_status, original.timestamp_consistency_status)

    def test_unrelated_and_malformed_suffixes_are_rejected(self):
        for suffix in (" · ", " · GPT-6-thinking", " · gpt-6", " · arbitrary", " - gpt-6-thinking",
                       "· gpt-6-thinking", " ·gpt-6-thinking", " · gpt-6-thinking trailing",
                       " · gpt-6-thinking · gpt-6-thinking", " · gpt-6.2-thinking", " · gpt-6-3-thinking",
                       " · gpt-6-thinking-wm", " · gpt-6-2-wm", " · gpt-6-2-thinking-WM",
                       " · gpt-6-2-thinking-wm-extra", " · gpt-6-20", " · gpt-6-2 trailing"):
            with self.subTest(suffix=suffix):
                text = build_mark_zhao_sample(None).replace("9:00:01 AM", "9:00:01 AM" + suffix)
                with self.assertRaisesRegex(ValueError, "synthetic.md: heading line .*timestamp line"):
                    self.record(text)

    def test_source_locations_with_blank_lines_crlf_and_inactive_branches(self):
        for newline in ("\n", "\r\n"):
            for branch in ("", "<details><summary>Alternative branch: unused</summary>x</details>\n",
                           "<details>\n<summary>Alternative branch: unused</summary>\nignored\n</details>\n"):
                text = build_mark_zhao_sample(None).replace("## Response:", branch + "\n\n## Response:\n\n")
                text = text.replace("8/3/2026, 9:00:01 AM", "bad timestamp")
                lines = text.splitlines()
                heading = lines.index("## Response:") + 1
                timestamp = lines.index("bad timestamp") + 1
                with self.subTest(newline=newline, branch=branch):
                    with self.assertRaisesRegex(ValueError, f"synthetic.md: heading line {heading}, timestamp line {timestamp}:"):
                        self.record(text.replace("\n", newline))

    def test_suffix_preserves_metadata_and_body(self):
        bare = build_mark_zhao_sample(f"CONVERSATION ID: {PROMPT_UUID}")
        labeled = bare.replace("9:00:01 AM", "9:00:01 AM · gpt-6-thinking")
        before, after = self.record(bare), self.record(labeled)
        for key in ("assistant", "developer", "user_name", "conversation_id", "timestamp_text",
                    "timestamp_rfc2822", "timestamp_iso8601", "unix_timestamp", "session_date",
                    "timestamp_convention_status", "metadata_quality", "notes", "archive_status",
                    "user_turns", "assistant_turns"):
            self.assertEqual(asdict(before)[key], asdict(after)[key], key)
        self.assertEqual(after.assistant, "ChatGPT (GPT-5.6 Sol)")
        self.assertEqual(after.body_text, labeled)
        self.assertEqual(after.sha256, build_gc_text_index.sha256_hex(labeled.encode()))
        self.assertEqual(after.archive_status, "draft")

    def test_message_timestamp_and_label_do_not_fill_missing_metadata(self):
        text = build_mark_zhao_sample(None).replace("9:00:01 AM", "9:00:01 AM · gpt-6-thinking")
        text = text.replace(TIMESTAMP_LINE, "").replace("ASSISTANT: ChatGPT (GPT-5.6 Sol)", "")
        record = self.record(text)
        self.assertIsNone(record.assistant)
        self.assertIsNone(record.timestamp_iso8601)
        self.assertIsNone(record.unix_timestamp)
        self.assertEqual(record.timestamp_convention_status, "missing_timestamp")
        self.assertIn("assistant", record.notes)
        self.assertIn("timestamp_iso8601", record.notes)

    def test_suffixed_fragments_thoughts_and_open_branch_preserve_roles(self):
        text = build_mark_zhao_sample(None)
        fragment = "\n## Response:\n8/3/2026, 9:00:02 AM · gpt-6-thinking\nMore.\n"
        thoughts = "\n## Thoughts:\n8/3/2026, 9:00:03 AM · gpt-6-thinking\nThought.\n"
        text += fragment + thoughts + "<details open>\n<summary>Alternative branch: active</summary>" + fragment + "</details>"
        self.assertEqual(build_gc_text_index.count_markdown_role_turns(text), (1, 1))


class RebuildSafetyTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name).resolve()
        self.text_root = self.root / "texts"
        self.source = self.text_root / "GC GPT-6" / "GC DRAFTS" / "synthetic.md"
        self.source.parent.mkdir(parents=True)
        self.source.write_text(build_mark_zhao_sample(None), encoding="utf-8")
        self.db = self.root / "catalog.sqlite"
        self.schema = build_gc_text_index.DEFAULT_SCHEMA_PATH

    def rebuild(self):
        return build_gc_text_index.build_database(self.text_root, self.db, self.schema)

    def assert_clean(self):
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), ["catalog.sqlite", "texts"])

    def test_successful_creation_replacement_metadata_and_fts(self):
        self.assertEqual(self.rebuild(), 1)
        old = self.db.read_bytes()
        self.source.write_text(build_mark_zhao_sample(None).replace("Synthetic summary.", "Distinctive replacement."))
        self.assertEqual(self.rebuild(), 1)
        self.assertNotEqual(old, self.db.read_bytes())
        with closing(sqlite3.connect(f"{self.db.as_uri()}?mode=ro", uri=True)) as conn:
            self.assertEqual(conn.execute("PRAGMA integrity_check").fetchall(), [("ok",)])
            self.assertEqual(conn.execute("PRAGMA user_version").fetchone()[0], 5)
            metadata = dict(conn.execute("SELECT key, value FROM index_metadata"))
            self.assertEqual(metadata["database_name"], self.db.name)
            self.assertEqual(metadata["extraction_rules_version"], "2026-12-20.1")
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM sessions_fts WHERE sessions_fts MATCH 'Distinctive'").fetchone()[0], 1)
        self.assert_clean()

    def test_parse_failure_preserves_existing_catalog(self):
        self.rebuild()
        old = self.db.read_bytes()
        self.source.write_text(build_mark_zhao_sample(None).replace("9:00:01 AM", "broken"))
        with self.assertRaisesRegex(ValueError, "synthetic.md: heading line"):
            self.rebuild()
        self.assertEqual(old, self.db.read_bytes())
        self.assert_clean()

    def test_failure_without_prior_catalog_leaves_it_absent(self):
        self.source.write_text(build_mark_zhao_sample(None).replace("9:00:01 AM", "broken"))
        with self.assertRaises(ValueError):
            self.rebuild()
        self.assertEqual(list(self.root.iterdir()), [self.text_root])

    def test_late_failures_preserve_catalog_and_clean_temporary_artifacts(self):
        self.rebuild()
        old = self.db.read_bytes()
        for target in ("insert_records", "validate_replacement", "os.replace"):
            with self.subTest(target=target):
                with mock.patch("build_gc_text_index." + target, side_effect=RuntimeError("injected failure")):
                    with self.assertRaisesRegex(RuntimeError, "injected failure"):
                        self.rebuild()
                self.assertEqual(old, self.db.read_bytes())
                self.assert_clean()

    def test_bad_schema_preserves_catalog(self):
        self.rebuild()
        old = self.db.read_bytes()
        schema = self.root / "bad.sql"
        schema.write_text("not valid SQL")
        with self.assertRaises(sqlite3.DatabaseError):
            build_gc_text_index.build_database(self.text_root, self.db, schema)
        self.assertEqual(old, self.db.read_bytes())
        schema.unlink()
        self.assert_clean()

    def test_validation_rejects_missing_rows_and_inconsistent_fts(self):
        self.rebuild()
        old = self.db.read_bytes()
        original = build_gc_text_index.insert_records
        def incomplete(conn, records):
            original(conn, [])
        def broken_fts(conn, records):
            original(conn, records)
            conn.execute("INSERT INTO sessions_fts(sessions_fts) VALUES ('delete-all')")
        for insert in (incomplete, broken_fts):
            with self.subTest(insert=insert.__name__):
                with mock.patch.object(build_gc_text_index, "insert_records", side_effect=insert):
                    with self.assertRaises((ValueError, sqlite3.DatabaseError)):
                        self.rebuild()
                self.assertEqual(old, self.db.read_bytes())
                self.assert_clean()

    def test_sidecars_are_refused_and_preserved(self):
        self.rebuild()
        old = self.db.read_bytes()
        for suffix in ("-wal", "-shm", "-journal"):
            sidecar = Path(str(self.db) + suffix)
            sidecar.write_bytes(b"preserve this sidecar")
            with self.assertRaisesRegex(ValueError, "sidecar exists"):
                self.rebuild()
            self.assertEqual(sidecar.read_bytes(), b"preserve this sidecar")
            self.assertEqual(old, self.db.read_bytes())
            sidecar.unlink()
        self.assert_clean()

    def test_concurrent_rebuild_is_refused(self):
        original = build_gc_text_index.insert_records
        def nested(conn, records):
            with self.assertRaisesRegex(ValueError, "Rebuild lock exists"):
                self.rebuild()
            original(conn, records)
        with mock.patch.object(build_gc_text_index, "insert_records", side_effect=nested):
            self.rebuild()
        self.assert_clean()

    def test_changed_destination_is_not_overwritten(self):
        self.rebuild()
        original = build_gc_text_index.validate_replacement
        def changed(conn, records):
            original(conn, records)
            self.db.write_bytes(b"external change")
        with mock.patch.object(build_gc_text_index, "validate_replacement", side_effect=changed):
            with self.assertRaisesRegex(ValueError, "Catalog changed"):
                self.rebuild()
        self.assertEqual(self.db.read_bytes(), b"external change")
        self.assert_clean()

    def test_symlink_and_case_collision_are_refused(self):
        self.rebuild()
        old = self.db.read_bytes()
        alias = self.root / "alias.sqlite"
        alias.symlink_to(self.db)
        with self.assertRaisesRegex(ValueError, "Symbolic link"):
            build_gc_text_index.build_database(self.text_root, alias, self.schema)
        alias.unlink()
        link = self.source.parent / "linked.md"
        link.symlink_to(self.source)
        with self.assertRaisesRegex(ValueError, "Symbolic link"):
            self.rebuild()
        link.unlink()
        with self.assertRaisesRegex(ValueError, "Case-only catalog collision"):
            build_gc_text_index.build_database(self.text_root, self.root / "CATALOG.sqlite", self.schema)
        self.assertEqual(old, self.db.read_bytes())
        self.assert_clean()


if __name__ == "__main__":
    unittest.main()
