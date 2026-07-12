"""Project-specific exceptions for the Grand Chronology MCP server."""

from __future__ import annotations


class GCMCPError(RuntimeError):
    """Base exception for expected Grand Chronology MCP failures."""


class IndexDatabaseError(GCMCPError):
    """Raised when the SQLite index cannot be read safely."""


class SessionNotFoundError(GCMCPError):
    """Raised when a session selector does not identify an indexed session."""


class UnsupportedTranscriptError(GCMCPError):
    """Raised when a requested transcript operation is not supported."""
