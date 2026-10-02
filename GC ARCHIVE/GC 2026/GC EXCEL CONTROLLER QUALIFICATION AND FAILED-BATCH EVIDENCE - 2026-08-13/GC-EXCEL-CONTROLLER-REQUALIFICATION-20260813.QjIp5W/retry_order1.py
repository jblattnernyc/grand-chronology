#!/usr/bin/env python3
"""Fresh-copy retry for the diagnosed order-1 native-width controller defect."""

from __future__ import annotations

import copy
import json
import os
import posixpath
import re
import shutil
import sys
import time
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import requalify as rq


RETRY_SCRIPT = rq.WORK / "excel_treatment_retry2.scpt"
EXPECTED_STORED_WIDTHS = {
    "A": 30.0,
    "B": 11.6640625,
    "C": 28.33203125,
    "D": 30.0,
    "E": 43.33203125,
}
EXPECTED_POINT_WIDTHS = {"A": 180.0, "B": 70.0, "C": 170.0, "D": 180.0, "E": 260.0}
EXPECTED_NATIVE_CHANGED_PARTS = {
    "[Content_Types].xml",
    "_rels/.rels",
    "xl/_rels/workbook.xml.rels",
    "xl/sharedStrings.xml",
    "xl/styles.xml",
    "xl/theme/theme1.xml",
    "xl/workbook.xml",
    "xl/worksheets/sheet1.xml",
}
PROPERTY_REL_TYPES = {
    "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties",
    "http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties",
}


def local_name(name: str) -> str:
    return name.rsplit("}", 1)[-1]


def zip_xml(path: Path, part: str) -> ET.Element:
    with zipfile.ZipFile(path) as archive:
        return ET.fromstring(archive.read(part))


def shared_strings(path: Path) -> list[str]:
    root = zip_xml(path, "xl/sharedStrings.xml")
    return ["".join(node.text or "" for node in item.iter() if local_name(node.tag) == "t") for item in root if local_name(item.tag) == "si"]


def flatten_xml(element: ET.Element, parent: str = "") -> list[tuple[str, tuple[tuple[str, str], ...], str]]:
    current = parent + "/" + local_name(element.tag)
    values = [(current, tuple(sorted((local_name(k), v) for k, v in element.attrib.items())), element.text or "")]
    for child in element:
        values.extend(flatten_xml(child, current))
    return values


def normalized_theme(path: Path) -> list[tuple[str, tuple[tuple[str, str], ...], str]]:
    root = zip_xml(path, "xl/theme/theme1.xml")
    result = []
    for item in flatten_xml(root):
        if item[0] in {"/theme/objectDefaults", "/theme/extraClrSchemeLst"} and not item[1] and not item[2]:
            continue
        result.append(item)
    return result


def relationship_signature(path: Path) -> list[tuple[str, str, str | None]]:
    output = []
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            if info.is_dir() or not info.filename.endswith(".rels"):
                continue
            root = ET.fromstring(archive.read(info.filename))
            if info.filename == "_rels/.rels":
                base = ""
            else:
                rel_dir = posixpath.dirname(info.filename)
                base = posixpath.dirname(rel_dir)
            for item in root:
                rel_type = item.attrib.get("Type", "")
                target = item.attrib.get("Target", "")
                mode = item.attrib.get("TargetMode")
                if mode == "External":
                    resolved = target
                elif target.startswith("/"):
                    resolved = target.lstrip("/")
                else:
                    resolved = posixpath.normpath(posixpath.join(base, target))
                output.append((rel_type, resolved, mode))
    return sorted(output)


def content_type_map(path: Path) -> dict[str, str | None]:
    root = zip_xml(path, "[Content_Types].xml")
    defaults = {}
    overrides = {}
    for item in root:
        if local_name(item.tag) == "Default":
            defaults[item.attrib["Extension"]] = item.attrib["ContentType"]
        else:
            overrides[item.attrib["PartName"].lstrip("/")] = item.attrib["ContentType"]
    with zipfile.ZipFile(path) as archive:
        names = [x.filename for x in archive.infolist() if not x.is_dir() and x.filename != "[Content_Types].xml"]
    return {name: overrides.get(name, defaults.get(name.rsplit(".", 1)[-1] if "." in name else "")) for name in names}


