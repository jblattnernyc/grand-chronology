#!/usr/bin/env python3

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


WORKSPACE = Path(__file__).resolve().parents[1]
SCRIPTS = WORKSPACE / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from converter_core import (  # noqa: E402
    DEFAULT_EXPORT_DIR,
    CitationResolutionError,
    AssetResolutionError,
    EmptyVisibleConversationError,
    OutputBoundaryError,
    PackageExistsError,
    UnsupportedVisibleContentError,
    active_branch,
    build_conversion,
    convert_package_atomic,
    detect_asset_media_signature,
    find_conversation,
    parse_generated_markdown,
    require_output_path,
    resolve_asset_part,
)


LEXINGTON_ID = "6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908"
BUNKER_HILL_ID = "6a5fb132-a034-83ea-ba7e-5dd245f14940"
RESOLVED_ASSET_ID = "68db32a5-8d30-832c-a34b-e35faac3e0da"
MISSING_ASSET_ID = "67d25de1-0334-8006-b13d-2b0f1c6a8b7d"


def text_message(role: str, text: str, **metadata):
    return {
        "author": {"role": role},
        "content": {"content_type": "text", "parts": [text]},
        "metadata": metadata,
        "recipient": None,
    }


def synthetic_conversation(nodes, current="a3"):
    return {
        "id": "11111111-1111-1111-1111-111111111111",
        "title": "Synthetic Conversation",
        "current_node": current,
        "mapping": nodes,
    }


