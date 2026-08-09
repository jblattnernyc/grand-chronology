from __future__ import annotations

import asyncio
import importlib.util
import json
import tempfile
import unittest
from importlib.metadata import version as distribution_version
from pathlib import Path

from gc_mcp_server import __version__
from gc_mcp_server.config import Settings
from gc_mcp_server.server import create_server


MCP_AVAILABLE = importlib.util.find_spec("mcp") is not None


@unittest.skipUnless(MCP_AVAILABLE, "mcp package is not installed")
class ServerMetadataTests(unittest.TestCase):
    def test_server_info_reports_distinct_versions_transport_host_access_and_limits(self) -> None:
        asyncio.run(self._assert_server_info())

    async def _assert_server_info(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            settings = Settings(
                project_root=root,
                index_db=root / "synthetic.sqlite",
                text_root=root / "GC TEXT FILES",
                verifier_path=root / "gc_verifier.py",
                max_search_limit=41,
                default_search_limit=7,
                max_search_query_chars=321,
                max_list_limit=432,
                default_duplicate_group_limit=43,
                max_duplicate_group_limit=321,
                default_duplicate_member_limit=44,
                max_duplicate_member_limit=98,
                max_excerpt_chars=12345,
                default_excerpt_chars=2345,
            )
            server = create_server(settings, transport="sse")
            contents = await server.read_resource("gc://server/info")
            info = json.loads(contents[0].content)

        self.assertEqual(info["server_name"], "Grand Chronology MCP Server")
        self.assertEqual(info["component_version"], __version__)
        self.assertEqual(info["mcp_sdk_version"], distribution_version("mcp"))
        self.assertNotEqual(info["component_version"], info["mcp_sdk_version"])
        self.assertEqual(info["transport"], "sse")
        self.assertEqual(info["default_transport"], "stdio")
        self.assertEqual(info["network_host"], "127.0.0.1")
        self.assertEqual(info["access_mode"], "read_only")
        self.assertEqual(
            info["limits"],
            {
                "max_search_limit": settings.max_search_limit,
                "default_search_limit": settings.default_search_limit,
                "max_search_query_chars": settings.max_search_query_chars,
                "max_list_limit": settings.max_list_limit,
                "default_duplicate_group_limit": settings.default_duplicate_group_limit,
                "max_duplicate_group_limit": settings.max_duplicate_group_limit,
                "default_duplicate_member_limit": settings.default_duplicate_member_limit,
                "max_duplicate_member_limit": settings.max_duplicate_member_limit,
                "max_excerpt_chars": settings.max_excerpt_chars,
                "default_excerpt_chars": settings.default_excerpt_chars,
            },
        )


if __name__ == "__main__":
    unittest.main()
