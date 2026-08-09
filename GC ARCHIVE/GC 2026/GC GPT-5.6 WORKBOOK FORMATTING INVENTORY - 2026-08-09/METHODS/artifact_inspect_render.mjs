#!/usr/bin/env node
/**
 * Read-only artifact-tool inspection and complete worksheet rendering.
 *
 * Source workbooks are imported but never exported or saved. Every worksheet is
 * inspected for values/formulas and rendered over its structurally determined
 * used range. Outputs remain inside the authorized inventory package.
 */

import crypto from "node:crypto";
import fs from "node:fs/promises";
import path from "node:path";
import process from "node:process";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const projectRoot = "/Users/john-blattner/Documents/GRAND CHRONOLOGY";
const outputRoot = path.join(
  projectRoot,
  "GC ARCHIVE/GC 2026/GC GPT-5.6 WORKBOOK FORMATTING INVENTORY - 2026-08-09",
);
const methodsRoot = path.join(outputRoot, "METHODS");
const previewsRoot = path.join(outputRoot, "PREVIEWS");
const structuralPath = path.join(methodsRoot, "STRUCTURAL_INVENTORY.json");
const outputPath = path.join(methodsRoot, "ARTIFACT_TOOL_INSPECTION.json");

function hashText(value, length = 12) {
  return crypto.createHash("sha256").update(value, "utf8").digest("hex").slice(0, length);
}

function hashBytes(bytes) {
  return crypto.createHash("sha256").update(bytes).digest("hex");
}

function slug(value, maxLength = 88) {
  const normalized = value
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/\.xlsx$/i, "")
    .replace(/[^a-z0-9]+/g, "_")
    .replace(/^_+|_+$/g, "")
    .slice(0, maxLength)
    .replace(/_+$/g, "");
  return normalized || "workbook";
}

function pngDimensions(bytes) {
  if (
    bytes.length >= 24 &&
    bytes[0] === 0x89 &&
    bytes[1] === 0x50 &&
    bytes[2] === 0x4e &&
    bytes[3] === 0x47
  ) {
    return {
      width_pixels: bytes.readUInt32BE(16),
      height_pixels: bytes.readUInt32BE(20),
    };
  }
  return { width_pixels: null, height_pixels: null };
}

async function inspectWorkbook(workbookInfo) {
  const workbookResult = {
    absolute_path: workbookInfo.absolute_path,
    repository_relative_path: workbookInfo.repository_relative_path,
    source_relative_path: workbookInfo.source_relative_path,
    imported: false,
    import_error: null,
    workbook_summary_ndjson: null,
    formula_error_scan_ndjson: null,
    worksheets: [],
  };

  try {
    const input = await FileBlob.load(workbookInfo.absolute_path);
    const workbook = await SpreadsheetFile.importXlsx(input);
    workbookResult.imported = true;

    const summary = await workbook.inspect({
      kind: "workbook,sheet,table,definedName,drawing",
      maxChars: 16000,
      tableMaxRows: 8,
      tableMaxCols: 10,
      tableMaxCellChars: 160,
    });
    workbookResult.workbook_summary_ndjson = summary.ndjson;

    for (const sheetInfo of workbookInfo.worksheets) {
      const worksheetResult = {
        name: sheetInfo.name,
        order: sheetInfo.order,
        used_range: sheetInfo.used_range,
        table_inspection_ndjson: null,
        computed_style_inspection_ndjson: null,
        preview: null,
        error: null,
      };
      try {
        const tableInspection = await workbook.inspect({
          kind: "table",
          sheetId: sheetInfo.name,
          range: sheetInfo.used_range,
          include: "values,formulas",
          maxChars: 40000,
          tableMaxRows: 200,
          tableMaxCols: 20,
          tableMaxCellChars: 1000,
        });
        worksheetResult.table_inspection_ndjson = tableInspection.ndjson;

        const styleInspection = await workbook.inspect({
          kind: "computedStyle",
          sheetId: sheetInfo.name,
          range: sheetInfo.used_range,
          maxChars: 40000,
        });
        worksheetResult.computed_style_inspection_ndjson = styleInspection.ndjson;

        const renderBlob = await workbook.render({
          sheetName: sheetInfo.name,
          range: sheetInfo.used_range,
          scale: 1.5,
          format: "png",
        });
        const bytes = Buffer.from(await renderBlob.arrayBuffer());
        const workbookToken = `${slug(workbookInfo.source_relative_path)}__${hashText(
          workbookInfo.source_relative_path,
        )}`;
        const workbookPreviewDir = path.join(previewsRoot, workbookToken);
        await fs.mkdir(workbookPreviewDir, { recursive: true });
        const sheetToken = `${String(sheetInfo.order).padStart(2, "0")}__${slug(
          sheetInfo.name,
          52,
        )}__${hashText(`${workbookInfo.source_relative_path}\u0000${sheetInfo.name}`, 10)}.png`;
        const previewPath = path.join(workbookPreviewDir, sheetToken);
        await fs.writeFile(previewPath, bytes);
        worksheetResult.preview = {
          absolute_path: previewPath,
          inventory_relative_path: path.relative(outputRoot, previewPath),
          sha256: hashBytes(bytes),
          size_bytes: bytes.length,
          ...pngDimensions(bytes),
          render_parameters: {
            sheetName: sheetInfo.name,
            range: sheetInfo.used_range,
            scale: 1.5,
            format: "png",
          },
        };
      } catch (error) {
        worksheetResult.error = `${error?.name || "Error"}: ${error?.message || String(error)}`;
      }
      workbookResult.worksheets.push(worksheetResult);
    }

    const formulaErrors = await workbook.inspect({
      kind: "match",
      searchTerm:
        "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!|#FIELD!|#BLOCKED!|#UNKNOWN!|#CONNECT!|#BUSY!",
      options: { useRegex: true, maxResults: 300 },
      summary: "final visible Excel formula error scan",
      maxChars: 20000,
    });
    workbookResult.formula_error_scan_ndjson = formulaErrors.ndjson;
  } catch (error) {
    workbookResult.import_error = `${error?.name || "Error"}: ${error?.message || String(error)}`;
  }
  return workbookResult;
}

async function main() {
  const structural = JSON.parse(await fs.readFile(structuralPath, "utf8"));
  const results = [];
  for (const workbookInfo of structural.workbooks) {
    results.push(await inspectWorkbook(workbookInfo));
  }
  const worksheetResults = results.flatMap((item) => item.worksheets);
  const payload = {
    method: {
      script: new URL(import.meta.url).pathname,
      executed_at: new Date().toISOString(),
      node_executable: process.execPath,
      node_version: process.version,
      artifact_tool_source: "Bundled workspace dependency runtime",
      artifact_tool_api_reference_version: "2.8.6+",
      source_workbooks_exported_or_saved: false,
    },
    workbook_count: results.length,
    imported_workbook_count: results.filter((item) => item.imported).length,
    worksheet_count: worksheetResults.length,
    successful_preview_count: worksheetResults.filter((item) => item.preview).length,
    worksheet_error_count: worksheetResults.filter((item) => item.error).length,
    workbooks: results,
  };
  await fs.writeFile(outputPath, `${JSON.stringify(payload, null, 2)}\n`, "utf8");
  process.stdout.write(
    `${JSON.stringify(
      {
        output: outputPath,
        workbook_count: payload.workbook_count,
        imported_workbook_count: payload.imported_workbook_count,
        worksheet_count: payload.worksheet_count,
        successful_preview_count: payload.successful_preview_count,
        worksheet_error_count: payload.worksheet_error_count,
      },
      null,
      2,
    )}\n`,
  );
}

await main();