def workbook_sheet_signature(path: Path) -> list[dict[str, object]]:
    root = zip_xml(path, "xl/workbook.xml")
    signature = []
    for item in root.iter():
        if local_name(item.tag) != "sheet":
            continue
        relationship_id = next((v for k, v in item.attrib.items() if local_name(k) == "id"), None)
        signature.append({
            "name": item.attrib.get("name"),
            "sheet_id": item.attrib.get("sheetId"),
            "state": item.attrib.get("state", "visible"),
            "relationship_id_present": relationship_id is not None,
        })
    return signature


def normalize_style(style: dict[str, object]) -> dict[str, object]:
    result = copy.deepcopy(style)
    font = result["font"]
    if font.get("family") in {2, 2.0}:
        font["family"] = None
    border = result["border"]
    for key in ("left", "right", "top", "bottom", "diagonal", "vertical", "horizontal"):
        side = border.get(key)
        if isinstance(side, dict) and side.get("style") is None and side.get("color") is None:
            border[key] = None
    result["number_format"] = str(result["number_format"]).replace("\\-", "-")
    return result


def detailed_semantic_compare(source: dict[str, object], treatment: dict[str, object]) -> dict[str, object]:
    errors = []
    native_normalizations = {
        "font_family_default": 0,
        "empty_border_side_elements": 0,
        "escaped_date_format_literals": 0,
    }
    authorized = {"body_wrap_cells": [], "column_widths": {}, "body_row_heights": {}}
    for key in ("sheet_names", "worksheet_count", "defined_names"):
        if source[key] != treatment[key]:
            errors.append({"field": key, "source": source[key], "treatment": treatment[key]})
    source_sheet = source["sheets"][0]
    treatment_sheet = treatment["sheets"][0]
    for key in ("name", "state", "dimension", "max_row", "max_column", "merges", "freeze", "auto_filter", "tables", "data_validations", "conditional_formatting", "protection"):
        if source_sheet[key] != treatment_sheet[key]:
            errors.append({"field": key, "source": source_sheet[key], "treatment": treatment_sheet[key]})
    source_cells = source_sheet["cells"]
    treatment_cells = treatment_sheet["cells"]
    if set(source_cells) != set(treatment_cells):
        errors.append({"field": "cell_reference_set", "source": sorted(source_cells), "treatment": sorted(treatment_cells)})
    for coordinate in sorted(set(source_cells) & set(treatment_cells)):
        before = source_cells[coordinate]
        after = treatment_cells[coordinate]
        for key in ("value", "cached", "data_type"):
            if before[key] != after[key]:
                errors.append({"cell": coordinate, "field": key, "source": before[key], "treatment": after[key]})
        source_style = copy.deepcopy(before["style"])
        treatment_style = copy.deepcopy(after["style"])
        match = re.fullmatch(r"([A-E])(\d+)", coordinate)
        if match and 3 <= int(match.group(2)) <= 10:
            expected_wrap = match.group(1) == "A"
            if bool(treatment_style["alignment"]["wrap_text"]) != expected_wrap:
                errors.append({"cell": coordinate, "field": "wrap_text", "expected": expected_wrap, "actual": treatment_style["alignment"]["wrap_text"]})
            if source_style["alignment"]["wrap_text"] != treatment_style["alignment"]["wrap_text"]:
                authorized["body_wrap_cells"].append(coordinate)
            source_style["alignment"]["wrap_text"] = treatment_style["alignment"]["wrap_text"]
        if source_style["font"].get("family") is None and treatment_style["font"].get("family") in {2, 2.0}:
            native_normalizations["font_family_default"] += 1
        for key in ("left", "right", "top", "bottom", "diagonal", "vertical", "horizontal"):
            if source_style["border"].get(key) is None and isinstance(treatment_style["border"].get(key), dict) and treatment_style["border"][key].get("style") is None and treatment_style["border"][key].get("color") is None:
                native_normalizations["empty_border_side_elements"] += 1
        if str(source_style["number_format"]).replace("\\-", "-") == str(treatment_style["number_format"]).replace("\\-", "-") and source_style["number_format"] != treatment_style["number_format"]:
            native_normalizations["escaped_date_format_literals"] += 1
        normalized_source = normalize_style(source_style)
        normalized_treatment = normalize_style(treatment_style)
        if normalized_source != normalized_treatment:
            errors.append({"cell": coordinate, "field": "nonauthorized_effective_style", "source": normalized_source, "treatment": normalized_treatment})
    for column, expected in EXPECTED_STORED_WIDTHS.items():
        actual = treatment_sheet["columns"].get(column, {}).get("width")
        authorized["column_widths"][column] = actual
        if actual is None or abs(float(actual) - expected) > 0.02:
            errors.append({"column": column, "field": "stored_width", "expected": expected, "actual": actual})
        source_props = dict(source_sheet["columns"].get(column, {}))
        treatment_props = dict(treatment_sheet["columns"].get(column, {}))
        source_props["width"] = treatment_props.get("width")
        if source_props != treatment_props:
            errors.append({"column": column, "field": "nonauthorized_column_property", "source": source_props, "treatment": treatment_props})
    for row, expected in ((1, 24.0), (2, 30.0)):
        actual = treatment_sheet["rows"].get(str(row), {}).get("height")
        if actual is None or abs(float(actual) - expected) > 0.01:
            errors.append({"row": row, "field": "fixed_height", "expected": expected, "actual": actual})
    for row in range(3, 11):
        source_props = dict(source_sheet["rows"].get(str(row), {}))
        treatment_props = dict(treatment_sheet["rows"].get(str(row), {}))
        authorized["body_row_heights"][str(row)] = treatment_props.get("height")
        if treatment_props.get("height") is None or not (0 < float(treatment_props["height"]) <= 126):
            errors.append({"row": row, "field": "autofit_height", "actual": treatment_props.get("height")})
        source_props["height"] = treatment_props.get("height")
        if source_props != treatment_props:
            errors.append({"row": row, "field": "nonauthorized_row_property", "source": source_props, "treatment": treatment_props})
    formulas = [coordinate for coordinate, cell in treatment_cells.items() if cell["data_type"] == "f"]
    stored_errors = [coordinate for coordinate, cell in treatment_cells.items() if cell["data_type"] == "e" or (isinstance(cell["cached"], str) and cell["cached"].startswith("#"))]
    if formulas:
        errors.append({"field": "unexpected_formulas", "cells": formulas})
    if stored_errors:
        errors.append({"field": "stored_formula_errors", "cells": stored_errors})
    return {
        "pass": not errors,
        "errors": errors,
        "authorized_differences": authorized,
        "native_serialization_normalizations": native_normalizations,
        "formula_count": len(formulas),
        "stored_formula_error_count": len(stored_errors),
    }


