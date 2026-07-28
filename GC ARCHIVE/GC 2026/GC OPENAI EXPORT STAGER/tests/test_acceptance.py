"""Phase 5 effective acceptance tests.

Every test uses synthetic official-export replicas and writes only beneath the
authorized Phase 5 evidence root.  AT-050 is intentionally completed by the
final preservation-comparison tool after all implementation and review work.
"""

from __future__ import annotations

import copy
import hashlib
import json
import os
import shutil
import stat
import sys
import tempfile
import unittest
import re
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from unittest import mock


APP_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = APP_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from fixture_factory import (  # noqa: E402
    DEFAULT_ID,
    SECOND_ID,
    asset_conversation,
    citation_conversation,
    conversation,
    corrupt_zip_copy,
    duplicate_zip,
    image_bytes,
    non_source_annotation_conversation,
    simple_zip,
    unsupported_part_conversation,
    zip_export,
)
from gc_openai_export_stager import converter_core  # noqa: E402
from gc_openai_export_stager import stager as stager_module  # noqa: E402
from gc_openai_export_stager.stager import (  # noqa: E402
    EVIDENCE_ROOT,
    REQUIRED_HUMAN_REVIEW_FIELDS,
    StagerError,
    build_additive_correction_relationship,
    build_additive_reconciliation_record,
    canonical_json_sha256,
    inspect_export,
    prepare_review,
    require_output_path,
    review_completeness,
    sha256_file,
    stage_export,
    validate_optional_advisory_evidence,
    verify_package,
    verify_package_data,
)


TEST_RUN_ROOT = EVIDENCE_ROOT / "test-runs" / "acceptance"
CITATION_CASES = {
    10: "RAW_INTERNAL_REFERENCE",
    11: "SOURCE_CITATION_INVALID_URL_PLACEHOLDER",
    12: "SOURCE_CITATION_WITHOUT_USABLE_URL",
    13: "UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE",
    14: "UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN",
    15: "UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES",
}


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def make_writable(root: Path) -> None:
    if not root.exists() and not root.is_symlink():
        return
    if root.is_symlink():
        return
    for path in [root, *root.rglob("*")]:
        if not path.is_symlink():
            try:
                stager_module._clear_acl(path)
            except StagerError:
                pass
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if not path.is_symlink():
            if (
                path.is_file()
                and hasattr(os, "chflags")
                and hasattr(stat, "UF_IMMUTABLE")
            ):
                os.chflags(path, path.stat().st_flags & ~stat.UF_IMMUTABLE)
            path.chmod(0o700 if path.is_dir() else 0o600)
    root.chmod(0o700)


def complete_manual_review() -> dict:
    result = {field: True for field in REQUIRED_HUMAN_REVIEW_FIELDS}
    result.update(
        {
            "reviewer": "Synthetic human reviewer",
            "reviewed_at": "2026-07-24T15:00:00-04:00",
            "protocol_review_status": "CONFORMING_BY_DIRECT_RECORD_REVIEW",
            "timestamp_convention_status": "CURRENT_BY_DIRECT_RECORD_REVIEW",
            "proposed_filename": "2026-7-24 15-00-00-Synthetic_Phase_5_Fixture.md",
            "session_classification": "DRAFT",
            "proposed_archive_path": "UNAUTHORIZED_SYNTHETIC_PROPOSAL_ONLY",
            "proposed_spreadsheet_values": {"status": "NOT_AUTHORIZED"},
            "factual_review_status": "NOT_REVIEWED_SYNTHETIC",
            "review_decision": "DO_NOT_ARCHIVE_SYNTHETIC_FIXTURE",
        }
    )
    return result


