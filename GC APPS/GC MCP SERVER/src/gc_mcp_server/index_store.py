"""Read-only access layer for the Grand Chronology SQLite text index."""

from __future__ import annotations

import hashlib
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional
from urllib.parse import quote

from .config import Settings
from .errors import IndexDatabaseError, SessionNotFoundError, UnsupportedTranscriptError
from .transcript_parser import (
    TranscriptParseError,
    get_pairing_diagnostics,
    get_prompt_pair,
    parse_transcript_messages,
)


METADATA_COLUMNS = [
    "id",
    "generation_folder",
    "topic_folder",
    "collection_folder",
    "archive_status",
    "topic",
    "conversation_title",
    "ai_generated_title",
    "assistant",
    "developer",
    "user_name",
    "chat_url",
    "conversation_id",
    "file_extension",
    "source_format",
    "filename",
    "relative_path",
    "absolute_path",
    "timestamp_text",
    "timestamp_rfc2822",
    "timestamp_iso8601",
    "unix_timestamp",
    "timestamp_timezone_abbrev",
    "timestamp_utc_offset",
    "timestamp_iso_precision",
    "timestamp_closing_request_present",
    "timestamp_convention",
    "timestamp_convention_status",
    "timestamp_consistency_status",
    "current_convention_status",
    "session_date",
    "filename_timestamp",
    "file_size_bytes",
    "file_modified_at",
    "sha256",
    "line_count",
    "word_count",
    "char_count",
    "user_turns",
    "assistant_turns",
    "metadata_quality",
    "notes",
    "indexed_at",
]

SEARCH_COLUMNS = [
    "id",
    "generation_folder",
    "topic_folder",
    "archive_status",
    "topic",
    "conversation_title",
    "ai_generated_title",
    "conversation_id",
    "filename",
    "relative_path",
    "timestamp_iso8601",
    "timestamp_convention_status",
    "current_convention_status",
    "metadata_quality",
]


def _row_to_dict(row: sqlite3.Row) -> Dict[str, Any]:
    return {key: row[key] for key in row.keys()}


def _bounded_int(value: int, default: int, minimum: int, maximum: int) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(minimum, min(maximum, parsed))


def _truncate(text: str, max_chars: int) -> Dict[str, Any]:
    if len(text) <= max_chars:
        return {"text": text, "truncated": False, "char_count": len(text)}
    return {"text": text[:max_chars].rstrip(), "truncated": True, "char_count": len(text)}


def _prompt_number(value: Any) -> int:
    if isinstance(value, bool):
        raise ValueError("prompt_number must be an integer from 1 through 35.")
    try:
        parsed = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("prompt_number must be an integer from 1 through 35.") from exc
    if isinstance(value, float) and not value.is_integer():
        raise ValueError("prompt_number must be an integer from 1 through 35.")
    if not 1 <= parsed <= 35:
        raise ValueError("prompt_number must be an integer from 1 through 35.")
    return parsed


