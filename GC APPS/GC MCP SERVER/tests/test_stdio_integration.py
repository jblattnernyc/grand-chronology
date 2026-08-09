from __future__ import annotations

import asyncio
import importlib.util
import json
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path


MCP_AVAILABLE = importlib.util.find_spec("mcp") is not None
PROJECT_ROOT = Path(__file__).resolve().parents[3]
APP_DIR = Path(__file__).resolve().parents[1]
ENTRY_PATH = APP_DIR / "run_gc_mcp_server.py"
SCHEMA_PATH = PROJECT_ROOT / "GC TEXT FILES" / "GC INDEX" / "gc_schema.sql"


@unittest.skipUnless(MCP_AVAILABLE, "mcp package is not installed")
class StdioIntegrationTests(unittest.TestCase):
    def test_stdio_initialize_list_and_read_only_metadata_call(self) -> None:
        asyncio.run(self._exercise_stdio_server())

    async def _exercise_stdio_server(self) -> None:
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        from mcp.types import TextResourceContents
        from pydantic import AnyUrl

        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)
            db_path = project_root / "GC TEXT FILES" / "GC INDEX" / "gc_text_files.sqlite"
            db_path.parent.mkdir(parents=True)
            conn = sqlite3.connect(db_path)
            conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
            conn.execute("INSERT INTO index_metadata(key, value) VALUES (?, ?)", ("test_marker", "stdio"))
            conn.commit()
            conn.close()

            env = os.environ.copy()
            env["GC_MCP_PROJECT_ROOT"] = str(project_root)
            env["GC_MCP_INDEX_DB"] = str(db_path)
            parameters = StdioServerParameters(
                command=sys.executable,
                args=[str(ENTRY_PATH)],
                env=env,
                cwd=APP_DIR,
            )
            async with stdio_client(parameters) as streams:
                async with ClientSession(*streams) as session:
                    await session.initialize()
                    tools = await session.list_tools()
                    self.assertEqual(len(tools.tools), 14)
                    resources = await session.list_resources()
                    self.assertEqual(len(resources.resources), 6)
                    server_info_result = await session.read_resource(AnyUrl("gc://server/info"))
                    server_info_content = server_info_result.contents[0]
                    self.assertIsInstance(server_info_content, TextResourceContents)
                    assert isinstance(server_info_content, TextResourceContents)
                    server_info = json.loads(server_info_content.text)
                    result = await session.call_tool("gc_get_index_metadata", {})

            self.assertEqual(server_info["component_version"], "0.4.1")
            self.assertEqual(server_info["transport"], "stdio")
            self.assertEqual(server_info["access_mode"], "read_only")
            self.assertFalse(result.isError)
            payload = result.structuredContent
            if payload is None:
                payload = json.loads(getattr(result.content[0], "text"))
            elif "result" in payload:
                payload = payload["result"]
            self.assertEqual(payload["test_marker"], "stdio")
            self.assertEqual(payload["access_mode"], "read_only")


if __name__ == "__main__":
    unittest.main()
