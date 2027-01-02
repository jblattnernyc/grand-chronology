#!/usr/bin/env python3
"""Run an isolated recovery-clone validation of the canonical Git repository."""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, Mapping, Sequence
from urllib.parse import urlsplit

from check_git_repository import is_transcript_path


DEFAULT_REPOSITORY_URL = "https://github.com/jblattnernyc/grand-chronology.git"
DEFAULT_GITHUB_REPOSITORY = "jblattnernyc/grand-chronology"
DEFAULT_BRANCH = "main"
DEFAULT_WORKFLOW = "check.yml"
DATABASE_PATH = Path("GC TEXT FILES/GC INDEX/gc_text_files.sqlite")
ARCHIVE_PATH = Path("GC ARCHIVE")
HOOK_PATH = Path(".githooks/pre-push")
ZERO_OID = "0" * 40

EXCLUDED_CLONE_PATHS = (
    Path("GC PUBLIC EDITION"),
    DATABASE_PATH,
    Path("GC APPS/GC RUNNER/docs/Grand Chronology Runner v1 Builder"),
    Path("GC APPS/GC RUNNER/docs/Grand Chronology Runner v2 Builder"),
    Path("GC APPS/GC VERIFIER/docs/Old Builds and Builders"),
)

REQUIRED_DATABASE_METADATA = {
    "schema_version",
    "extraction_rules_version",
    "session_file_count",
}


class RecoveryError(RuntimeError):
    """Raised when a recovery validation requirement is not satisfied."""


@dataclass(frozen=True)
class RecoveryResult:
    visibility: str
    head: str
    tracked_files: int
    transcript_files: int
    historical_archive_files: int
    sqlite_sessions: int
    workflow_url: str
    source_worktree_clean: bool


def redact_credentials(text: str) -> str:
    """Remove URL user information from diagnostic text."""
    return re.sub(r"(https?://)[^/@\s]+@", r"\1[REDACTED]@", text)


