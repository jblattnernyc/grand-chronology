#!/usr/bin/env python3
"""Phase 15 tests for the Autorunner MCP control-plane scaffold."""

from __future__ import annotations

import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


AUTORUNNER_ROOT = Path(__file__).resolve().parent
DEV_ROOT = AUTORUNNER_ROOT / "dev"
if str(DEV_ROOT) not in sys.path:
    sys.path.insert(0, str(DEV_ROOT))

from gc_autorunner_mcp import server, tools
from gc_autorunner_mcp.policies import Phase15PolicyError


class Phase15AutorunnerMcpPolicyTests(unittest.TestCase):
    def test_tool_list_is_read_only_and_non_submitting(self) -> None:
        names = {definition["name"] for definition in tools.tools_list()}

        self.assertIn("autorunner_status", names)
        self.assertIn("phase14_stage2e_scaffold_check", names)
        self.assertIn("archive_immutability_check", names)
        self.assertNotIn("submit_prompt", names)
        self.assertNotIn("advance_state", names)

        prohibited_fragments = ("submit", "send", "enter", "advance", "complete", "prompt_35")
        for name in names:
            self.assertFalse(any(fragment in name for fragment in prohibited_fragments), name)

    def test_unknown_or_mutating_tool_names_are_refused(self) -> None:
        with self.assertRaises(Phase15PolicyError):
            tools.call_tool("submit_prompt", {})
        with self.assertRaises(Phase15PolicyError):
            tools.call_tool("advance_state", {})
        with self.assertRaises(Phase15PolicyError):
            tools.call_tool("unknown_readonly_tool", {})

    def test_provider_status_reports_configuration_without_revealing_value_or_invoking_provider(self) -> None:
        with patch.dict(
            os.environ,
            {
                tools.PHASE14_PROMPT_PRESENCE_BRIDGE_ENV: "bridge_mod:bridge",
                tools.PHASE14_STAGE2E_OBSERVER_ENV: "observer_mod:observe",
                tools.PHASE14_PROVIDER_ENV: "secret_provider_module:observe",
            },
            clear=False,
        ):
            result = tools.call_tool("phase14_provider_status", {})

        self.assertTrue(result["prompt_presence_bridge_configured"])
        self.assertTrue(result["stage2e_observer_configured"])
        self.assertTrue(result["official_extension_provider_configured"])
        self.assertFalse(result["provider_value_returned"])
        self.assertNotIn("secret_provider_module", json.dumps(result))
        self.assertFalse(result["codex_chrome_extension_invoked"])
        self.assertFalse(result["live_provider_invoked"])

    def test_archive_immutability_check_is_bounded_to_gc_text_files(self) -> None:
        result = tools.call_tool("archive_immutability_check", {"since": "2999-01-01T00:00:00"})

        self.assertTrue(result["archive_immutable"])
        self.assertEqual(result["modified_files"], [])
        self.assertIn("GC TEXT FILES", result["gc_text_files_root"])
        self.assertFalse(result["state_mutated"])
        self.assertFalse(result["prompt_submitted"])
        self.assertFalse(result["prompt_35_involved"])

    def test_local_validation_refuses_unlisted_suite(self) -> None:
        with self.assertRaises(Phase15PolicyError):
            tools.call_tool("local_validation", {"suite": "rm_rf"})


class Phase15AutorunnerMcpServerTests(unittest.TestCase):
    def test_initialize_and_tools_list_follow_mcp_shape(self) -> None:
        init_response = server.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        tools_response = server.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})

        self.assertIsNotNone(init_response)
        self.assertEqual(init_response["result"]["serverInfo"]["name"], "grand-chronology-autorunner-mcp")
        self.assertIn("read-only", init_response["result"]["instructions"])

        self.assertIsNotNone(tools_response)
        tool_names = {item["name"] for item in tools_response["result"]["tools"]}
        self.assertIn("phase14_provider_status", tool_names)
        self.assertIn("local_validation", tool_names)

    def test_tools_call_returns_json_text_content(self) -> None:
        response = server.handle_request(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "phase14_provider_status", "arguments": {}},
            }
        )

        self.assertIsNotNone(response)
        self.assertFalse(response["result"]["isError"])
        text = response["result"]["content"][0]["text"]
        result = json.loads(text)
        self.assertEqual(result["tool"], "phase14_provider_status")
        self.assertFalse(result["prompt_submitted"])

    def test_server_returns_tool_error_for_prohibited_tool_name(self) -> None:
        response = server.handle_request(
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "submit_prompt", "arguments": {}},
            }
        )

        self.assertIsNotNone(response)
        self.assertTrue(response["result"]["isError"])
        self.assertIn("Refusing prohibited Phase 15 tool name", response["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
