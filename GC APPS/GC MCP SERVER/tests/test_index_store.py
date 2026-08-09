from __future__ import annotations

import hashlib
import sqlite3
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, cast
from unittest import mock

from gc_mcp_server.config import Settings
from gc_mcp_server.errors import (
    IndexDatabaseError,
    SessionNotFoundError,
    UnsupportedTranscriptError,
)
from gc_mcp_server.index_store import METADATA_COLUMNS, SEARCH_COLUMNS, IndexStore


PROJECT_ROOT = Path(__file__).resolve().parents[3]
SCHEMA_PATH = PROJECT_ROOT / "GC TEXT FILES" / "GC INDEX" / "gc_schema.sql"
SYNTHETIC_CONVERSATION_ID = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"


def _insert_session(conn: sqlite3.Connection, root: Path, *, session_id: int = 1) -> None:
    text_root = root / "GC TEXT FILES"
    transcript = (
        text_root
        / "GC GPT-5.5"
        / "GC TEST"
        / f"2026-1-1 0-0-{session_id}-Test-{session_id}.md"
    )
    transcript.parent.mkdir(parents=True, exist_ok=True)
    body = """
## USER
What is Test?

## ASSISTANT
Test is a controlled sample transcript.

## USER
Could you please explain Test in depth?

## ASSISTANT
This sample is used for read-only MCP server tests.
""".strip()
    transcript.write_text(body, encoding="utf-8")
    transcript_bytes = body.encode("utf-8")
    modified_at = datetime.fromtimestamp(transcript.stat().st_mtime, timezone.utc)
    modified_at_text = modified_at.replace(microsecond=0).isoformat().replace("+00:00", "Z")

    values = {
        "id": session_id,
        "generation_folder": "GC GPT-5.5",
        "topic_folder": "GC TEST",
        "collection_folder": None,
        "archive_status": "topic_folder",
        "topic": "TEST",
        "conversation_title": "Test Conversation",
        "ai_generated_title": "Test Explained",
        "assistant": "ChatGPT",
        "developer": "OpenAI",
        "user_name": "John Blattner",
        "chat_url": None,
        "conversation_id": SYNTHETIC_CONVERSATION_ID,
        "file_extension": "md",
        "source_format": "markdown",
        "filename": transcript.name,
        "relative_path": f"GC GPT-5.5/GC TEST/{transcript.name}",
        "absolute_path": str(transcript),
        "timestamp_text": None,
        "timestamp_rfc2822": None,
        "timestamp_iso8601": "2026-01-01T05:00:00Z",
        "unix_timestamp": 1767243600,
        "timestamp_timezone_abbrev": "EST",
        "timestamp_utc_offset": "-05:00",
        "timestamp_iso_precision": "seconds",
        "timestamp_closing_request_present": 1,
        "timestamp_convention": "current",
        "timestamp_convention_status": "current",
        "timestamp_consistency_status": "offset_consistent",
        "current_convention_status": "current",
        "session_date": "2026-01-01",
        "filename_timestamp": "2026-1-1 0-0-0",
        "file_size_bytes": len(transcript_bytes),
        "file_modified_at": modified_at_text,
        "sha256": hashlib.sha256(transcript_bytes).hexdigest(),
        "line_count": len(body.splitlines()),
        "word_count": len(body.split()),
        "char_count": len(body),
        "user_turns": 2,
        "assistant_turns": 2,
        "body_text": body,
        "metadata_quality": "complete",
        "notes": None,
        "indexed_at": "2026-01-01T05:00:00Z",
    }
    columns = ", ".join(values)
    placeholders = ", ".join("?" for _ in values)
    conn.execute(f"INSERT INTO sessions ({columns}) VALUES ({placeholders})", list(values.values()))
    conn.execute(
        """
        INSERT INTO sessions_fts(rowid, topic, conversation_title, ai_generated_title, filename, body_text)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            session_id,
            values["topic"],
            values["conversation_title"],
            values["ai_generated_title"],
            values["filename"],
            body,
        ),
    )


class IndexStoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.db = self.root / "GC TEXT FILES" / "GC INDEX" / "gc_text_files.sqlite"
        self.db.parent.mkdir(parents=True, exist_ok=True)

        conn = sqlite3.connect(self.db)
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.execute("INSERT INTO index_metadata(key, value) VALUES ('session_file_count', '1')")
        _insert_session(conn, self.root)
        conn.commit()
        conn.close()

        self.store = IndexStore(
            Settings(
                project_root=self.root,
                index_db=self.db,
                text_root=self.root / "GC TEXT FILES",
                verifier_path=self.root / "GC APPS" / "GC VERIFIER" / "gc_verifier.py",
            )
        )

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_get_index_metadata(self) -> None:
        metadata = self.store.get_index_metadata()
        self.assertEqual(metadata["session_file_count"], "1")
        self.assertEqual(metadata["access_mode"], "read_only")

    def test_representative_response_contract_is_field_for_field_stable(self) -> None:
        metadata = self.store.get_session_metadata(1)
        self.assertEqual(list(metadata), [*METADATA_COLUMNS, "source_integrity"])
        self.assertEqual(metadata["id"], 1)
        self.assertEqual(metadata["topic"], "TEST")
        self.assertEqual(metadata["conversation_id"], SYNTHETIC_CONVERSATION_ID)
        self.assertEqual(
            list(metadata["source_integrity"]),
            [
                "status",
                "relative_path",
                "indexed_at",
                "index_record_current",
                "content_current",
                "checksum_status",
                "size_status",
                "modified_time_status",
                "indexed_sha256",
                "disk_sha256",
                "indexed_file_size_bytes",
                "disk_file_size_bytes",
                "indexed_file_modified_at",
                "disk_file_modified_at",
            ],
        )

        listed = self.store.list_sessions(limit=1)
        self.assertEqual(list(listed), ["count", "limit", "results"])
        self.assertEqual(list(listed["results"][0]), SEARCH_COLUMNS)
        self.assertEqual((listed["count"], listed["limit"]), (1, 1))

        searched = self.store.search_sessions("controlled sample", limit=1)
        self.assertEqual(
            list(searched),
            ["query", "search_mode", "count", "limit", "results"],
        )
        self.assertEqual(
            list(searched["results"][0]),
            [*SEARCH_COLUMNS, "snippet", "score"],
        )
        self.assertEqual(searched["search_mode"], "fts5")

        excerpt = self.store.get_session_excerpt(1, prompt_number=2, role="assistant")
        self.assertEqual(
            list(excerpt),
            [
                "id",
                "relative_path",
                "prompt_number",
                "role",
                "pairing_status",
                "pairing_diagnostics",
                "normalized_message_count",
                "max_chars",
                "source_integrity",
                "assistant_response",
            ],
        )
        self.assertEqual(
            list(excerpt["assistant_response"]),
            ["line_start", "text", "truncated", "char_count"],
        )

    def test_established_exception_behavior(self) -> None:
        with self.assertRaisesRegex(SessionNotFoundError, "No indexed session matched selector"):
            self.store.get_session_metadata("missing.md")
        with self.assertRaisesRegex(UnsupportedTranscriptError, "role must be one of"):
            self.store.get_session_excerpt(1, role="invalid")

        missing_db = self.root / "missing.sqlite"
        missing_store = IndexStore(
            Settings(
                project_root=self.root,
                index_db=missing_db,
                text_root=self.root / "GC TEXT FILES",
                verifier_path=self.root / "GC APPS" / "GC VERIFIER" / "gc_verifier.py",
            )
        )
        with self.assertRaisesRegex(IndexDatabaseError, "SQLite index database not found"):
            missing_store.get_index_metadata()

    def test_search_sessions(self) -> None:
        result = self.store.search_sessions("controlled sample", limit=5)
        self.assertEqual(result["count"], 1)
        self.assertEqual(result["search_mode"], "fts5")
        self.assertEqual(result["results"][0]["topic"], "TEST")
        self.assertEqual(
            result["results"][0]["conversation_id"],
            SYNTHETIC_CONVERSATION_ID,
        )

    def test_conversation_id_is_exposed_and_supports_exact_filters(self) -> None:
        metadata = self.store.get_session_metadata(1)
        listed = self.store.list_sessions(conversation_id=SYNTHETIC_CONVERSATION_ID)
        searched = self.store.search_sessions(
            "controlled sample",
            conversation_id=SYNTHETIC_CONVERSATION_ID,
        )
        missing = self.store.list_sessions(
            conversation_id="11111111-2222-4333-8444-555555555555"
        )

        self.assertEqual(metadata["conversation_id"], SYNTHETIC_CONVERSATION_ID)
        self.assertEqual(listed["results"][0]["conversation_id"], SYNTHETIC_CONVERSATION_ID)
        self.assertEqual(searched["results"][0]["conversation_id"], SYNTHETIC_CONVERSATION_ID)
        self.assertEqual(missing["count"], 0)
        with self.assertRaisesRegex(ValueError, "canonical lowercase UUID"):
            self.store.list_sessions(conversation_id="NOT-A-UUID")

    def test_search_query_length_is_bounded(self) -> None:
        with self.assertRaisesRegex(ValueError, "must not exceed 500 characters"):
            self.store.search_sessions("x" * 501)

    def test_invalid_fts_query_uses_controlled_like_fallback(self) -> None:
        result = self.store.search_sessions("(")
        self.assertEqual(result["search_mode"], "like_fallback")
        self.assertEqual(result["fallback_reason"], "invalid_fts_query")

    def test_missing_fts_table_uses_controlled_like_fallback(self) -> None:
        conn = sqlite3.connect(self.db)
        conn.execute("DROP TABLE sessions_fts")
        conn.commit()
        conn.close()

        result = self.store.search_sessions("controlled sample")
        self.assertEqual(result["count"], 1)
        self.assertEqual(result["search_mode"], "like_fallback")
        self.assertEqual(result["fallback_reason"], "fts_unavailable")

        wildcard = self.store.search_sessions("%")
        self.assertEqual(wildcard["count"], 0)
        self.assertEqual(wildcard["fallback_reason"], "fts_unavailable")

    def test_unclassified_index_error_does_not_trigger_like_fallback(self) -> None:
        with mock.patch.object(
            self.store,
            "_all",
            side_effect=IndexDatabaseError("database disk image is malformed"),
        ):
            with self.assertRaisesRegex(IndexDatabaseError, "disk image is malformed"):
                self.store.search_sessions("controlled sample")

    def test_get_session_excerpt(self) -> None:
        excerpt = self.store.get_session_excerpt("1", prompt_number=2, role="assistant")
        self.assertIn("read-only MCP server tests", excerpt["assistant_response"]["text"])
        self.assertEqual(excerpt["pairing_status"], "paired")
        self.assertTrue(excerpt["pairing_diagnostics"]["adjacency_valid"])
        self.assertEqual(excerpt["source_integrity"]["status"], "current")

    def test_numeric_session_selector_accepts_int(self) -> None:
        metadata = self.store.get_session_metadata(1)
        self.assertEqual(metadata["topic"], "TEST")
        self.assertEqual(metadata["source_integrity"]["checksum_status"], "match")
        self.assertTrue(metadata["source_integrity"]["index_record_current"])

    def test_source_integrity_detects_disk_content_change(self) -> None:
        metadata = self.store.get_session_metadata(1)
        transcript = Path(metadata["absolute_path"])
        transcript.write_text(transcript.read_text(encoding="utf-8") + "\nChanged after indexing.", encoding="utf-8")

        integrity = self.store.get_source_integrity(1)
        self.assertEqual(integrity["status"], "content_changed")
        self.assertEqual(integrity["checksum_status"], "mismatch")
        self.assertFalse(integrity["content_current"])
        self.assertFalse(integrity["index_record_current"])

    def test_body_retrieval_includes_source_integrity(self) -> None:
        body = self.store.get_session_excerpt(1, role="body", max_chars=100)
        self.assertEqual(body["source_integrity"]["status"], "current")

    def test_invalid_prompt_numbers_are_rejected_instead_of_clamped(self) -> None:
        for invalid in (0, 36, -1, True, 1.5, "not-a-number"):
            with self.subTest(invalid=invalid):
                with self.assertRaisesRegex(ValueError, "1 through 35"):
                    self.store.get_session_excerpt(
                        1,
                        prompt_number=cast(Any, invalid),
                        role="pair",
                    )

        with self.assertRaisesRegex(ValueError, "1 through 35"):
            self.store.get_session_excerpt(1, prompt_number=36, role="body")

    def test_malformed_turns_do_not_shift_later_prompt_pairing(self) -> None:
        malformed = """
## USER
Prompt one.
## ASSISTANT
Answer one.
## USER
Prompt two has no response.
## USER
Prompt three.
## ASSISTANT
Answer three.
""".strip()
        conn = sqlite3.connect(self.db)
        conn.execute("UPDATE sessions SET body_text = ? WHERE id = 1", [malformed])
        conn.commit()
        conn.close()

        prompt_two = self.store.get_session_excerpt(1, prompt_number=2, role="pair")
        prompt_three = self.store.get_session_excerpt(1, prompt_number=3, role="pair")

        self.assertEqual(prompt_two["pairing_status"], "missing_adjacent_assistant")
        self.assertIsNone(prompt_two["assistant_response"])
        self.assertEqual(prompt_two["pairing_diagnostics"]["missing_assistant_prompt_numbers"], [2])
        self.assertEqual(prompt_three["pairing_status"], "paired")
        self.assertEqual(prompt_three["assistant_response"]["text"], "Answer three.")

    def test_timestamp_audit(self) -> None:
        audit = self.store.audit_timestamp_conventions()
        self.assertEqual(audit["not_current_count"], 0)
        self.assertEqual(audit["summary"][0]["timestamp_convention_status"], "current")

    def test_duplicate_group_members_are_bounded_and_report_truncation(self) -> None:
        conn = sqlite3.connect(self.db)
        for session_id in range(2, 6):
            _insert_session(conn, self.root, session_id=session_id)
        conn.commit()
        conn.close()

        bounded_store = IndexStore(
            Settings(
                project_root=self.root,
                index_db=self.db,
                text_root=self.root / "GC TEXT FILES",
                verifier_path=self.root / "GC APPS" / "GC VERIFIER" / "gc_verifier.py",
                default_duplicate_member_limit=2,
                max_duplicate_member_limit=2,
            )
        )
        result = bounded_store.find_duplicate_checksums(limit=50, members_per_group=99)

        self.assertEqual(result["members_per_group"], 2)
        self.assertEqual(result["count"], 1)
        group = result["groups"][0]
        self.assertEqual(group["count"], 5)
        self.assertEqual(group["returned_session_count"], 2)
        self.assertTrue(group["sessions_truncated"])
        self.assertEqual(len(group["sessions"]), 2)


if __name__ == "__main__":
    unittest.main()
