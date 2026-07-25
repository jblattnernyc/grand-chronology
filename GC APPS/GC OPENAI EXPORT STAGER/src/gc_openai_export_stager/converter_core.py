#!/usr/bin/env python3
"""Preservation-safe OpenAI conversation JSON to Markdown conversion.

The module reads official OpenAI export material and writes only inside the
dedicated 2026-07-22 converter workspace.  It deliberately does not integrate
with ``GC TEXT FILES`` or any Grand Chronology application.
"""

from __future__ import annotations

import hashlib
import json
import mimetypes
import os
import re
import shutil
import tempfile
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Iterator


VERSION = "0.4.0-phase3"
WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_EXPORT_DIR = Path(
    "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
    "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
    "2026-07-21-19-34-12-fd8235ccc41d44dd98932118f80c0d52"
)
DEFAULT_EXPORT_ZIP = Path(str(DEFAULT_EXPORT_DIR) + ".zip")
EXPECTED_EXPORT_ZIP_SHA256 = (
    "4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92"
)

ROLE_MARKER_RE = re.compile(r"^## (USER|ASSISTANT)[ \t]*$", re.MULTILINE)
ROLE_MARKER_COLLISION_RE = re.compile(
    r"^## (?:USER|ASSISTANT)[ \t]*$", re.MULTILINE
)
CITATION_WRAPPER_RE = re.compile(
    r"\ue200(?P<kind>cite|i)\ue202(?P<body>[^\ue201]*)\ue201"
)
CITATION_TOKEN_RE = re.compile(
    r"turn(?P<turn>\d+)(?P<type>[a-z_]+?)(?P<index>\d+)(?:\b|$)",
    re.IGNORECASE,
)
INTERNAL_REFERENCE_RE = re.compile(
    r"turn\d+[a-z_]+\d+(?:cite)*(?=turn|\b)", re.IGNORECASE
)
URL_RE = re.compile(r"https?://[^\s<>)\]}]+", re.IGNORECASE)
DISPLAY_CONTROL_RE = re.compile(r"[\ue203-\ue20f]")
SAFE_ASSET_SUFFIX_RE = re.compile(r"^\.[a-z0-9]{1,8}$")
SAFE_IMAGE_SUFFIXES = {
    ".avif",
    ".bmp",
    ".gif",
    ".heic",
    ".jpeg",
    ".jpg",
    ".png",
    ".tif",
    ".tiff",
    ".webp",
}
MEDIA_TYPE_SUFFIXES = {
    "image/avif": ".avif",
    "image/bmp": ".bmp",
    "image/gif": ".gif",
    "image/heic": ".heic",
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/tiff": ".tiff",
    "image/webp": ".webp",
}

HIDDEN_CONTENT_TYPES = {
    "thoughts",
    "reasoning_recap",
    "user_editable_context",
    "computer_initialize_state",
}
INLINE_REFERENCE_TYPES = {
    "grouped_webpages",
    "grouped_webpages_model_predicted_fallback",
    "image_v2",
    "image_inline",
    "image_group",
    "webpage",
    "nav_list",
    "products",
    "video",
    "alt_text",
    "forecast",
    "stock",
    "attribution",
}
NON_SOURCE_TOOL_LABELS = {
    "calculator": "calculation",
    "finance": "financial data",
    "forecast": "forecast data",
    "stock": "market data",
}


class ConverterError(RuntimeError):
    """Base class for controlled converter failures."""


class ConversationNotFoundError(ConverterError):
    """Raised when a direct conversation ID is absent."""


class DuplicateConversationIDError(ConverterError):
    """Raised when an export contains more than one requested ID."""


class UnsupportedVisibleContentError(ConverterError):
    """Raised when visible content cannot be rendered without information loss."""


class CitationResolutionError(ConverterError):
    """Raised when an internal citation wrapper cannot be resolved."""


class EmptyVisibleConversationError(ConverterError):
    """Raised when the active branch contains no renderable visible messages."""


class OutputBoundaryError(ConverterError):
    """Raised when a write target is outside the dedicated workspace."""


class AssetResolutionError(ConverterError):
    """Raised when a visible source asset cannot be safely packaged."""


class PackageExistsError(ConverterError):
    """Raised when an atomic package destination already exists."""


_ASSET_CATALOG_CACHE: dict[str, dict[str, Any]] = {}
_ASSET_HASH_CACHE: dict[str, tuple[int, int, str]] = {}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def require_output_path(path: Path) -> Path:
    """Return an absolute path only when it is inside the converter workspace."""
    resolved = path.resolve()
    root = WORKSPACE_ROOT.resolve()
    if resolved != root and root not in resolved.parents:
        raise OutputBoundaryError(f"Refusing write outside converter workspace: {resolved}")
    return resolved


def write_text(path: Path, value: str) -> None:
    destination = require_output_path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(value, encoding="utf-8", newline="\n")


def write_json(path: Path, value: Any) -> None:
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def cached_sha256_file(path: Path) -> str:
    """Hash an immutable source file once per observed size and mtime."""
    resolved = path.resolve()
    stat = resolved.stat()
    key = str(resolved)
    cached = _ASSET_HASH_CACHE.get(key)
    signature = (stat.st_size, stat.st_mtime_ns)
    if cached and cached[:2] == signature:
        return cached[2]
    digest = sha256_file(resolved)
    _ASSET_HASH_CACHE[key] = (signature[0], signature[1], digest)
    return digest


