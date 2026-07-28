"""Deterministic synthetic official-export replicas for Phase 5 tests."""

from __future__ import annotations

import copy
import io
import json
import zipfile
from pathlib import Path
from typing import Any


DEFAULT_ID = "11111111-2222-3333-4444-555555555555"
SECOND_ID = "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"
WRAPPER_PREFIX = "\ue200cite\ue202"
WRAPPER_SUFFIX = "\ue201"


def message(
    node_id: str,
    role: str,
    parts: list[Any],
    *,
    parent: str | None,
    metadata: dict[str, Any] | None = None,
) -> tuple[str, dict[str, Any]]:
    return (
        node_id,
        {
            "id": node_id,
            "parent": parent,
            "message": {
                "id": f"message-{node_id}",
                "author": {"role": role},
                "content": {
                    "content_type": "multimodal_text"
                    if any(isinstance(part, dict) for part in parts)
                    else "text",
                    "parts": parts,
                },
                "create_time": 1.0 if role == "user" else 2.0,
                "metadata": metadata or {},
            },
        },
    )


def conversation(
    conversation_id: str = DEFAULT_ID,
    *,
    assistant_text: str = "A deterministic assistant response.",
    user_text: str = "What is a synthetic chronology fixture?",
    assistant_metadata: dict[str, Any] | None = None,
    assistant_parts: list[Any] | None = None,
    title: str = "Synthetic Phase 5 Fixture",
    update_time: float = 2.0,
    extra_top_level: dict[str, Any] | None = None,
    draft: bool = False,
) -> dict[str, Any]:
    root = {"id": "root", "parent": None, "message": None}
    user_id, user_node = message("user-node", "user", [user_text], parent="root")
    mapping: dict[str, Any] = {"root": root, user_id: user_node}
    current_node = user_id
    if not draft:
        assistant_id, assistant_node = message(
            "assistant-node",
            "assistant",
            assistant_parts if assistant_parts is not None else [assistant_text],
            parent=user_id,
            metadata=assistant_metadata,
        )
        mapping[assistant_id] = assistant_node
        current_node = assistant_id
    result = {
        "id": conversation_id,
        "conversation_id": conversation_id,
        "title": title,
        "create_time": 1.0,
        "update_time": update_time,
        "current_node": current_node,
        "mapping": mapping,
        "default_model_slug": "gpt-5",
    }
    result.update(extra_top_level or {})
    return result


def citation_conversation(category: str) -> dict[str, Any]:
    token = "turn0search0"
    wrapper = f"{WRAPPER_PREFIX}{token}{WRAPPER_SUFFIX}"
    metadata: dict[str, Any] = {}
    text = wrapper
    if category == "RAW_INTERNAL_REFERENCE":
        text = token
    elif category == "SOURCE_CITATION_INVALID_URL_PLACEHOLDER":
        metadata = {
            "content_references": [
                {"type": "webpage", "alt": "Invalid URL"}
            ]
        }
    elif category == "SOURCE_CITATION_WITHOUT_USABLE_URL":
        metadata = {
            "content_references": [
                {"type": "webpage", "alt": "Source details unavailable"}
            ]
        }
    elif category == "UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE":
        metadata = {
            "content_references": [
                {
                    "type": "entity",
                    "url": "https://example.test/source",
                    "refs": [{"ref_type": "search", "ref_index": 9}],
                }
            ]
        }
    elif category == "UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN":
        text = f"{WRAPPER_PREFIX}not-a-reference{WRAPPER_SUFFIX}"
        metadata = {
            "content_references": [
                {
                    "type": "entity",
                    "url": "https://example.test/source",
                    "refs": [{"ref_type": "search", "ref_index": 9}],
                }
            ]
        }
    elif category == "UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES":
        metadata = {}
    else:
        raise ValueError(category)
    return conversation(assistant_text=text, assistant_metadata=metadata)


def non_source_annotation_conversation() -> dict[str, Any]:
    text = f"{WRAPPER_PREFIX}turn0calculator0{WRAPPER_SUFFIX}"
    return conversation(assistant_text=text)


def asset_conversation(
    *,
    pointer: str = "file-service://file-test",
    extra_part: dict[str, Any] | None = None,
) -> dict[str, Any]:
    part = {
        "content_type": "image_asset_pointer",
        "asset_pointer": pointer,
        "width": 2,
        "height": 2,
    }
    if extra_part:
        part.update(extra_part)
    return conversation(assistant_parts=["Visible asset:", part])


def unsupported_part_conversation() -> dict[str, Any]:
    return conversation(
        assistant_parts=[
            "Unsupported:",
            {"content_type": "audio_asset_pointer", "asset_pointer": "file-audio"},
        ]
    )


def image_bytes(format_name: str, *, size: tuple[int, int] = (2, 2)) -> bytes:
    from PIL import Image

    buffer = io.BytesIO()
    image = Image.new("RGB", size, (32, 64, 96))
    options: dict[str, Any] = {}
    if format_name.upper() == "GIF":
        image = image.convert("P")
    image.save(buffer, format=format_name, **options)
    return buffer.getvalue()


def zip_export(
    path: Path,
    conversations: list[dict[str, Any]],
    *,
    second_shard: list[dict[str, Any]] | None = None,
    assets: dict[str, bytes] | None = None,
    original_names: dict[str, str] | None = None,
    extra_members: dict[str, bytes] | None = None,
) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "conversations-000.json",
            json.dumps(conversations, ensure_ascii=False, sort_keys=True),
        )
        if second_shard is not None:
            archive.writestr(
                "conversations-001.json",
                json.dumps(second_shard, ensure_ascii=False, sort_keys=True),
            )
        if original_names is not None:
            archive.writestr(
                "conversation_asset_file_names.json",
                json.dumps(original_names, sort_keys=True),
            )
        for name, data in sorted((assets or {}).items()):
            archive.writestr(name, data)
        for name, data in sorted((extra_members or {}).items()):
            archive.writestr(name, data)
    return path


def simple_zip(path: Path, *, conversation_id: str = DEFAULT_ID) -> Path:
    return zip_export(path, [conversation(conversation_id)])


def duplicate_zip(path: Path) -> Path:
    row = conversation()
    return zip_export(path, [row], second_shard=[copy.deepcopy(row)])


def corrupt_zip_copy(source: Path, destination: Path) -> Path:
    data = bytearray(source.read_bytes())
    with zipfile.ZipFile(source, "r") as archive:
        first = archive.infolist()[0]
    data_offset = (
        first.header_offset
        + 30
        + len(first.filename.encode("utf-8"))
        + len(first.extra)
    )
    if first.compress_size < 1 or data_offset + first.compress_size > len(data):
        raise ValueError("Fixture ZIP has no corruptible compressed member data")
    data[data_offset + first.compress_size // 2] ^= 0xFF
    destination.write_bytes(bytes(data))
    return destination