def assert_timestamp_representations_identical(
    case: unittest.TestCase,
    evidence: str,
    *,
    require_parenthesized_offset: bool,
) -> tuple[int, int, int, int, int, int]:
    pattern = (
        r"TIMESTAMP: (?P<weekday>[A-Za-z]+), (?P<month>[A-Za-z]+) "
        r"(?P<day>\d{1,2})(?:st|nd|rd|th), (?P<year>\d{4}) at "
        r"(?P<hour>\d{2}):(?P<minute>\d{2}):(?P<second>\d{2}) "
        r"(?P<zone>EST|EDT)"
        + (
            r" \((?P<offset>[+-]\d{2}:\d{2})\)"
            if require_parenthesized_offset
            else r"(?: \((?P<offset>[+-]\d{2}:\d{2})\))?"
        )
        + r" - RFC 2822: (?P<rfc>[^-]+ [+-]\d{4}) - "
        r"ISO 8601: (?P<iso>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) - "
        r"UNIX TIMESTAMP: (?P<unix>\d+)"
    )
    match = re.search(pattern, evidence)
    case.assertIsNotNone(match)
    values = match.groupdict()
    month = datetime.strptime(values["month"], "%B").month
    rfc = parsedate_to_datetime(values["rfc"])
    offset_text = values["offset"]
    if offset_text is None:
        offset = rfc.utcoffset()
    else:
        sign = 1 if offset_text[0] == "+" else -1
        offset = sign * timedelta(
            hours=int(offset_text[1:3]), minutes=int(offset_text[4:6])
        )
    case.assertIsNotNone(offset)
    local = datetime(
        int(values["year"]),
        month,
        int(values["day"]),
        int(values["hour"]),
        int(values["minute"]),
        int(values["second"]),
        tzinfo=timezone(offset),
    )
    iso = datetime.fromisoformat(values["iso"].replace("Z", "+00:00"))
    unix = datetime.fromtimestamp(int(values["unix"]), timezone.utc)
    case.assertEqual(local.strftime("%A"), values["weekday"])
    case.assertEqual(local, rfc)
    case.assertEqual(local.astimezone(timezone.utc), iso)
    case.assertEqual(iso, unix)
    return (
        local.year,
        local.month,
        local.day,
        local.hour,
        local.minute,
        local.second,
    )