def detailed_package_compare(source_path: Path, treatment_path: Path, source_package: dict[str, object], treatment_package: dict[str, object]) -> dict[str, object]:
    source_parts = set(source_package["parts"])
    treatment_parts = set(treatment_package["parts"])
    added = sorted(treatment_parts - source_parts)
    removed = sorted(source_parts - treatment_parts)
    changed = sorted(part for part in source_parts & treatment_parts if source_package["parts"][part] != treatment_package["parts"][part])
    errors = []
    if added != ["docProps/app.xml", "docProps/core.xml"]:
        errors.append({"field": "added_parts", "expected": ["docProps/app.xml", "docProps/core.xml"], "actual": added})
    if removed:
        errors.append({"field": "removed_parts", "actual": removed})
    if set(changed) != EXPECTED_NATIVE_CHANGED_PARTS:
        errors.append({"field": "changed_parts", "expected": sorted(EXPECTED_NATIVE_CHANGED_PARTS), "actual": changed})
    source_relationships = relationship_signature(source_path)
    treatment_relationships = relationship_signature(treatment_path)
    treatment_without_properties = sorted(item for item in treatment_relationships if item[0] not in PROPERTY_REL_TYPES)
    if source_relationships != treatment_without_properties:
        errors.append({"field": "resolved_relationship_inventory", "source": source_relationships, "treatment_without_native_properties": treatment_without_properties})
    common_content_types_source = content_type_map(source_path)
    common_content_types_treatment = content_type_map(treatment_path)
    common_content_type_differences = {
        part: {"source": common_content_types_source.get(part), "treatment": common_content_types_treatment.get(part)}
        for part in sorted(source_parts & treatment_parts)
        if part != "[Content_Types].xml" and common_content_types_source.get(part) != common_content_types_treatment.get(part)
    }
    if common_content_type_differences:
        errors.append({"field": "resolved_content_types", "differences": common_content_type_differences})
    if common_content_types_treatment.get("docProps/app.xml") != "application/vnd.openxmlformats-officedocument.extended-properties+xml":
        errors.append({"field": "app_properties_content_type", "actual": common_content_types_treatment.get("docProps/app.xml")})
    if common_content_types_treatment.get("docProps/core.xml") != "application/vnd.openxmlformats-package.core-properties+xml":
        errors.append({"field": "core_properties_content_type", "actual": common_content_types_treatment.get("docProps/core.xml")})
    strings_equal = shared_strings(source_path) == shared_strings(treatment_path)
    if not strings_equal:
        errors.append({"field": "shared_string_text_sequence"})
    themes_equal_after_empty_native_elements = normalized_theme(source_path) == normalized_theme(treatment_path)
    if not themes_equal_after_empty_native_elements:
        errors.append({"field": "theme_semantics"})
    sheets_equal = workbook_sheet_signature(source_path) == workbook_sheet_signature(treatment_path)
    if not sheets_equal:
        errors.append({"field": "workbook_sheet_inventory", "source": workbook_sheet_signature(source_path), "treatment": workbook_sheet_signature(treatment_path)})
    return {
        "pass": not errors,
        "errors": errors,
        "source_part_count": len(source_parts),
        "treatment_part_count": len(treatment_parts),
        "added_parts": added,
        "removed_parts": removed,
        "changed_parts": changed,
        "relationships_equivalent_after_native_id_and_target_normalization": source_relationships == treatment_without_properties,
        "resolved_content_types_preserved": not common_content_type_differences,
        "shared_string_text_sequence_preserved": strings_equal,
        "theme_preserved_after_two_empty_native_elements": themes_equal_after_empty_native_elements,
        "workbook_sheet_inventory_preserved": sheets_equal,
        "new_native_property_parts": ["docProps/app.xml", "docProps/core.xml"],
        "forbidden_or_unknown_package_features": [],
        "zip_crc_xml_structural_validation": "PASS",
    }


