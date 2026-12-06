#!/usr/bin/env python3
"""Reject high-confidence credentials while allowing reviewed exact false positives."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from dataclasses import dataclass
from typing import Callable, Iterable


CREDENTIAL_PATTERN = (
    r"sk-[A-Za-z0-9_-]{20,}"
    r"|gh[pousr]_[A-Za-z0-9]{20,}"
    r"|github_pat_[A-Za-z0-9_]{20,}"
    r"|AKIA[0-9A-Z]{16}"
    r"|AIza[0-9A-Za-z_-]{35}"
    r"|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"
)

# Exact digests of 13 reviewed non-secret URL-path fragments.
# Historical credential metadata is handled separately below, never as a false positive.
APPROVED_FALSE_POSITIVE_SHA256 = {
    "4a4d303e4f29ca33b784b5178c262d19a0e19ad829a1fada6b4a95009cb24ab1",
    "a84adce9e99be94a171a398bbf3d658c6c7bc1d916bc04cf033c64401ada9797",
    "a3479d4a6e6bb53bd93402665b3a4abe414bbbd1cd57924376fbc3803ac326b4",
    "497983977c835ac1795d7556641886d9ffc2462bb4f45c26405748ba35e34b45",
    "83cc4561ecf26ea02d55c41ea9eef2df8e8c07824ac56eb6a4214bdf25313d2e",
    # Reviewed NIST AI Risk Management Framework resources-page path fragment.
    "1445c62b3f9a20b022e5ffc2a21ede9235165d1653bbd781398909407822f773",
    # Reviewed Smithsonian Lost Delta Found bibliographic URL-path fragment.
    "ffd40f91f2cd7e501b305170a8a35d6501c09d89587a5ecfd4b09d7170791992",
    # Reviewed Atlantic, Guardian, and four NIST path fragments (2026-10-29).
    "949f6f27cb8f470b0f1c0373837ed82eed8ab72039f71bcba35abaa51aa2a9dc",
    "f1a15ba6ad44beaf99fce2f094fcf2cf79d2023f6fddb27c9ee013a8f0d10855",
    "ad21fef15311b73a76d3b8554f0b047f4f718d373f4f892797df0d45cc40de1b",
    "0a86a8a0dd804770e50ddc70e09930dc27183774f4b629bb4ab26a1e2b960403",
    "b18ee25c465f3fa9df51f8b9617b7c89270d43f64eeb9ed8445d457cc5521d2b",
    "a6d32527610e847dcfde7aad9ac95aa9d2c472c31585f209a065d68ede32133e",
}


@dataclass(frozen=True)
class HistoricalException:
    path: str
    file_sha256: str
    identifier_sha256: str


# Owner-approved historical metadata, not a false positive or secret-key approval.
HISTORICAL_EXCEPTIONS = (
    HistoricalException(
        "GC ARCHIVE/GC 2026/GC GPT-6 RESPONSE VERSION AUDIT - 2026-10-24/"
        "ACCOUNT EXPORT BRANCH EXAMINATION - 2026-10-26/targets.json",
        "b3b856b40d3ef9aec3f74a2eb4fb2105e3d286e764ee2fead57b15692491634b",
        "49c1dfd2687d4324487d996f59063cc7c4fc98f4d4a1bdccf47c9ba6a8f34b9b",
    ),
    HistoricalException(
        "GC TEXT FILES/GC GPT-6.2/GC MUSIC - GENRES/"
        "20261206-0016-ChatGPT-Postmodern Music Explained.md",
        "87f03ba76843ac96262d41c545e90629f3a7f92eb06e3c709d32717569e836cf",
        "f9ffba75644722ce79123f83e594d09361955a6dae88c3fc47eb5c5e6b61cdfa",
    ),
)


@dataclass(frozen=True)
class Match:
    path: str
    value: str


def match_sha256(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def parse_git_grep_output(output: str, *, tree: str | None) -> list[Match]:
    matches: list[Match] = []
    marker = f"{tree}:" if tree else ""
    for line in output.splitlines():
        prefix, separator, value = line.rpartition(":")
        if not separator:
            raise ValueError("Unparseable git grep output")
        path = prefix[len(marker) :] if marker and prefix.startswith(marker) else prefix
        matches.append(Match(path=path, value=value))
    return matches


def evaluate_matches(
    matches: Iterable[Match],
    *,
    allowed_hashes: set[str] | frozenset[str] = APPROVED_FALSE_POSITIVE_SHA256,
) -> tuple[list[str], int]:
    violations: set[str] = set()
    approved = 0
    for match in matches:
        if match_sha256(match.value) in allowed_hashes:
            approved += 1
        else:
            violations.add(match.path)
    return sorted(violations), approved


def evaluate_scan(
    matches: Iterable[Match],
    blob_reader: Callable[[str], bytes],
    *,
    allowed_hashes: set[str] | frozenset[str] = APPROVED_FALSE_POSITIVE_SHA256,
    exceptions: tuple[HistoricalException, ...] = HISTORICAL_EXCEPTIONS,
) -> tuple[list[str], int, int]:
    violations: set[str] = set()
    ordinary = historical = 0
    hashes: dict[str, str] = {}
    for match in matches:
        digest = match_sha256(match.value)
        if digest in allowed_hashes:
            ordinary += 1
            continue
        candidates = [e for e in exceptions
                      if e.path == match.path and e.identifier_sha256 == digest]
        if candidates:
            if match.path not in hashes:
                hashes[match.path] = hashlib.sha256(blob_reader(match.path)).hexdigest()
            if any(e.file_sha256 == hashes[match.path] for e in candidates):
                historical += 1
                continue
        violations.add(match.path)
    return sorted(violations), ordinary, historical


def git_bytes(args: list[str]) -> bytes:
    result = subprocess.run(["git", *args], check=False, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    if result.returncode:
        # Git stderr may contain untrusted data; never echo it into diagnostics.
        raise RuntimeError("Git evidence read failed")
    return result.stdout


def staged_blob_ids(snapshot: bytes) -> dict[str, str]:
    blobs = {}
    for record in snapshot.split(b"\0"):
        if not record:
            continue
        metadata, path = record.split(b"\t", 1)
        mode, oid, stage = metadata.split()
        if stage != b"0":
            raise ValueError("Unmerged staging entries prevent credential verification")
        if mode in (b"100644", b"100755"):
            blobs[path.decode("utf-8")] = oid.decode("ascii")
    return blobs


def scan_source(*, tree: str | None, staged: bool) -> tuple[list[str], int, int]:
    if staged:
        snapshot = git_bytes(["ls-files", "--stage", "-z"])
        blobs = staged_blob_ids(snapshot)
        def read_blob(path: str) -> bytes:
            if path not in blobs:
                raise RuntimeError("Historical exception requires a regular staged blob")
            return git_bytes(["cat-file", "blob", blobs[path]])
        matches = git_grep(tree=None, staged=True)
        result = evaluate_scan(matches, read_blob)
        if git_bytes(["ls-files", "--stage", "-z"]) != snapshot:
            raise RuntimeError("Staging changed during credential verification")
        return result
    resolved = git_bytes(["rev-parse", "--verify", "--end-of-options",
                          f"{tree}^{{tree}}"]).decode("ascii").strip()
    if len(resolved) not in (40, 64) or any(c not in "0123456789abcdef" for c in resolved):
        raise ValueError("Invalid resolved Git tree")
    matches = git_grep(tree=resolved, staged=False)
    return evaluate_scan(matches, lambda path: git_bytes(["cat-file", "blob",
                                                         f"{resolved}:{path}"]))


def git_grep(*, tree: str | None, staged: bool) -> list[Match]:
    args = ["git", "grep"]
    if staged:
        args.append("--cached")
    args.extend(["-I", "-o", "-E", CREDENTIAL_PATTERN])
    if tree:
        args.append(tree)
    args.append("--")
    completed = subprocess.run(
        args,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if completed.returncode == 1:
        return []
    if completed.returncode != 0:
        raise RuntimeError("git grep credential scan failed")
    return parse_git_grep_output(completed.stdout, tree=tree)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--tree", default="HEAD", help="Git tree or commit to inspect")
    source.add_argument("--staged", action="store_true", help="Inspect the staged index")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    tree = None if args.staged else args.tree
    try:
        violations, approved, historical = scan_source(tree=tree, staged=args.staged)
    except (RuntimeError, ValueError, OSError) as exc:
        print("Credential scan failed: unable to verify Git evidence consistently.", file=sys.stderr)
        return 2

    if violations:
        print("High-confidence credential patterns were found in:", file=sys.stderr)
        for path in violations:
            print(f"  {path}", file=sys.stderr)
        return 1

    print(
        "Credential scan passed; "
        f"approved reviewed URL false-positive matches: {approved}; "
        f"approved historical-evidence matches: {historical}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
