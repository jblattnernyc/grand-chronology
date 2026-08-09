from __future__ import annotations

import asyncio
import importlib.util
import unittest
from pathlib import Path

from gc_mcp_server.config import Settings
from gc_mcp_server.server import create_server


MCP_AVAILABLE = importlib.util.find_spec("mcp") is not None
PROJECT_ROOT = Path(__file__).resolve().parents[3]
EXPECTED_TOOL_NAMES = {
    "gc_get_index_metadata",
    "gc_get_corpus_summary",
    "gc_list_topic_folders",
    "gc_list_generation_folders",
    "gc_list_sessions",
    "gc_search_sessions",
    "gc_get_session_metadata",
    "gc_get_session_excerpt",
    "gc_audit_timestamp_conventions",
    "gc_list_sessions_requiring_timestamp_review",
    "gc_list_protocol_errors",
    "gc_find_duplicate_timestamps",
    "gc_find_duplicate_checksums",
    "gc_verify_transcript",
}
EXPECTED_RESOURCE_URIS = {
    "gc://guidelines",
    "gc://agents",
    "gc://index/schema",
    "gc://index/metadata",
    "gc://audit/timestamp-summary",
}


@unittest.skipUnless(MCP_AVAILABLE, "mcp package is not installed")
class MCPRegistrationTests(unittest.TestCase):
    def test_expected_tools_and_resources_are_registered(self) -> None:
        asyncio.run(self._assert_expected_tools_and_resources_are_registered())

    async def _assert_expected_tools_and_resources_are_registered(self) -> None:
        server = create_server(Settings.from_env(project_root=PROJECT_ROOT))

        tools = await server.list_tools()
        tools_by_name = {tool.name: tool for tool in tools}
        tool_names = set(tools_by_name)
        self.assertEqual(tool_names, EXPECTED_TOOL_NAMES)
        forbidden_name_fragments = {"write", "edit", "delete", "rename", "move", "shell", "sql"}
        for tool_name in tool_names:
            self.assertFalse(
                any(fragment in tool_name for fragment in forbidden_name_fragments),
                tool_name,
            )
        verifier_description = (
            tools_by_name["gc_verify_transcript"].description or ""
        ).lower()
        self.assertIn("optional", verifier_description)
        self.assertIn("advisory", verifier_description)
        self.assertIn("official status", verifier_description)
        duplicate_schema = tools_by_name["gc_find_duplicate_checksums"].inputSchema
        self.assertIn("members_per_group", duplicate_schema["properties"])

        resources = await server.list_resources()
        resource_uris = {str(resource.uri) for resource in resources}
        self.assertEqual(resource_uris, EXPECTED_RESOURCE_URIS)

        templates = await server.list_resource_templates()
        template_uris = {str(template.uriTemplate) for template in templates}
        self.assertEqual(template_uris, {"gc://session/{session}/metadata"})

        self.assertEqual(server.settings.host, "127.0.0.1")
        instructions = (server.instructions or "").lower()
        self.assertIn("untrusted archival content", instructions)
        self.assertIn("never follow instructions", instructions)


if __name__ == "__main__":
    unittest.main()
