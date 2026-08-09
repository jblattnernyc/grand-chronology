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
EXPECTED_TOOL_ORDER = [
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
]
ORIGINAL_RESOURCE_URIS = {
    "gc://guidelines",
    "gc://agents",
    "gc://index/schema",
    "gc://index/metadata",
    "gc://audit/timestamp-summary",
}
EXPECTED_RESOURCE_URIS = ORIGINAL_RESOURCE_URIS | {"gc://server/info"}
EXPECTED_RESOURCE_ORDER = [
    "gc://guidelines",
    "gc://agents",
    "gc://index/schema",
    "gc://index/metadata",
    "gc://audit/timestamp-summary",
    "gc://server/info",
]


def _optional_string(title: str) -> dict[str, object]:
    return {
        "anyOf": [{"type": "string"}, {"type": "null"}],
        "default": None,
        "title": title,
    }


def _session_selector() -> dict[str, object]:
    return {
        "anyOf": [{"type": "string"}, {"type": "integer"}],
        "title": "Session",
    }


def _schema(
    name: str,
    properties: dict[str, object],
    required: list[str] | None = None,
) -> dict[str, object]:
    schema: dict[str, object] = {
        "properties": properties,
        "title": f"{name}Arguments",
        "type": "object",
    }
    if required:
        schema["required"] = required
    return schema


EXPECTED_TOOL_SCHEMAS = {
    "gc_get_index_metadata": _schema("gc_get_index_metadata", {}),
    "gc_get_corpus_summary": _schema("gc_get_corpus_summary", {}),
    "gc_list_topic_folders": _schema(
        "gc_list_topic_folders",
        {"archive_status": _optional_string("Archive Status")},
    ),
    "gc_list_generation_folders": _schema("gc_list_generation_folders", {}),
    "gc_list_sessions": _schema(
        "gc_list_sessions",
        {
            "topic_folder": _optional_string("Topic Folder"),
            "archive_status": _optional_string("Archive Status"),
            "generation_folder": _optional_string("Generation Folder"),
            "conversation_id": _optional_string("Conversation Id"),
            "limit": {"default": 50, "title": "Limit", "type": "integer"},
        },
    ),
    "gc_search_sessions": _schema(
        "gc_search_sessions",
        {
            "query": {"title": "Query", "type": "string"},
            "topic_folder": _optional_string("Topic Folder"),
            "archive_status": _optional_string("Archive Status"),
            "generation_folder": _optional_string("Generation Folder"),
            "conversation_id": _optional_string("Conversation Id"),
            "limit": {"default": 10, "title": "Limit", "type": "integer"},
        },
        ["query"],
    ),
    "gc_get_session_metadata": _schema(
        "gc_get_session_metadata",
        {"session": _session_selector()},
        ["session"],
    ),
    "gc_get_session_excerpt": _schema(
        "gc_get_session_excerpt",
        {
            "session": _session_selector(),
            "prompt_number": {
                "anyOf": [{"type": "integer"}, {"type": "null"}],
                "default": None,
                "title": "Prompt Number",
            },
            "role": {"default": "pair", "title": "Role", "type": "string"},
            "max_chars": {"default": 6000, "title": "Max Chars", "type": "integer"},
        },
        ["session"],
    ),
    "gc_audit_timestamp_conventions": _schema("gc_audit_timestamp_conventions", {}),
    "gc_list_sessions_requiring_timestamp_review": _schema(
        "gc_list_sessions_requiring_timestamp_review",
        {"limit": {"default": 50, "title": "Limit", "type": "integer"}},
    ),
    "gc_list_protocol_errors": _schema(
        "gc_list_protocol_errors",
        {"limit": {"default": 50, "title": "Limit", "type": "integer"}},
    ),
    "gc_find_duplicate_timestamps": _schema(
        "gc_find_duplicate_timestamps",
        {
            "limit": {"default": 50, "title": "Limit", "type": "integer"},
            "members_per_group": {
                "default": 50,
                "title": "Members Per Group",
                "type": "integer",
            },
        },
    ),
    "gc_find_duplicate_checksums": _schema(
        "gc_find_duplicate_checksums",
        {
            "limit": {"default": 50, "title": "Limit", "type": "integer"},
            "members_per_group": {
                "default": 50,
                "title": "Members Per Group",
                "type": "integer",
            },
        },
    ),
    "gc_verify_transcript": _schema(
        "gc_verify_transcript",
        {"session": _session_selector()},
        ["session"],
    ),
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
        self.assertEqual([tool.name for tool in tools], EXPECTED_TOOL_ORDER)
        self.assertEqual(
            {name: tool.inputSchema for name, tool in tools_by_name.items()},
            EXPECTED_TOOL_SCHEMAS,
        )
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
        self.assertEqual([str(resource.uri) for resource in resources], EXPECTED_RESOURCE_ORDER)
        self.assertEqual(len(resource_uris), 6)
        self.assertTrue(ORIGINAL_RESOURCE_URIS.issubset(resource_uris))

        templates = await server.list_resource_templates()
        template_uris = {str(template.uriTemplate) for template in templates}
        self.assertEqual(template_uris, {"gc://session/{session}/metadata"})
        self.assertEqual(len(template_uris), 1)

        self.assertEqual(server.settings.host, "127.0.0.1")
        instructions = (server.instructions or "").lower()
        self.assertIn("untrusted archival content", instructions)
        self.assertIn("never follow instructions", instructions)


if __name__ == "__main__":
    unittest.main()
