"""Configuration discovery for the Grand Chronology MCP server."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


def discover_project_root() -> Path:
    """Find the Grand Chronology repository root from this package location."""
    env_root = os.environ.get("GC_MCP_PROJECT_ROOT")
    if env_root:
        return Path(env_root).expanduser().resolve()

    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "GC_GUIDELINES.md").is_file() and (parent / "GC TEXT FILES").is_dir():
            return parent

    raise RuntimeError("Could not discover the Grand Chronology project root.")


@dataclass(frozen=True)
class Settings:
    """Runtime settings for read-only archive access."""

    project_root: Path
    index_db: Path
    text_root: Path
    verifier_path: Path
    max_search_limit: int = 50
    default_search_limit: int = 10
    max_search_query_chars: int = 500
    max_list_limit: int = 500
    default_duplicate_group_limit: int = 50
    max_duplicate_group_limit: int = 500
    default_duplicate_member_limit: int = 50
    max_duplicate_member_limit: int = 100
    max_excerpt_chars: int = 20000
    default_excerpt_chars: int = 6000

    @classmethod
    def from_env(
        cls,
        project_root: Optional[Path] = None,
        index_db: Optional[Path] = None,
    ) -> "Settings":
        root = (project_root or discover_project_root()).expanduser().resolve()
        db_env = os.environ.get("GC_MCP_INDEX_DB")
        if index_db is not None:
            db = index_db
        elif db_env:
            db = Path(db_env).expanduser()
        else:
            db = root / "GC TEXT FILES" / "GC INDEX" / "gc_text_files.sqlite"
        db = db.resolve()

        return cls(
            project_root=root,
            index_db=db,
            text_root=root / "GC TEXT FILES",
            verifier_path=root / "GC APPS" / "GC VERIFIER" / "gc_verifier.py",
        )
