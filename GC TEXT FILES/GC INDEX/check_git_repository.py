#!/usr/bin/env python3
"""Validate Grand Chronology Git scope and preservation immutability."""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import stat
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from validate_gpt56_transition import (
    MANIFEST_PATH_RE,
    TransitionValidationError,
    validate_transition,
)


TEXT_ROOT = "GC TEXT FILES/"
INDEX_ROOT = "GC TEXT FILES/GC INDEX/"
ARCHIVE_ROOT = "GC ARCHIVE/"
CANONICAL_TRACKED_GC_ROOTS = frozenset(
    {
        "GC APPS",
        "GC ARCHIVE",
        "GC TEXT FILES",
    }
)
ARCHIVE_YEAR_RE = re.compile(r"GC [0-9]{4}")
DRAFT_RUNNER_ACTIVE_ROOT = "GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/"
AUTHORIZED_DRAFT_RUNNER_RELOCATIONS = frozenset(
    {
        (
            "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/gc_draft_runner.py",
            f"{DRAFT_RUNNER_ACTIVE_ROOT}gc_draft_runner.py",
        ),
        (
            "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/README.md",
            f"{DRAFT_RUNNER_ACTIVE_ROOT}README.md",
        ),
        (
            "GC ARCHIVE/GC 2026/GC DRAFT RUNNER/CHANGELOG.md",
            f"{DRAFT_RUNNER_ACTIVE_ROOT}CHANGELOG.md",
        ),
    }
)
PRESERVATION_DIFF_PATHS = (
    "GC TEXT FILES",
    "GC ARCHIVE",
    DRAFT_RUNNER_ACTIVE_ROOT.rstrip("/"),
)
GENERATED_DATABASE = "GC TEXT FILES/GC INDEX/gc_text_files.sqlite"
RTF_ACCESSION_ROOT = (
    "GC ARCHIVE/GC 2026/GC SUPPLEMENTARY RESPONSE RECORDS OVERHAUL - 2026-10-26/"
    "SUPERSEDED GPT-6 RTF TEMPLATES/"
)
# Closed, owner-approved unused-template population; never a general RTF exemption.
AUTHORIZED_RTF_RELOCATIONS = {
    "GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC ITERATIVE REFINEMENTS/GC ITERATIVE REFINEMENT TEMPLATE.rtf": (
        RTF_ACCESSION_ROOT + "GC ITERATIVE REFINEMENT TEMPLATE.rtf",
        "d9b7b9109341bd68065036dcc397cebfc34699d6eacfc4703c35c87299e5939e",
    ),
    "GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS/GC PAIRWISE COMPARISONS/GC PAIRWISE COMPARISON TEMPLATE.rtf": (
        RTF_ACCESSION_ROOT + "GC PAIRWISE COMPARISON TEMPLATE.rtf",
        "df3f37d52f4d9f344ac72c11c1623abbe51831ebce56445ecde4c5d94d588b67",
    ),
}
MODERNIST_FILENAME = "20261202-0031-ChatGPT-Modernist Music Explained.md"
MODERNIST_SOURCE = f"GC TEXT FILES/GC GPT-6.2/GC MUSIC/{MODERNIST_FILENAME}"
MODERNIST_DESTINATION = f"GC TEXT FILES/GC GPT-6.2/GC MUSIC - GENRES/{MODERNIST_FILENAME}"
MODERNIST_SHA256 = "c0fccdf44c3ef4930a54116d418c036bc43a3fde80511db99331e8ab19bd25c4"

DEFAULT_MAX_FILE_BYTES = 25 * 1024 * 1024