def run_command(
    args: Sequence[str],
    *,
    cwd: Path | None = None,
    input_text: str | None = None,
    expected_returncodes: set[int] | None = None,
) -> subprocess.CompletedProcess[str]:
    """Run one command without a shell and return captured text output."""
    allowed = expected_returncodes or {0}
    try:
        completed = subprocess.run(
            list(args),
            cwd=cwd,
            input=input_text,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    except FileNotFoundError as exc:
        raise RecoveryError(f"Required command is unavailable: {args[0]}") from exc
    if completed.returncode not in allowed:
        detail = redact_credentials((completed.stderr or completed.stdout).strip())
        command_name = Path(args[0]).name
        raise RecoveryError(
            f"{command_name} failed with exit status {completed.returncode}"
            + (f": {detail}" if detail else "")
        )
    return completed


def git_output(root: Path, *args: str) -> str:
    return run_command(["git", *args], cwd=root).stdout.strip()


def validate_repository_url(url: str, repository_slug: str) -> None:
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname != "github.com":
        raise RecoveryError("The recovery remote must use canonical GitHub HTTPS.")
    if parsed.username or parsed.password:
        raise RecoveryError("Credential-bearing repository URLs are not permitted.")
    path_slug = parsed.path.strip("/")
    if path_slug.endswith(".git"):
        path_slug = path_slug[:-4]
    if path_slug != repository_slug:
        raise RecoveryError("The recovery URL does not identify the configured canonical repository.")


def locate_repository_root(start: Path) -> Path:
    completed = run_command(["git", "rev-parse", "--show-toplevel"], cwd=start)
    return Path(completed.stdout.strip()).resolve()


def working_tree_clean(root: Path) -> bool:
    return not git_output(root, "status", "--porcelain", "--untracked-files=all")


def changed_transcript_paths(root: Path) -> list[str]:
    changed = run_command(
        ["git", "diff", "--name-only", "-z", "HEAD", "--", "GC TEXT FILES"],
        cwd=root,
    ).stdout.split("\0")
    untracked = run_command(
        [
            "git",
            "ls-files",
            "--others",
            "--exclude-standard",
            "-z",
            "--",
            "GC TEXT FILES",
        ],
        cwd=root,
    ).stdout.split("\0")
    return sorted({path for path in [*changed, *untracked] if is_transcript_path(path)})


def changed_historical_archive_paths(root: Path) -> list[str]:
    changed = run_command(
        ["git", "diff", "--name-only", "-z", "HEAD", "--", ARCHIVE_PATH.as_posix()],
        cwd=root,
    ).stdout.split("\0")
    untracked = run_command(
        [
            "git",
            "ls-files",
            "--others",
            "--exclude-standard",
            "-z",
            "--",
            ARCHIVE_PATH.as_posix(),
        ],
        cwd=root,
    ).stdout.split("\0")
    return sorted(path for path in [*changed, *untracked] if path)


def transcript_manifest(root: Path) -> dict[str, str]:
    paths = run_command(
        ["git", "ls-files", "-z", "--", "GC TEXT FILES"], cwd=root
    ).stdout.split("\0")
    manifest: dict[str, str] = {}
    for relative_path in sorted(path for path in paths if is_transcript_path(path)):
        source = root / relative_path
        if not source.is_file():
            raise RecoveryError(f"Tracked transcript is missing: {relative_path}")
        manifest[relative_path] = hashlib.sha256(source.read_bytes()).hexdigest()
    return manifest


def historical_archive_manifest(root: Path) -> dict[str, str]:
    paths = run_command(
        ["git", "ls-files", "-z", "--", ARCHIVE_PATH.as_posix()], cwd=root
    ).stdout.split("\0")
    manifest: dict[str, str] = {}
    for relative_path in sorted(path for path in paths if path):
        source = root / relative_path
        if not source.is_file():
            raise RecoveryError(
                f"Tracked historical archive file is missing: {relative_path}"
            )
        manifest[relative_path] = hashlib.sha256(source.read_bytes()).hexdigest()
    return manifest


def compare_manifests(
    expected: Mapping[str, str], actual: Mapping[str, str], *, label: str
) -> None:
    missing = sorted(set(expected) - set(actual))
    additional = sorted(set(actual) - set(expected))
    altered = sorted(
        path for path in set(expected) & set(actual) if expected[path] != actual[path]
    )
    if missing or additional or altered:
        details: list[str] = []
        if missing:
            details.append(f"missing={len(missing)}")
        if additional:
            details.append(f"additional={len(additional)}")
        if altered:
            details.append(f"altered={len(altered)}")
        raise RecoveryError(f"File manifest mismatch ({label}): {', '.join(details)}")


def find_present_excluded_paths(root: Path) -> list[str]:
    return [path.as_posix() for path in EXCLUDED_CLONE_PATHS if (root / path).exists()]


def validate_database(database: Path, manifest: Mapping[str, str]) -> int:
    if not database.is_file():
        raise RecoveryError("The SQLite index was not generated.")
    try:
        with contextlib.closing(sqlite3.connect(database)) as connection, connection:
            integrity = [row[0] for row in connection.execute("PRAGMA integrity_check")]
            if integrity != ["ok"]:
                raise RecoveryError(f"SQLite integrity check failed: {integrity!r}")
            session_count = int(connection.execute("SELECT COUNT(*) FROM sessions").fetchone()[0])
            metadata = dict(connection.execute("SELECT key, value FROM index_metadata"))
            missing_metadata = sorted(REQUIRED_DATABASE_METADATA - set(metadata))
            if missing_metadata:
                raise RecoveryError(
                    "SQLite metadata is incomplete: " + ", ".join(missing_metadata)
                )
            if int(metadata["session_file_count"]) != session_count:
                raise RecoveryError("SQLite metadata session count does not match the sessions table.")
            if session_count != len(manifest):
                raise RecoveryError("SQLite session count does not match the transcript manifest.")
            database_manifest = {
                f"GC TEXT FILES/{relative_path}": sha256
                for relative_path, sha256 in connection.execute(
                    "SELECT relative_path, sha256 FROM sessions"
                )
            }
    except sqlite3.DatabaseError as exc:
        raise RecoveryError(f"SQLite validation failed: {exc}") from exc
    compare_manifests(manifest, database_manifest, label="SQLite catalog")
    return session_count


@contextlib.contextmanager
def recovery_workspace(*, parent: Path | None = None) -> Iterator[Path]:
    """Yield a program-owned temporary directory and remove it afterward."""
    parent_text = str(parent) if parent else None
    with tempfile.TemporaryDirectory(
        prefix="grand-chronology-recovery.", dir=parent_text
    ) as temporary_root:
        yield Path(temporary_root)


def verify_github_state(
    repository_slug: str, head: str, workflow: str, expected_visibility: str = "public"
) -> tuple[str, str]:
    run_command(["gh", "auth", "status"])
    repository_data = json.loads(
        run_command(
            [
                "gh",
                "repo",
                "view",
                repository_slug,
                "--json",
                "visibility,isPrivate,defaultBranchRef",
            ]
        ).stdout
    )
    visibility = str(repository_data.get("visibility", "")).upper()
    default_branch = (repository_data.get("defaultBranchRef") or {}).get("name")
    if expected_visibility not in ("private", "public"):
        raise RecoveryError("Expected repository visibility must be private or public.")
    expected_private = expected_visibility == "private"
    if visibility != expected_visibility.upper() or repository_data.get("isPrivate") is not expected_private:
        raise RecoveryError(f"GitHub did not confirm the expected {expected_visibility} repository visibility.")
    if default_branch != DEFAULT_BRANCH:
        raise RecoveryError("The GitHub default branch is not main.")

    runs = json.loads(
        run_command(
            [
                "gh",
                "run",
                "list",
                "--repo",
                repository_slug,
                "--commit",
                head,
                "--workflow",
                workflow,
                "--limit",
                "1",
                "--json",
                "headSha,status,conclusion,url",
            ]
        ).stdout
    )
    if not runs:
        raise RecoveryError("No GitHub Actions result exists for the recovery commit.")
    run = runs[0]
    if run.get("headSha") != head or run.get("status") != "completed" or run.get("conclusion") != "success":
        raise RecoveryError("The GitHub Actions result for the recovery commit is not successful.")
    return visibility, str(run.get("url", ""))


def verify_hook_guards(clone: Path, repository_url: str, head: str) -> None:
    hook = clone / HOOK_PATH
    if not hook.is_file() or not hook.stat().st_mode & 0o111:
        raise RecoveryError("The tracked pre-push hook is missing or not executable.")
    if git_output(clone, "config", "--local", "--get", "core.hooksPath") != ".githooks":
        raise RecoveryError("The tracked local Git hooks were not activated.")

    deletion = run_command(
        [str(hook), "origin", repository_url],
        cwd=clone,
        input_text=f"refs/heads/main {ZERO_OID} refs/heads/main {head}\n",
        expected_returncodes={1},
    )
    if "Refusing to delete protected branch main." not in deletion.stderr:
        raise RecoveryError("The pre-push hook did not demonstrate its main-deletion guard.")

    parent = git_output(clone, "rev-parse", f"{head}^")
    non_fast_forward = run_command(
        [str(hook), "origin", repository_url],
        cwd=clone,
        input_text=f"refs/heads/main {parent} refs/heads/main {head}\n",
        expected_returncodes={1},
    )
    if "Refusing a non-fast-forward update" not in non_fast_forward.stderr:
        raise RecoveryError("The pre-push hook did not demonstrate its non-fast-forward guard.")


def run_recovery(args: argparse.Namespace) -> RecoveryResult:
    validate_repository_url(DEFAULT_REPOSITORY_URL, DEFAULT_GITHUB_REPOSITORY)
    source_root = locate_repository_root(Path.cwd())
    source_branch = git_output(source_root, "branch", "--show-current")
    if source_branch != DEFAULT_BRANCH:
        raise RecoveryError(
            f"The source repository branch is {source_branch!r}, not {DEFAULT_BRANCH!r}."
        )
    source_origin = git_output(source_root, "remote", "get-url", "origin")
    validate_repository_url(source_origin, DEFAULT_GITHUB_REPOSITORY)
    source_head = git_output(source_root, "rev-parse", "HEAD")
    origin_head = git_output(source_root, "rev-parse", f"origin/{DEFAULT_BRANCH}")
    if source_head != origin_head:
        raise RecoveryError("The source HEAD does not match the local origin/main reference.")
    remote_line = run_command(
        ["git", "ls-remote", DEFAULT_REPOSITORY_URL, f"refs/heads/{DEFAULT_BRANCH}"]
    ).stdout.strip()
    remote_head = remote_line.split()[0] if remote_line else ""
    if remote_head != source_head:
        raise RecoveryError("The source HEAD does not match the canonical remote main branch.")

    source_clean = working_tree_clean(source_root)
    if not source_clean and not args.allow_source_changes:
        raise RecoveryError(
            "The source repository has local changes; commit or remove them, or use "
            "--allow-source-changes for an authorized implementation test."
        )
    source_transcript_changes = changed_transcript_paths(source_root)
    if source_transcript_changes:
        raise RecoveryError(
            "The source repository contains transcript changes: "
            + ", ".join(source_transcript_changes)
        )
    source_archive_changes = changed_historical_archive_paths(source_root)
    if source_archive_changes:
        raise RecoveryError(
            "The source repository contains historical archive changes: "
            + ", ".join(source_archive_changes)
        )
    source_manifest_before = transcript_manifest(source_root)
    source_archive_manifest_before = historical_archive_manifest(source_root)
    if not source_archive_manifest_before:
        raise RecoveryError("The tracked historical archive is empty.")
    visibility, workflow_url = verify_github_state(
        DEFAULT_GITHUB_REPOSITORY, source_head, DEFAULT_WORKFLOW, args.expected_visibility
    )

    temporary_path: Path | None = None
    result: RecoveryResult | None = None
    with recovery_workspace(parent=args.temporary_parent) as temporary_root:
        temporary_path = temporary_root
        clone = temporary_root / "grand-chronology"
        run_command(
            [
                "git",
                "clone",
                "--branch",
                DEFAULT_BRANCH,
                "--single-branch",
                "--no-tags",
                DEFAULT_REPOSITORY_URL,
                str(clone),
            ]
        )
        clone_head = git_output(clone, "rev-parse", "HEAD")
        if clone_head != source_head or git_output(clone, "rev-parse", "origin/main") != source_head:
            raise RecoveryError("The recovery clone does not match the canonical remote main commit.")
        if git_output(clone, "branch", "--show-current") != DEFAULT_BRANCH:
            raise RecoveryError("The recovery clone did not check out main.")
        run_command(["git", "fsck", "--full", "--strict"], cwd=clone)

        tracked_files = len(
            [path for path in git_output(clone, "ls-files").splitlines() if path]
        )
        present_excluded = find_present_excluded_paths(clone)
        if present_excluded:
            raise RecoveryError(
                "Excluded paths were present before validation: " + ", ".join(present_excluded)
            )
        clone_manifest = transcript_manifest(clone)
        compare_manifests(source_manifest_before, clone_manifest, label="recovery clone")
        clone_archive_manifest = historical_archive_manifest(clone)
        compare_manifests(
            source_archive_manifest_before,
            clone_archive_manifest,
            label="historical archive recovery clone",
        )

        run_command(["make", "git-hooks-install"], cwd=clone)
        verify_hook_guards(clone, DEFAULT_REPOSITORY_URL, source_head)
        run_command(["make", "check"], cwd=clone)
        run_command(["make", "index-rebuild-check"], cwd=clone)
        run_command(["make", "git-check"], cwd=clone)

        ignored = run_command(
            ["git", "check-ignore", "--quiet", DATABASE_PATH.as_posix()],
            cwd=clone,
            expected_returncodes={0, 1},
        )
        if ignored.returncode != 0:
            raise RecoveryError("The generated SQLite database is not ignored by Git.")
        sqlite_sessions = validate_database(clone / DATABASE_PATH, clone_manifest)

        if changed_transcript_paths(clone):
            raise RecoveryError("Validation changed one or more archived transcripts in the clone.")
        if changed_historical_archive_paths(clone):
            raise RecoveryError(
                "Validation changed one or more historical archive files in the clone."
            )
        compare_manifests(clone_manifest, transcript_manifest(clone), label="post-validation clone")
        compare_manifests(
            clone_archive_manifest,
            historical_archive_manifest(clone),
            label="post-validation historical archive clone",
        )
        run_command(["git", "diff", "--exit-code"], cwd=clone)
        run_command(["git", "diff", "--cached", "--exit-code"], cwd=clone)
        if not working_tree_clean(clone):
            raise RecoveryError("The recovery clone is not clean after validation.")

        compare_manifests(
            source_manifest_before,
            transcript_manifest(source_root),
            label="source workspace after recovery test",
        )
        compare_manifests(
            source_archive_manifest_before,
            historical_archive_manifest(source_root),
            label="source historical archive after recovery test",
        )
        result = RecoveryResult(
            visibility=visibility,
            head=source_head,
            tracked_files=tracked_files,
            transcript_files=len(clone_manifest),
            historical_archive_files=len(clone_archive_manifest),
            sqlite_sessions=sqlite_sessions,
            workflow_url=workflow_url,
            source_worktree_clean=source_clean,
        )

    if temporary_path is None or temporary_path.exists():
        raise RecoveryError("The program-owned temporary recovery directory was not removed.")
    if result is None:
        raise RecoveryError("The recovery test did not produce a result.")
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--expected-visibility",
        choices=("private", "public"),
        default="public",
        help="Required GitHub repository visibility (default: public).",
    )
    parser.add_argument(
        "--allow-source-changes",
        action="store_true",
        help="Permit authorized non-preservation source changes during implementation validation.",
    )
    parser.add_argument(
        "--temporary-parent",
        type=Path,
        help="Existing parent for the program-created temporary directory; intended for tests.",
    )
    return parser


def print_result(result: RecoveryResult) -> None:
    print("RECOVERY_VALIDATION")
    print(f"visibility={result.visibility}")
    print(f"head={result.head}")
    print(f"tracked_files={result.tracked_files}")
    print(f"transcript_files={result.transcript_files}")
    print("transcript_hashes=identical")
    print(f"historical_archive_files={result.historical_archive_files}")
    print("historical_archive_hashes=identical")
    print(f"sqlite_sessions={result.sqlite_sessions}")
    print("sqlite_integrity=ok")
    print("hook_activation=passed")
    print("hook_deletion_guard=passed")
    print("hook_non_fast_forward_guard=passed")
    print("project_checks=passed")
    print("git_checks=passed")
    print("latest_github_workflow=success")
    print(f"github_workflow_url={result.workflow_url}")
    print(f"source_worktree_clean={'yes' if result.source_worktree_clean else 'no-authorized-changes'}")
    print("clone_status=clean")
    print("temporary_clone_removed=yes")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = run_recovery(args)
    except (RecoveryError, json.JSONDecodeError, OSError, ValueError) as exc:
        print(f"Recovery validation failed: {redact_credentials(str(exc))}", file=sys.stderr)
        return 1
    print_result(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
