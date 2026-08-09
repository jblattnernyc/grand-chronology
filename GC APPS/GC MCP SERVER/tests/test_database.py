from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from gc_mcp_server.database import ReadOnlyIndexDatabase
from gc_mcp_server.errors import IndexDatabaseError


class _FakeRow:
    def __init__(self, **values: object):
        self.values = values

    def keys(self) -> list[str]:
        return list(self.values)

    def __getitem__(self, key: str) -> object:
        return self.values[key]


class _FakeCursor:
    def __init__(self, rows: list[_FakeRow]):
        self.rows = rows

    def fetchall(self) -> list[_FakeRow]:
        return self.rows

    def fetchone(self) -> _FakeRow | None:
        return self.rows[0] if self.rows else None


class _FakeConnection:
    def __init__(
        self,
        *,
        fail_query: bool = False,
        fail_pragma: bool = False,
        fail_schema_validation: bool = False,
    ):
        self.fail_query = fail_query
        self.fail_pragma = fail_pragma
        self.fail_schema_validation = fail_schema_validation
        self.closed = False
        self.row_factory: object = None
        self.executed_sql: list[str] = []

    def execute(self, sql: str, params: tuple[object, ...] = ()) -> _FakeCursor:
        self.executed_sql.append(sql)
        if sql == "PRAGMA schema_version;" and self.fail_schema_validation:
            raise sqlite3.DatabaseError("synthetic schema validation failure")
        if sql.startswith("PRAGMA"):
            if self.fail_pragma:
                raise sqlite3.OperationalError("synthetic pragma failure")
            return _FakeCursor([])
        if self.fail_query:
            raise sqlite3.OperationalError("synthetic query failure")
        return _FakeCursor([_FakeRow(value=params[0] if params else "ok")])

    def close(self) -> None:
        self.closed = True


class ReadOnlyIndexDatabaseTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.db_path = self.root / "database with spaces.sqlite"
        connection = sqlite3.connect(self.db_path)
        connection.execute("CREATE TABLE samples (id INTEGER PRIMARY KEY, value TEXT NOT NULL)")
        connection.execute("INSERT INTO samples(value) VALUES (?)", ("alpha",))
        connection.commit()
        connection.close()
        self.database = ReadOnlyIndexDatabase(self.db_path)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def assert_sqlite_diagnostics_translated(self, error: IndexDatabaseError) -> None:
        cause = error.__cause__
        self.assertIsInstance(cause, sqlite3.Error)
        assert isinstance(cause, sqlite3.Error)
        self.assertEqual(
            error.sqlite_error_name,
            getattr(cause, "sqlite_errorname", None),
        )
        self.assertEqual(
            error.sqlite_error_code,
            getattr(cause, "sqlite_errorcode", None),
        )

    def test_file_uri_and_connection_are_read_only_and_query_only(self) -> None:
        self.assertTrue(self.database.file_uri.startswith("file:"))
        self.assertIn("database%20with%20spaces.sqlite", self.database.file_uri)
        self.assertTrue(self.database.file_uri.endswith("?mode=ro"))

        connection = self.database.connect()
        try:
            self.assertIs(connection.row_factory, sqlite3.Row)
            query_only = connection.execute("PRAGMA query_only;").fetchone()[0]
            self.assertEqual(query_only, 1)
            with self.assertRaises(sqlite3.OperationalError):
                connection.execute("INSERT INTO samples(value) VALUES ('forbidden')")
        finally:
            connection.close()

    def test_parameterized_single_and_multirow_reads_succeed(self) -> None:
        row = self.database.one("SELECT id, value FROM samples WHERE value = ?", ["alpha"])
        rows = self.database.all("SELECT id, value FROM samples WHERE value = ?", ["alpha"])

        self.assertEqual(row, {"id": 1, "value": "alpha"})
        self.assertEqual(rows, [{"id": 1, "value": "alpha"}])
        self.assertIsNone(
            self.database.one("SELECT id, value FROM samples WHERE value = ?", ["alpha' OR 1=1 --"])
        )

    def test_connections_close_after_success_and_query_failure(self) -> None:
        successful = _FakeConnection()
        with mock.patch(
            "gc_mcp_server.database.sqlite3.connect",
            return_value=successful,
        ) as connect:
            self.assertEqual(self.database.all("SELECT ?", ["value"]), [{"value": "value"}])
        connect.assert_called_once_with(self.database.file_uri, uri=True)
        self.assertTrue(successful.closed)

        failing = _FakeConnection(fail_query=True)
        with mock.patch("gc_mcp_server.database.sqlite3.connect", return_value=failing):
            with self.assertRaisesRegex(IndexDatabaseError, "synthetic query failure"):
                self.database.all("SELECT value FROM samples")
        self.assertTrue(failing.closed)

    def test_connection_closes_if_query_only_configuration_fails(self) -> None:
        failing = _FakeConnection(fail_pragma=True)
        with mock.patch("gc_mcp_server.database.sqlite3.connect", return_value=failing):
            with self.assertRaisesRegex(IndexDatabaseError, "synthetic pragma failure"):
                self.database.connect()
        self.assertTrue(failing.closed)

    def test_connection_validates_schema_readability_and_closes_on_failure(self) -> None:
        failing = _FakeConnection(fail_schema_validation=True)
        with mock.patch("gc_mcp_server.database.sqlite3.connect", return_value=failing):
            with self.assertRaisesRegex(IndexDatabaseError, "synthetic schema validation failure"):
                self.database.connect()

        self.assertEqual(
            failing.executed_sql,
            ["PRAGMA query_only = ON;", "PRAGMA schema_version;"],
        )
        self.assertTrue(failing.closed)

    def test_sqlite_diagnostics_survive_error_translation(self) -> None:
        with self.assertRaises(IndexDatabaseError) as context:
            self.database.all("SELECT value FROM missing_table")

        self.assert_sqlite_diagnostics_translated(context.exception)
        if context.exception.sqlite_error_name is not None:
            self.assertEqual(context.exception.sqlite_error_name, "SQLITE_ERROR")
            self.assertEqual(context.exception.sqlite_error_code, 1)

    def test_missing_and_invalid_databases_use_established_error_type(self) -> None:
        with self.assertRaisesRegex(IndexDatabaseError, "SQLite index database not found"):
            ReadOnlyIndexDatabase(self.root / "missing.sqlite").all("SELECT 1")

        invalid_path = self.root / "invalid.sqlite"
        invalid_path.write_text("not a SQLite database", encoding="utf-8")
        with self.assertRaises(IndexDatabaseError) as context:
            ReadOnlyIndexDatabase(invalid_path).all("SELECT 1")
        self.assert_sqlite_diagnostics_translated(context.exception)
        if context.exception.sqlite_error_name is not None:
            self.assertEqual(context.exception.sqlite_error_name, "SQLITE_NOTADB")
            self.assertEqual(context.exception.sqlite_error_code, 26)


if __name__ == "__main__":
    unittest.main()