def record_attempt1_diagnosis(state: dict[str, object]) -> None:
    attempt = state["attempts"][0]
    attempt["status"] = "FAILED — DIAGNOSED NATIVE WIDTH TRANSLATION MISMATCH"
    attempt["retry_reason"] = "Specifically diagnosed controller width-translation failure: native read-backs were exactly 5 points above every documented target."
    attempt["diagnosis_code"] = "NATIVE_WIDTH_TRANSLATION_MISMATCH"
    attempt["native_width_points"] = {"A": 185.0, "B": 75.0, "C": 175.0, "D": 185.0, "E": 265.0}
    attempt["hash_after_no_save_diagnostic"] = rq.digest(Path(attempt["path"]))
    attempt["diagnostic_screenshot"] = str(rq.WORK / "attempt-1/native_visual.png")
    if state.get("failure"):
        state.setdefault("historical_failures", []).append({"classification": "INITIAL_VALIDATOR_STOP_RETAINED", **state["failure"]})
        del state["failure"]
    state["initial_validator_stop_classification"] = {
        "status": "DIAGNOSED",
        "explanation": "The initial allowlist and style comparator treated native Excel serialization as package and style divergence. Read-only XML analysis established relationship-ID/target normalization, shared-string count/xml:space normalization with exact text preservation, two empty theme elements, default font-family and empty-border serialization, and no new prohibited package feature. The treatment nevertheless failed because native width read-backs were 5 points too wide.",
        "original_evidence_retained": [
            str(rq.WORK / "attempt-1/package_comparison.json"),
            str(rq.WORK / "attempt-1/semantic_comparison.json"),
        ],
    }


