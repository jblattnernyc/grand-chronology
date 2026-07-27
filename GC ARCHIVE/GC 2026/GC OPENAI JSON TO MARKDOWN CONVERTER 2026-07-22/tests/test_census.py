#!/usr/bin/env python3

from __future__ import annotations

import sys
import unittest
from pathlib import Path


WORKSPACE = Path(__file__).resolve().parents[1]
SCRIPTS = WORKSPACE / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from run_census import (  # noqa: E402
    assistant_length_band,
    choose_evidence,
    failure_categories,
    model_family,
)
from converter_core import resolve_asset_filename  # noqa: E402


class CensusTests(unittest.TestCase):
    def test_model_family_prefers_specific_gpt5_generation(self):
        self.assertEqual(model_family("gpt-5-6-thinking"), "GPT-5.6")
        self.assertEqual(model_family("gpt-5-2-thinking"), "GPT-5.2")
        self.assertEqual(model_family("gpt-4-1"), "GPT-4.1")

    def test_assistant_length_band_boundaries_are_stable(self):
        self.assertEqual(assistant_length_band(9_999), "SHORT_UNDER_10K")
        self.assertEqual(assistant_length_band(10_000), "MEDIUM_10K_TO_49K")
        self.assertEqual(assistant_length_band(50_000), "LONG_50K_TO_199K")
        self.assertEqual(assistant_length_band(200_000), "VERY_LONG_200K_PLUS")

    def test_asset_pointer_resolution_is_filename_bounded(self):
        available = {"file-AbCd.dat", "unrelated.dat"}
        self.assertEqual(
            resolve_asset_filename("file-service://file-AbCd", available),
            "file-AbCd.dat",
        )
        self.assertEqual(
            resolve_asset_filename("file-service://missing", available), ""
        )

    def test_failure_categories_are_independent(self):
        manifest = {
            "diagnostics": {
                "no_visible_messages": False,
                "unsupported_visible_parts": [{"part_type": "dict"}],
            },
            "citation_summary": {"unresolved_wrapper_count": 2},
            "validation": {
                "unresolved_internal_reference_count": 0,
                "missing_expected_source_urls": [],
                "content_fidelity": "EXACT",
            },
        }
        self.assertEqual(
            failure_categories(manifest),
            ["UNSUPPORTED_VISIBLE_CONTENT", "UNRESOLVED_CITATION"],
        )

    def test_missing_asset_is_distinct_from_supported_asset_packaging(self):
        manifest = {
            "diagnostics": {
                "no_visible_messages": False,
                "unsupported_visible_parts": [],
                "missing_asset_count": 1,
            },
            "citation_summary": {
                "unresolved_wrapper_count": 0,
                "source_citation_without_url_count": 0,
            },
            "validation": {
                "unresolved_internal_reference_count": 0,
                "missing_expected_source_urls": [],
                "content_fidelity": "EXACT",
            },
        }
        self.assertEqual(failure_categories(manifest), ["MISSING_VISIBLE_ASSET"])

    def test_media_signature_failure_is_distinct_from_missing_asset(self):
        manifest = {
            "diagnostics": {
                "no_visible_messages": False,
                "unsupported_visible_parts": [],
                "missing_asset_count": 0,
                "asset_validation_failure_count": 1,
            },
            "citation_summary": {
                "unresolved_wrapper_count": 0,
                "source_citation_without_url_count": 0,
            },
            "validation": {
                "unresolved_internal_reference_count": 0,
                "missing_expected_source_urls": [],
                "content_fidelity": "EXACT",
            },
        }
        self.assertEqual(
            failure_categories(manifest), ["ASSET_MEDIA_VALIDATION_FAILURE"]
        )

    def test_evidence_selection_is_bounded_and_deduplicated(self):
        rows = [
            {
                "conversation_id": "pass",
                "strict_status": "PASS",
                "strict_failure_categories": [],
                "citation_wrapper_count": 4,
                "unresolved_citation_wrapper_count": 0,
                "unsupported_visible_part_count": 0,
                "inactive_node_count": 2,
                "consecutive_assistant_transitions": 3,
            },
            {
                "conversation_id": "failure",
                "strict_status": "REVIEW_REQUIRED",
                "strict_failure_categories": [
                    "UNSUPPORTED_VISIBLE_CONTENT",
                    "UNRESOLVED_CITATION",
                ],
                "citation_wrapper_count": 5,
                "unresolved_citation_wrapper_count": 5,
                "unsupported_visible_part_count": 2,
                "inactive_node_count": 0,
                "consecutive_assistant_transitions": 0,
            },
        ]
        selected = choose_evidence(rows)
        self.assertEqual(set(selected), {"pass", "failure"})
        self.assertGreaterEqual(len(selected["pass"]), 1)
        self.assertGreaterEqual(len(selected["failure"]), 1)


if __name__ == "__main__":
    unittest.main()
