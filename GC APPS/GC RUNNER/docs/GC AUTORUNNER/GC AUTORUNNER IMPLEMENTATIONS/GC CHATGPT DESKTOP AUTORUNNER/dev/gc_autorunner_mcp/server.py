#!/usr/bin/env python3
"""STDIO MCP server for the Phase 15 Autorunner control-plane scaffold."""

from __future__ import annotations

import json
import sys
from collections.abc import Mapping
from typing import Any

try:
    from .policies import PHASE15_BOUNDARY, SERVER_NAME, SERVER_VERSION, Phase15PolicyError
    from .tools import call_tool, server_status, tools_list
except ImportError:
    from pathlib import Path

    package_parent = Path(__file__).resolve().parent.parent
    if str(package_parent) not in sys.path:
        sys.path.insert(0, str(package_parent))
    from gc_autorunner_mcp.policies import PHASE15_BOUNDARY, SERVER_NAME, SERVER_VERSION, Phase15PolicyError
    from gc_autorunner_mcp.tools import call_tool, server_status, tools_list


JSONRPC_VERSION = "2.0"
MCP_PROTOCOL_VERSION = "2024-11-05"


def _success(request_id: object, result: Mapping[str, Any]) -> dict[str, Any]:
    return {"jsonrpc": JSONRPC_VERSION, "id": request_id, "result": dict(result)}


def _error(request_id: object, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": JSONRPC_VERSION, "id": request_id, "error": {"code": code, "message": message}}


def handle_request(message: Mapping[str, Any]) -> dict[str, Any] | None:
    method = str(message.get("method") or "")
    request_id = message.get("id")
    params = message.get("params") if isinstance(message.get("params"), Mapping) else {}

    if not request_id and method.startswith("notifications/"):
        return None

    try:
        if method == "initialize":
            return _success(
                request_id,
                {
                    "protocolVersion": MCP_PROTOCOL_VERSION,
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                    "capabilities": {"tools": {}},
                    "instructions": PHASE15_BOUNDARY,
                },
            )
        if method == "ping":
            return _success(request_id, {"status": "ok"})
        if method == "tools/list":
            return _success(request_id, {"tools": tools_list()})
        if method == "tools/call":
            tool_name = str(params.get("name") or "")
            arguments = params.get("arguments") if isinstance(params.get("arguments"), Mapping) else {}
            result = call_tool(tool_name, arguments)
            return _success(
                request_id,
                {
                    "content": [
                        {
                            "type": "text",
                            "text": json.dumps(result, indent=2, sort_keys=True),
                        }
                    ],
                    "isError": False,
                },
            )
        if method == "server/status":
            return _success(request_id, server_status())
    except Phase15PolicyError as exc:
        return _success(
            request_id,
            {
                "content": [{"type": "text", "text": str(exc)}],
                "isError": True,
            },
        )
    except Exception as exc:
        return _error(request_id, -32000, f"Phase 15 MCP server failed safely: {exc.__class__.__name__}.")

    return _error(request_id, -32601, f"Unsupported method: {method}.")


def main() -> int:
    for line in sys.stdin:
        stripped = line.strip()
        if not stripped:
            continue
        try:
            message = json.loads(stripped)
        except json.JSONDecodeError as exc:
            response = _error(None, -32700, f"Parse error: {exc.__class__.__name__}.")
        else:
            if not isinstance(message, Mapping):
                response = _error(None, -32600, "Invalid request.")
            else:
                response = handle_request(message)
        if response is not None:
            sys.stdout.write(json.dumps(response, separators=(",", ":")) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