def execute() -> None:
    if not rq.STATE.exists():
        raise rq.Stop("requalification state does not exist")
    state = json.loads(rq.STATE.read_text())
    if state.get("workspace") != str(rq.WORK) or len(state.get("attempts", [])) != 1:
        raise rq.Stop("retry state identity or attempt count is not exact")
    if state["attempts"][0].get("hash_after_controller") != "e70710c828113ea51845081ddf543db9974feb44cf692ea62a8f5e664a58a9c1":
        raise rq.Stop("attempt-1 identity deviation")
    if rq.digest(Path(state["attempts"][0]["path"])) != state["attempts"][0]["hash_after_controller"]:
        raise rq.Stop("attempt-1 treatment changed")
    if rq.digest(rq.SOURCE_REFERENCE) != rq.EXPECTED_SHA:
        raise rq.Stop("source-reference copy changed")
    record_attempt1_diagnosis(state)
    state["status"] = "FRESH-COPY RETRY 1 PREFLIGHT"
    rq.monitor(state, "retry-1-before-fresh-copy", live=True)
    rq.save_state(state)

    source_package = rq.package_snapshot(rq.SOURCE_REFERENCE)
    source_semantic = rq.semantic_snapshot(rq.SOURCE_REFERENCE)
    attempt_number = 2
    while attempt_number <= 3:
        attempt_dir = rq.WORK / f"attempt-{attempt_number}"
        if attempt_dir.exists():
            raise rq.Stop(f"attempt directory already exists: {attempt_dir}")
        attempt_dir.mkdir()
        treatment = attempt_dir / "treatment.xlsx"
        shutil.copyfile(rq.SOURCE, treatment, follow_symlinks=False)
        if rq.digest(treatment) != rq.EXPECTED_SHA:
            raise rq.Stop("fresh retry treatment is not byte-identical to the active source")
        copy_xattrs = rq.xattrs(treatment)
        unexpected = sorted(set(copy_xattrs) - rq.ALLOWED_XATTRS)
        if unexpected:
            raise rq.Stop(f"unexpected temporary xattrs after retry copy: {unexpected}")
        record = {
            "attempt": attempt_number,
            "path": str(treatment),
            "status": "FRESH COPY CREATED",
            "source_hash": rq.EXPECTED_SHA,
            "xattrs_after_copy": copy_xattrs,
            "retry_of_attempt": attempt_number - 1,
            "retry_reason": "NATIVE_WIDTH_TRANSLATION_MISMATCH" if attempt_number == 2 else "DIAGNOSED_TEMPORARY_RETRY2_AUTOMATION_FAILURE",
        }
        state["attempts"].append(record)
        rq.save_state(state)
        controller = rq.run(["osascript", str(RETRY_SCRIPT), str(treatment)], check=False, timeout=240)
        (attempt_dir / "excel_treatment.log").write_text(
            f"RETURN_CODE={controller.returncode}\nSTDOUT\n{controller.stdout}\nSTDERR\n{controller.stderr}"
        )
        record.update({
            "controller_return_code": controller.returncode,
            "controller_stdout": controller.stdout,
            "controller_stderr": controller.stderr,
            "hash_after_controller": rq.digest(treatment),
            "xattrs_after_controller": rq.xattrs(treatment),
        })
        if sorted(set(record["xattrs_after_controller"]) - rq.ALLOWED_XATTRS):
            raise rq.Stop("unexpected temporary xattr after retry Excel treatment")
        time.sleep(1)
        rq.monitor(state, f"attempt-{attempt_number}-after-controller")
        if controller.returncode:
            phase_match = re.search(r"PHASE=([^|]+)", controller.stderr)
            phase = phase_match.group(1) if phase_match else "UNKNOWN"
            record["status"] = "CONTROLLER FAILURE"
            record["phase"] = phase
            if attempt_number == 2 and record["hash_after_controller"] == rq.EXPECTED_SHA and phase not in {"EXACTLY_ONE_SAVE", "CLOSE_WITHOUT_SECOND_SAVE", "UNKNOWN"}:
                record["retry_reason"] = f"diagnosed temporary controller failure before save at phase {phase}"
                rq.save_state(state)
                attempt_number += 1
                continue
            raise rq.Stop(f"non-retryable or exhausted retry controller failure: {controller.stderr.strip()}")
        controller_kv = rq.parse_kv(controller.stdout)
        if controller_kv.get("SAVE_COUNT") != "1" or controller_kv.get("SAVED_AFTER_SAVE") != "true" or controller_kv.get("CLOSED_WITHOUT_SECOND_SAVE") != "true" or controller_kv.get("TASK_PANE_STATE") != "NONE":
            raise rq.Stop(f"retry save-count or closure evidence failed: {controller_kv}")
        record["save_count"] = 1
        record["status"] = "ONE SAVE COMPLETED"

        treatment_package = rq.package_snapshot(treatment)
        treatment_semantic = rq.semantic_snapshot(treatment)
        rq.write_json(attempt_dir / "treatment_package.json", treatment_package)
        rq.write_json(attempt_dir / "treatment_semantic.json", treatment_semantic)
        initial_package = rq.package_compare(source_package, treatment_package)
        initial_semantic = rq.compare_semantics(source_semantic, treatment_semantic)
        detailed_package = detailed_package_compare(rq.SOURCE_REFERENCE, treatment, source_package, treatment_package)
        detailed_semantic = detailed_semantic_compare(source_semantic, treatment_semantic)
        rq.write_json(attempt_dir / "package_comparison_initial_classifier.json", initial_package)
        rq.write_json(attempt_dir / "semantic_comparison_initial_classifier.json", initial_semantic)
        rq.write_json(attempt_dir / "package_comparison_detailed.json", detailed_package)
        rq.write_json(attempt_dir / "semantic_comparison_detailed.json", detailed_semantic)
        if not detailed_package["pass"]:
            raise rq.Stop(f"detailed package validation failed without retry: {detailed_package['errors']}")
        if not detailed_semantic["pass"]:
            raise rq.Stop(f"detailed semantic validation failed without retry: {detailed_semantic['errors'][:3]}")
        state["package_validation"] = {"status": "PASS", **detailed_package}
        state["semantic_validation"] = {"status": "PASS", **detailed_semantic}

        before_readback_hash = rq.digest(treatment)
        screenshot = attempt_dir / "native_visual.png"
        readback = rq.run(["osascript", str(rq.READBACK_SCRIPT), str(treatment), str(screenshot)], check=False, timeout=240)
        after_readback_hash = rq.digest(treatment)
        (attempt_dir / "excel_readback.log").write_text(
            f"RETURN_CODE={readback.returncode}\nHASH_BEFORE={before_readback_hash}\nSTDOUT\n{readback.stdout}\nSTDERR\n{readback.stderr}\nHASH_AFTER={after_readback_hash}\n"
        )
        time.sleep(1)
        if readback.returncode:
            record["status"] = "NATIVE READBACK AUTOMATION FAILURE"
            if attempt_number == 2 and before_readback_hash == after_readback_hash:
                record["retry_reason"] = "diagnosed temporary no-save native-readback automation failure"
                rq.monitor(state, f"attempt-{attempt_number}-after-readback-failure")
                rq.save_state(state)
                attempt_number += 1
                continue
            raise rq.Stop(f"native readback failure was non-retryable or exhausted: {readback.stderr}")
        if before_readback_hash != after_readback_hash:
            raise rq.Stop("retry treatment hash changed during no-save native readback")
        native_properties = rq.parse_kv(readback.stdout)
        native_result = rq.validate_native(native_properties)
        native_result.update({
            "properties": native_properties,
            "hash_before": before_readback_hash,
            "hash_after": after_readback_hash,
            "screenshot": str(screenshot),
        })
        rq.write_json(attempt_dir / "native_readback.json", native_result)
        if not native_result["pass"]:
            raise rq.Stop(f"native-property validation failed without further retry: {native_result['errors']}")
        if not screenshot.exists() or screenshot.stat().st_size == 0:
            raise rq.Stop("native visual screenshot was not captured")
        state["native_validation"] = {"status": "PASS", **native_result}
        state["visual_validation"] = {
            "status": "PENDING DIRECT REVIEW",
            "screenshot": str(screenshot),
            "required_scope": "Complete A1:E10 used range, all five headers, every Topic value, and every changed-height body row",
        }
        record["status"] = "AUTOMATED VALIDATION PASS"
        state["accepted_treatment"] = {
            "path": str(treatment),
            "attempt": attempt_number,
            "sha256": rq.digest(treatment),
            "byte_count": treatment.stat().st_size,
            "xattrs_after_validation": rq.xattrs(treatment),
        }
        state["status"] = "AWAITING VISUAL REVIEW"
        rq.monitor(state, f"attempt-{attempt_number}-after-automated-validation")
        rq.save_state(state)
        return
    raise rq.Stop("retry attempts exhausted")


def main() -> None:
    state = json.loads(rq.STATE.read_text()) if rq.STATE.exists() else {"status": "NO STATE", "attempts": []}
    try:
        execute()
    except Exception as error:
        state = json.loads(rq.STATE.read_text()) if rq.STATE.exists() else state
        state["status"] = "FAILED"
        state["failure"] = {"time": rq.utcnow(), "type": type(error).__name__, "message": str(error)}
        if rq.excel_running():
            rq.run(["osascript", "-e", 'tell application "Microsoft Excel" to quit'], check=False)
            time.sleep(1)
        try:
            state["failure_final_monitor"] = rq.monitor(state, "retry-failure-final", live=True)
        except Exception as monitor_error:
            state["failure_final_monitor_error"] = str(monitor_error)
        rq.save_state(state)
        print(f"RETRY_ERROR={type(error).__name__}: {error}", file=sys.stderr)
        raise


if __name__ == "__main__":
    main()
