#!/usr/bin/env python3
"""Command-line interface for the preservation-safe converter prototype."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    ConverterError,
    convert_package_atomic,
    convert_and_write,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert one official OpenAI conversation JSON record to staged Markdown."
    )
    parser.add_argument("--export-dir", type=Path, default=DEFAULT_EXPORT_DIR)
    parser.add_argument("--source-zip", type=Path, default=DEFAULT_EXPORT_ZIP)
    parser.add_argument("--conversation-id", required=True)
    parser.add_argument(
        "--package-dir",
        type=Path,
        help="Preferred Phase 2 atomic package destination.",
    )
    parser.add_argument(
        "--output", type=Path, help="Legacy text-only staged Markdown destination."
    )
    parser.add_argument(
        "--manifest", type=Path, help="Legacy text-only sidecar destination."
    )
    parser.add_argument(
        "--allow-review-output",
        action="store_true",
        help="Permit staged output with unsupported parts or unresolved citations.",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        if args.package_dir:
            if args.output or args.manifest:
                raise ValueError(
                    "--package-dir cannot be combined with --output or --manifest"
                )
            manifest = convert_package_atomic(
                args.export_dir,
                args.conversation_id,
                args.package_dir,
                source_zip=args.source_zip,
                strict=not args.allow_review_output,
            )
        else:
            if not args.output or not args.manifest:
                raise ValueError(
                    "Use --package-dir, or provide both legacy --output and --manifest"
                )
            manifest = convert_and_write(
                args.export_dir,
                args.conversation_id,
                args.output,
                args.manifest,
                source_zip=args.source_zip,
                strict=not args.allow_review_output,
            )
    except (ConverterError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    paths = (
        {
            "package_path": manifest["package"]["package_path"],
            "package_status": manifest["package"]["package_status"],
        }
        if "package" in manifest
        else {
            "markdown_path": manifest["output"]["markdown_path"],
            "manifest_path": manifest["output"]["manifest_path"],
        }
    )
    print(json.dumps({
        "conversation_id": manifest["conversation_id"],
        "prototype_status": manifest["prototype_status"],
        "content_fidelity": manifest["validation"]["content_fidelity"],
        "citation_fidelity": manifest["validation"]["citation_fidelity"],
        "source_unchanged": manifest["source"]["source_unchanged"],
        **paths,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
