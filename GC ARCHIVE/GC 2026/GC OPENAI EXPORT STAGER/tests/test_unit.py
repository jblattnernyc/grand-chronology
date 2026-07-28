"""Focused unit tests for fail-closed Stager primitives."""

from __future__ import annotations

import json
import os
import shutil
import stat
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock


APP_ROOT = Path(__file__).resolve().parents[1]
for entry in (APP_ROOT / "src", Path(__file__).resolve().parent):
    if str(entry) not in sys.path:
        sys.path.insert(0, str(entry))

from fixture_factory import (  # noqa: E402
    DEFAULT_ID,
    asset_conversation,
    citation_conversation,
    conversation,
    image_bytes,
    simple_zip,
    zip_export,
)
from gc_openai_export_stager.stager import (  # noqa: E402
    EVIDENCE_ROOT,
    StagerError,
    canonical_json_sha256,
    prepare_review,
    review_completeness,
    sha256_file,
    stage_export,
    validate_optional_advisory_evidence,
    verify_package_data,
)
from gc_openai_export_stager import stager as stager_module  # noqa: E402


UNIT_ROOT = EVIDENCE_ROOT / "test-runs" / "unit"


def remove_owned_tree(root: Path) -> None:
    if not root.exists():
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
    shutil.rmtree(root)


def make_owned_tree_writable(root: Path) -> None:
    for path in [root, *root.rglob("*")]:
        if not path.is_symlink():
            stager_module._clear_acl(path)
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if not path.is_symlink():
            path.chmod(0o700 if path.is_dir() else 0o600)
    root.chmod(0o700)