def load_asset_catalog(export_dir: Path) -> dict[str, Any]:
    """Load top-level export assets and original-name metadata read-only."""
    resolved = export_dir.resolve()
    key = str(resolved)
    cached = _ASSET_CATALOG_CACHE.get(key)
    if cached is not None:
        return cached
    source_files = {
        path.name: path.resolve()
        for path in resolved.iterdir()
        if path.is_file()
    }
    name_map_path = resolved / "conversation_asset_file_names.json"
    name_map: dict[str, str] = {}
    if name_map_path.is_file():
        loaded = load_json(name_map_path)
        if isinstance(loaded, dict):
            name_map = {
                str(filename): str(original)
                for filename, original in loaded.items()
                if isinstance(filename, str) and isinstance(original, str)
            }
    catalog = {
        "export_dir": resolved,
        "source_files": source_files,
        "available_filenames": set(source_files),
        "original_names": name_map,
    }
    _ASSET_CATALOG_CACHE[key] = catalog
    return catalog


def resolve_asset_filename(pointer: str, available: set[str]) -> str:
    """Resolve a source pointer to one top-level official-export filename."""
    identifier = pointer.split("://", 1)[-1]
    identifier = identifier.split("?", 1)[0].rstrip("/")
    basename = Path(identifier).name
    candidates = [basename]
    if basename and not basename.endswith(".dat"):
        candidates.append(f"{basename}.dat")
    return next((candidate for candidate in candidates if candidate in available), "")


def detect_asset_media_signature(path: Path) -> dict[str, str]:
    """Identify a supported image type from file-header bytes only.

    This is deliberately independent of the original filename and the export's
    generic ``.dat`` storage name. It establishes media-type identity, not a
    complete decoder-level proof that every byte of the image is well formed.
    """
    with path.open("rb") as handle:
        header = handle.read(64)
    detected = ""
    signature = "UNRECOGNIZED"
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        detected, signature = "image/png", "PNG"
    elif header.startswith(b"\xff\xd8\xff"):
        detected, signature = "image/jpeg", "JPEG"
    elif header.startswith((b"GIF87a", b"GIF89a")):
        detected, signature = "image/gif", "GIF"
    elif len(header) >= 12 and header[:4] == b"RIFF" and header[8:12] == b"WEBP":
        detected, signature = "image/webp", "WEBP"
    elif header.startswith(b"BM"):
        detected, signature = "image/bmp", "BMP"
    elif header.startswith((b"II*\x00", b"MM\x00*")):
        detected, signature = "image/tiff", "TIFF"
    elif len(header) >= 12 and header[4:8] == b"ftyp":
        brands = {
            header[index : index + 4]
            for index in range(8, min(len(header), 40), 4)
        }
        if brands & {b"avif", b"avis"}:
            detected, signature = "image/avif", "ISO_BMFF_AVIF"
        elif brands & {
            b"heic",
            b"heix",
            b"hevc",
            b"hevx",
            b"heim",
            b"heis",
            b"mif1",
            b"msf1",
        }:
            detected, signature = "image/heic", "ISO_BMFF_HEIC"
    return {
        "detected_media_type": detected,
        "detected_suffix": MEDIA_TYPE_SUFFIXES.get(detected, ".bin"),
        "signature_family": signature,
        "header_prefix_hex": header[:16].hex(),
    }


def normalized_declared_media_type(original_filename: str) -> str:
    media_type = mimetypes.guess_type(original_filename)[0] or ""
    return "image/jpeg" if media_type == "image/jpg" else media_type


def _escape_image_alt(value: str) -> str:
    cleaned = re.sub(r"\s+", " ", value).strip() or "Visible conversation asset"
    return cleaned.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def resolve_asset_part(
    part: dict[str, Any], asset_index: int, catalog: dict[str, Any]
) -> dict[str, Any]:
    """Build a deterministic, checksum-backed asset packaging record."""
    pointer = str(part.get("asset_pointer") or "")
    scheme = pointer.split("://", 1)[0] if "://" in pointer else "NONE"
    export_filename = resolve_asset_filename(
        pointer, catalog["available_filenames"]
    )
    source_path = catalog["source_files"].get(export_filename)
    original_filename = str(catalog["original_names"].get(export_filename) or "")
    declared_media_type = normalized_declared_media_type(original_filename)
    record: dict[str, Any] = {
        "asset_index": asset_index,
        "asset_pointer": pointer,
        "pointer_scheme": scheme,
        "resolved_export_filename": export_filename,
        "original_filename": original_filename,
        "source_exists": bool(source_path),
        "source_path": str(source_path) if source_path else "",
        "source_size_bytes": source_path.stat().st_size if source_path else 0,
        "source_sha256": "",
        "declared_media_type": declared_media_type,
        "detected_media_type": "",
        "media_type": "",
        "detected_suffix": "",
        "signature_family": "",
        "header_prefix_hex": "",
        "signature_validation_status": "NOT_EVALUATED",
        "markdown_relative_path": "",
        "destination_filename": "",
        "quarantine_category": "",
        "width": part.get("width"),
        "height": part.get("height"),
    }
    if scheme not in {"file-service", "sediment"}:
        record["quarantine_category"] = "ASSET_POINTER_SCHEME_UNSUPPORTED"
    elif not source_path:
        record["quarantine_category"] = "ASSET_SOURCE_MISSING"
    else:
        digest = cached_sha256_file(source_path)
        detection = detect_asset_media_signature(source_path)
        record.update(detection)
        record["media_type"] = detection["detected_media_type"]
        suffix = detection["detected_suffix"]
        if not detection["detected_media_type"]:
            record["quarantine_category"] = "ASSET_SIGNATURE_UNRECOGNIZED"
            record["signature_validation_status"] = "UNRECOGNIZED"
        elif not declared_media_type:
            record["quarantine_category"] = "ASSET_DECLARED_MEDIA_TYPE_MISSING"
            record["signature_validation_status"] = "DECLARED_TYPE_MISSING"
        elif declared_media_type != detection["detected_media_type"]:
            record["quarantine_category"] = "ASSET_SIGNATURE_MEDIA_TYPE_MISMATCH"
            record["signature_validation_status"] = "MISMATCH"
        else:
            record["signature_validation_status"] = "MATCH"
        destination = f"asset-{asset_index:04d}-{digest[:16]}{suffix}"
        record.update(
            {
                "source_sha256": digest,
                "destination_filename": destination,
                "markdown_relative_path": f"assets/{destination}",
                "markdown_kind": "image" if suffix != ".bin" else "link",
            }
        )
    label = original_filename or export_filename or pointer or "Visible conversation asset"
    record["markdown_alt"] = _escape_image_alt(label)
    return record


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def conversation_shards(export_dir: Path) -> list[Path]:
    numbered = sorted(export_dir.glob("conversations-*.json"))
    if numbered:
        return numbered
    single = export_dir / "conversations.json"
    return [single] if single.is_file() else []