# Owner-approved fixed historical evidence; no directory-wide size exemption.
HISTORICAL_SIZE_EXCEPTIONS = {
    "GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION/evidence/test_results.json": (
        77186790, "f0b73623d54a145461687248b0da30203913562ed3095f43bbdf95d89d250f82",
    ),
    "GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION/reference/pre-broader-validation/evidence/test_results.json": (
        68197098, "8767199e3bbd24a80e9659b2befb10820f51afcf3eb82cb92ebdc46fbe0ed14e",
    ),
    "GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION/reference/pre-cleanup-diagnostics-84a18414-b517-4541-96c4-5b7326075dae/evidence/test_results.json": (
        74748029, "ce2804a2fdac8193e5d730ff020cfa932e7709e3f0585bbde10314d21d62c2be",
    ),
    "GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION/reference/pre-final-bounded-attempt-453393bc-3333-4773-9a09-f5c643a9c3c3/evidence/test_results.json": (
        75965820, "20306c03fde8ba0802e79356afbd76593d05ddfba58bb65ac0b8f0ac0fa9ce36",
    ),
    "GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION/reference/appended-evidence-review/test_results.json": (
        64472569, "f190d8fda59bd8be1bf687c0221a951d7c839779eb50f0693ec410c99b6b6d03",
    ),
    "GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION/reference/pre-instrumented-diagnosis/evidence/test_results.json": (
        73468183, "015622a380d140434a7eda185233c179979dfe78e36921b0fc18f889c5b1de1e",
    ),
    "GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION/reference/current-state-reconciliation-bf7d2271-70c3-4c20-9b3a-7891655bbbed/evidence/test_results.json": (
        74655882, "6b18185e7a66125bd5bedcbb90d05f7478d417def1a573c6a77e9929a2ba8859",
    ),
}

FORBIDDEN_PREFIXES = (
    "GC QUEUES/",
    "GC PUBLIC EDITION/",
    "GC APPS/GC RUNNER/docs/Grand Chronology Runner v1 Builder/",
    "GC APPS/GC RUNNER/docs/Grand Chronology Runner v2 Builder/",
    "GC APPS/GC VERIFIER/docs/Old Builds and Builders/",
)

FORBIDDEN_COMPONENTS = {
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
}

FORBIDDEN_SUFFIXES = {".dmg", ".pkg", ".pyc", ".pyo"}
ACTIVE_BUILDER_PREFIXES = (
    "GC APPS/GC RUNNER/GC RUNNER BUILDER/",
    "GC APPS/GC VERIFIER/GC VERIFIER BUILDER/",
)
GENERATED_REPORT_SUFFIXES = (
    "__gc_verification.json",
    "__responses_parsed.csv",
)
GENERATED_REPORT_NAMES = {
    "audit_summary.json",
    "audit_summary.csv",
    "audit_summary.html",
    "audit_summary.pdf",
    "run_log.txt",
}

TRANSITION_MANIFEST_TRAILER = "Grand-Chronology-Transition-Manifest"
TRANSITION_AUTHORIZATION_TRAILER = "Grand-Chronology-Transition-Authorization"
TRAILER_RE = re.compile(r"^([A-Za-z0-9-]+):[ \t]*(\S(?:.*\S)?)?[ \t]*$")


@dataclass(frozen=True)
class Change:
    status: str
    old_path: str | None
    new_path: str | None


def repository_root() -> Path:
    completed = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if completed.returncode != 0:
        message = completed.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(message or "git rev-parse --show-toplevel failed")
    return Path(completed.stdout.decode("utf-8", errors="surrogateescape").strip())


