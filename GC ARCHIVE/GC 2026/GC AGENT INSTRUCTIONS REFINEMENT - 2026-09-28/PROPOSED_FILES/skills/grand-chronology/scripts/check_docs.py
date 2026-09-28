"""Read-only checks for the maintained Grand Chronology skill (standard library only).

Checks fixed files, inline Markdown links, ATX heading fragments, discovery of the
four references, selected stale paths, and the expected interface fields.
Does not implement a full Markdown or YAML parser; use the documented PyYAML
validator procedure for YAML. No applications, subprocesses, network, or writes.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

REFERENCES = ("session-review.md", "spreadsheets.md", "workspaces.md", "maintenance.md")
MARKDOWN = ("SKILL.md", *("references/" + name for name in REFERENCES))
REQUIRED = (*MARKDOWN, "agents/openai.yaml")
CANONICAL = ("AGENTS.md", "GC_GUIDELINES.md", "GIT_RECOVERY.md")
STALE = ("SUPPLEMANTARY", "Documents/AI/GRAND CHRONOLOGY", "GC APPS/GC VERIFIER/gc_verify_v2.py", "GC APPS/GC OPENAI EXPORT STAGER")


def prose(text: str) -> str:
    """Exclude fenced examples; inspect real headings and inline links only."""
    lines = []
    marker = None
    for line in text.splitlines():
        fence = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence:
            token = fence.group(1)
            if marker is None:
                marker = token
            elif token[0] == marker[0] and len(token) >= len(marker):
                marker = None
            continue
        if marker is None:
            lines.append(line)
    return "\n".join(lines)


def anchors(text: str) -> set[str]:
    result = set()
    counts: dict[str, int] = {}
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", prose(text), re.M):
        slug = re.sub(r"[^\w\s-]", "", heading.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(slug if count == 0 else f"{slug}-{count}")
    return result


def safe_file(path: Path, boundary: Path) -> bool:
    try:
        path.relative_to(boundary)
    except ValueError:
        return False
    current = path
    while True:
        if current.is_symlink():
            return False
        if current == boundary:
            break
        current = current.parent
    return path.is_file()


def check(root: Path, skill: Path) -> list[str]:
    if root.is_symlink() or skill.is_symlink():
        return ["Root and skill directory must not themselves be symbolic links"]
    # Normalize operating-system aliases such as macOS /var before checking
    # links inside the supplied documentation boundaries.
    root = root.resolve()
    skill = skill.resolve()
    errors = []
    texts = {}
    for rel in REQUIRED:
        path = skill / rel
        if not safe_file(path, skill):
            errors.append(f"Missing, nonregular, or symbolic-link skill file: {rel}")
            continue
        try:
            texts[rel] = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"Cannot read {rel}: {exc}")
    if len(texts) != len(REQUIRED):
        return errors
    front = re.match(r"\A---\n(.*?)\n---\n", texts["SKILL.md"], re.S)
    if not front or not re.search(r"^name: grand-chronology$", front.group(1), re.M) or not re.search(r"^description: \S", front.group(1), re.M):
        errors.append("Missing expected skill name/description frontmatter; full YAML validation is separate")
    interface = texts["agents/openai.yaml"]
    if not interface.startswith("interface:\n"):
        errors.append("Missing interface mapping")
    for key in ("display_name", "short_description", "default_prompt"):
        match = re.search(r"^  " + key + r": (.+)$", interface, re.M)
        try:
            value = json.loads(match.group(1)) if match else None
        except json.JSONDecodeError:
            value = None
        if not isinstance(value, str) or not value.strip():
            errors.append(f"Expected nonempty double-quoted interface field: {key}")
        elif key == "default_prompt" and "$grand-chronology" not in value:
            errors.append("default_prompt must identify $grand-chronology")
    allowed = { (skill / rel).resolve(): (skill / rel, skill) for rel in REQUIRED }
    allowed.update({(root / rel).resolve(): (root / rel, root) for rel in CANONICAL})
    reached = set()
    for rel in MARKDOWN:
        text = texts[rel]
        for stale in STALE:
            if stale in text:
                errors.append(f"Known stale active-path spelling in {rel}: {stale}")
        visible = re.sub(r"`+[^`\n]*`+", "", prose(text))
        for link in re.findall(r"\[[^\]\n]+\]\((<[^>]+>|[^)\s]+)\)", visible):
            parsed = urlsplit(link.strip("<>"))
            if parsed.scheme in ("https", "http", "mailto"):
                continue  # No network validation.
            if parsed.scheme or parsed.netloc:
                errors.append(f"Unsupported link scheme in {rel}: {link}")
                continue
            target = skill / rel if not parsed.path else (skill / rel).parent / unquote(parsed.path)
            # Reject links through symlinks before resolving dot segments.
            if any(p.is_symlink() for p in (target, *target.parents)):
                errors.append(f"Symbolic-link target in {rel}: {link}")
                continue
            resolved = target.resolve()
            if resolved not in allowed:
                errors.append(f"Target outside the fixed documentation scope in {rel}: {link}")
                continue
            original, boundary = allowed[resolved]
            if not safe_file(original, boundary):
                errors.append(f"Missing or unsafe link target in {rel}: {link}")
                continue
            if rel == "SKILL.md":
                reached.add(resolved)
            if parsed.fragment:
                target_text = original.read_text(encoding="utf-8")
                if unquote(parsed.fragment) not in anchors(target_text):
                    errors.append(f"Missing heading fragment in {rel}: {link}")
    for ref in REFERENCES:
        if (skill / "references" / ref).resolve() not in reached:
            errors.append(f"Reference not linked from SKILL.md: {ref}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--skill-dir", type=Path)
    args = parser.parse_args()
    errors = check(args.root, args.skill_dir or args.root / "skills/grand-chronology")
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    print("PASS: fixed skill files, inline local links, heading fragments, reference discovery, and metadata field conventions. Full YAML and behavioral validation are separate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