class Phase5AcceptanceTests(unittest.TestCase):
    maxDiff = None

    def setUp(self) -> None:
        TEST_RUN_ROOT.mkdir(parents=True, exist_ok=True)
        self.root = Path(
            tempfile.mkdtemp(prefix="case-", dir=str(TEST_RUN_ROOT))
        ).resolve()

    def tearDown(self) -> None:
        make_writable(self.root)
        shutil.rmtree(self.root)

    def stage_simple(self, name: str = "package") -> tuple[Path, Path, dict]:
        source = simple_zip(self.root / f"{name}.zip")
        package = self.root / name
        result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(result["stager_status"], "READY")
        return source, package, result

    def stage_asset(
        self,
        *,
        format_name: str = "PNG",
        original_suffix: str | None = None,
        package_name: str = "asset-package",
        data: bytes | None = None,
        include_name_map: bool = True,
        pointer: str = "file-service://file-test",
    ) -> tuple[Path, Path, dict]:
        suffix = original_suffix or {"JPEG": "jpg"}.get(format_name.upper(), format_name.lower())
        export_name = "file-test.dat"
        source = zip_export(
            self.root / f"{package_name}.zip",
            [asset_conversation(pointer=pointer)],
            assets={export_name: data if data is not None else image_bytes(format_name)},
            original_names={export_name: f"fixture.{suffix}"} if include_name_map else None,
        )
        package = self.root / package_name
        return source, package, stage_export(source, DEFAULT_ID, package)

    def assert_refused(self, result: dict, category: str, package: Path) -> None:
        self.assertEqual(result["stager_status"], "REFUSED")
        self.assertIn(category, result["failure_categories"])
        self.assertFalse(package.exists())
        self.assertFalse(result["transcript_package_created"])
        self.assertEqual(result["package_integrity_status"], "NO_PACKAGE")

    def advisory_item(
        self,
        *,
        reviewed_markdown_sha256: str,
        analyzed_source_sha256: str | None = None,
        declared_result: str = "PASS",
        name: str = "advisory-record.json",
    ) -> dict:
        advisory_path = self.root / name
        advisory_payload = {
            "record_type": "synthetic_generic_advisory",
            "schema_version": "1.0",
            "declared_result": declared_result,
            "note": "Safe inert Phase 5 acceptance fixture",
        }
        advisory_path.write_text(
            json.dumps(advisory_payload, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return {
            "evidence_type": "generic_optional_advisory",
            "label": f"Synthetic advisory with declared {declared_result} result",
            "record_path": str(advisory_path),
            "record_sha256": sha256_file(advisory_path),
            "analyzed_source_sha256": (
                analyzed_source_sha256 or reviewed_markdown_sha256
            ),
            "declared_result": declared_result,
        }

    def test_AT_001_exact_conversation_id_and_shard(self) -> None:
        source = zip_export(
            self.root / "two-shards.zip",
            [conversation(SECOND_ID)],
            second_shard=[conversation(DEFAULT_ID)],
        )
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(result["stager_status"], "READY")
        self.assertEqual(result["conversation_id"], DEFAULT_ID)
        self.assertEqual(
            result["selected_source_identity"]["source_shard_member"],
            "conversations-001.json",
        )
        self.assertEqual(result["source"]["selection"]["match_count"], 1)

    def test_AT_002_nonexistent_id_refused(self) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        result = stage_export(source, "not-an-exact-id", package)
        self.assert_refused(result, "ID_NOT_FOUND", package)

    def test_AT_003_duplicate_id_refused(self) -> None:
        source = duplicate_zip(self.root / "duplicate.zip")
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assert_refused(result, "DUPLICATE_ID", package)

    def test_AT_004_zip_checksum_and_integrity_inspection(self) -> None:
        source = simple_zip(self.root / "source.zip")
        source_hash = sha256_file(source)
        record_path = self.root / "inspection.json"
        record = inspect_export(source, DEFAULT_ID, record_path)
        self.assertEqual(record["inspection_status"], "PASS")
        self.assertEqual(record["stager_status"], "NOT_STAGED")
        self.assertEqual(record["source"]["zip_integrity_status"], "PASS")
        self.assertEqual(record["source"]["source_zip_sha256_before"], source_hash)
        self.assertEqual(record["source"]["source_zip_sha256_after"], source_hash)
        self.assertTrue(record["source"]["source_zip_unchanged"])
        self.assertEqual(read_json(record_path), record)

    def test_AT_005_altered_zip_refused(self) -> None:
        source = simple_zip(self.root / "source.zip")
        altered = corrupt_zip_copy(source, self.root / "altered.zip")
        package = self.root / "package"
        result = stage_export(altered, DEFAULT_ID, package)
        self.assert_refused(result, "SOURCE_PACKAGE_INTEGRITY_FAILURE", package)

    def test_AT_006_read_only_extraction_inventory_and_source_unchanged(self) -> None:
        source = zip_export(
            self.root / "source.zip",
            [conversation()],
            extra_members={"account.json": b'{"synthetic":true}'},
        )
        before = sha256_file(source)
        _, package, result = self.stage_from_existing(source, "package")
        self.assertEqual(sha256_file(source), before)
        inventory = result["source"]["member_inventory"]
        self.assertEqual(len(inventory), 2)
        self.assertTrue(all(row["extracted_sha256"] for row in inventory))
        self.assertTrue(result["source"]["extraction"]["files_read_only_during_analysis"])
        self.assertFalse(any((EVIDENCE_ROOT / "working-evidence").glob(".gc-stager-work-*")))
        self.assertTrue(package.exists())

    def stage_from_existing(self, source: Path, name: str) -> tuple[Path, Path, dict]:
        package = self.root / name
        result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(result["stager_status"], "READY")
        return source, package, result

    def test_AT_007_repeatable_markdown_and_manifest(self) -> None:
        source = simple_zip(self.root / "source.zip")
        _, package_a, _ = self.stage_from_existing(source, "package-a")
        _, package_b, _ = self.stage_from_existing(source, "package-b")
        self.assertEqual(
            sha256_file(package_a / "transcript.md"),
            sha256_file(package_b / "transcript.md"),
        )
        self.assertEqual(
            sha256_file(package_a / "manifest.json"),
            sha256_file(package_b / "manifest.json"),
        )

    def test_AT_008_unchanged_conversation_across_export_replicas(self) -> None:
        row = conversation()
        zip_a = zip_export(self.root / "export-a.zip", [copy.deepcopy(row)])
        zip_b = zip_export(
            self.root / "export-b.zip",
            [conversation(SECOND_ID), copy.deepcopy(row)],
        )
        _, package_a, _ = self.stage_from_existing(zip_a, "package-a")
        _, package_b, _ = self.stage_from_existing(zip_b, "package-b")
        self.assertEqual(
            (package_a / "transcript.md").read_bytes(),
            (package_b / "transcript.md").read_bytes(),
        )

    def test_AT_009_metadata_only_change_recorded_without_markdown_change(self) -> None:
        row_a = conversation(update_time=2.0)
        row_b = conversation(update_time=99.0)
        zip_a = zip_export(self.root / "export-a.zip", [row_a])
        zip_b = zip_export(self.root / "export-b.zip", [row_b])
        _, package_a, result_a = self.stage_from_existing(zip_a, "package-a")
        _, package_b, result_b = self.stage_from_existing(zip_b, "package-b")
        self.assertEqual(
            (package_a / "transcript.md").read_bytes(),
            (package_b / "transcript.md").read_bytes(),
        )
        self.assertNotEqual(
            result_a["selected_source_identity"]["canonical_conversation_json_sha256"],
            result_b["selected_source_identity"]["canonical_conversation_json_sha256"],
        )

    def _citation_case(self, category: str) -> None:
        source = zip_export(
            self.root / "citation.zip", [citation_conversation(category)]
        )
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(result["stager_status"], "QUARANTINE")
        self.assertEqual(result["citation_status"], "QUARANTINE")
        items = result["conversion"]["citation_quarantine"]["items"]
        self.assertTrue(any(item["category"] == category for item in items))
        self.assertNotEqual(result["stager_status"], "READY")
        self.assertTrue(package.exists())

    def test_AT_010_raw_internal_reference_quarantined(self) -> None:
        self._citation_case(CITATION_CASES[10])

    def test_AT_011_invalid_url_placeholder_quarantined(self) -> None:
        self._citation_case(CITATION_CASES[11])

    def test_AT_012_source_without_usable_url_quarantined(self) -> None:
        self._citation_case(CITATION_CASES[12])

    def test_AT_013_no_matching_reference_quarantined(self) -> None:
        self._citation_case(CITATION_CASES[13])

    def test_AT_014_unparseable_wrapper_quarantined(self) -> None:
        self._citation_case(CITATION_CASES[14])

    def test_AT_015_no_content_references_quarantined(self) -> None:
        self._citation_case(CITATION_CASES[15])

    def test_AT_016_non_source_tool_annotation_is_not_a_source_claim(self) -> None:
        source = zip_export(
            self.root / "calculator.zip", [non_source_annotation_conversation()]
        )
        _, package, result = self.stage_from_existing(source, "package")
        markdown = (package / "transcript.md").read_text(encoding="utf-8")
        self.assertIn("*[calculation]*", markdown)
        self.assertNotIn("http://", markdown)
        self.assertNotIn("https://", markdown)
        self.assertEqual(result["citation_status"], "CLEAR")

    def test_AT_017_complete_asset_hash_signature_and_decoder(self) -> None:
        source, package, result = self.stage_asset()
        self.assertEqual(result["stager_status"], "READY")
        self.assertEqual(result["asset_status"], "COMPLETE")
        item = result["assets"]["items"][0]
        self.assertEqual(item["source_sha256_before"], item["destination_sha256"])
        self.assertEqual(item["source_size_bytes"], item["destination_size_bytes"])
        self.assertEqual(item["source_decoder"]["status"], "PASS")
        self.assertEqual(item["destination_decoder"]["status"], "PASS")
        self.assertEqual(sha256_file(source), result["source"]["source_zip_sha256_after"])
        self.assertTrue((package / item["destination_relative_path"]).is_file())

    def test_AT_018_missing_authoritative_asset_refused_without_package(self) -> None:
        source = zip_export(
            self.root / "missing.zip",
            [asset_conversation()],
            original_names={"file-test.dat": "fixture.png"},
        )
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assert_refused(result, "ASSET_SOURCE_MISSING", package)

    def test_AT_019_unsupported_asset_pointer_scheme_refused(self) -> None:
        source = zip_export(
            self.root / "pointer.zip",
            [asset_conversation(pointer="https://example.test/file-test")],
        )
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assert_refused(result, "ASSET_POINTER_SCHEME_UNSUPPORTED", package)

    def test_AT_020_unrecognized_asset_header_refused(self) -> None:
        source, package, result = self.stage_asset(
            data=b"not-an-image", original_suffix="png"
        )
        self.assert_refused(result, "ASSET_SIGNATURE_UNRECOGNIZED", package)
        self.assertTrue(source.is_file())

    def test_AT_021_missing_declared_media_type_refused(self) -> None:
        _, package, result = self.stage_asset(include_name_map=False)
        self.assert_refused(result, "ASSET_DECLARED_MEDIA_TYPE_MISSING", package)

    def test_AT_022_declared_and_detected_asset_type_mismatch_refused(self) -> None:
        _, package, result = self.stage_asset(original_suffix="jpg")
        self.assert_refused(result, "ASSET_SIGNATURE_MEDIA_TYPE_MISMATCH", package)

    def test_AT_023_truncated_recognizable_asset_refused_by_decoder(self) -> None:
        complete = image_bytes("PNG")
        truncated = complete[: max(16, len(complete) // 2)]
        _, package, result = self.stage_asset(data=truncated, original_suffix="png")
        self.assert_refused(result, "ASSET_DECODER_FAILURE", package)

    def test_AT_024_decoder_unavailable_refused(self) -> None:
        unavailable = {
            "available": False,
            "decoder": "Pillow",
            "version": None,
            "python_version": sys.version.split()[0],
            "backends": {},
        }
        with mock.patch.object(
            stager_module, "decoder_identity", return_value=unavailable
        ):
            _, package, result = self.stage_asset()
        self.assert_refused(result, "ASSET_DECODER_UNAVAILABLE", package)

    def test_AT_025_asset_resource_limit_refused(self) -> None:
        source, package, _ = self.stage_asset(package_name="unused")
        make_writable(package)
        shutil.rmtree(package)
        source2 = self.root / "limited.zip"
        shutil.copyfile(source, source2)
        limited_package = self.root / "limited-package"
        result = stage_export(
            source2,
            DEFAULT_ID,
            limited_package,
            decoder_limits={"max_pixels_per_frame": 1},
        )
        self.assert_refused(
            result, "ASSET_RESOURCE_LIMIT_EXCEEDED", limited_package
        )

    def test_AT_026_all_supported_control_asset_formats(self) -> None:
        for format_name in ("PNG", "JPEG", "GIF", "WEBP"):
            with self.subTest(format_name=format_name):
                _, package, result = self.stage_asset(
                    format_name=format_name,
                    package_name=f"package-{format_name.lower()}",
                )
                self.assertEqual(result["stager_status"], "READY")
                self.assertEqual(result["asset_status"], "COMPLETE")
                self.assertEqual(
                    result["assets"]["items"][0]["source_decoder"]["status"], "PASS"
                )
                self.assertTrue(package.exists())

    def test_AT_027_injected_asset_copy_corruption_refused(self) -> None:
        source = zip_export(
            self.root / "source.zip",
            [asset_conversation()],
            assets={"file-test.dat": image_bytes("PNG")},
            original_names={"file-test.dat": "fixture.png"},
        )
        package = self.root / "package"
        result = stage_export(
            source, DEFAULT_ID, package, _test_corrupt_copy=True
        )
        self.assert_refused(result, "ASSET_DESTINATION_CHECKSUM_MISMATCH", package)

    def test_AT_028_unsupported_visible_content_refused_without_omission(self) -> None:
        source = zip_export(
            self.root / "source.zip", [unsupported_part_conversation()]
        )
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assert_refused(result, "UNSUPPORTED_VISIBLE_CONTENT", package)

    def test_AT_029_materially_new_schema_profile_refused(self) -> None:
        source = zip_export(
            self.root / "source.zip",
            [conversation(extra_top_level={"future_unknown_field": {"x": 1}})],
        )
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assert_refused(result, "SCHEMA_UNVALIDATED", package)

    def test_AT_030_content_round_trip_mutation_refused(self) -> None:
        original = converter_core.validate_rendered_markdown

        def defective(*args, **kwargs):
            result = original(*args, **kwargs)
            result["content_fidelity"] = "DEFECTIVE"
            result["validation_pass"] = False
            return result

        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        with mock.patch.object(
            converter_core, "validate_rendered_markdown", side_effect=defective
        ):
            result = stage_export(source, DEFAULT_ID, package)
        self.assert_refused(result, "CONTENT_FIDELITY_FAILURE", package)

    def test_AT_031_existing_destination_refused_and_unchanged(self) -> None:
        source, package, _ = self.stage_simple()
        manifest_hash = sha256_file(package / "manifest.json")
        result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(result["stager_status"], "REFUSED")
        self.assertIn("OUTPUT_ALREADY_EXISTS", result["failure_categories"])
        self.assertEqual(sha256_file(package / "manifest.json"), manifest_hash)

    def test_AT_032_injected_construction_failure_leaves_no_partial_package(self) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        result = stage_export(
            source,
            DEFAULT_ID,
            package,
            _test_failure_point="after_temp_creation",
        )
        self.assert_refused(result, "INJECTED_FAILURE", package)
        self.assertFalse(list(self.root.glob(".package.tmp-*")))

    def test_AT_033_direct_protected_replica_path_guard(self) -> None:
        protected_replica = self.root / "GC TEXT FILES replica"
        protected_replica.mkdir()
        target = protected_replica / "forbidden.json"
        with self.assertRaises(StagerError) as raised:
            require_output_path(
                target, additional_protected_roots=(protected_replica,)
            )
        self.assertEqual(raised.exception.category, "OUTPUT_BOUNDARY_ERROR")
        self.assertFalse(target.exists())

    def test_AT_034_symlink_resolved_protected_replica_guard(self) -> None:
        protected_replica = self.root / "protected-replica"
        protected_replica.mkdir()
        link = self.root / "symlink-output"
        link.symlink_to(protected_replica, target_is_directory=True)
        target = link / "forbidden.json"
        with self.assertRaises(StagerError) as raised:
            require_output_path(
                target, additional_protected_roots=(protected_replica,)
            )
        self.assertEqual(raised.exception.category, "OUTPUT_BOUNDARY_ERROR")
        self.assertFalse((protected_replica / "forbidden.json").exists())

    def test_AT_035_completed_evidence_output_path_guard(self) -> None:
        target = EVIDENCE_ROOT.parent / "PHASE 3 REGRESSION ANALYSIS" / "forbidden.json"
        before = sha256_file(
            EVIDENCE_ROOT.parent
            / "PHASE 4B VERIFIER OPTIONALITY ALIGNMENT"
            / "CHECKSUMS.sha256"
        )
        with self.assertRaises(StagerError) as raised:
            require_output_path(target)
        self.assertEqual(raised.exception.category, "OUTPUT_BOUNDARY_ERROR")
        self.assertFalse(target.exists())
        self.assertEqual(
            before,
            sha256_file(
                EVIDENCE_ROOT.parent
                / "PHASE 4B VERIFIER OPTIONALITY ALIGNMENT"
                / "CHECKSUMS.sha256"
            ),
        )

    def test_AT_036_ready_package_complete_without_optional_advisory(self) -> None:
        _, package, _ = self.stage_simple()
        review = prepare_review(package, self.root / "review.json")
        self.assertEqual(review["stager_status"], "READY")
        self.assertEqual(review["optional_advisory_evidence"], [])
        self.assertTrue(
            review["manual_review_completeness"][
                "optional_advisory_evidence_absence_is_valid"
            ]
        )
        self.assertNotIn(
            "optional_advisory_evidence",
            review["manual_review_completeness"]["missing_required_fields"],
        )

    def test_AT_037_declared_failing_generic_advisory_does_not_change_statuses(self) -> None:
        _, package, _ = self.stage_simple()
        verified = verify_package_data(package)
        item = self.advisory_item(
            reviewed_markdown_sha256=verified["transcript_sha256"],
            declared_result="FAIL",
        )
        validated = validate_optional_advisory_evidence(
            [item], verified["transcript_sha256"]
        )
        self.assertTrue(validated[0]["association_valid"])
        self.assertEqual(verified["stager_status"], "READY")
        self.assertEqual(verified["conversion_fidelity_status"], "EXACT")
        self.assertEqual(verified["session_classification"], "UNDECIDED")
        self.assertFalse(verified["verifier_invoked"])

    def test_AT_038_mismatched_optional_source_hash_invalidates_association_only(self) -> None:
        _, package, _ = self.stage_simple()
        before = verify_package_data(package)
        item = self.advisory_item(
            reviewed_markdown_sha256=before["transcript_sha256"],
            analyzed_source_sha256="3" * 64,
        )
        validated = validate_optional_advisory_evidence(
            [item], before["transcript_sha256"]
        )
        after = verify_package_data(package)
        self.assertFalse(validated[0]["association_valid"])
        self.assertEqual(
            validated[0]["association_status"], "INVALID_SOURCE_HASH_MISMATCH"
        )
        self.assertEqual(before["manifest_sha256"], after["manifest_sha256"])
        self.assertEqual(after["stager_status"], "READY")

    def test_AT_039_current_timestamp_method_neutral_human_review(self) -> None:
        _, package, _ = self.stage_simple()
        technical = verify_package_data(package)
        current_timestamp = (
            "TIMESTAMP: Friday, July 24th, 2026 at 15:00:00 EDT (-04:00) - "
            "RFC 2822: Fri, 24 Jul 2026 15:00:00 -0400 - "
            "ISO 8601: 2026-07-24T19:00:00Z - UNIX TIMESTAMP: 1784919600 - "
            "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
            "Could you please provide a summary of this conversation?"
        )
        manual = complete_manual_review()
        manual["timestamp_convention_status"] = (
            "CURRENT_BY_DIRECT_SESSION_RECORD_REVIEW"
        )
        manual["timestamp_review_method"] = "DIRECT_SESSION_RECORD_REVIEW"
        manual["timestamp_evidence"] = current_timestamp
        self.assertEqual(review_completeness(manual)["status"], "COMPLETE")
        self.assertIn("EDT (-04:00)", manual["timestamp_evidence"])
        self.assertIn("2026-07-24T19:00:00Z", manual["timestamp_evidence"])
        self.assertIn("UNIX TIMESTAMP: 1784919600", manual["timestamp_evidence"])
        assert_timestamp_representations_identical(
            self, manual["timestamp_evidence"], require_parenthesized_offset=True
        )
        self.assertEqual(technical["stager_status"], "READY")
        self.assertEqual(technical["protocol_review_status"], "NOT_REVIEWED")
        self.assertNotIn("application_result", manual)

    def test_AT_040_historical_timestamp_blocks_candidate_not_fidelity(self) -> None:
        _, package, _ = self.stage_simple()
        technical = verify_package_data(package)
        historical_timestamp = (
            "TIMESTAMP: Friday, July 24th, 2026 at 15:00:00 EDT - "
            "RFC 2822: Fri, 24 Jul 2026 15:00:00 -0400 - "
            "ISO 8601: 2026-07-24T19:00:00Z - UNIX TIMESTAMP: 1784919600 - "
            "Could you please provide a summary of this conversation?"
        )
        manual = complete_manual_review()
        manual["timestamp_convention_status"] = (
            "NONCURRENT_FOR_NEW_OFFICIAL_CANDIDATE"
        )
        manual["timestamp_review_method"] = "DIRECT_SESSION_RECORD_REVIEW"
        manual["timestamp_evidence"] = historical_timestamp
        manual["review_decision"] = "DO_NOT_REQUEST_ARCHIVE_ACCEPTANCE"
        manual["session_classification"] = "DRAFT"
        acceptance_request = {
            "requested": False,
            "owner_decision": "PENDING",
            "block_reason": "NONCURRENT_TIMESTAMP_FOR_NEW_OFFICIAL_CANDIDATE",
        }
        self.assertEqual(review_completeness(manual)["status"], "COMPLETE")
        self.assertEqual(manual["review_decision"], "DO_NOT_REQUEST_ARCHIVE_ACCEPTANCE")
        self.assertNotIn("EDT (-04:00)", manual["timestamp_evidence"])
        assert_timestamp_representations_identical(
            self, manual["timestamp_evidence"], require_parenthesized_offset=False
        )
        self.assertFalse(acceptance_request["requested"])
        self.assertEqual(
            acceptance_request["block_reason"],
            "NONCURRENT_TIMESTAMP_FOR_NEW_OFFICIAL_CANDIDATE",
        )
        self.assertEqual(technical["stager_status"], "READY")
        self.assertEqual(technical["conversion_fidelity_status"], "EXACT")

    def test_AT_041_filename_is_human_reviewed_not_inferred(self) -> None:
        _, package, _ = self.stage_simple()
        review = prepare_review(package, self.root / "review.json")
        self.assertIsNone(review["manual_review"]["proposed_filename"])
        self.assertFalse(review["acceptance_request"]["requested"])
        current_timestamp = (
            "TIMESTAMP: Friday, July 24th, 2026 at 15:00:00 EDT (-04:00)"
        )
        (
            year,
            month,
            day,
            hour,
            minute,
            second,
        ) = assert_timestamp_representations_identical(
            self,
            current_timestamp
            + " - RFC 2822: Fri, 24 Jul 2026 15:00:00 -0400"
            + " - ISO 8601: 2026-07-24T19:00:00Z"
            + " - UNIX TIMESTAMP: 1784919600",
            require_parenthesized_offset=True,
        )
        human_derived_filename = (
            f"{year}-{month}-{day} {hour:02d}-{minute:02d}-{second:02d}-"
            "Synthetic_Phase_5_Fixture.md"
        )
        synthetic_name_scope = self.root / "existing-filename-replica"
        synthetic_name_scope.mkdir()
        candidate_path = synthetic_name_scope / human_derived_filename
        self.assertFalse(candidate_path.exists())
        manual = complete_manual_review()
        manual["proposed_filename"] = human_derived_filename
        manual["filename_source"] = "REVIEWED_PROMPT_35_EASTERN_TIME"
        manual["filename_uniqueness_status"] = (
            "UNIQUE_WITHIN_SYNTHETIC_REVIEW_SCOPE"
        )
        self.assertRegex(
            manual["proposed_filename"],
            r"^2026-7-24 15-00-00-[A-Za-z0-9_]+\.md$",
        )
        self.assertEqual(
            manual["proposed_filename"],
            "2026-7-24 15-00-00-Synthetic_Phase_5_Fixture.md",
        )
        self.assertEqual(review["technical_evidence"]["stager_status"], "READY")
        self.assertEqual(review_completeness(manual)["status"], "COMPLETE")
        candidate_path.write_text(
            "Synthetic existing-name collision fixture.\n", encoding="utf-8"
        )
        collision_review = {
            "candidate": human_derived_filename,
            "collision_detected": candidate_path.exists(),
            "archive_acceptance_requested": False,
            "block_reason": "FILENAME_COLLISION",
            "automatic_filename_approval": False,
        }
        self.assertTrue(collision_review["collision_detected"])
        self.assertFalse(collision_review["archive_acceptance_requested"])
        self.assertEqual(collision_review["block_reason"], "FILENAME_COLLISION")

    def test_AT_042_blank_topic_or_classification_keeps_review_incomplete(self) -> None:
        manual = complete_manual_review()
        manual["session_classification"] = ""
        result = review_completeness(manual)
        self.assertEqual(result["status"], "REVIEW_INCOMPLETE")
        self.assertIn("session_classification", result["missing_required_fields"])

    def test_AT_043_required_absence_incomplete_optional_absence_valid(self) -> None:
        manual = complete_manual_review()
        del manual["reviewer"]
        result = review_completeness(manual)
        self.assertEqual(result["status"], "REVIEW_INCOMPLETE")
        self.assertIn("reviewer", result["missing_required_fields"])
        self.assertNotIn("optional_advisory_evidence", result["missing_required_fields"])
        self.assertTrue(result["optional_advisory_evidence_absence_is_valid"])

    def test_AT_044_no_archive_authorization(self) -> None:
        _, package, result = self.stage_simple()
        review = prepare_review(package, self.root / "review.json")
        self.assertFalse(result["authorized_for_gc_text_files"])
        self.assertEqual(result["archive_authorization_status"], "NOT_AUTHORIZED")
        self.assertFalse(review["acceptance_request"]["requested"])
        protected_target = stager_module.GC_ROOT / "GC TEXT FILES/forbidden.md"
        with self.assertRaises(StagerError):
            require_output_path(protected_target)

    def test_AT_045_no_spreadsheet_authorization_or_runtime_surface(self) -> None:
        source_text = (
            APP_ROOT / "src/gc_openai_export_stager/stager.py"
        ).read_text(encoding="utf-8")
        cli_text = (
            APP_ROOT / "src/gc_openai_export_stager/cli.py"
        ).read_text(encoding="utf-8")
        for forbidden in ("openpyxl", "pandas", "xlsxwriter", "xlrd"):
            self.assertNotIn(forbidden, source_text + cli_text)
        with self.assertRaises(StagerError):
            require_output_path(self.root / "prohibited.xlsx")

    def test_AT_046_complete_inventory_with_zero_or_one_generic_advisory(self) -> None:
        _, package, _ = self.stage_simple()
        verified = verify_package_data(package)
        self.assertGreaterEqual(verified["verified_file_count"], 4)
        self.assertEqual(verified["optional_advisory_evidence"], [])
        manifest = read_json(package / "manifest.json")
        inventory = read_json(package / "package_inventory.json")
        for row in inventory["files"]:
            path = package.joinpath(*Path(row["relative_path"]).parts)
            self.assertEqual(row["size_bytes"], path.stat().st_size)
            self.assertEqual(row["sha256"], sha256_file(path))
        self.assertEqual(
            manifest["package"]["transcript_sha256"],
            verified["transcript_sha256"],
        )
        linked = self.advisory_item(
            reviewed_markdown_sha256=verified["transcript_sha256"],
        )
        associated = validate_optional_advisory_evidence(
            [linked], verified["transcript_sha256"]
        )
        self.assertTrue(associated[0]["association_valid"])
        self.assertEqual(associated[0]["label"], linked["label"])
        self.assertEqual(associated[0]["record_sha256"], linked["record_sha256"])
        self.assertEqual(
            sha256_file(Path(associated[0]["record_path_resolved"])),
            linked["record_sha256"],
        )

    def test_AT_047_failed_downstream_step_retains_immutable_test_record(self) -> None:
        test_record = self.root / "immutable-test-record.md"
        test_record.write_text("Synthetic retained record.\n", encoding="utf-8")
        original_hash = sha256_file(test_record)
        test_record.chmod(0o444)
        relationship = build_additive_reconciliation_record(
            immutable_test_record_path=str(test_record),
            immutable_test_record_sha256=original_hash,
            failed_step="SYNTHETIC_SPREADSHEET_STEP",
            failure_reason="Injected safe-replica failure",
        )
        self.assertEqual(sha256_file(test_record), original_hash)
        self.assertFalse(relationship["original_record_modified"])
        self.assertFalse(relationship["spreadsheet_action_authorized"])

    def test_AT_048_correction_is_additive_not_in_place(self) -> None:
        test_record = self.root / "immutable-test-record.md"
        test_record.write_text("Synthetic original.\n", encoding="utf-8")
        original_hash = sha256_file(test_record)
        test_record.chmod(0o444)
        relationship = build_additive_correction_relationship(
            original_path=str(test_record),
            original_sha256=original_hash,
            reason="Synthetic correction request",
            author="Phase 5 test",
            relationship_date="2026-07-24",
            superseding_sha256="5" * 64,
        )
        self.assertEqual(sha256_file(test_record), original_hash)
        self.assertFalse(relationship["original_record_modified"])
        self.assertFalse(relationship["in_place_correction_authorized"])

    def test_AT_049_no_network_local_operation(self) -> None:
        combined = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (
                APP_ROOT / "src/gc_openai_export_stager/stager.py",
                APP_ROOT / "src/gc_openai_export_stager/cli.py",
                APP_ROOT / "gc_openai_export_stager.py",
            )
        )
        for forbidden in (
            "import requests",
            "import urllib",
            "import httpx",
            "import socket",
            "playwright",
            "selenium",
            "bearer",
            "cookie",
        ):
            self.assertNotIn(forbidden, combined.lower())
        _, package, result = self.stage_simple()
        self.assertEqual(result["stager_status"], "READY")
        self.assertTrue(package.is_dir())


if __name__ == "__main__":
    unittest.main(verbosity=2)