def iter_conversations(export_dir: Path) -> Iterator[tuple[Path, dict[str, Any]]]:
    shards = conversation_shards(export_dir)
    if not shards:
        raise ConverterError(f"No conversation JSON files found in {export_dir}")
    for shard in shards:
        rows = load_json(shard)
        if not isinstance(rows, list):
            raise ConverterError(f"Conversation shard is not a JSON list: {shard}")
        for row in rows:
            if isinstance(row, dict):
                yield shard, row


def get_conversation_id(conversation: dict[str, Any]) -> str:
    return str(conversation.get("id") or conversation.get("conversation_id") or "")


def find_conversation(export_dir: Path, requested_id: str) -> tuple[Path, dict[str, Any]]:
    matches = [
        (shard, conversation)
        for shard, conversation in iter_conversations(export_dir)
        if get_conversation_id(conversation) == requested_id
    ]
    if not matches:
        raise ConversationNotFoundError(
            f"Conversation ID {requested_id} is absent from {export_dir}"
        )
    if len(matches) > 1:
        raise DuplicateConversationIDError(
            f"Conversation ID {requested_id} occurs {len(matches)} times"
        )
    return matches[0]


def active_branch(conversation: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """Follow ``current_node`` through parents and return the root-to-leaf branch."""
    mapping = conversation.get("mapping")
    current = conversation.get("current_node")
    if not isinstance(mapping, dict):
        raise ConverterError("Conversation mapping is absent or malformed")
    if not current or current not in mapping:
        raise ConverterError("Conversation current_node is absent from mapping")
    reverse: list[tuple[str, dict[str, Any]]] = []
    seen: set[str] = set()
    node_id = str(current)
    while node_id:
        if node_id not in mapping:
            raise ConverterError(f"Active branch parent {node_id} is absent from mapping")
        if node_id in seen:
            raise ConverterError(f"Cycle detected in active branch at {node_id}")
        seen.add(node_id)
        node = mapping[node_id]
        if not isinstance(node, dict):
            raise ConverterError(f"Active branch node {node_id} is malformed")
        reverse.append((node_id, node))
        parent = node.get("parent")
        node_id = str(parent) if parent else ""
    reverse.reverse()
    return reverse


def _usable_url(url: str) -> bool:
    lowered = url.lower()
    if not lowered.startswith(("http://", "https://")):
        return False
    if "images.openai.com/" in lowered:
        return False
    if re.match(r"https?://(?:chat\.openai\.com|chatgpt\.com)/(?:c|share)/", lowered):
        return False
    return True


def urls_in_text(text: str) -> list[str]:
    return sorted({url.rstrip(".,;:") for url in URL_RE.findall(text) if _usable_url(url)})


def _escape_link_label(value: str) -> str:
    cleaned = re.sub(r"\s+", " ", value).strip() or "Source"
    return cleaned.replace("[", "\\[").replace("]", "\\]")


def _direct_reference_objects(reference: dict[str, Any]) -> Iterator[dict[str, Any]]:
    """Yield primary cited objects, excluding search-engine supporting candidates."""
    yield reference
    for key in ("items", "images", "sources", "products", "videos"):
        values = reference.get(key)
        if isinstance(values, list):
            for value in values:
                if isinstance(value, dict):
                    yield value


def _link_from_object(value: dict[str, Any]) -> dict[str, str] | None:
    url = value.get("url") or value.get("source_url")
    if not isinstance(url, str) or not _usable_url(url):
        return None
    label = value.get("attribution") or value.get("title") or "Source"
    return {"label": str(label).strip() or "Source", "url": url}


def _deduplicate_links(links: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    answer: list[dict[str, str]] = []
    seen: set[str] = set()
    for link in links:
        if link["url"] in seen:
            continue
        seen.add(link["url"])
        answer.append(link)
    return answer


def reference_links(reference: dict[str, Any]) -> list[dict[str, str]]:
    return _deduplicate_links(
        link
        for value in _direct_reference_objects(reference)
        for link in [_link_from_object(value)]
        if link is not None
    )


def reference_urls(reference: dict[str, Any]) -> list[str]:
    answer = {link["url"] for link in reference_links(reference)}
    for key in ("alt", "prompt_text"):
        value = reference.get(key)
        if isinstance(value, str):
            answer.update(urls_in_text(value))
    return sorted(answer)


def render_links(links: list[dict[str, str]], image: bool = False) -> str:
    rendered: list[str] = []
    for link in links:
        label = _escape_link_label(link["label"])
        if image:
            label = f"Image: {label}"
        rendered.append(f"[{label}]({link['url']})")
    return "(" + "; ".join(rendered) + ")" if rendered else ""


def render_reference(reference: dict[str, Any], image: bool = False) -> str:
    for key in ("alt", "prompt_text"):
        value = reference.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return render_links(reference_links(reference), image=image)


def _reference_lookup(
    references: list[dict[str, Any]],
) -> dict[tuple[str, int], list[dict[str, str]]]:
    lookup: dict[tuple[str, int], list[dict[str, str]]] = defaultdict(list)
    for reference in references:
        for value in _direct_reference_objects(reference):
            link = _link_from_object(value)
            refs = value.get("refs")
            if link is None or not isinstance(refs, list):
                continue
            for ref in refs:
                if not isinstance(ref, dict):
                    continue
                ref_type = str(ref.get("ref_type") or "").lower()
                ref_index = ref.get("ref_index")
                if ref_type and isinstance(ref_index, int):
                    lookup[(ref_type, ref_index)].append(link)
    return {key: _deduplicate_links(value) for key, value in lookup.items()}


def _meaningful_inline_references(
    references: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    answer: list[dict[str, Any]] = []
    for reference in references:
        if reference.get("type") not in INLINE_REFERENCE_TYPES:
            continue
        if (
            str(reference.get("alt") or "").strip()
            or str(reference.get("prompt_text") or "").strip()
            or reference_links(reference)
        ):
            answer.append(reference)
    return answer


def render_citations(text: str, metadata: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """Replace internal citation wrappers with source-backed Markdown links."""
    references = metadata.get("content_references") or []
    references = [value for value in references if isinstance(value, dict)]
    matches = list(CITATION_WRAPPER_RE.finditer(text))
    lookup = _reference_lookup(references)
    inline = _meaningful_inline_references(references)
    sequential = len(inline) == len(matches)
    image_queue = [
        value
        for value in inline
        if value.get("type") in {"image_v2", "image_inline", "image_group"}
    ]
    image_index = 0
    resolved: list[dict[str, Any]] = []
    unresolved: list[str] = []
    quarantine_items: list[dict[str, Any]] = []
    expected_urls: set[str] = set()
    rendered_urls: set[str] = set()
    match_index = 0

    def replacement(match: re.Match[str]) -> str:
        nonlocal image_index, match_index
        kind = match.group("kind")
        body = match.group("body")
        selected: dict[str, Any] | None = None
        links: list[dict[str, str]] = []
        rendered = ""
        method = ""

        if sequential:
            selected = inline[match_index]
            method = "sequential_content_reference"
        elif kind == "i" and image_index < len(image_queue):
            selected = image_queue[image_index]
            image_index += 1
            method = "sequential_image_reference"
        else:
            token_types: list[str] = []
            for raw_token in body.split("\ue202"):
                token = CITATION_TOKEN_RE.fullmatch(raw_token.strip())
                if token:
                    token_type = token.group("type").lower()
                    token_types.append(token_type)
                    key = (token_type, int(token.group("index")))
                    links.extend(lookup.get(key, []))
            links = _deduplicate_links(links)
            if links:
                method = "reference_token_lookup"
            elif token_types and all(value in NON_SOURCE_TOOL_LABELS for value in token_types):
                labels = list(dict.fromkeys(NON_SOURCE_TOOL_LABELS[value] for value in token_types))
                rendered = "*[" + "; ".join(labels) + "]*"
                method = "non_source_tool_annotation"

        if selected is not None:
            rendered = render_reference(selected, image=(kind == "i"))
        elif not rendered:
            rendered = render_links(links, image=(kind == "i"))

        match_index += 1
        if not rendered:
            unresolved.append(match.group(0))
            parsed_tokens = [
                raw_token.strip()
                for raw_token in body.split("\ue202")
                if CITATION_TOKEN_RE.fullmatch(raw_token.strip())
            ]
            category = (
                "UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES"
                if not references
                else "UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN"
                if not parsed_tokens
                else "UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE"
            )
            quarantine_items.append(
                {
                    "category": category,
                    "kind": kind,
                    "internal_reference": body,
                    "tokens": parsed_tokens,
                    "rendered": match.group(0),
                }
            )
            return match.group(0)
        urls = urls_in_text(rendered)
        expected_urls.update(urls)
        rendered_urls.update(urls)
        resolved.append(
            {
                "kind": kind,
                "internal_reference": body,
                "method": method,
                "rendered": rendered,
                "urls": urls,
            }
        )
        if not urls and method != "non_source_tool_annotation":
            category = (
                "SOURCE_CITATION_INVALID_URL_PLACEHOLDER"
                if "invalid url" in rendered.lower()
                else "SOURCE_CITATION_WITHOUT_USABLE_URL"
            )
            quarantine_items.append(
                {
                    "category": category,
                    "kind": kind,
                    "internal_reference": body,
                    "tokens": [],
                    "rendered": rendered,
                }
            )
        return rendered

    rendered_text = CITATION_WRAPPER_RE.sub(replacement, text)
    rendered_text = DISPLAY_CONTROL_RE.sub("", rendered_text)
    raw_reference_surface = CITATION_WRAPPER_RE.sub("", rendered_text)
    for match in INTERNAL_REFERENCE_RE.finditer(raw_reference_surface):
        quarantine_items.append(
            {
                "category": "RAW_INTERNAL_REFERENCE",
                "kind": "raw",
                "internal_reference": match.group(0),
                "tokens": [match.group(0)],
                "rendered": match.group(0),
            }
        )
    all_primary_metadata_urls = sorted(
        {
            url
            for reference in references
            for url in reference_urls(reference)
            if _usable_url(url)
        }
    )
    report = {
        "wrapper_count": len(matches),
        "resolved_wrapper_count": len(resolved),
        "unresolved_wrapper_count": len(unresolved),
        "unresolved_wrappers": unresolved,
        "resolutions": resolved,
        "source_citation_without_url_count": sum(
            item["category"]
            in {
                "SOURCE_CITATION_WITHOUT_USABLE_URL",
                "SOURCE_CITATION_INVALID_URL_PLACEHOLDER",
            }
            for item in quarantine_items
        ),
        "raw_internal_reference_count": sum(
            item["category"] == "RAW_INTERNAL_REFERENCE"
            for item in quarantine_items
        ),
        "quarantine_items": quarantine_items,
        "quarantine_category_counts": dict(
            Counter(item["category"] for item in quarantine_items)
        ),
        "expected_inline_source_urls": sorted(expected_urls),
        "rendered_inline_source_urls": sorted(rendered_urls),
        "all_primary_metadata_urls": all_primary_metadata_urls,
    }
    return rendered_text, report


def _message_text(
    content: dict[str, Any],
    *,
    asset_mode: str,
    asset_catalog: dict[str, Any] | None,
    next_asset_index: int,
) -> tuple[str, list[dict[str, Any]], list[dict[str, Any]], int]:
    unsupported: list[dict[str, Any]] = []
    assets: list[dict[str, Any]] = []
    parts = content.get("parts")
    if isinstance(parts, list):
        texts: list[str] = []
        for index, part in enumerate(parts):
            if isinstance(part, str):
                texts.append(part)
            elif (
                isinstance(part, dict)
                and part.get("content_type") == "image_asset_pointer"
                and asset_mode == "package"
            ):
                if asset_catalog is None:
                    raise AssetResolutionError(
                        "Asset packaging requires an official export directory"
                    )
                next_asset_index += 1
                asset = resolve_asset_part(part, next_asset_index, asset_catalog)
                asset["part_index"] = index
                assets.append(asset)
                if asset["source_exists"] and not asset["quarantine_category"]:
                    if asset["markdown_kind"] == "image":
                        texts.append(
                            f"![{asset['markdown_alt']}]"
                            f"({asset['markdown_relative_path']})"
                        )
                    else:
                        texts.append(
                            f"[Visible asset: {asset['markdown_alt']}]"
                            f"({asset['markdown_relative_path']})"
                        )
                else:
                    texts.append(
                        "[UNRESOLVED VISIBLE ASSET: "
                        f"{asset['asset_pointer'] or 'missing pointer'}]"
                    )
            else:
                unsupported.append(
                    {
                        "part_index": index,
                        "part_type": type(part).__name__,
                        "keys": sorted(part) if isinstance(part, dict) else [],
                    }
                )
        return "\n".join(texts), unsupported, assets, next_asset_index
    for key in ("text", "result"):
        value = content.get(key)
        if isinstance(value, str):
            return value, unsupported, assets, next_asset_index
    unsupported.append(
        {
            "part_index": None,
            "part_type": "missing_supported_text_field",
            "keys": sorted(content),
        }
    )
    return "", unsupported, assets, next_asset_index


def visible_messages(
    conversation: dict[str, Any],
    *,
    asset_mode: str = "block",
    export_dir: Path | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if asset_mode not in {"block", "package"}:
        raise ConverterError(f"Unknown asset mode: {asset_mode}")
    messages: list[dict[str, Any]] = []
    excluded: list[dict[str, str]] = []
    unsupported: list[dict[str, Any]] = []
    visible_assets: list[dict[str, Any]] = []
    asset_catalog = (
        load_asset_catalog(export_dir)
        if asset_mode == "package" and export_dir is not None
        else None
    )
    next_asset_index = 0
    for node_id, node in active_branch(conversation):
        message = node.get("message")
        if not isinstance(message, dict):
            excluded.append({"node_id": node_id, "reason": "no_message"})
            continue
        role = str((message.get("author") or {}).get("role") or "")
        content = message.get("content")
        content = content if isinstance(content, dict) else {}
        content_type = str(content.get("content_type") or "")
        recipient = message.get("recipient")
        if role not in {"user", "assistant"}:
            excluded.append({"node_id": node_id, "reason": f"non_visible_role:{role or 'none'}"})
            continue
        if content_type in HIDDEN_CONTENT_TYPES:
            excluded.append({"node_id": node_id, "reason": f"hidden_content_type:{content_type}"})
            continue
        if role == "assistant" and recipient not in {None, "", "all"}:
            excluded.append({"node_id": node_id, "reason": f"non_visible_recipient:{recipient}"})
            continue
        text, unsupported_parts, message_assets, next_asset_index = _message_text(
            content,
            asset_mode=asset_mode,
            asset_catalog=asset_catalog,
            next_asset_index=next_asset_index,
        )
        for item in unsupported_parts:
            unsupported.append(
                {
                    "node_id": node_id,
                    "role": role,
                    "content_type": content_type,
                    **item,
                }
            )
        for asset in message_assets:
            asset.update(
                {
                    "node_id": node_id,
                    "role": role,
                    "content_type": content_type,
                }
            )
            visible_assets.append(asset)
        if not text.strip():
            excluded.append({"node_id": node_id, "reason": "empty_visible_text"})
            continue
        metadata = message.get("metadata")
        metadata = metadata if isinstance(metadata, dict) else {}
        rendered_text, citation = render_citations(text.strip("\n"), metadata)
        rendered_text = rendered_text.strip("\n")
        markdown_text = escape_role_marker_collisions(rendered_text)
        messages.append(
            {
                "node_id": node_id,
                "role": role,
                "source_text": text.strip("\n"),
                "rendered_text": rendered_text,
                "markdown_text": markdown_text,
                "escaped_role_marker_line_count": len(
                    ROLE_MARKER_COLLISION_RE.findall(rendered_text)
                ),
                "content_type": content_type,
                "create_time": message.get("create_time"),
                "model_slug": metadata.get("model_slug"),
                "citation": citation,
                "assets": message_assets,
            }
        )
    diagnostics = {
        "active_branch_node_count": len(active_branch(conversation)),
        "visible_message_count": len(messages),
        "no_visible_messages": not messages,
        "excluded_nodes": excluded,
        "excluded_reason_counts": dict(Counter(item["reason"] for item in excluded)),
        "unsupported_visible_parts": unsupported,
        "asset_mode": asset_mode,
        "visible_assets": visible_assets,
        "visible_asset_count": len(visible_assets),
        "resolved_asset_count": sum(
            asset["source_exists"] and not asset["quarantine_category"]
            for asset in visible_assets
        ),
        "missing_asset_count": sum(
            asset["quarantine_category"] == "ASSET_SOURCE_MISSING"
            for asset in visible_assets
        ),
        "asset_validation_failure_count": sum(
            bool(asset["quarantine_category"]) for asset in visible_assets
        ),
        "signature_validated_asset_count": sum(
            asset["signature_validation_status"] == "MATCH"
            for asset in visible_assets
        ),
        "asset_quarantine_category_counts": dict(
            Counter(
                asset["quarantine_category"]
                for asset in visible_assets
                if asset["quarantine_category"]
            )
        ),
        "escaped_role_marker_line_count": sum(
            message["escaped_role_marker_line_count"] for message in messages
        ),
    }
    return messages, diagnostics


def escape_role_marker_collisions(text: str) -> str:
    """Escape literal transcript-marker lines while preserving visible wording.

    A leading backslash makes Markdown render the literal ``##`` text instead
    of interpreting it as a transcript boundary.  The escape is therefore
    presentational and reversible; it does not alter the visible content.
    """
    return ROLE_MARKER_COLLISION_RE.sub(lambda match: "\\" + match.group(0), text)


def render_markdown(conversation: dict[str, Any], messages: list[dict[str, Any]]) -> str:
    title = (
        str(conversation.get("title") or "Untitled Conversation")
        .replace("\n", " ")
        .strip()
    )
    sections = [f"# {title}"]
    for message in messages:
        sections.append(f"## {message['role'].upper()}\n\n{message['markdown_text']}")
    return "\n\n".join(sections).rstrip() + "\n"


def parse_generated_markdown(text: str) -> dict[str, Any]:
    markers = list(ROLE_MARKER_RE.finditer(text))
    messages: list[dict[str, str]] = []
    for index, marker in enumerate(markers):
        end = markers[index + 1].start() if index + 1 < len(markers) else len(text)
        messages.append(
            {
                "role": marker.group(1).lower(),
                "text": text[marker.end() : end].strip("\n"),
            }
        )
    header = text[: markers[0].start()] if markers else text
    title = re.search(r"^# (.+?)\s*$", header, re.MULTILINE)
    return {"title": title.group(1).strip() if title else "", "messages": messages}


def normalize_surface(text: str) -> str:
    value = unicodedata.normalize("NFC", text.replace("\r\n", "\n").replace("\r", "\n"))
    return "\n".join(line.rstrip() for line in value.strip("\n").split("\n"))


def validate_rendered_markdown(
    conversation: dict[str, Any], messages: list[dict[str, Any]], markdown: str
) -> dict[str, Any]:
    parsed = parse_generated_markdown(markdown)
    expected = [
        (message["role"], normalize_surface(message["markdown_text"]))
        for message in messages
    ]
    observed = [
        (message["role"], normalize_surface(message["text"])) for message in parsed["messages"]
    ]
    unresolved = CITATION_WRAPPER_RE.findall(markdown)
    internal = INTERNAL_REFERENCE_RE.findall(markdown)
    expected_urls = sorted(
        {
            url
            for message in messages
            for url in message["citation"]["expected_inline_source_urls"]
        }
    )
    rendered_urls = urls_in_text(markdown)
    missing_urls = sorted(set(expected_urls) - set(rendered_urls))
    source_citations_without_urls = sum(
        message["citation"]["source_citation_without_url_count"]
        for message in messages
    )
    content_fidelity = "EXACT" if expected == observed else "DEFECTIVE"
    citation_fidelity = (
        "PRESERVED"
        if not unresolved
        and not internal
        and not missing_urls
        and not source_citations_without_urls
        else "DEGRADED"
    )
    return {
        "conversation_id": get_conversation_id(conversation),
        "content_fidelity": content_fidelity,
        "citation_fidelity": citation_fidelity,
        "expected_message_count": len(expected),
        "observed_message_count": len(observed),
        "expected_roles": [role for role, _ in expected],
        "observed_roles": [role for role, _ in observed],
        "unresolved_citation_wrapper_count": len(unresolved),
        "unresolved_internal_reference_count": len(internal),
        "expected_inline_source_urls": expected_urls,
        "rendered_source_urls": rendered_urls,
        "missing_expected_source_urls": missing_urls,
        "source_citation_without_url_count": source_citations_without_urls,
        "validation_pass": content_fidelity == "EXACT" and citation_fidelity == "PRESERVED",
    }


def build_conversion(
    conversation: dict[str, Any],
    *,
    strict: bool = True,
    asset_mode: str = "block",
    export_dir: Path | None = None,
) -> tuple[str, dict[str, Any]]:
    messages, diagnostics = visible_messages(
        conversation, asset_mode=asset_mode, export_dir=export_dir
    )
    unresolved = [
        item
        for message in messages
        for item in message["citation"]["unresolved_wrappers"]
    ]
    source_citations_without_urls = sum(
        message["citation"]["source_citation_without_url_count"]
        for message in messages
    )
    citation_quarantine_items = [
        {
            "message_index": message_index,
            "node_id": message["node_id"],
            "role": message["role"],
            **item,
        }
        for message_index, message in enumerate(messages)
        for item in message["citation"]["quarantine_items"]
    ]
    citation_quarantine_counts = dict(
        Counter(item["category"] for item in citation_quarantine_items)
    )
    if strict and not messages:
        raise EmptyVisibleConversationError(
            "Conversation active branch contains no renderable visible messages"
        )
    if strict and diagnostics["unsupported_visible_parts"]:
        raise UnsupportedVisibleContentError(
            f"Conversation contains {len(diagnostics['unsupported_visible_parts'])} "
            "unsupported visible content parts"
        )
    if strict and diagnostics["asset_validation_failure_count"]:
        raise AssetResolutionError(
            "Conversation contains "
            f"{diagnostics['asset_validation_failure_count']} visible assets that "
            "fail source resolution or media-signature validation"
        )
    if strict and (unresolved or source_citations_without_urls):
        raise CitationResolutionError(
            "Conversation contains "
            f"{len(unresolved)} unresolved citation wrappers and "
            f"{source_citations_without_urls} source citations without usable URLs"
        )
    markdown = render_markdown(conversation, messages)
    validation = validate_rendered_markdown(conversation, messages, markdown)
    if strict and validation["content_fidelity"] != "EXACT":
        raise ConverterError("Generated Markdown failed the exact round-trip check")
    if strict and validation["citation_fidelity"] != "PRESERVED":
        raise CitationResolutionError(
            "Generated Markdown retains unresolved internal references, omits an "
            "expected source URL, or contains a source citation without a usable URL"
        )
    manifest = {
        "converter_version": VERSION,
        "generated_at_utc": utc_now(),
        "conversation_id": get_conversation_id(conversation),
        "title": conversation.get("title"),
        "create_time": conversation.get("create_time"),
        "update_time": conversation.get("update_time"),
        "current_node": conversation.get("current_node"),
        "default_model_slug": conversation.get("default_model_slug"),
        "visible_model_slugs": sorted(
            {str(message["model_slug"]) for message in messages if message.get("model_slug")}
        ),
        "diagnostics": diagnostics,
        "asset_summary": {
            "asset_mode": asset_mode,
            "visible_asset_count": diagnostics["visible_asset_count"],
            "resolved_asset_count": diagnostics["resolved_asset_count"],
            "missing_asset_count": diagnostics["missing_asset_count"],
            "asset_validation_failure_count": diagnostics[
                "asset_validation_failure_count"
            ],
            "signature_validated_asset_count": diagnostics[
                "signature_validated_asset_count"
            ],
            "signature_policy": "MAGIC_HEADER_MATCHES_DECLARED_ORIGINAL_FILENAME",
            "quarantine_category_counts": diagnostics[
                "asset_quarantine_category_counts"
            ],
            "packaging_ready": (
                asset_mode == "package"
                and not diagnostics["asset_validation_failure_count"]
                and not diagnostics["unsupported_visible_parts"]
            ),
        },
        "citation_summary": {
            "wrapper_count": sum(message["citation"]["wrapper_count"] for message in messages),
            "resolved_wrapper_count": sum(
                message["citation"]["resolved_wrapper_count"] for message in messages
            ),
            "unresolved_wrapper_count": sum(
                message["citation"]["unresolved_wrapper_count"] for message in messages
            ),
            "source_citation_without_url_count": source_citations_without_urls,
            "raw_internal_reference_count": sum(
                message["citation"]["raw_internal_reference_count"]
                for message in messages
            ),
            "quarantine_item_count": len(citation_quarantine_items),
            "quarantine_category_counts": citation_quarantine_counts,
            "expected_inline_source_url_count": len(
                {
                    url
                    for message in messages
                    for url in message["citation"]["expected_inline_source_urls"]
                }
            ),
            "all_primary_metadata_url_count": len(
                {
                    url
                    for message in messages
                    for url in message["citation"]["all_primary_metadata_urls"]
                }
            ),
        },
        "citation_quarantine": {
            "status": "QUARANTINE" if citation_quarantine_items else "CLEAR",
            "category_counts": citation_quarantine_counts,
            "items": citation_quarantine_items,
        },
        "message_inventory": [
            {
                "index": index,
                "node_id": message["node_id"],
                "role": message["role"],
                "content_type": message["content_type"],
                "create_time": message["create_time"],
                "model_slug": message["model_slug"],
                "source_characters": len(message["source_text"]),
                "rendered_characters": len(message["rendered_text"]),
                "markdown_characters": len(message["markdown_text"]),
                "escaped_role_marker_line_count": message[
                    "escaped_role_marker_line_count"
                ],
                "assets": message["assets"],
                "citation": message["citation"],
            }
            for index, message in enumerate(messages)
        ],
        "validation": validation,
        "prototype_status": (
            "PASS"
            if validation["validation_pass"]
            and messages
            and not diagnostics["unsupported_visible_parts"]
            and not diagnostics["asset_validation_failure_count"]
            and not unresolved
            and not source_citations_without_urls
            else "REVIEW_REQUIRED"
        ),
        "authorized_for_gc_text_files": False,
    }
    return markdown, manifest


def convert_and_write(
    export_dir: Path,
    conversation_id: str,
    output_path: Path,
    manifest_path: Path,
    *,
    source_zip: Path | None = None,
    strict: bool = True,
) -> dict[str, Any]:
    output_path = require_output_path(output_path)
    manifest_path = require_output_path(manifest_path)
    shard, conversation = find_conversation(export_dir, conversation_id)
    shard_hash_before = sha256_file(shard)
    zip_hash_before = sha256_file(source_zip) if source_zip and source_zip.is_file() else None
    markdown, manifest = build_conversion(conversation, strict=strict)
    write_text(output_path, markdown)
    manifest.update(
        {
            "source": {
                "export_directory": str(export_dir.resolve()),
                "source_shard": str(shard.resolve()),
                "source_shard_sha256_before": shard_hash_before,
                "source_shard_sha256_after": sha256_file(shard),
                "source_zip": str(source_zip.resolve()) if source_zip else None,
                "source_zip_sha256_before": zip_hash_before,
                "source_zip_sha256_after": (
                    sha256_file(source_zip) if source_zip and source_zip.is_file() else None
                ),
            },
            "output": {
                "markdown_path": str(output_path),
                "markdown_sha256": sha256_file(output_path),
                "markdown_size_bytes": output_path.stat().st_size,
                "manifest_path": str(manifest_path),
            },
        }
    )
    manifest["source"]["source_unchanged"] = (
        manifest["source"]["source_shard_sha256_before"]
        == manifest["source"]["source_shard_sha256_after"]
        and manifest["source"]["source_zip_sha256_before"]
        == manifest["source"]["source_zip_sha256_after"]
    )
    write_json(manifest_path, manifest)
    return manifest


def _fsync_file(path: Path) -> None:
    with path.open("rb") as handle:
        os.fsync(handle.fileno())


def _fsync_directory(path: Path) -> None:
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def convert_package_atomic(
    export_dir: Path,
    conversation_id: str,
    package_dir: Path,
    *,
    source_zip: Path | None = None,
    strict: bool = True,
) -> dict[str, Any]:
    """Create one complete conversation package by atomic directory rename.

    The destination must not already exist. All files are first written and
    verified inside a program-created sibling directory. A failed conversion
    leaves no partial destination package.
    """
    destination = require_output_path(package_dir)
    if destination == WORKSPACE_ROOT.resolve():
        raise OutputBoundaryError("Package destination cannot be the workspace root")
    if destination.exists():
        raise PackageExistsError(f"Package destination already exists: {destination}")
    parent = require_output_path(destination.parent)
    parent.mkdir(parents=True, exist_ok=True)

    shard, conversation = find_conversation(export_dir, conversation_id)
    shard_hash_before = sha256_file(shard)
    zip_hash_before = (
        sha256_file(source_zip) if source_zip and source_zip.is_file() else None
    )
    markdown, manifest = build_conversion(
        conversation,
        strict=strict,
        asset_mode="package",
        export_dir=export_dir,
    )
    asset_records = [
        asset
        for message in manifest["message_inventory"]
        for asset in message["assets"]
    ]

    temporary = Path(
        tempfile.mkdtemp(prefix=f".{destination.name}.tmp-", dir=str(parent))
    )
    try:
        markdown_path = temporary / "transcript.md"
        manifest_path = temporary / "manifest.json"
        assets_dir = temporary / "assets"
        copied_assets: list[dict[str, Any]] = []
        if any(asset["source_exists"] for asset in asset_records):
            assets_dir.mkdir(parents=True, exist_ok=True)
        for asset in asset_records:
            if not asset["source_exists"] or asset["quarantine_category"]:
                continue
            source_path = Path(asset["source_path"])
            output_asset = assets_dir / asset["destination_filename"]
            shutil.copyfile(source_path, output_asset)
            _fsync_file(output_asset)
            source_hash_after = sha256_file(source_path)
            output_hash = sha256_file(output_asset)
            output_signature = detect_asset_media_signature(output_asset)
            if source_hash_after != asset["source_sha256"] or output_hash != asset[
                "source_sha256"
            ]:
                raise AssetResolutionError(
                    f"Asset checksum verification failed for {source_path}"
                )
            if (
                output_signature["detected_media_type"]
                != asset["detected_media_type"]
                or output_signature["signature_family"]
                != asset["signature_family"]
            ):
                raise AssetResolutionError(
                    f"Asset media-signature verification failed for {source_path}"
                )
            copied_assets.append(
                {
                    "asset_index": asset["asset_index"],
                    "source_path": str(source_path),
                    "source_sha256_before": asset["source_sha256"],
                    "source_sha256_after": source_hash_after,
                    "destination_relative_path": asset["markdown_relative_path"],
                    "destination_sha256": output_hash,
                    "destination_size_bytes": output_asset.stat().st_size,
                    "declared_media_type": asset["declared_media_type"],
                    "detected_media_type": asset["detected_media_type"],
                    "signature_family": asset["signature_family"],
                    "signature_validation_status": asset[
                        "signature_validation_status"
                    ],
                }
            )

        write_text(markdown_path, markdown)
        _fsync_file(markdown_path)
        shard_hash_after = sha256_file(shard)
        zip_hash_after = (
            sha256_file(source_zip) if source_zip and source_zip.is_file() else None
        )
        source_unchanged = (
            shard_hash_before == shard_hash_after
            and zip_hash_before == zip_hash_after
            and all(
                asset["source_sha256_before"] == asset["source_sha256_after"]
                for asset in copied_assets
            )
        )
        if not source_unchanged:
            raise ConverterError("Source checksum changed during package creation")

        manifest.update(
            {
                "source": {
                    "export_directory": str(export_dir.resolve()),
                    "source_shard": str(shard.resolve()),
                    "source_shard_sha256_before": shard_hash_before,
                    "source_shard_sha256_after": shard_hash_after,
                    "source_zip": str(source_zip.resolve()) if source_zip else None,
                    "source_zip_sha256_before": zip_hash_before,
                    "source_zip_sha256_after": zip_hash_after,
                    "source_unchanged": source_unchanged,
                },
                "package": {
                    "format_version": "1.1",
                    "package_status": (
                        "READY" if manifest["prototype_status"] == "PASS" else "QUARANTINE"
                    ),
                    "atomic_directory_commit": True,
                    "package_path": str(destination),
                    "markdown_relative_path": "transcript.md",
                    "markdown_sha256": sha256_file(markdown_path),
                    "markdown_size_bytes": markdown_path.stat().st_size,
                    "manifest_relative_path": "manifest.json",
                    "asset_directory_relative_path": "assets"
                    if copied_assets
                    else "",
                    "copied_asset_count": len(copied_assets),
                    "copied_assets": copied_assets,
                },
                "authorized_for_gc_text_files": False,
            }
        )
        write_json(manifest_path, manifest)
        _fsync_file(manifest_path)
        if assets_dir.is_dir():
            _fsync_directory(assets_dir)
        _fsync_directory(temporary)
        os.replace(temporary, destination)
        _fsync_directory(parent)
        return manifest
    except Exception:
        if temporary.exists():
            shutil.rmtree(temporary)
        raise
