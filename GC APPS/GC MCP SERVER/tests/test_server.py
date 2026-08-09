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


class ServerMainTests(unittest.TestCase):
    def test_stdio_is_default_and_keyboard_interrupt_is_clean(self) -> None:
        with (
            mock.patch.object(sys, "argv", ["run_gc_mcp_server.py"]),
            mock.patch.object(server, "create_server", return_value=_InterruptingServer()),
        ):
            self.assertEqual(server.main(), 0)


if __name__ == "__main__":
    unittest.main()
