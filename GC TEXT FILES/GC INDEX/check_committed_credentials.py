#!/usr/bin/env python3
"""Reject high-confidence credentials while allowing reviewed exact false positives."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from dataclasses import dataclass
from typing import Iterable


CREDENTIAL_PATTERN = (
    r"sk-[A-Za-z0-9_-]{20,}"
    r"|gh[pousr]_[A-Za-z0-9]{20,}"
    r"|github_pat_[A-Za-z0-9_]{20,}"
    r"|AKIA[0-9A-Z]{16}"
    r"|AIza[0-9A-Za-z_-]{35}"
    r"|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"
)

# SHA-256 values identify seven reviewed, non-secret URL-path fragments in
# preserved public-source links from Medium, NIST, Reuters, and the Library of
# Congress, and the Smithsonian. The literal strings are not duplicated here. Any changed or new
# credential-shaped value remains blocked.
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
}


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
        detail = completed.stderr.strip()
        raise RuntimeError(detail or "git grep credential scan failed")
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
        matches = git_grep(tree=tree, staged=args.staged)
        violations, approved = evaluate_matches(matches)
    except (RuntimeError, ValueError) as exc:
        print(f"Credential scan failed: {exc}", file=sys.stderr)
        return 2

    if violations:
        print("High-confidence credential patterns were found in:", file=sys.stderr)
        for path in violations:
            print(f"  {path}", file=sys.stderr)
        return 1

    print(
        "Credential scan passed; "
        f"approved reviewed URL false-positive matches: {approved}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
