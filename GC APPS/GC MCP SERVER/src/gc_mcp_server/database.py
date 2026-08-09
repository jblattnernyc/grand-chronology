"""Read-only SQLite access for the Grand Chronology MCP server."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional
from urllib.parse import quote

from .errors import IndexDatabaseError


def _row_to_dict(row: sqlite3.Row) -> Dict[str, Any]:
    return {key: row[key] for key in row.keys()}


def _translate_sqlite_error(exc: sqlite3.Error) -> IndexDatabaseError:
    """Preserve machine-readable SQLite diagnostics without exposing SQL."""
    return IndexDatabaseError(
        str(exc),
        sqlite_error_name=getattr(exc, "sqlite_errorname", None),
        sqlite_error_code=getattr(exc, "sqlite_errorcode", None),
    )


class ReadOnlyIndexDatabase:
    """Execute bounded application-owned queries against a read-only SQLite index."""

    def __init__(self, path: Path):
        self.path = path

    @property
    def file_uri(self) -> str:
        """Return the encoded SQLite file URI used for read-only connections."""
        return f"file:{quote(self.path.as_posix(), safe='/:')}?mode=ro"

    def connect(self) -> sqlite3.Connection:
        """Open and validate one query-only connection with dictionary-compatible rows."""
        if not self.path.is_file():
            raise IndexDatabaseError(f"SQLite index database not found: {self.path}")

        connection: Optional[sqlite3.Connection] = None
        try:
            connection = sqlite3.connect(self.file_uri, uri=True)
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA query_only = ON;")
            connection.execute("PRAGMA schema_version;").fetchone()
            return connection
        except sqlite3.Error as exc:
            if connection is not None:
                connection.close()
            raise _translate_sqlite_error(exc) from exc

    def all(self, sql: str, params: Iterable[Any] = ()) -> List[Dict[str, Any]]:
        """Execute an application-owned query and return all rows as dictionaries."""
        connection: Optional[sqlite3.Connection] = None
        try:
            connection = self.connect()
            rows = connection.execute(sql, tuple(params)).fetchall()
            return [_row_to_dict(row) for row in rows]
        except sqlite3.Error as exc:
            raise _translate_sqlite_error(exc) from exc
        finally:
            if connection is not None:
                connection.close()

    def one(self, sql: str, params: Iterable[Any] = ()) -> Optional[Dict[str, Any]]:
        """Execute an application-owned query and return at most one dictionary row."""
        connection: Optional[sqlite3.Connection] = None
        try:
            connection = self.connect()
            row = connection.execute(sql, tuple(params)).fetchone()
            return _row_to_dict(row) if row else None
        except sqlite3.Error as exc:
            raise _translate_sqlite_error(exc) from exc
        finally:
            if connection is not None:
                connection.close()
