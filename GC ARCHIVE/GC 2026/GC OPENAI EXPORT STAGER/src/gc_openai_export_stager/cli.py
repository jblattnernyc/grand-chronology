"""Command-line interface for the Grand Chronology OpenAI Export Stager."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .stager import (
    STAGER_VERSION,
    inspect_export,
    prepare_review,
    stage_export,
    status_exit_code,
    verify_package,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gc_openai_export_stager",
        description=(
            "Inspect and stage one exact conversation from an explicitly supplied "
            "official OpenAI export ZIP. This utility never writes GC TEXT FILES."
        ),
    )
    parser.add_argument("--version", action="version", version=STAGER_VERSION)
    commands = parser.add_subparsers(dest="command", required=True)

    inspect_parser = commands.add_parser("inspect")
    inspect_parser.add_argument("--source-zip", type=Path, required=True)
    inspect_parser.add_argument("--conversation-id", required=True)
    inspect_parser.add_argument("--record", type=Path, required=True)

    stage_parser = commands.add_parser("stage")
    stage_parser.add_argument("--source-zip", type=Path, required=True)
    stage_parser.add_argument("--conversation-id", required=True)
    stage_parser.add_argument("--package-dir", type=Path, required=True)

    verify_parser = commands.add_parser("verify-package")
    verify_parser.add_argument("--package-dir", type=Path, required=True)
    verify_parser.add_argument("--record", type=Path, required=True)

    review_parser = commands.add_parser("prepare-review")
    review_parser.add_argument("--package-dir", type=Path, required=True)
    review_parser.add_argument("--record", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "inspect":
        record = inspect_export(args.source_zip, args.conversation_id, args.record)
    elif args.command == "stage":
        record = stage_export(
            args.source_zip, args.conversation_id, args.package_dir
        )
    elif args.command == "verify-package":
        record = verify_package(args.package_dir, args.record)
    else:
        record = prepare_review(args.package_dir, args.record)
    summary = {
        key: record.get(key)
        for key in (
            "record_type",
            "stager_status",
            "status",
            "package_integrity_status",
            "failure_categories",
            "authorized_for_gc_text_files",
            "verifier_invoked",
        )
        if key in record
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return status_exit_code(record)


if __name__ == "__main__":
    raise SystemExit(main())