class ConverterTests(unittest.TestCase):
    def test_active_branch_excludes_inactive_sibling(self):
        nodes = {
            "root": {"parent": None, "children": ["a1"], "message": None},
            "a1": {"parent": "root", "children": ["a2", "inactive"], "message": text_message("user", "Question")},
            "a2": {"parent": "a1", "children": ["a3"], "message": text_message("assistant", "Preamble")},
            "a3": {"parent": "a2", "children": [], "message": text_message("assistant", "Answer")},
            "inactive": {"parent": "a1", "children": [], "message": text_message("assistant", "Wrong branch")},
        }
        branch_ids = [node_id for node_id, _ in active_branch(synthetic_conversation(nodes))]
        self.assertEqual(branch_ids, ["root", "a1", "a2", "a3"])

    def test_consecutive_assistant_messages_are_preserved(self):
        nodes = {
            "root": {"parent": None, "children": ["a1"], "message": None},
            "a1": {"parent": "root", "children": ["a2"], "message": text_message("user", "Question")},
            "a2": {"parent": "a1", "children": ["a3"], "message": text_message("assistant", "Preamble")},
            "a3": {"parent": "a2", "children": [], "message": text_message("assistant", "Answer")},
        }
        markdown, manifest = build_conversion(synthetic_conversation(nodes))
        parsed = parse_generated_markdown(markdown)
        self.assertEqual([m["role"] for m in parsed["messages"]], ["user", "assistant", "assistant"])
        self.assertEqual(manifest["prototype_status"], "PASS")

    def test_literal_role_marker_lines_are_escaped_without_splitting_messages(self):
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {
                "parent": "root",
                "children": ["a"],
                "message": text_message("user", "Question"),
            },
            "a": {
                "parent": "u",
                "children": [],
                "message": text_message(
                    "assistant", "Example transcript:\n## USER\nPrompt\n## ASSISTANT\nAnswer"
                ),
            },
        }
        markdown, manifest = build_conversion(
            synthetic_conversation(nodes, current="a")
        )
        parsed = parse_generated_markdown(markdown)
        self.assertEqual([message["role"] for message in parsed["messages"]], ["user", "assistant"])
        self.assertIn("\\## USER", markdown)
        self.assertIn("\\## ASSISTANT", markdown)
        self.assertEqual(manifest["diagnostics"]["escaped_role_marker_line_count"], 2)
        self.assertEqual(manifest["validation"]["content_fidelity"], "EXACT")
        self.assertEqual(manifest["prototype_status"], "PASS")

    def test_hidden_reasoning_is_excluded(self):
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {"parent": "root", "children": ["t"], "message": text_message("user", "Question")},
            "t": {
                "parent": "u",
                "children": ["a3"],
                "message": {
                    "author": {"role": "assistant"},
                    "content": {"content_type": "thoughts", "parts": ["Secret reasoning"]},
                    "metadata": {},
                    "recipient": None,
                },
            },
            "a3": {"parent": "t", "children": [], "message": text_message("assistant", "Visible answer")},
        }
        markdown, manifest = build_conversion(synthetic_conversation(nodes))
        self.assertNotIn("Secret reasoning", markdown)
        self.assertEqual(
            manifest["diagnostics"]["excluded_reason_counts"]["hidden_content_type:thoughts"],
            1,
        )

    def test_grouped_web_citation_is_resolved(self):
        wrapper = "\ue200cite\ue202turn0search1\ue201"
        reference = {
            "type": "grouped_webpages",
            "alt": "([Example Archive](https://example.org/source))",
            "items": [{
                "attribution": "Example Archive",
                "title": "Source",
                "url": "https://example.org/source",
                "refs": [{"ref_type": "search", "ref_index": 1, "turn_index": 0}],
            }],
        }
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {"parent": "root", "children": ["a3"], "message": text_message("user", "Question")},
            "a3": {
                "parent": "u",
                "children": [],
                "message": text_message("assistant", f"Answer {wrapper}", content_references=[reference]),
            },
        }
        markdown, manifest = build_conversion(synthetic_conversation(nodes))
        self.assertIn("https://example.org/source", markdown)
        self.assertNotIn("turn0search1", markdown)
        self.assertEqual(manifest["validation"]["citation_fidelity"], "PRESERVED")

    def test_auxiliary_metadata_url_stays_in_manifest_without_false_failure(self):
        wrapper = "\ue200cite\ue202turn0search1\ue201"
        reference = {
            "type": "grouped_webpages",
            "alt": "([Visible source](https://example.org/visible))",
            "items": [
                {
                    "title": "Auxiliary source",
                    "url": "https://example.org/auxiliary",
                }
            ],
        }
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {
                "parent": "root",
                "children": ["a"],
                "message": text_message("user", "Question"),
            },
            "a": {
                "parent": "u",
                "children": [],
                "message": text_message(
                    "assistant", f"Answer {wrapper}", content_references=[reference]
                ),
            },
        }
        markdown, manifest = build_conversion(
            synthetic_conversation(nodes, current="a")
        )
        self.assertIn("https://example.org/visible", markdown)
        self.assertNotIn("https://example.org/auxiliary", markdown)
        self.assertEqual(manifest["citation_summary"]["expected_inline_source_url_count"], 1)
        self.assertEqual(manifest["citation_summary"]["all_primary_metadata_url_count"], 2)
        self.assertEqual(manifest["prototype_status"], "PASS")

    def test_source_citation_without_usable_url_fails_strict_mode(self):
        wrapper = "\ue200cite\ue202turn0search1\ue201"
        reference = {"type": "grouped_webpages", "alt": "Source unavailable"}
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {
                "parent": "root",
                "children": ["a"],
                "message": text_message("user", "Question"),
            },
            "a": {
                "parent": "u",
                "children": [],
                "message": text_message(
                    "assistant", f"Answer {wrapper}", content_references=[reference]
                ),
            },
        }
        with self.assertRaises(CitationResolutionError):
            build_conversion(synthetic_conversation(nodes, current="a"))

    def test_image_citation_uses_export_alt_text(self):
        wrapper = "\ue200i\ue202turn9image1\ue201"
        reference = {
            "type": "image_v2",
            "alt": "[Image source](https://example.org/image-page)",
            "images": [{"title": "Image", "url": "https://example.org/image-page"}],
        }
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {"parent": "root", "children": ["a3"], "message": text_message("user", "Question")},
            "a3": {
                "parent": "u",
                "children": [],
                "message": text_message("assistant", wrapper, content_references=[reference]),
            },
        }
        markdown, manifest = build_conversion(synthetic_conversation(nodes))
        self.assertIn("https://example.org/image-page", markdown)
        self.assertEqual(manifest["citation_summary"]["resolved_wrapper_count"], 1)

    def test_unresolved_citation_fails_strict_mode(self):
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {"parent": "root", "children": ["a3"], "message": text_message("user", "Question")},
            "a3": {"parent": "u", "children": [], "message": text_message("assistant", "Answer \ue200cite\ue202turn9search9\ue201")},
        }
        with self.assertRaises(CitationResolutionError):
            build_conversion(synthetic_conversation(nodes))

    def test_unresolved_citation_has_precise_quarantine_category(self):
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {
                "parent": "root",
                "children": ["a3"],
                "message": text_message("user", "Question"),
            },
            "a3": {
                "parent": "u",
                "children": [],
                "message": text_message(
                    "assistant", "Answer \ue200cite\ue202turn9search9\ue201"
                ),
            },
        }
        _, manifest = build_conversion(synthetic_conversation(nodes), strict=False)
        self.assertEqual(
            manifest["citation_quarantine"]["category_counts"],
            {"UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES": 1},
        )

    def test_raw_internal_reference_fails_strict_mode(self):
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {
                "parent": "root",
                "children": ["a3"],
                "message": text_message("user", "Question"),
            },
            "a3": {
                "parent": "u",
                "children": [],
                "message": text_message("assistant", "Answer turn9search9"),
            },
        }
        with self.assertRaises(CitationResolutionError):
            build_conversion(synthetic_conversation(nodes))

        _, manifest = build_conversion(synthetic_conversation(nodes), strict=False)
        self.assertEqual(
            manifest["citation_quarantine"]["category_counts"],
            {"RAW_INTERNAL_REFERENCE": 1},
        )

    def test_invalid_url_placeholder_has_specific_quarantine_category(self):
        wrapper = "\ue200cite\ue202turn0view0\ue201"
        reference = {
            "type": "webpage",
            "alt": "([Invalid URL]())",
        }
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {
                "parent": "root",
                "children": ["a3"],
                "message": text_message("user", "Question"),
            },
            "a3": {
                "parent": "u",
                "children": [],
                "message": text_message(
                    "assistant", f"Answer {wrapper}", content_references=[reference]
                ),
            },
        }
        _, manifest = build_conversion(synthetic_conversation(nodes), strict=False)
        self.assertEqual(
            manifest["citation_quarantine"]["category_counts"],
            {"SOURCE_CITATION_INVALID_URL_PLACEHOLDER": 1},
        )

    def test_calculator_reference_becomes_non_source_annotation(self):
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {"parent": "root", "children": ["a3"], "message": text_message("user", "Question")},
            "a3": {
                "parent": "u",
                "children": [],
                "message": text_message(
                    "assistant", "Result: 42 \ue200cite\ue202turn9calculator0\ue201"
                ),
            },
        }
        markdown, manifest = build_conversion(synthetic_conversation(nodes))
        self.assertIn("*[calculation]*", markdown)
        self.assertNotIn("turn9calculator0", markdown)
        self.assertEqual(manifest["prototype_status"], "PASS")

    def test_multimodal_visible_part_fails_strict_mode(self):
        nodes = {
            "root": {"parent": None, "children": ["u"], "message": None},
            "u": {
                "parent": "root",
                "children": ["a3"],
                "message": {
                    "author": {"role": "user"},
                    "content": {
                        "content_type": "multimodal_text",
                        "parts": ["Describe this", {"content_type": "image_asset_pointer", "asset_pointer": "file-service://test"}],
                    },
                    "metadata": {},
                    "recipient": None,
                },
            },
            "a3": {"parent": "u", "children": [], "message": text_message("assistant", "Answer")},
        }
        with self.assertRaises(UnsupportedVisibleContentError):
            build_conversion(synthetic_conversation(nodes))

    def test_resolved_visible_asset_renders_checksum_backed_relative_link(self):
        _, conversation = find_conversation(DEFAULT_EXPORT_DIR, RESOLVED_ASSET_ID)
        markdown, manifest = build_conversion(
            conversation,
            asset_mode="package",
            export_dir=DEFAULT_EXPORT_DIR,
        )
        self.assertEqual(manifest["asset_summary"]["visible_asset_count"], 1)
        self.assertEqual(manifest["asset_summary"]["resolved_asset_count"], 1)
        self.assertEqual(manifest["asset_summary"]["missing_asset_count"], 0)
        self.assertIn("(assets/asset-0001-", markdown)
        asset = next(
            asset
            for message in manifest["message_inventory"]
            for asset in message["assets"]
        )
        self.assertEqual(len(asset["source_sha256"]), 64)
        self.assertEqual(asset["declared_media_type"], "image/png")
        self.assertEqual(asset["detected_media_type"], "image/png")
        self.assertEqual(asset["signature_family"], "PNG")
        self.assertEqual(asset["signature_validation_status"], "MATCH")
        self.assertEqual(
            manifest["asset_summary"]["signature_validated_asset_count"], 1
        )
        self.assertEqual(manifest["prototype_status"], "PASS")

    def test_media_signature_detection_is_filename_independent(self):
        with tempfile.TemporaryDirectory() as temporary:
            image = Path(temporary) / "opaque.dat"
            image.write_bytes(b"\xff\xd8\xff\xe0" + b"\x00" * 60)
            detected = detect_asset_media_signature(image)
            self.assertEqual(detected["detected_media_type"], "image/jpeg")
            self.assertEqual(detected["detected_suffix"], ".jpg")
            self.assertEqual(detected["signature_family"], "JPEG")

    def test_declared_media_mismatch_is_quarantined(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "asset.dat"
            source.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00" * 64)
            catalog = {
                "available_filenames": {"asset.dat"},
                "source_files": {"asset.dat": source},
                "original_names": {"asset.dat": "incorrect.jpg"},
            }
            record = resolve_asset_part(
                {
                    "content_type": "image_asset_pointer",
                    "asset_pointer": "file-service://asset",
                },
                1,
                catalog,
            )
            self.assertEqual(record["detected_media_type"], "image/png")
            self.assertEqual(record["declared_media_type"], "image/jpeg")
            self.assertEqual(record["signature_validation_status"], "MISMATCH")
            self.assertEqual(
                record["quarantine_category"],
                "ASSET_SIGNATURE_MEDIA_TYPE_MISMATCH",
            )

    def test_unrecognized_asset_signature_is_quarantined(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "asset.dat"
            source.write_bytes(b"not-an-image")
            catalog = {
                "available_filenames": {"asset.dat"},
                "source_files": {"asset.dat": source},
                "original_names": {"asset.dat": "claimed.png"},
            }
            record = resolve_asset_part(
                {
                    "content_type": "image_asset_pointer",
                    "asset_pointer": "sediment://asset",
                },
                1,
                catalog,
            )
            self.assertEqual(record["signature_validation_status"], "UNRECOGNIZED")
            self.assertEqual(
                record["quarantine_category"], "ASSET_SIGNATURE_UNRECOGNIZED"
            )

    def test_missing_visible_asset_fails_phase2_strict_mode(self):
        _, conversation = find_conversation(DEFAULT_EXPORT_DIR, MISSING_ASSET_ID)
        with self.assertRaises(AssetResolutionError):
            build_conversion(
                conversation,
                asset_mode="package",
                export_dir=DEFAULT_EXPORT_DIR,
            )

    def test_atomic_asset_package_is_complete_and_refuses_overwrite(self):
        staging = WORKSPACE / "staging"
        staging.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="phase2-test-", dir=staging) as temporary:
            package = Path(temporary) / "package"
            manifest = convert_package_atomic(
                DEFAULT_EXPORT_DIR,
                RESOLVED_ASSET_ID,
                package,
            )
            self.assertTrue((package / "transcript.md").is_file())
            self.assertTrue((package / "manifest.json").is_file())
            self.assertEqual(len(list((package / "assets").iterdir())), 1)
            self.assertEqual(manifest["package"]["package_status"], "READY")
            self.assertEqual(manifest["package"]["copied_asset_count"], 1)
            self.assertEqual(manifest["package"]["format_version"], "1.1")
            self.assertEqual(
                manifest["package"]["copied_assets"][0][
                    "signature_validation_status"
                ],
                "MATCH",
            )
            self.assertTrue(manifest["source"]["source_unchanged"])
            with self.assertRaises(PackageExistsError):
                convert_package_atomic(
                    DEFAULT_EXPORT_DIR,
                    RESOLVED_ASSET_ID,
                    package,
                )

    def test_atomic_missing_asset_failure_leaves_no_package(self):
        staging = WORKSPACE / "staging"
        staging.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="phase2-test-", dir=staging) as temporary:
            package = Path(temporary) / "missing-package"
            with self.assertRaises(AssetResolutionError):
                convert_package_atomic(
                    DEFAULT_EXPORT_DIR,
                    MISSING_ASSET_ID,
                    package,
                )
            self.assertFalse(package.exists())

    def test_output_boundary_rejects_external_path(self):
        with self.assertRaises(OutputBoundaryError):
            require_output_path(Path("/tmp/not-authorized.md"))

    def test_empty_visible_conversation_fails_strict_mode(self):
        nodes = {
            "root": {"parent": None, "children": [], "message": None},
        }
        with self.assertRaises(EmptyVisibleConversationError):
            build_conversion(synthetic_conversation(nodes, current="root"))

    def test_lexington_control_recovers_omitted_passages(self):
        _, conversation = find_conversation(DEFAULT_EXPORT_DIR, LEXINGTON_ID)
        markdown, manifest = build_conversion(conversation)
        self.assertEqual(manifest["diagnostics"]["visible_message_count"], 15)
        self.assertIn(
            "Ray Raphael published *The First American Revolution: Before Lexington and Concord* in 2002",
            markdown,
        )
        self.assertEqual(manifest["citation_summary"]["unresolved_wrapper_count"], 0)
        self.assertEqual(manifest["prototype_status"], "PASS")

    def test_bunker_hill_control_recovers_omitted_passages(self):
        _, conversation = find_conversation(DEFAULT_EXPORT_DIR, BUNKER_HILL_ID)
        markdown, manifest = build_conversion(conversation)
        self.assertEqual(manifest["diagnostics"]["visible_message_count"], 15)
        self.assertIn("British regulars then launched repeated frontal assaults uphill", markdown)
        self.assertEqual(manifest["citation_summary"]["unresolved_wrapper_count"], 0)
        self.assertEqual(manifest["prototype_status"], "PASS")


if __name__ == "__main__":
    unittest.main()
