"""Project-specific exceptions for the Grand Chronology MCP server."""

from __future__ import annotations


class GCMCPError(RuntimeError):
    """Base exception for expected Grand Chronology MCP failures."""


class IndexDatabaseError(GCMCPError):
    """Raised when the SQLite index cannot be read safely."""

    def __init__(
        self,
        message: str,
        *,
        sqlite_error_name: str | None = None,
        sqlite_error_code: int | None = None,
    ) -> None:
        super().__init__(message)
        self.sqlite_error_name = sqlite_error_name
        self.sqlite_error_code = sqlite_error_code


class SessionNotFoundError(GCMCPError):
    """Raised when a session selector does not identify an indexed session."""


class UnsupportedTranscriptError(GCMCPError):
    """Raised when a requested transcript operation is not supported."""
