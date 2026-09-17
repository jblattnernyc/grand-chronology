import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import unittest


INDEX_DIR = Path(__file__).resolve().parent
MAKEFILE = INDEX_DIR / "Makefile"
INSPECTION_TARGETS = (
    "integrity",
    "metadata",
    "count",
    "formats",
    "quality",
    "gaps",
    "timestamps",
    "recent",
    "duplicates",
    "duplicate-paths",
    "duplicate-timestamps",
    "queries",
)


class SQLiteReadOnlyMakefileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.make = shutil.which("make")
        cls.sqlite_cli = shutil.which("sqlite3")
        if cls.make is None or cls.sqlite_cli is None:
            raise unittest.SkipTest("make and sqlite3 are required")

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory(
            prefix="gc index read only fixtures "
        )
        self.temp_path = Path(self.temp_directory.name)
        self.database = self.temp_path / "catalog fixture.sqlite"
        self.queries = self.temp_path / "saved queries.sql"
        self.argument_log = self.temp_path / "sqlite arguments.jsonl"
        self.sqlite_wrapper = self.temp_path / "sqlite wrapper"
        self.sqlite_wrapper.write_text(
            "#!/usr/bin/env python3\n"
            "import json\n"
            "import os\n"
            "import sys\n"
            "with open(os.environ['SQLITE_ARGUMENT_LOG'], 'a', encoding='utf-8') as log:\n"
            "    log.write(json.dumps(sys.argv[1:]) + '\\n')\n"
            "sqlite_cli = os.environ['REAL_SQLITE']\n"
            "os.execv(sqlite_cli, [sqlite_cli, *sys.argv[1:]])\n",
            encoding="utf-8",
        )
        self.sqlite_wrapper.chmod(0o755)
        self.queries.write_text(
            "SELECT 'fixture' AS saved_query_result;\n", encoding="utf-8"
        )

    def tearDown(self):
        self.temp_directory.cleanup()

    def create_catalog(self):
        connection = sqlite3.connect(self.database)
        try:
            connection.executescript(
                """
                CREATE TABLE index_metadata (key TEXT, value TEXT);
                INSERT INTO index_metadata VALUES ('schema_version', 'fixture');

                CREATE TABLE sessions (
                    id INTEGER PRIMARY KEY,
                    generation_folder TEXT,
                    topic_folder TEXT,
                    session_date TEXT,
                    topic TEXT,
                    ai_generated_title TEXT,
                    filename TEXT,
                    timestamp_iso8601 TEXT,
                    source_format TEXT,
                    file_extension TEXT,
                    metadata_quality TEXT,
                    notes TEXT,
                    timestamp_convention TEXT,
                    timestamp_convention_status TEXT,
                    timestamp_consistency_status TEXT,
                    current_convention_status TEXT,
                    timestamp_iso_precision TEXT,
                    timestamp_timezone_abbrev TEXT,
                    timestamp_utc_offset TEXT,
                    timestamp_closing_request_present INTEGER,
                    sha256 TEXT,
                    relative_path TEXT
                );

                INSERT INTO sessions VALUES (
                    1,
                    'GC GPT-5.6',
                    'GC TEST',
                    '2026-08-31',
                    'Fixture Topic',
                    'Fixture Title',
                    'fixture.md',
                    '2026-08-31T12:00:00Z',
                    'markdown',
                    '.md',
                    'complete',
                    '',
                    'current',
                    'current',
                    'offset_consistent',
                    'current',
                    'seconds',
                    'EDT',
                    '-0400',
                    1,
                    'fixture-sha256',
                    'GC GPT-5.6/GC TEST/fixture.md'
                );

                INSERT INTO sessions VALUES (
                    2,
                    'GC GPT-5.6',
                    'GC TEST',
                    '2026-08-31',
                    'Second Fixture Topic',
                    'Second Fixture Title',
                    'second fixture.md',
                    '2026-08-31T12:00:00Z',
                    'markdown',
                    '.md',
                    'partial',
                    'fixture gap',
                    'current',
                    'current',
                    'offset_consistent',
                    'current',
                    'seconds',
                    'EDT',
                    '-0400',
                    1,
                    'fixture-sha256',
                    'GC GPT-5.6/GC TEST/second fixture.md'
                );
                """
            )
            connection.commit()
        finally:
            connection.close()

    def run_make(self, target, *, database=None, queries=None):
        database = database or self.database
        queries = queries or self.queries
        environment = os.environ.copy()
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        environment["SQLITE_ARGUMENT_LOG"] = str(self.argument_log)
        environment["REAL_SQLITE"] = self.sqlite_cli
        return subprocess.run(
            [
                self.make,
                "-f",
                str(MAKEFILE),
                f"DB={database}",
                f"QUERIES={queries}",
                f"SQLITE={self.sqlite_wrapper}",
                target,
            ],
            cwd=self.temp_path,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )

    def logged_arguments(self):
        if not self.argument_log.exists():
            return []
        return [
            json.loads(line)
            for line in self.argument_log.read_text(encoding="utf-8").splitlines()
        ]

    def database_digest(self):
        return hashlib.sha256(self.database.read_bytes()).hexdigest()

    def assert_no_sqlite_sidecars(self):
        sidecars = list(self.temp_path.glob(f"{self.database.name}-*"))
        self.assertEqual(sidecars, [])

    def test_missing_catalogs_fail_without_creation_for_all_inspection_targets(self):
        for target in INSPECTION_TARGETS:
            with self.subTest(target=target):
                missing_database = self.temp_path / f"missing {target}.sqlite"
                result = self.run_make(target, database=missing_database)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("SQLite catalog does not exist", result.stderr)
                self.assertFalse(missing_database.exists())
        self.assertEqual(self.logged_arguments(), [])

    def test_all_inspection_targets_open_a_spaced_path_read_only_and_preserve_output(self):
        self.create_catalog()
        original_digest = self.database_digest()
        expected_output = {
            "integrity": "ok",
            "metadata": "schema_version",
            "count": "indexed_session_files",
            "formats": "file_extension",
            "quality": "metadata_quality",
            "gaps": "source_format",
            "timestamps": "timestamp_convention_status",
            "recent": "fixture.md",
            "duplicates": "sha256",
            "duplicate-paths": "relative_path",
            "duplicate-timestamps": "timestamp_iso8601",
            "queries": "saved_query_result",
        }

        self.assertIn(" ", str(self.database))
        for target in INSPECTION_TARGETS:
            with self.subTest(target=target):
                previous_call_count = len(self.logged_arguments())
                result = self.run_make(target)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(expected_output[target], result.stdout)
                self.assertNotIn("Generated SQLite catalog is present", result.stdout)
                arguments = self.logged_arguments()
                self.assertEqual(len(arguments), previous_call_count + 1)
                self.assertIn("-readonly", arguments[-1])
                self.assertIn(str(self.database), arguments[-1])
                self.assertEqual(self.database_digest(), original_digest)
                self.assert_no_sqlite_sidecars()

    def test_saved_queries_reject_writes(self):
        self.create_catalog()
        original_digest = self.database_digest()
        write_query = self.temp_path / "attempted write.sql"
        write_query.write_text(
            "CREATE TABLE forbidden_write (value TEXT);\n", encoding="utf-8"
        )

        result = self.run_make("queries", queries=write_query)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("readonly", result.stderr.lower())
        self.assertEqual(self.database_digest(), original_digest)
        self.assert_no_sqlite_sidecars()
        connection = sqlite3.connect(f"file:{self.database}?mode=ro", uri=True)
        try:
            table = connection.execute(
                "SELECT name FROM sqlite_master WHERE name = 'forbidden_write'"
            ).fetchone()
        finally:
            connection.close()
        self.assertIsNone(table)

    def test_validate_uses_all_seven_read_only_inspection_commands(self):
        self.create_catalog()
        original_digest = self.database_digest()

        result = self.run_make("validate")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ok", result.stdout)
        self.assertIn("schema_version", result.stdout)
        self.assertIn("indexed_session_files", result.stdout)
        arguments = self.logged_arguments()
        self.assertEqual(len(arguments), 7)
        for invocation in arguments:
            self.assertIn("-readonly", invocation)
            self.assertIn(str(self.database), invocation)
        self.assertEqual(self.database_digest(), original_digest)
        self.assert_no_sqlite_sidecars()


if __name__ == "__main__":
    unittest.main()
