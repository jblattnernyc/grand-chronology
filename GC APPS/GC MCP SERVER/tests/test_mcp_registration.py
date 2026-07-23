from __future__ import annotations

import importlib.util
import asyncio
import unittest
from pathlib import Path

from gc_mcp_server.config import Settings
from gc_mcp_server.server import create_server


MCP_AVAILABLE = importlib.util.find_spec("mcp") is not None
PROJECT_ROOT = Path(__file__).resolve().parents[3]


@unittest.skipUnless(MCP_AVAILABLE, "mcp package is not installed")
class MCPRegistrationTests(unittest.TestCase):
    def test_expected_tools_and_resources_are_registered(self) -> None:
        asyncio.run(self._assert_expected_tools_and_resources_are_registered())

    async def _assert_expected_tools_and_resources_are_registered(self) -> None:
        server = create_server(Settings.from_env(project_root=PROJECT_ROOT))

        tools = await server.list_tools()
        tools_by_name = {tool.name: tool for tool in tools}
        tool_names = set(tools_by_name)
        self.assertEqual(len(tool_names), 14)
        self.assertIn("gc_search_sessions", tool_names)
        self.assertIn("gc_get_session_excerpt", tool_names)
        self.assertIn("gc_verify_transcript", tool_names)
        verifier_description = (
            tools_by_name["gc_verify_transcript"].description or ""
        ).lower()
        self.assertIn("optional", verifier_description)
        self.assertIn("advisory", verifier_description)
        self.assertIn("official status", verifier_description)

        resources = await server.list_resources()
        resource_uris = {str(resource.uri) for resource in resources}
        self.assertIn("gc://guidelines", resource_uris)
        self.assertIn("gc://index/schema", resource_uris)
        self.assertIn("gc://audit/timestamp-summary", resource_uris)

        templates = await server.list_resource_templates()
        template_uris = {str(template.uriTemplate) for template in templates}
        self.assertEqual(template_uris, {"gc://session/{session}/metadata"})


if __name__ == "__main__":
    unittest.main()