def run_git(args: list[str]) -> bytes:
    root = repository_root()
    completed = subprocess.run(
        ["git", "-C", str(root), *args],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if completed.returncode != 0:
        message = completed.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(message or f"git {' '.join(args)} failed")
    return completed.stdout


def split_nul(data: bytes) -> list[str]:
    return [part.decode("utf-8", errors="surrogateescape") for part in data.split(b"\0") if part]


def is_transcript_path(path: str | None) -> bool:
    if not path or not path.startswith(TEXT_ROOT) or path.startswith(INDEX_ROOT):
        return False
    return PurePosixPath(path).suffix.lower() in {".md", ".txt"}


def is_historical_archive_path(path: str | None) -> bool:
    return bool(path and path.startswith(ARCHIVE_ROOT))


def is_active_project_workspace_path(path: str) -> bool:
    """Return whether a tracked path belongs to a noncanonical root-level GC tree."""
    parts = PurePosixPath(path).parts
    if not parts:
        return False
    root = parts[0]
    return root.startswith("GC ") and root not in CANONICAL_TRACKED_GC_ROOTS


def is_authorized_draft_runner_relocation(change: Change) -> bool:
    return change.status.startswith("R") and (
        change.old_path,
        change.new_path,
    ) in AUTHORIZED_DRAFT_RUNNER_RELOCATIONS


def scope_violation(path: str) -> str | None:
    if path == GENERATED_DATABASE:
        return "generated SQLite catalog"
    if any(path.startswith(prefix) for prefix in FORBIDDEN_PREFIXES):
        return "excluded project tree"
    if is_active_project_workspace_path(path):
        return "active root-level GC project workspace"

    pure = PurePosixPath(path)
    if path.startswith(ARCHIVE_ROOT):
        if len(pure.parts) < 3 or not ARCHIVE_YEAR_RE.fullmatch(pure.parts[1]):
            return "historical archive content outside a GC YYYY accession directory"
        if pure.name == ".DS_Store" or any(
            component in FORBIDDEN_COMPONENTS for component in pure.parts
        ):
            return "disposable archive metadata, dependency, or cache"
        if pure.suffix.lower() in FORBIDDEN_SUFFIXES or any(
            component.endswith(".app") for component in pure.parts
        ):
            return "disposable archive bytecode or application build product"
        return None

    if any(component in FORBIDDEN_COMPONENTS for component in pure.parts):
        return "generated dependency or cache directory"
    if "GC AUTORUNNER" in pure.parts and "outputs" in pure.parts and "runs" in pure.parts:
        output_index = pure.parts.index("outputs")
        if output_index + 1 < len(pure.parts) and pure.parts[output_index + 1] == "runs":
            return "generated Autorunner run output"
    if "models" in pure.parts and path.startswith("GC APPS/GC NLP/models/") and pure.name != ".gitkeep":
        return "downloaded NLP model"
    if any(path.startswith(prefix) for prefix in ACTIVE_BUILDER_PREFIXES) and any(
        component in {"build", "dist", "release"} for component in pure.parts
    ):
        return "generated builder output"
    if pure.suffix.lower() in FORBIDDEN_SUFFIXES or any(
        component.endswith(".app") for component in pure.parts
    ):
        return "generated application product"
    if pure.name in GENERATED_REPORT_NAMES or any(pure.name.endswith(suffix) for suffix in GENERATED_REPORT_SUFFIXES):
        return "generated verification report"
    return None


def case_only_collisions(paths: list[str]) -> list[tuple[str, ...]]:
    grouped: dict[str, set[str]] = {}
    for path in paths:
        grouped.setdefault(path.casefold(), set()).add(path)
    return sorted(
        (tuple(sorted(values)) for values in grouped.values() if len(values) > 1),
        key=lambda values: tuple(value.casefold() for value in values),
    )


def special_stage_entries(stage_records: list[str]) -> tuple[list[str], list[str]]:
    gitlinks: list[str] = []
    archive_symlinks: list[str] = []
    for record in stage_records:
        header, separator, path = record.partition("\t")
        mode = header.split(" ", 1)[0]
        if mode == "160000":
            gitlinks.append(record)
        elif mode == "120000" and separator and path.startswith(ARCHIVE_ROOT):
            archive_symlinks.append(record)
    return gitlinks, archive_symlinks


def parse_name_status(data: bytes) -> list[Change]:
    parts = split_nul(data)
    changes: list[Change] = []
    index = 0
    while index < len(parts):
        status = parts[index]
        index += 1
        code = status[:1]
        if code in {"R", "C"}:
            if index + 1 >= len(parts):
                raise ValueError("Incomplete rename/copy record from git diff")
            old_path, new_path = parts[index], parts[index + 1]
            index += 2
        else:
            if index >= len(parts):
                raise ValueError("Incomplete path record from git diff")
            old_path = parts[index] if code == "D" else None
            new_path = None if code == "D" else parts[index]
            index += 1
        changes.append(Change(status=status, old_path=old_path, new_path=new_path))
    return changes


def preservation_violations(
    changes: list[Change],
) -> tuple[list[str], int, int, int]:
    violations: list[str] = []
    transcript_additions = 0
    archive_additions = 0
    draft_runner_relocations = 0
    for change in changes:
        code = change.status[:1]
        if is_authorized_draft_runner_relocation(change):
            draft_runner_relocations += 1
            continue
        old_is_transcript = is_transcript_path(change.old_path)
        new_is_transcript = is_transcript_path(change.new_path)
        if code == "A" and new_is_transcript:
            transcript_additions += 1
            continue
        old_is_archive = is_historical_archive_path(change.old_path)
        new_is_archive = is_historical_archive_path(change.new_path)
        if code == "A" and new_is_archive:
            archive_additions += 1
            continue
        if old_is_transcript or new_is_transcript:
            path_text = change.new_path or change.old_path or "<unknown>"
            violations.append(f"{change.status}\t{path_text}")
        elif old_is_archive or new_is_archive:
            path_text = change.new_path or change.old_path or "<unknown>"
            violations.append(f"{change.status}\t{path_text}")
    return violations, transcript_additions, archive_additions, draft_runner_relocations


def authorized_relocations():
    return {
        **AUTHORIZED_RTF_RELOCATIONS,
        MODERNIST_SOURCE: (MODERNIST_DESTINATION, MODERNIST_SHA256),
    }


def relocation_entries(revision: str | None) -> dict[str, tuple[str, str]]:
    """Read regularity and blob identity from Git, never from working files."""
    relocations = authorized_relocations()
    paths = list(relocations)
    paths.extend(destination for destination, _ in relocations.values())
    if revision is None:
        records = split_nul(run_git(["ls-files", "--stage", "-z", "--", *paths]))
    else:
        records = split_nul(run_git(["ls-tree", "-rz", revision, "--", *paths]))
    entries = {}
    for record in records:
        metadata, path = record.split("\t", 1)
        fields = metadata.split()
        if revision is None:
            mode, oid, stage = fields
            if stage != "0" or path in entries:
                raise RuntimeError("Preservation relocation requires unambiguous stage-0 entries")
        else:
            mode, kind, oid = fields
            if kind != "blob":
                raise RuntimeError("Preservation relocation requires Git blobs")
        entries[path] = (mode, oid)
    return entries


def validate_relocations(changes, before, after):
    """Represent only proved exact relocations as permitted destination additions.

    Also reject invalid deletion/addition pairs: RTF source deletions alone
    would otherwise fall outside the ordinary Markdown/text transcript guard.
    """
    result = list(changes)
    for source, (destination, digest) in authorized_relocations().items():
        related = [c for c in result if source in (c.old_path, c.new_path)
                   or destination in (c.old_path, c.new_path)]
        if not related:
            continue
        if source not in before:
            if source == MODERNIST_SOURCE and related == [Change("A", None, source)]:
                continue  # Original transcript accession predates the relocation.
            if destination not in before:
                # A new fixed destination needs proof of its approved source.
                result.append(Change("M", None, destination))
            continue  # Later changes to archive records retain ordinary protection.
        rename = [Change("R100", source, destination)]
        pair = [Change("D", source, None), Change("A", None, destination)]
        shape = related == rename or (len(related) == 2 and all(c in related for c in pair))
        valid = (shape and destination not in before and source not in after
                 and destination in after)
        if valid:
            old_mode, old_oid = before[source]
            new_mode, new_oid = after[destination]
            valid = old_mode in {"100644", "100755"} and new_mode == old_mode
            if valid:
                valid = all(hashlib.sha256(run_git(["cat-file", "blob", oid])).hexdigest()
                            == digest for oid in (old_oid, new_oid))
        if valid:
            result = [c for c in result if c not in related]
            result.append(Change("A", None, destination))
        else:
            # Fail closed even when rename detection yields only a source deletion.
            result.append(Change("M", None, destination))
    return result


def staged_changes() -> list[Change]:
    base = run_git(["rev-parse", "HEAD^{tree}"]).decode().strip()
    index_before = run_git(["ls-files", "--stage", "-z"])
    before = relocation_entries(base)
    after = relocation_entries(None)
    data = run_git(
        [
            "diff",
            "--cached",
            "--name-status",
            "-z",
            "--find-renames",
            "--",
            *PRESERVATION_DIFF_PATHS,
        ]
    )
    changes = validate_relocations(parse_name_status(data), before, after)
    if index_before != run_git(["ls-files", "--stage", "-z"]) or base != run_git(
        ["rev-parse", "HEAD^{tree}"]
    ).decode().strip():
        raise RuntimeError("Git inputs changed during preservation relocation validation")
    return changes


def ranged_changes(base: str, head: str) -> list[Change]:
    base = run_git(["rev-parse", f"{base}^{{tree}}"]).decode().strip()
    head = run_git(["rev-parse", f"{head}^{{tree}}"]).decode().strip()
    data = run_git(
        [
            "diff",
            "--name-status",
            "-z",
            "--find-renames",
            base,
            head,
            "--",
            *PRESERVATION_DIFF_PATHS,
        ]
    )
    return validate_relocations(
        parse_name_status(data), relocation_entries(base), relocation_entries(head)
    )


def check_immutability(base: str | None, head: str) -> int:
    changes = ranged_changes(base, head) if base else staged_changes()
    violations, transcript_additions, archive_additions, draft_runner_relocations = preservation_violations(
        changes
    )
    if violations:
        print("Preservation immutability violations:", file=sys.stderr)
        for violation in violations:
            print(f"  {violation}", file=sys.stderr)
        return 1
    print(
        "Preservation immutability check passed; "
        f"permitted transcript additions: {transcript_additions}; "
        f"permitted historical-archive additions: {archive_additions}; "
        f"permitted Draft Runner relocations: {draft_runner_relocations}."
    )
    return 0


def commit_trailers(head: str) -> dict[str, list[str]]:
    message = run_git(["show", "-s", "--format=%B", head]).decode(
        "utf-8", errors="replace"
    )
    trailers: dict[str, list[str]] = {}
    for line in message.splitlines():
        match = TRAILER_RE.fullmatch(line)
        if match:
            trailers.setdefault(match.group(1), []).append(match.group(2) or "")
    return trailers


def check_immutability_or_transition(base: str, head: str, branch: str) -> int:
    changes = ranged_changes(base, head)
    violations, transcript_additions, archive_additions, draft_runner_relocations = preservation_violations(
        changes
    )
    transition_manifest_changes = [
        change
        for change in changes
        if any(
            path is not None and MANIFEST_PATH_RE.fullmatch(path)
            for path in (change.old_path, change.new_path)
        )
    ]
    trailers = commit_trailers(head)
    manifest_values = trailers.get(TRANSITION_MANIFEST_TRAILER, [])
    authorization_values = trailers.get(TRANSITION_AUTHORIZATION_TRAILER, [])
    has_transition_trailers = bool(manifest_values or authorization_values)
    if not violations and not transition_manifest_changes and not has_transition_trailers:
        print(
            "Preservation immutability check passed; "
            f"permitted transcript additions: {transcript_additions}; "
            f"permitted historical-archive additions: {archive_additions}; "
            f"permitted Draft Runner relocations: {draft_runner_relocations}."
        )
        return 0

    if len(manifest_values) != 1 or len(authorization_values) != 1:
        if violations:
            print("Preservation immutability violations:", file=sys.stderr)
            for violation in violations:
                print(f"  {violation}", file=sys.stderr)
        print(
            "A reserved GPT-5.6 transition manifest or trailer is present, but "
            "the exact two transition trailers are absent or ambiguous; ordinary "
            "preservation rules remain controlling.",
            file=sys.stderr,
        )
        return 1

    try:
        validate_transition(
            repository_root(),
            manifest_values[0],
            authorization_values[0],
            base,
            head,
            branch,
        )
    except TransitionValidationError as exc:
        print(f"Exceptional GPT-5.6 transition validation failed: {exc}", file=sys.stderr)
        return 1
    print(
        "Exceptional GPT-5.6 four-file transition validation passed; "
        "ordinary preservation rules remain unchanged for every other change."
    )
    return 0


def historical_size_exception_error(root: Path, path: str, stage_records: list[str]) -> str | None:
    """Require the approved bytes in both the working tree and the Git index."""
    expected_size, expected_digest = HISTORICAL_SIZE_EXCEPTIONS[path]
    records = [record.split("\t", 1)[0].split() for record in stage_records
               if "\t" in record and record.split("\t", 1)[1] == path]
    if (len(records) != 1 or len(records[0]) != 3
            or records[0][0] not in {"100644", "100755"}
            or records[0][2] != "0"
            or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", records[0][1])):
        return "fixed historical exception requires one regular stage-0 Git blob"
    try:
        current = root
        for part in PurePosixPath(path).parts:
            current = current / part
            if stat.S_ISLNK(current.lstat().st_mode):
                return "fixed historical exception rejects symbolic links"
        before = current.lstat()
        if not stat.S_ISREG(before.st_mode) or before.st_size != expected_size:
            return "fixed historical exception working-tree size or type mismatch"
        digest = hashlib.sha256()
        with os.fdopen(os.open(current, os.O_RDONLY | os.O_NOFOLLOW), "rb") as source:
            opened = os.fstat(source.fileno())
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(chunk)
            finished = os.fstat(source.fileno())
        after = current.lstat()
        def identity(info):
            return (info.st_dev, info.st_ino, info.st_mode, info.st_size,
                    info.st_mtime_ns, info.st_ctime_ns)
        if any(identity(info) != identity(before) for info in (opened, finished, after)):
            return "fixed historical exception working-tree input changed during review"
        if digest.hexdigest() != expected_digest:
            return "fixed historical exception working-tree SHA-256 mismatch"
        blob = run_git(["cat-file", "blob", records[0][1]])
        if len(blob) != expected_size or hashlib.sha256(blob).hexdigest() != expected_digest:
            return "fixed historical exception staged blob size or SHA-256 mismatch"
    except (OSError, RuntimeError) as exc:
        return f"fixed historical exception could not be verified: {exc}"
    return None


def check_scope(max_file_bytes: int) -> int:
    root = repository_root()
    paths = split_nul(run_git(["ls-files", "-z"]))
    stage_records = split_nul(run_git(["ls-files", "--stage", "-z"]))
    violations: list[str] = []
    oversized: list[str] = []
    for path in paths:
        reason = scope_violation(path)
        if reason:
            violations.append(f"{path} ({reason})")
            continue
        file_path = root / path
        if path in HISTORICAL_SIZE_EXCEPTIONS:
            reason = historical_size_exception_error(root, path, stage_records)
            if reason:
                violations.append(f"{path} ({reason})")
            continue
        if file_path.is_file() and file_path.stat().st_size > max_file_bytes:
            oversized.append(f"{path} ({file_path.stat().st_size} bytes)")

    collisions = case_only_collisions(paths)
    gitlinks, archive_symlinks = special_stage_entries(stage_records)

    if violations or oversized or collisions or gitlinks or archive_symlinks:
        if violations:
            print("Forbidden tracked paths:", file=sys.stderr)
            for violation in violations:
                print(f"  {violation}", file=sys.stderr)
        if oversized:
            print("Tracked files above the configured size limit:", file=sys.stderr)
            for violation in oversized:
                print(f"  {violation}", file=sys.stderr)
        if gitlinks:
            print("Unexpected embedded repositories or gitlinks:", file=sys.stderr)
            for record in gitlinks:
                print(f"  {record}", file=sys.stderr)
        if archive_symlinks:
            print("Symbolic links are not permitted in GC ARCHIVE:", file=sys.stderr)
            for record in archive_symlinks:
                print(f"  {record}", file=sys.stderr)
        if collisions:
            print("Case-only tracked path collisions:", file=sys.stderr)
            for collision in collisions:
                print(f"  {' | '.join(collision)}", file=sys.stderr)
        return 1

    total_bytes = sum(
        (root / path).stat().st_size for path in paths if (root / path).is_file()
    )
    print(f"Git scope check passed: {len(paths)} tracked files, {total_bytes} working-tree bytes.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    immutability = subparsers.add_parser(
        "immutability",
        help="Reject changes to archived transcripts and historical archive records",
    )
    immutability.add_argument("--base", help="Base Git revision; omit to inspect staged changes")
    immutability.add_argument("--head", default="HEAD", help="Head revision used with --base")

    transition = subparsers.add_parser(
        "immutability-or-gpt56-transition",
        help="Apply ordinary immutability or the single closed GPT-5.6 transition exception",
    )
    transition.add_argument("--base", required=True, help="Exact transition base Git revision")
    transition.add_argument("--head", required=True, help="Transition head Git revision")
    transition.add_argument("--branch", required=True, help="Protected target branch")

    scope = subparsers.add_parser("scope", help="Reject forbidden or unexpectedly large tracked files")
    scope.add_argument("--max-file-bytes", type=int, default=DEFAULT_MAX_FILE_BYTES)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "immutability":
            return check_immutability(args.base, args.head)
        if args.command == "immutability-or-gpt56-transition":
            return check_immutability_or_transition(args.base, args.head, args.branch)
        return check_scope(args.max_file_bytes)
    except (RuntimeError, TransitionValidationError, ValueError) as exc:
        print(f"Git repository check failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