def _conversation_id_filter(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    if not isinstance(value, str) or not re.fullmatch(
        r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
        value,
    ):
        raise ValueError("conversation_id must be an exact canonical lowercase UUID.")
    return value


def _index_database_error(exc: sqlite3.Error) -> IndexDatabaseError:
    """Preserve machine-readable SQLite diagnostics without exposing SQL."""
    return IndexDatabaseError(
        str(exc),
        sqlite_error_name=getattr(exc, "sqlite_errorname", None),
        sqlite_error_code=getattr(exc, "sqlite_errorcode", None),
    )


def _fts_fallback_reason(exc: IndexDatabaseError) -> Optional[str]:
    """Classify only expected FTS query or availability failures for fallback."""
    message = str(exc).casefold()
    invalid_query_markers = (
        "fts5: syntax error",
        "unterminated string",
        "malformed match expression",
        "unknown special query",
    )
    unavailable_markers = (
        "no such table: sessions_fts",
        "no such module: fts5",
        "no such function: bm25",
        "no such function: snippet",
        "unable to use function bm25",
        "unable to use function snippet",
    )
    if any(marker in message for marker in invalid_query_markers):
        return "invalid_fts_query"
    if any(marker in message for marker in unavailable_markers):
        return "fts_unavailable"
    return None


def _like_pattern(value: str) -> str:
    """Escape LIKE metacharacters so FTS fallback treats the query literally."""
    escaped = value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return f"%{escaped}%"


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _modified_at_utc(path: Path) -> str:
    modified = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
    return modified.replace(microsecond=0).isoformat().replace("+00:00", "Z")


class IndexStore:
    """Safe, read-only interface to `gc_text_files.sqlite`."""

    def __init__(self, settings: Settings):
        self.settings = settings

    def _connect(self) -> sqlite3.Connection:
        db_path = self.settings.index_db
        if not db_path.is_file():
            raise IndexDatabaseError(f"SQLite index database not found: {db_path}")

        uri = f"file:{quote(db_path.as_posix(), safe='/:')}?mode=ro"
        conn = sqlite3.connect(uri, uri=True)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA query_only = ON;")
        return conn

    def _all(self, sql: str, params: Iterable[Any] = ()) -> List[Dict[str, Any]]:
        conn: Optional[sqlite3.Connection] = None
        try:
            conn = self._connect()
            return [_row_to_dict(row) for row in conn.execute(sql, tuple(params)).fetchall()]
        except sqlite3.Error as exc:
            raise _index_database_error(exc) from exc
        finally:
            if conn is not None:
                conn.close()

    def _one(self, sql: str, params: Iterable[Any] = ()) -> Optional[Dict[str, Any]]:
        conn: Optional[sqlite3.Connection] = None
        try:
            conn = self._connect()
            row = conn.execute(sql, tuple(params)).fetchone()
        except sqlite3.Error as exc:
            raise _index_database_error(exc) from exc
        finally:
            if conn is not None:
                conn.close()
        return _row_to_dict(row) if row else None

    def get_index_metadata(self) -> Dict[str, Any]:
        rows = self._all("SELECT key, value FROM index_metadata ORDER BY key;")
        metadata = {row["key"]: row["value"] for row in rows}
        metadata["database_path"] = str(self.settings.index_db)
        metadata["access_mode"] = "read_only"
        return metadata

    def corpus_summary(self) -> Dict[str, Any]:
        return {
            "index_metadata": self.get_index_metadata(),
            "archive_status_counts": self._all(
                """
                SELECT archive_status, COUNT(*) AS count
                FROM sessions
                GROUP BY archive_status
                ORDER BY count DESC, archive_status;
                """
            ),
            "source_format_counts": self._all(
                """
                SELECT source_format, file_extension, COUNT(*) AS count
                FROM sessions
                GROUP BY source_format, file_extension
                ORDER BY source_format, file_extension;
                """
            ),
            "metadata_quality_counts": self._all(
                """
                SELECT source_format, metadata_quality, COUNT(*) AS count
                FROM sessions
                GROUP BY source_format, metadata_quality
                ORDER BY source_format, metadata_quality;
                """
            ),
        }

    def list_topic_folders(self, archive_status: Optional[str] = None) -> List[Dict[str, Any]]:
        params: List[Any] = []
        where = ""
        if archive_status:
            where = "WHERE archive_status = ?"
            params.append(archive_status)
        return self._all(
            f"""
            SELECT topic_folder, archive_status, COUNT(*) AS count
            FROM sessions
            {where}
            GROUP BY topic_folder, archive_status
            ORDER BY topic_folder, archive_status;
            """,
            params,
        )

    def list_generation_folders(self) -> List[Dict[str, Any]]:
        return self._all(
            """
            SELECT generation_folder, COUNT(*) AS count
            FROM sessions
            GROUP BY generation_folder
            ORDER BY generation_folder;
            """
        )

    def list_sessions(
        self,
        topic_folder: Optional[str] = None,
        archive_status: Optional[str] = None,
        generation_folder: Optional[str] = None,
        conversation_id: Optional[str] = None,
        limit: int = 50,
    ) -> Dict[str, Any]:
        limit = _bounded_int(limit, 50, 1, self.settings.max_list_limit)
        conversation_id = _conversation_id_filter(conversation_id)
        clauses: List[str] = []
        params: List[Any] = []
        if topic_folder:
            clauses.append("topic_folder = ?")
            params.append(topic_folder)
        if archive_status:
            clauses.append("archive_status = ?")
            params.append(archive_status)
        if generation_folder:
            clauses.append("generation_folder = ?")
            params.append(generation_folder)
        if conversation_id:
            clauses.append("conversation_id = ?")
            params.append(conversation_id)
        where = "WHERE " + " AND ".join(clauses) if clauses else ""
        params.append(limit)

        rows = self._all(
            f"""
            SELECT {", ".join(SEARCH_COLUMNS)}
            FROM sessions
            {where}
            ORDER BY COALESCE(timestamp_iso8601, ''), relative_path
            LIMIT ?;
            """,
            params,
        )
        return {"count": len(rows), "limit": limit, "results": rows}

    def _get_session_metadata_row(self, session: str | int) -> Dict[str, Any]:
        column_sql = ", ".join(METADATA_COLUMNS)
        row: Optional[Dict[str, Any]]
        if str(session).isdigit():
            row = self._one(f"SELECT {column_sql} FROM sessions WHERE id = ?;", [int(session)])
        else:
            row = self._one(f"SELECT {column_sql} FROM sessions WHERE relative_path = ?;", [session])

        if not row:
            raise SessionNotFoundError(f"No indexed session matched selector: {session}")
        return row

    def _source_integrity(self, metadata: Dict[str, Any]) -> Dict[str, Any]:
        indexed_sha256 = metadata.get("sha256")
        indexed_size = metadata.get("file_size_bytes")
        indexed_modified_at = metadata.get("file_modified_at")
        result: Dict[str, Any] = {
            "status": "not_checked",
            "relative_path": metadata.get("relative_path"),
            "indexed_at": metadata.get("indexed_at"),
            "index_record_current": False,
            "content_current": False,
            "checksum_status": "not_checked",
            "size_status": "not_checked",
            "modified_time_status": "not_checked",
            "indexed_sha256": indexed_sha256,
            "disk_sha256": None,
            "indexed_file_size_bytes": indexed_size,
            "disk_file_size_bytes": None,
            "indexed_file_modified_at": indexed_modified_at,
            "disk_file_modified_at": None,
        }

        try:
            path = Path(str(metadata["absolute_path"])).resolve()
            path.relative_to(self.settings.text_root.resolve())
        except (KeyError, OSError, RuntimeError, ValueError):
            result["status"] = "outside_text_root"
            return result

        if not path.is_file():
            result["status"] = "missing"
            return result

        try:
            disk_size = path.stat().st_size
            disk_modified_at = _modified_at_utc(path)
            disk_sha256 = _sha256_file(path)
        except OSError:
            result["status"] = "unreadable"
            return result

        checksum_status = "match" if indexed_sha256 and disk_sha256 == indexed_sha256 else "mismatch"
        if not indexed_sha256:
            checksum_status = "indexed_checksum_missing"
        size_status = "match" if disk_size == indexed_size else "mismatch"
        modified_time_status = "match" if disk_modified_at == indexed_modified_at else "mismatch"
        content_current = checksum_status == "match"
        index_record_current = content_current and size_status == "match" and modified_time_status == "match"

        if index_record_current:
            status = "current"
        elif content_current:
            status = "metadata_changed"
        elif checksum_status == "mismatch":
            status = "content_changed"
        else:
            status = "checksum_unavailable"

        result.update(
            {
                "status": status,
                "index_record_current": index_record_current,
                "content_current": content_current,
                "checksum_status": checksum_status,
                "size_status": size_status,
                "modified_time_status": modified_time_status,
                "disk_sha256": disk_sha256,
                "disk_file_size_bytes": disk_size,
                "disk_file_modified_at": disk_modified_at,
            }
        )
        return result

    def get_source_integrity(self, session: str | int) -> Dict[str, Any]:
        """Compare an indexed session record with its immutable source file on disk."""
        return self._source_integrity(self._get_session_metadata_row(session))

    def get_session_metadata(self, session: str | int) -> Dict[str, Any]:
        row = self._get_session_metadata_row(session)
        row["source_integrity"] = self._source_integrity(row)
        return row

    def _get_body_text(self, session: str | int) -> Dict[str, Any]:
        columns = (
            "id, relative_path, absolute_path, body_text, sha256, "
            "file_size_bytes, file_modified_at, indexed_at"
        )
        if str(session).isdigit():
            row = self._one(f"SELECT {columns} FROM sessions WHERE id = ?;", [int(session)])
        else:
            row = self._one(f"SELECT {columns} FROM sessions WHERE relative_path = ?;", [session])
        if not row:
            raise SessionNotFoundError(f"No indexed session matched selector: {session}")
        return row

    def get_session_text(self, session: str | int, max_chars: int = 12000) -> Dict[str, Any]:
        max_chars = _bounded_int(max_chars, 12000, 1, self.settings.max_excerpt_chars)
        row = self._get_body_text(session)
        payload = _truncate(row["body_text"], max_chars)
        return {
            "id": row["id"],
            "relative_path": row["relative_path"],
            "max_chars": max_chars,
            "source_integrity": self._source_integrity(row),
            **payload,
        }

    def get_session_excerpt(
        self,
        session: str | int,
        prompt_number: Optional[int] = None,
        role: str = "pair",
        max_chars: int = 6000,
    ) -> Dict[str, Any]:
        max_chars = _bounded_int(max_chars, self.settings.default_excerpt_chars, 1, self.settings.max_excerpt_chars)
        role = (role or "pair").strip().lower()
        if role not in {"pair", "user", "assistant", "body"}:
            raise UnsupportedTranscriptError("role must be one of: pair, user, assistant, body")
        number = _prompt_number(prompt_number) if prompt_number is not None else None
        if role == "body" or prompt_number is None:
            return self.get_session_text(session, max_chars=max_chars)
        if number is None:  # Defensive narrowing for static type checkers.
            raise ValueError("prompt_number must be an integer from 1 through 35.")

        row = self._get_body_text(session)
        try:
            messages = parse_transcript_messages(row["body_text"])
        except TranscriptParseError as exc:
            raise UnsupportedTranscriptError(f"Malformed or ambiguous transcript structure: {exc}") from exc
        pair = get_prompt_pair(messages, number)

        result: Dict[str, Any] = {
            "id": row["id"],
            "relative_path": row["relative_path"],
            "prompt_number": number,
            "role": role,
            "pairing_status": pair.pairing_status,
            "pairing_diagnostics": get_pairing_diagnostics(messages),
            "normalized_message_count": len(messages),
            "max_chars": max_chars,
            "source_integrity": self._source_integrity(row),
        }

        if role in {"pair", "user"}:
            if pair.user_prompt:
                result["user_prompt"] = {
                    "line_start": pair.user_prompt.line_start,
                    **_truncate(pair.user_prompt.content, max_chars),
                }
            else:
                result["user_prompt"] = None
        if role in {"pair", "assistant"}:
            if pair.assistant_response:
                result["assistant_response"] = {
                    "line_start": pair.assistant_response.line_start,
                    **_truncate(pair.assistant_response.content, max_chars),
                }
            else:
                result["assistant_response"] = None
        return result

    def search_sessions(
        self,
        query: str,
        topic_folder: Optional[str] = None,
        archive_status: Optional[str] = None,
        generation_folder: Optional[str] = None,
        conversation_id: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> Dict[str, Any]:
        query = (query or "").strip()
        if not query:
            raise ValueError("query must not be blank.")
        if len(query) > self.settings.max_search_query_chars:
            raise ValueError(
                f"query must not exceed {self.settings.max_search_query_chars} characters."
            )
        conversation_id = _conversation_id_filter(conversation_id)
        limit_value = _bounded_int(
            limit if limit is not None else self.settings.default_search_limit,
            self.settings.default_search_limit,
            1,
            self.settings.max_search_limit,
        )

        clauses = ["sessions_fts MATCH ?"]
        params: List[Any] = [query]
        if topic_folder:
            clauses.append("s.topic_folder = ?")
            params.append(topic_folder)
        if archive_status:
            clauses.append("s.archive_status = ?")
            params.append(archive_status)
        if generation_folder:
            clauses.append("s.generation_folder = ?")
            params.append(generation_folder)
        if conversation_id:
            clauses.append("s.conversation_id = ?")
            params.append(conversation_id)
        params.append(limit_value)

        sql = f"""
            SELECT {", ".join("s." + col for col in SEARCH_COLUMNS)},
                   snippet(sessions_fts, 4, '[', ']', '...', 40) AS snippet,
                   bm25(sessions_fts) AS score
            FROM sessions_fts
            JOIN sessions AS s ON s.id = sessions_fts.rowid
            WHERE {" AND ".join(clauses)}
            ORDER BY score, COALESCE(s.timestamp_iso8601, ''), s.relative_path
            LIMIT ?;
        """
        try:
            rows = self._all(sql, params)
            return {"query": query, "search_mode": "fts5", "count": len(rows), "limit": limit_value, "results": rows}
        except IndexDatabaseError as exc:
            fallback_reason = _fts_fallback_reason(exc)
            if fallback_reason is None:
                raise
            rows = self._search_sessions_like(
                query,
                topic_folder,
                archive_status,
                generation_folder,
                conversation_id,
                limit_value,
            )
            return {
                "query": query,
                "search_mode": "like_fallback",
                "fallback_reason": fallback_reason,
                "count": len(rows),
                "limit": limit_value,
                "results": rows,
            }

    def _search_sessions_like(
        self,
        query: str,
        topic_folder: Optional[str],
        archive_status: Optional[str],
        generation_folder: Optional[str],
        conversation_id: Optional[str],
        limit: int,
    ) -> List[Dict[str, Any]]:
        clauses = [
            """
            (
                body_text LIKE ? ESCAPE '\\'
                OR topic LIKE ? ESCAPE '\\'
                OR conversation_title LIKE ? ESCAPE '\\'
                OR ai_generated_title LIKE ? ESCAPE '\\'
                OR filename LIKE ? ESCAPE '\\'
            )
            """
        ]
        pattern = _like_pattern(query)
        params: List[Any] = [pattern, pattern, pattern, pattern, pattern]
        if topic_folder:
            clauses.append("topic_folder = ?")
            params.append(topic_folder)
        if archive_status:
            clauses.append("archive_status = ?")
            params.append(archive_status)
        if generation_folder:
            clauses.append("generation_folder = ?")
            params.append(generation_folder)
        if conversation_id:
            clauses.append("conversation_id = ?")
            params.append(conversation_id)
        params.append(limit)
        return self._all(
            f"""
            SELECT {", ".join(SEARCH_COLUMNS)}
            FROM sessions
            WHERE {" AND ".join(clauses)}
            ORDER BY COALESCE(timestamp_iso8601, ''), relative_path
            LIMIT ?;
            """,
            params,
        )

    def audit_timestamp_conventions(self) -> Dict[str, Any]:
        count_row = self._one(
            "SELECT COUNT(*) AS count FROM sessions WHERE current_convention_status <> 'current';"
        )
        if count_row is None:
            raise IndexDatabaseError("Timestamp audit count query returned no row.")
        return {
            "summary": self._all(
                """
                SELECT source_format, timestamp_convention, timestamp_convention_status,
                       timestamp_consistency_status, current_convention_status,
                       timestamp_iso_precision, timestamp_timezone_abbrev,
                       timestamp_utc_offset, timestamp_closing_request_present,
                       COUNT(*) AS count
                FROM sessions
                GROUP BY source_format, timestamp_convention, timestamp_convention_status,
                         timestamp_consistency_status, current_convention_status,
                         timestamp_iso_precision, timestamp_timezone_abbrev,
                         timestamp_utc_offset, timestamp_closing_request_present
                ORDER BY source_format, timestamp_convention, timestamp_convention_status,
                         timestamp_consistency_status, current_convention_status,
                         timestamp_iso_precision, timestamp_timezone_abbrev,
                         timestamp_utc_offset, timestamp_closing_request_present;
                """
            ),
            "not_current_count": count_row["count"],
        }

    def list_sessions_requiring_timestamp_review(self, limit: int = 50) -> Dict[str, Any]:
        limit = _bounded_int(limit, 50, 1, self.settings.max_list_limit)
        rows = self._all(
            f"""
            SELECT {", ".join(SEARCH_COLUMNS)}, timestamp_iso_precision,
                   timestamp_timezone_abbrev, timestamp_utc_offset
            FROM sessions
            WHERE current_convention_status <> 'current'
            ORDER BY relative_path
            LIMIT ?;
            """,
            [limit],
        )
        return {"count": len(rows), "limit": limit, "results": rows}

    def list_protocol_errors(self, limit: int = 50) -> Dict[str, Any]:
        limit = _bounded_int(limit, 50, 1, self.settings.max_list_limit)
        rows = self._all(
            f"""
            SELECT {", ".join(SEARCH_COLUMNS)}
            FROM sessions
            WHERE archive_status = 'protocol_error'
            ORDER BY relative_path
            LIMIT ?;
            """,
            [limit],
        )
        return {"count": len(rows), "limit": limit, "results": rows}

    def find_duplicate_timestamps(
        self,
        limit: int = 50,
        members_per_group: int = 50,
    ) -> Dict[str, Any]:
        return self._find_duplicate_groups("timestamp_iso8601", limit, members_per_group)

    def find_duplicate_checksums(
        self,
        limit: int = 50,
        members_per_group: int = 50,
    ) -> Dict[str, Any]:
        return self._find_duplicate_groups("sha256", limit, members_per_group)

    def _find_duplicate_groups(
        self,
        column: str,
        limit: int,
        members_per_group: int,
    ) -> Dict[str, Any]:
        if column not in {"timestamp_iso8601", "sha256"}:
            raise ValueError("Unsupported duplicate column.")
        limit = _bounded_int(
            limit,
            self.settings.default_duplicate_group_limit,
            1,
            self.settings.max_duplicate_group_limit,
        )
        members_per_group = _bounded_int(
            members_per_group,
            self.settings.default_duplicate_member_limit,
            1,
            self.settings.max_duplicate_member_limit,
        )
        groups = self._all(
            f"""
            SELECT {column} AS value, COUNT(*) AS count
            FROM sessions
            WHERE {column} IS NOT NULL AND NULLIF(TRIM({column}), '') IS NOT NULL
            GROUP BY {column}
            HAVING COUNT(*) > 1
            ORDER BY count DESC, value
            LIMIT ?;
            """,
            [limit],
        )
        for group in groups:
            sessions = self._all(
                f"""
                SELECT {", ".join(SEARCH_COLUMNS)}
                FROM sessions
                WHERE {column} = ?
                ORDER BY relative_path
                LIMIT ?;
                """,
                [group["value"], members_per_group],
            )
            group["sessions"] = sessions
            group["returned_session_count"] = len(sessions)
            group["sessions_truncated"] = group["count"] > len(sessions)
        return {
            "column": column,
            "count": len(groups),
            "limit": limit,
            "members_per_group": members_per_group,
            "groups": groups,
        }

    def resolve_session_path(self, session: str | int) -> Path:
        metadata = self._get_session_metadata_row(session)
        path = Path(metadata["absolute_path"]).resolve()
        text_root = self.settings.text_root.resolve()
        try:
            path.relative_to(text_root)
        except ValueError as exc:
            raise UnsupportedTranscriptError(f"Indexed path is outside GC TEXT FILES: {path}") from exc
        if not path.is_file():
            raise SessionNotFoundError(f"Indexed transcript file not found on disk: {path}")
        return path
