from __future__ import annotations

import sys
import unittest
from unittest import mock

from gc_mcp_server import server


class _InterruptingServer:
    def run(self, *, transport: str) -> None:
        if transport != "stdio":
            raise AssertionError(f"Unexpected transport: {transport}")
        raise KeyboardInterrupt


class _RecordingServer:
    def __init__(self) -> None:
        self.transport: str | None = None

    def run(self, *, transport: str) -> None:
        self.transport = transport


class ServerMainTests(unittest.TestCase):
    def test_stdio_is_default_and_keyboard_interrupt_is_clean(self) -> None:
        with (
            mock.patch.object(sys, "argv", ["run_gc_mcp_server.py"]),
            mock.patch.object(
                server,
                "create_server",
                return_value=_InterruptingServer(),
            ) as create_server,
        ):
            self.assertEqual(server.main(), 0)
        self.assertEqual(create_server.call_args.kwargs, {"transport": "stdio"})

    def test_explicit_transport_is_passed_to_create_server_and_run(self) -> None:
        recording_server = _RecordingServer()
        with (
            mock.patch.object(
                sys,
                "argv",
                ["run_gc_mcp_server.py", "--transport", "streamable-http"],
            ),
            mock.patch.object(
                server,
                "create_server",
                return_value=recording_server,
            ) as create_server,
        ):
            self.assertEqual(server.main(), 0)
        self.assertEqual(recording_server.transport, "streamable-http")
        self.assertEqual(
            create_server.call_args.kwargs,
            {"transport": "streamable-http"},
        )


if __name__ == "__main__":
    unittest.main()