def coherently_rehash_package(package: Path) -> None:
    """Rebuild all package-local integrity records after an adversarial edit."""
    manifest_path = package / "manifest.json"
    lifecycle_path = package / "lifecycle.ndjson"
    inventory_path = package / "package_inventory.json"
    checksum_path = package / "PACKAGE_CHECKSUMS.sha256"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    lifecycle = json.loads(lifecycle_path.read_text(encoding="utf-8"))
    lifecycle["manifest_sha256"] = sha256_file(manifest_path)
    lifecycle["transcript_sha256"] = sha256_file(package / "transcript.md")
    lifecycle["outcome"] = manifest["stager_status"]
    lifecycle_path.write_text(
        json.dumps(lifecycle, sort_keys=True, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    for row in inventory["files"]:
        path = package.joinpath(*Path(row["relative_path"]).parts)
        row["size_bytes"] = path.stat().st_size
        row["sha256"] = sha256_file(path)
    inventory_path.write_text(
        json.dumps(inventory, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    checksum_rows = [
        f"{sha256_file(path)}  {path.relative_to(package).as_posix()}"
        for path in sorted(package.rglob("*"))
        if path.is_file() and path != checksum_path
    ]
    checksum_path.write_text("\n".join(checksum_rows) + "\n", encoding="utf-8")
    stager_module._make_package_immutable(package)
    stager_module._finalize_committed_package_immutability(package)


def assert_top_level_schema_contract(
    case: unittest.TestCase, record: dict, schema: dict
) -> None:
    case.assertTrue(set(schema["required"]).issubset(record))
    for field, rules in schema.get("properties", {}).items():
        if field not in record:
            continue
        if "const" in rules:
            case.assertEqual(record[field], rules["const"], field)
        if "enum" in rules:
            case.assertIn(record[field], rules["enum"], field)
        if rules.get("type") == "array":
            case.assertIsInstance(record[field], list, field)
        if rules.get("type") == "object":
            case.assertIsInstance(record[field], dict, field)


class StagerUnitTests(unittest.TestCase):
    def setUp(self) -> None:
        UNIT_ROOT.mkdir(parents=True, exist_ok=True)
        self.root = Path(tempfile.mkdtemp(prefix="case-", dir=UNIT_ROOT)).resolve()

    def tearDown(self) -> None:
        remove_owned_tree(self.root)

    def test_canonical_json_hash_ignores_key_order(self) -> None:
        self.assertEqual(
            canonical_json_sha256({"a": 1, "b": [2, 3]}),
            canonical_json_sha256({"b": [2, 3], "a": 1}),
        )

    def test_zip_path_traversal_is_refused(self) -> None:
        source = self.root / "traversal.zip"
        with zipfile.ZipFile(source, "x") as archive:
            archive.writestr(
                "conversations-000.json",
                json.dumps([conversation()], sort_keys=True),
            )
            archive.writestr("../escape.txt", "forbidden")
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(result["failure_categories"], ["ZIP_UNSAFE_MEMBER"])
        self.assertFalse(package.exists())
        self.assertFalse((self.root.parent / "escape.txt").exists())

    def test_zip_symlink_member_is_refused(self) -> None:
        source = self.root / "symlink.zip"
        link_info = zipfile.ZipInfo("unsafe-link")
        link_info.create_system = 3
        link_info.external_attr = 0o120777 << 16
        with zipfile.ZipFile(source, "x") as archive:
            archive.writestr(
                "conversations-000.json",
                json.dumps([conversation()], sort_keys=True),
            )
            archive.writestr(link_info, "target")
        package = self.root / "package"
        result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(result["failure_categories"], ["ZIP_SYMLINK_MEMBER"])
        self.assertFalse(package.exists())

    def test_zip_member_limit_is_refused(self) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        result = stage_export(
            source,
            DEFAULT_ID,
            package,
            zip_limits={"max_members": 0},
        )
        self.assertEqual(result["failure_categories"], ["ZIP_RESOURCE_LIMIT_EXCEEDED"])
        self.assertFalse(package.exists())

    def test_optional_evidence_requires_only_generic_fields(self) -> None:
        source_hash = "a" * 64
        advisory = self.root / "advisory.json"
        advisory.write_text('{"synthetic":true}\n', encoding="utf-8")
        result = validate_optional_advisory_evidence(
            [
                {
                    "evidence_type": "independent_review",
                    "label": "Synthetic",
                    "record_path": str(advisory),
                    "record_sha256": sha256_file(advisory),
                    "analyzed_source_sha256": source_hash,
                }
            ],
            source_hash,
        )
        self.assertTrue(result[0]["association_valid"])
        self.assertNotIn("result_schema", result[0])

    def test_optional_evidence_invalid_digest_is_not_associated(self) -> None:
        advisory = self.root / "advisory.json"
        advisory.write_text('{"synthetic":true}\n', encoding="utf-8")
        result = validate_optional_advisory_evidence(
            [
                {
                    "evidence_type": "independent_review",
                    "label": "Synthetic",
                    "record_path": str(advisory),
                    "record_sha256": "not-a-digest",
                    "analyzed_source_sha256": "a" * 64,
                }
            ],
            "a" * 64,
        )
        self.assertFalse(result[0]["association_valid"])
        self.assertEqual(
            result[0]["association_status"], "INVALID_RECORD_SHA256_FORMAT"
        )

    def test_empty_human_review_is_incomplete_without_optional_defect(self) -> None:
        result = review_completeness({})
        self.assertEqual(result["status"], "REVIEW_INCOMPLETE")
        self.assertTrue(result["optional_advisory_evidence_absence_is_valid"])
        self.assertNotIn(
            "optional_advisory_evidence", result["missing_required_fields"]
        )

    def test_versioned_schemas_match_generated_record_contracts(self) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        manifest = stage_export(source, DEFAULT_ID, package)
        refusal = stage_export(
            source, "absent", self.root / "refused-package"
        )
        review = prepare_review(package, self.root / "review.json")
        cases = (
            (
                manifest,
                APP_ROOT / "schemas/evidence_package_manifest.schema.json",
            ),
            (
                refusal,
                APP_ROOT / "schemas/refusal_record.schema.json",
            ),
            (
                review,
                APP_ROOT / "schemas/review_bundle.schema.json",
            ),
        )
        for record, schema_path in cases:
            with self.subTest(schema=schema_path.name):
                schema = json.loads(schema_path.read_text(encoding="utf-8"))
                self.assertEqual(
                    schema["$schema"],
                    "https://json-schema.org/draft/2020-12/schema",
                )
                assert_top_level_schema_contract(self, record, schema)

    def test_working_evidence_root_symlink_is_refused_before_extraction(self) -> None:
        source = simple_zip(self.root / "source.zip")
        redirect = self.root / "redirect-target"
        redirect.mkdir()
        symlink_root = self.root / "working-link"
        symlink_root.symlink_to(redirect, target_is_directory=True)
        package = self.root / "package"
        with mock.patch.object(
            stager_module, "WORKING_EVIDENCE_ROOT", symlink_root
        ):
            result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(
            result["failure_categories"], ["WORKING_EVIDENCE_ROOT_UNSAFE"]
        )
        self.assertFalse(package.exists())
        self.assertEqual(list(redirect.iterdir()), [])

    def test_verify_rejects_unlisted_package_symlink(self) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        self.assertEqual(stage_export(source, DEFAULT_ID, package)["stager_status"], "READY")
        make_owned_tree_writable(package)
        (package / "unlisted-link").symlink_to(package / "transcript.md")
        with self.assertRaises(StagerError) as raised:
            verify_package_data(package)
        self.assertEqual(raised.exception.category, "PACKAGE_SYMLINK_PROHIBITED")

    def test_verify_rejects_coherently_rehashed_false_manifest_transcript_hash(
        self,
    ) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        self.assertEqual(stage_export(source, DEFAULT_ID, package)["stager_status"], "READY")
        make_owned_tree_writable(package)

        manifest_path = package / "manifest.json"
        lifecycle_path = package / "lifecycle.ndjson"
        inventory_path = package / "package_inventory.json"
        checksum_path = package / "PACKAGE_CHECKSUMS.sha256"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["package"]["transcript_sha256"] = "0" * 64
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        lifecycle = json.loads(lifecycle_path.read_text(encoding="utf-8"))
        lifecycle["manifest_sha256"] = sha256_file(manifest_path)
        lifecycle_path.write_text(
            json.dumps(lifecycle, sort_keys=True, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
        for row in inventory["files"]:
            path = package.joinpath(*Path(row["relative_path"]).parts)
            row["size_bytes"] = path.stat().st_size
            row["sha256"] = sha256_file(path)
        inventory_path.write_text(
            json.dumps(inventory, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        checksum_rows = []
        for path in sorted(package.rglob("*")):
            if path.is_file() and path != checksum_path:
                checksum_rows.append(
                    f"{sha256_file(path)}  {path.relative_to(package).as_posix()}"
                )
        checksum_path.write_text("\n".join(checksum_rows) + "\n", encoding="utf-8")
        stager_module._make_package_immutable(package)
        stager_module._finalize_committed_package_immutability(package)

        with self.assertRaises(StagerError) as raised:
            verify_package_data(package)
        self.assertEqual(
            raised.exception.category, "PACKAGE_MANIFEST_INCONSISTENT"
        )

    def test_verify_rejects_coherently_rehashed_out_of_source_transcript(
        self,
    ) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        self.assertEqual(stage_export(source, DEFAULT_ID, package)["stager_status"], "READY")
        make_owned_tree_writable(package)
        transcript = package / "transcript.md"
        transcript.write_text(
            transcript.read_text(encoding="utf-8") + "\nFORGED OUT-OF-SOURCE CONTENT\n",
            encoding="utf-8",
        )
        manifest_path = package / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["package"]["transcript_sha256"] = sha256_file(transcript)
        manifest["package"]["transcript_size_bytes"] = transcript.stat().st_size
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        coherently_rehash_package(package)
        with self.assertRaises(StagerError) as raised:
            verify_package_data(package)
        self.assertEqual(
            raised.exception.category, "PACKAGE_SOURCE_DERIVATIVE_MISMATCH"
        )

    def test_verify_rejects_coherently_erased_citation_quarantine(
        self,
    ) -> None:
        source = zip_export(
            self.root / "source.zip",
            [citation_conversation("UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES")],
        )
        package = self.root / "package"
        self.assertEqual(
            stage_export(source, DEFAULT_ID, package)["stager_status"], "QUARANTINE"
        )
        make_owned_tree_writable(package)
        manifest_path = package / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        quarantine = manifest["conversion"]["citation_quarantine"]
        quarantine.update({"status": "CLEAR", "items": [], "category_counts": {}})
        validation = manifest["conversion"]["validation"]
        validation.update(
            {
                "citation_fidelity": "PRESERVED",
                "unresolved_citation_wrapper_count": 0,
                "unresolved_internal_reference_count": 0,
                "validation_pass": True,
            }
        )
        manifest["stager_status"] = "READY"
        manifest["citation_status"] = "CLEAR"
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        coherently_rehash_package(package)
        with self.assertRaises(StagerError) as raised:
            verify_package_data(package)
        self.assertEqual(
            raised.exception.category, "PACKAGE_SOURCE_DERIVATIVE_MISMATCH"
        )

    def test_verify_rejects_coherently_fabricated_decoder_evidence(
        self,
    ) -> None:
        source = zip_export(
            self.root / "source.zip",
            [asset_conversation()],
            assets={"file-test.dat": image_bytes("PNG")},
            original_names={"file-test.dat": "fixture.png"},
        )
        package = self.root / "package"
        self.assertEqual(stage_export(source, DEFAULT_ID, package)["stager_status"], "READY")
        make_owned_tree_writable(package)
        manifest_path = package / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        fabricated = {
            "available": True,
            "decoder": "Fabricated Decoder",
            "version": "999",
            "python_version": "999",
            "backends": {},
        }
        manifest["assets"]["decoder_identity"] = fabricated
        for item in manifest["assets"]["items"]:
            item["source_decoder"]["decoder_identity"] = fabricated
            item["destination_decoder"]["decoder_identity"] = fabricated
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        coherently_rehash_package(package)
        with self.assertRaises(StagerError) as raised:
            verify_package_data(package)
        self.assertEqual(
            raised.exception.category, "PACKAGE_DECODER_EVIDENCE_INCONSISTENT"
        )

    def test_refusal_records_pre_post_hash_and_lifecycle(self) -> None:
        source = simple_zip(self.root / "source.zip")
        source_hash = sha256_file(source)
        result = stage_export(source, "absent", self.root / "package")
        self.assertEqual(result["official_zip_sha256_before"], source_hash)
        self.assertEqual(result["official_zip_sha256_after"], source_hash)
        self.assertTrue(result["official_zip_unchanged"])
        self.assertEqual(
            result["lifecycle_audit"]["authorization_identifier"],
            "PHASE5_APPROVED_AS_WRITTEN",
        )
        self.assertEqual(result["lifecycle_audit"]["outcome"], "REFUSED")

    def test_post_immutability_commit_failure_cleans_flagged_temporary_tree(
        self,
    ) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        injected = StagerError(
            "INJECTED_ATOMIC_COMMIT_FAILURE",
            "Synthetic failure after immutable-file flags were applied",
        )
        with mock.patch.object(
            stager_module, "_rename_noreplace", side_effect=injected
        ):
            result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(
            result["failure_categories"], ["INJECTED_ATOMIC_COMMIT_FAILURE"]
        )
        self.assertFalse(package.exists())
        self.assertEqual(list(self.root.glob(".package.tmp-*")), [])

    def test_post_commit_acl_finalization_failure_rolls_back_package(
        self,
    ) -> None:
        source = simple_zip(self.root / "source.zip")
        package = self.root / "package"
        injected = StagerError(
            "INJECTED_ACL_FINALIZATION_FAILURE",
            "Synthetic failure after atomic commit",
        )
        with mock.patch.object(
            stager_module,
            "_finalize_committed_package_immutability",
            side_effect=injected,
        ):
            result = stage_export(source, DEFAULT_ID, package)
        self.assertEqual(
            result["failure_categories"], ["INJECTED_ACL_FINALIZATION_FAILURE"]
        )
        self.assertFalse(package.exists())
        self.assertEqual(list(self.root.glob(".package.tmp-*")), [])

    def test_false_review_confirmations_remain_incomplete(self) -> None:
        review = {
            field: "synthetic"
            for field in stager_module.REQUIRED_HUMAN_REVIEW_FIELDS
        }
        for field in stager_module.REQUIRED_TRUE_REVIEW_CONFIRMATIONS:
            review[field] = False
        result = review_completeness(review)
        self.assertEqual(result["status"], "REVIEW_INCOMPLETE")
        self.assertTrue(
            stager_module.REQUIRED_TRUE_REVIEW_CONFIRMATIONS.issubset(
                result["missing_required_fields"]
            )
        )

    def test_release_checksum_inventory_matches_complete_application(self) -> None:
        checksum_path = APP_ROOT / "RELEASE_CHECKSUMS.sha256"
        self.assertTrue(checksum_path.is_file())
        recorded = {}
        for line in checksum_path.read_text(encoding="utf-8").splitlines():
            digest, relative = line.split("  ", 1)
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertNotIn(relative, recorded)
            recorded[relative] = digest
        expected = {
            path.relative_to(APP_ROOT).as_posix()
            for path in APP_ROOT.rglob("*")
            if path.is_file()
            and not path.is_symlink()
            and "__pycache__" not in path.parts
            and path.suffix != ".pyc"
            and path != checksum_path
        }
        self.assertEqual(set(recorded), expected)
        for relative, digest in recorded.items():
            self.assertEqual(sha256_file(APP_ROOT / relative), digest)


if __name__ == "__main__":
    unittest.main(verbosity=2)
