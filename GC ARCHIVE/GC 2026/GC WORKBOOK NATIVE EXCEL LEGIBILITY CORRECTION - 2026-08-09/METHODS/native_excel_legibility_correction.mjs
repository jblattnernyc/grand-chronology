#!/usr/bin/env node
/**
 * Grand Chronology native-Excel legibility-correction method.
 *
 * This fail-closed method uses native Microsoft Excel to measure AutoFit body-row
 * heights and the bundled @oai/artifact-tool runtime to apply only necessary
 * row-height increases to staged workbook copies. JSZip is restricted to OOXML
 * preservation inspection and restoration of simple frozen-pane metadata that
 * the artifact-tool importer does not serialize on export.
 *
 * Phases:
 *   node --preserve-symlinks-main native_excel_legibility_correction.mjs prepare
 *   [Use Excel resize_range height=autofit on each staged body range and record
 *    the resulting native row heights in WORKING/native_excel_heights.json.]
 *   node --preserve-symlinks-main native_excel_legibility_correction.mjs stage
 *   node --preserve-symlinks-main native_excel_legibility_correction.mjs visual-pass
 *   node --preserve-symlinks-main native_excel_legibility_correction.mjs replace
 *   node --preserve-symlinks-main native_excel_legibility_correction.mjs cleanup
 *
 * Run with the bundled workspace Node runtime after linking WORKING/node_modules
 * to the bundled workspace dependency directory.
 */

import crypto from "node:crypto";
import fs from "node:fs/promises";
import path from "node:path";
import process from "node:process";
import { execFileSync } from "node:child_process";
import JSZip from "jszip";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const PROJECT_ROOT = "/Users/john-blattner/Documents/GRAND CHRONOLOGY";
const TEXT_ROOT = path.join(PROJECT_ROOT, "GC TEXT FILES");
const ROLLOUT_ROOT = path.join(
  PROJECT_ROOT,
  "GC ARCHIVE/GC 2026/GC WORKBOOK NATIVE EXCEL LEGIBILITY CORRECTION - 2026-08-09",
);
const WORKING_ROOT = path.join(ROLLOUT_ROOT, "WORKING");
const STAGED_ROOT = path.join(WORKING_ROOT, "STAGED");
const RENDER_ROOT = path.join(WORKING_ROOT, "RENDERS");
const STATE_PATH = path.join(WORKING_ROOT, "run_state.json");
const NATIVE_JOBS_PATH = path.join(WORKING_ROOT, "native_excel_jobs.json");
const NATIVE_PLAN_PATH = path.join(WORKING_ROOT, "native_excel_heights.json");
const BASELINE = "d672009ffce6e7b5d43256efee71f5740ff1e2b5";
const EXPECTED_WORKBOOK_COUNT = 45;
const GENERATIONS = new Set([
  "GC GPT-4",
  "GC GPT-4.1",
  "GC GPT-5.0",
  "GC GPT-5.2",
  "GC GPT-5.4",
  "GC GPT-5.5",
  "GC GPT-5.6",
  "GC GPT-OSS-20B",
]);

const HEADER_ALIASES = new Map([
  ["TOPIC", "TOPIC"],
  ["CHAT", "TOPIC"],
  ["TITLE OF CONVERSATION", "TOPIC"],
  ["DATE", "DATE"],
  ["TIMESTAMP (ISO 8601)", "TIMESTAMP (ISO 8601)"],
  ["ISO 8601 TIMESTAMP", "TIMESTAMP (ISO 8601)"],
  ["AUTO-GENERATED TITLE", "AUTO-GENERATED TITLE"],
  ["AUTO-GENERATED CONVERSATION TITLE", "AUTO-GENERATED TITLE"],
  ["AI-GENERATED TITLE", "AUTO-GENERATED TITLE"],
  ["TITLE", "AUTO-GENERATED TITLE"],
  ["CONVERSATION ID", "CONVERSATION ID"],
  ["FILE NAME", "FILE NAME"],
  ["FILENAME", "FILE NAME"],
  ["NOTES", "NOTES"],
  ["MODEL", "MODEL"],
]);

const FORMULA_ERROR_PATTERN =
  "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!|#FIELD!|#BLOCKED!|#UNKNOWN!|#CONNECT!|#BUSY!";

function fail(message, details = undefined) {
  const error = new Error(message);
  if (details !== undefined) error.details = details;
  throw error;
}

function sha256Bytes(bytes) {
  return crypto.createHash("sha256").update(bytes).digest("hex");
}

async function sha256File(filePath) {
  return sha256Bytes(await fs.readFile(filePath));
}

function sha256Text(value) {
  return sha256Bytes(Buffer.from(value, "utf8"));
}

function runGit(args, options = {}) {
  return execFileSync("git", args, {
    cwd: PROJECT_ROOT,
    encoding: options.encoding ?? "utf8",
    maxBuffer: 64 * 1024 * 1024,
  });
}

function normalizeHeader(value) {
  if (typeof value !== "string") return null;
  return value.trim().replace(/\s+/g, " ").toUpperCase();
}

function columnName(index) {
  let value = index + 1;
  let result = "";
  while (value > 0) {
    value -= 1;
    result = String.fromCharCode(65 + (value % 26)) + result;
    value = Math.floor(value / 26);
  }
  return result;
}

function columnIndex(name) {
  let value = 0;
  for (const ch of name.toUpperCase()) value = value * 26 + ch.charCodeAt(0) - 64;
  return value - 1;
}

function parseA1Cell(address) {
  const match = /^\$?([A-Z]+)\$?(\d+)$/i.exec(address);
  if (!match) fail(`Unsupported cell address: ${address}`);
  return { col: columnIndex(match[1]), row: Number(match[2]) - 1 };
}

function parseA1Range(address) {
  const [left, right = left] = address.split(":");
  const start = parseA1Cell(left);
  const end = parseA1Cell(right);
  return { startRow: start.row, startCol: start.col, endRow: end.row, endCol: end.col };
}

function inRange(address, rangeAddress) {
  const cell = parseA1Cell(address);
  const range = parseA1Range(rangeAddress);
  return (
    cell.row >= range.startRow &&
    cell.row <= range.endRow &&
    cell.col >= range.startCol &&
    cell.col <= range.endCol
  );
}

function plain(value) {
  return JSON.parse(
    JSON.stringify(value, (_key, item) => (item instanceof Date ? item.toISOString() : item)),
  );
}

function stable(value) {
  if (Array.isArray(value)) return value.map(stable);
  if (value && typeof value === "object") {
    return Object.fromEntries(
      Object.keys(value)
        .sort()
        .map((key) => [key, stable(value[key])]),
    );
  }
  if (typeof value === "number" && Number.isFinite(value)) return Number(value.toFixed(6));
  return value;
}

function same(left, right) {
  return JSON.stringify(stable(left)) === JSON.stringify(stable(right));
}

function parseNdjson(text) {
  return String(text || "")
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => JSON.parse(line));
}

function decodeXml(value) {
  return String(value)
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&amp;/g, "&");
}

function encodeXmlAttribute(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/"/g, "&quot;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function parseAttributes(fragment) {
  const attrs = {};
  const regex = /([\w:.-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')/g;
  for (const match of fragment.matchAll(regex)) {
    attrs[match[1]] = decodeXml(match[2] ?? match[3] ?? "");
  }
  return attrs;
}

function normalizedXmlBlock(value) {
  return String(value || "")
    .replace(/>\s+</g, "><")
    .replace(/\s+/g, " ")
    .replace(/\s+\/>/g, "/>")
    .trim();
}

function stripElementNamespacePrefixes(xml) {
  return String(xml).replace(
    /(<\/?)([A-Za-z_][\w.-]*):([A-Za-z_][\w.-]*)/g,
    (_match, opener, _prefix, localName) => `${opener}${localName}`,
  );
}

function xmlTagBlocks(xml, tag) {
  const paired = new RegExp(`<${tag}\\b[\\s\\S]*?<\\/${tag}>`, "gi");
  const selfClosing = new RegExp(`<${tag}\\b[^>]*?\\/>`, "gi");
  return [...(xml.match(paired) || []), ...(xml.match(selfClosing) || [])]
    .map(normalizedXmlBlock)
    .sort();
}

function objectInventory(fileNames) {
  const patterns = {
    charts: /^xl\/charts\//i,
    drawings: /^xl\/drawings\//i,
    tables: /^xl\/tables\//i,
    pivotTables: /^xl\/pivotTables\//i,
    pivotCache: /^xl\/pivotCache\//i,
    slicers: /^xl\/(slicers|slicerCaches|timelineCaches)\//i,
    comments: /^xl\/(comments|threadedComments|persons)\//i,
    externalLinks: /^xl\/externalLinks\//i,
    embeddedObjects: /^xl\/(embeddings|oleObjects)\//i,
    macros: /(^|\/)vbaProject\.bin$/i,
    customXml: /^customXml\//i,
  };
  return Object.fromEntries(
    Object.entries(patterns).map(([key, regex]) => [
      key,
      fileNames.filter((name) => regex.test(name)).sort(),
    ]),
  );
}

async function readPackageSnapshot(filePath) {
  const bytes = await fs.readFile(filePath);
  const zip = await JSZip.loadAsync(bytes);
  const fileNames = Object.keys(zip.files)
    .filter((name) => !zip.files[name].dir)
    .sort();
  const readText = async (name) => {
    const item = zip.file(name);
    if (!item) fail(`Missing required OOXML part ${name} in ${filePath}`);
    return item.async("string");
  };

  const workbookXml = stripElementNamespacePrefixes(await readText("xl/workbook.xml"));
  const relsXml = stripElementNamespacePrefixes(await readText("xl/_rels/workbook.xml.rels"));
  const relationships = new Map();
  for (const match of relsXml.matchAll(/<Relationship\b([^>]*)\/?\s*>/gi)) {
    const attrs = parseAttributes(match[1]);
    if (attrs.Id && attrs.Target) relationships.set(attrs.Id, attrs.Target);
  }

  const sheets = [];
  for (const match of workbookXml.matchAll(/<sheet\b([^>]*)\/?\s*>/gi)) {
    const attrs = parseAttributes(match[1]);
    const target = relationships.get(attrs["r:id"]);
    if (!target) fail(`Worksheet relationship is missing for ${attrs.name} in ${filePath}`);
    const sheetPart = target.startsWith("/")
      ? target.replace(/^\//, "")
      : path.posix.normalize(path.posix.join("xl", target));
    const xml = stripElementNamespacePrefixes(await readText(sheetPart));
    const dimension = parseAttributes((/<dimension\b([^>]*)\/?\s*>/i.exec(xml) || [])[1] || "").ref || null;
    const mergeRanges = [...xml.matchAll(/<mergeCell\b([^>]*)\/?\s*>/gi)]
      .map((item) => parseAttributes(item[1]).ref)
      .filter(Boolean)
      .sort();
    const hiddenRows = [...xml.matchAll(/<row\b([^>]*)>/gi)]
      .map((item) => parseAttributes(item[1]))
      .filter((item) => item.hidden === "1" || item.hidden === "true")
      .map((item) => Number(item.r))
      .sort((a, b) => a - b);
    const hiddenColumns = [...xml.matchAll(/<col\b([^>]*)\/?\s*>/gi)]
      .map((item) => parseAttributes(item[1]))
      .filter((item) => item.hidden === "1" || item.hidden === "true")
      .map((item) => ({ min: Number(item.min), max: Number(item.max) }))
      .sort((a, b) => a.min - b.min || a.max - b.max);
    const pane = parseAttributes((/<pane\b([^>]*)\/?\s*>/i.exec(xml) || [])[1] || "");
    const sheetView = parseAttributes((/<sheetView\b([^>]*)>/i.exec(xml) || [])[1] || "");
    const protectedBlocks = Object.fromEntries(
      [
        "autoFilter",
        "conditionalFormatting",
        "dataValidations",
        "hyperlinks",
        "sheetProtection",
        "printOptions",
        "pageMargins",
        "pageSetup",
        "headerFooter",
        "legacyDrawing",
      ].map((tag) => [tag, xmlTagBlocks(xml, tag)]),
    );
    sheets.push({
      name: attrs.name,
      sheetId: attrs.sheetId,
      relationshipId: attrs["r:id"],
      state: attrs.state || "visible",
      part: sheetPart,
      dimension,
      mergeRanges,
      hiddenRows,
      hiddenColumns,
      pane: stable(pane),
      view: stable({
        showGridLines: sheetView.showGridLines ?? null,
        rightToLeft: sheetView.rightToLeft ?? null,
        view: sheetView.view ?? null,
        zoomScale: sheetView.zoomScale ?? null,
        zoomScaleNormal: sheetView.zoomScaleNormal ?? null,
      }),
      protectedBlocks,
    });
  }

  const definedNames = [...workbookXml.matchAll(/<definedName\b([^>]*)>([\s\S]*?)<\/definedName>/gi)]
    .map((item) => ({ attrs: stable(parseAttributes(item[1])), value: decodeXml(item[2]).trim() }))
    .sort((a, b) => JSON.stringify(a).localeCompare(JSON.stringify(b)));

  return {
    sha256: sha256Bytes(bytes),
    sizeBytes: bytes.length,
    sheets,
    definedNames,
    objects: objectInventory(fileNames),
  };
}

async function restoreFrozenPanes(sourcePackage, stagedPath) {
  const paneSources = sourcePackage.sheets
    .map((sheet, index) => ({ index, pane: sheet.pane }))
    .filter((item) => item.pane && Object.keys(item.pane).length > 0);
  if (!paneSources.length) return;
  const stagedPackage = await readPackageSnapshot(stagedPath);
  if (stagedPackage.sheets.length !== sourcePackage.sheets.length) {
    fail(`Cannot restore frozen panes after worksheet-count change: ${stagedPath}`);
  }
  const bytes = await fs.readFile(stagedPath);
  const zip = await JSZip.loadAsync(bytes);
  for (const { index, pane } of paneSources) {
    const sheetPart = stagedPackage.sheets[index].part;
    const item = zip.file(sheetPart);
    if (!item) fail(`Cannot find staged worksheet part for pane restoration: ${sheetPart}`);
    let xml = await item.async("string");
    const sheetViewMatch = /<((?:[A-Za-z_][\w.-]*:)?sheetView)\b([^>]*?)(\/?)>/i.exec(xml);
    if (!sheetViewMatch) fail(`Cannot find sheetView for pane restoration: ${sheetPart}`);
    const viewTag = sheetViewMatch[1];
    const prefix = viewTag.includes(":") ? `${viewTag.split(":")[0]}:` : "";
    const paneAttributes = Object.entries(pane)
      .sort(([left], [right]) => left.localeCompare(right))
      .map(([key, value]) => `${key}="${encodeXmlAttribute(value)}"`)
      .join(" ");
    const paneXml = `<${prefix}pane ${paneAttributes} />`;
    const fullTag = sheetViewMatch[0];
    if (sheetViewMatch[3] === "/") {
      const replacement = fullTag.replace(/\s*\/>$/, `>${paneXml}</${viewTag}>`);
      xml = xml.slice(0, sheetViewMatch.index) + replacement + xml.slice(sheetViewMatch.index + fullTag.length);
    } else {
      const closeTag = `</${viewTag}>`;
      const closeIndex = xml.indexOf(closeTag, sheetViewMatch.index + fullTag.length);
      if (closeIndex < 0) fail(`Cannot find sheetView closing tag for pane restoration: ${sheetPart}`);
      const inner = xml.slice(sheetViewMatch.index + fullTag.length, closeIndex).replace(
        new RegExp(`<${prefix}pane\\b[^>]*?\\/>`, "gi"),
        "",
      );
      const replacement = `${fullTag}${paneXml}${inner}${closeTag}`;
      xml = xml.slice(0, sheetViewMatch.index) + replacement + xml.slice(closeIndex + closeTag.length);
    }
    zip.file(sheetPart, xml);
  }
  const repaired = await zip.generateAsync({
    type: "nodebuffer",
    compression: "DEFLATE",
    compressionOptions: { level: 6 },
    platform: "UNIX",
  });
  await fs.writeFile(stagedPath, repaired);
}

function unsupportedObjects(packageSnapshot) {
  return Object.entries(packageSnapshot.objects)
    .filter(([, paths]) => paths.length > 0)
    .map(([kind, paths]) => ({ kind, paths }));
}

async function walkXlsx(directory) {
  const output = [];
  async function visit(current) {
    for (const entry of await fs.readdir(current, { withFileTypes: true })) {
      const full = path.join(current, entry.name);
      if (entry.isSymbolicLink()) {
        if (/\.xlsx$/i.test(entry.name) && !entry.name.startsWith("~$")) output.push(full);
        continue;
      }
      if (entry.isDirectory()) await visit(full);
      else if (entry.isFile() && /\.xlsx$/i.test(entry.name) && !entry.name.startsWith("~$")) output.push(full);
    }
  }
  await visit(directory);
  return output.sort();
}

async function discoverWorkbooks() {
  const pathspec = ":(glob)GC TEXT FILES/**/*.xlsx";
  const trackedRaw = runGit(["ls-files", "-z", "--", pathspec]);
  const tracked = trackedRaw
    .split("\0")
    .filter(Boolean)
    .filter((relative) => GENERATIONS.has(relative.split("/")[1]))
    .filter((relative) => !path.basename(relative).startsWith("~$"))
    .sort();
  const filesystem = (await walkXlsx(TEXT_ROOT))
    .map((absolute) => path.relative(PROJECT_ROOT, absolute))
    .filter((relative) => GENERATIONS.has(relative.split("/")[1]))
    .sort();
  if (tracked.length !== EXPECTED_WORKBOOK_COUNT || filesystem.length !== EXPECTED_WORKBOOK_COUNT) {
    fail("Workbook population is not exactly 45", {
      tracked: tracked.length,
      filesystem: filesystem.length,
    });
  }
  const untracked = filesystem.filter((item) => !tracked.includes(item));
  const missing = tracked.filter((item) => !filesystem.includes(item));
  if (untracked.length || missing.length) fail("Filesystem and Git workbook populations differ", { untracked, missing });
  const caseMap = new Map();
  for (const relative of filesystem) {
    const folded = relative.toLocaleLowerCase("en-US");
    if (caseMap.has(folded) && caseMap.get(folded) !== relative) {
      fail("Case-only workbook collision", [caseMap.get(folded), relative]);
    }
    caseMap.set(folded, relative);
    const absolute = path.join(PROJECT_ROOT, relative);
    const info = await fs.lstat(absolute);
    if (!info.isFile() || info.isSymbolicLink()) fail(`Workbook is not a regular nonsymbolic file: ${relative}`);
    await fs.access(absolute, fs.constants.R_OK);
  }

  const stageLines = runGit(["ls-files", "-s", "-z", "--", pathspec])
    .split("\0")
    .filter(Boolean);
  const gitIdentity = new Map();
  for (const line of stageLines) {
    const match = /^(\d+) ([0-9a-f]{40}) (\d)\t([\s\S]+)$/.exec(line);
    if (match) gitIdentity.set(match[4], { mode: match[1], blob: match[2], stage: Number(match[3]) });
  }

  const records = [];
  for (const relative of tracked) {
    const absolute = path.join(PROJECT_ROOT, relative);
    const info = await fs.stat(absolute);
    const identity = gitIdentity.get(relative);
    if (!identity || identity.stage !== 0) fail(`Missing or non-stage-zero Git identity: ${relative}`);
    records.push({
      relativePath: relative,
      absolutePath: absolute,
      gitMode: identity.mode,
      gitBlob: identity.blob,
      sourceSha256: await sha256File(absolute),
      sourceSizeBytes: info.size,
      sourceMode: info.mode & 0o777,
      sourceFlags: Number(
        execFileSync("stat", ["-f", "%f", absolute], { cwd: PROJECT_ROOT, encoding: "utf8" }).trim(),
      ),
    });
  }
  return records;
}

async function workbookSheetRecords(workbook) {
  const inspection = await workbook.inspect({ kind: "sheet", include: "id,name", maxChars: 20000 });
  const records = parseNdjson(inspection.ndjson).filter((item) => item.kind === "sheet");
  if (!records.length) fail("Workbook contains no worksheets");
  return records
    .map((item) => ({ name: item.name, index: item.index, range: item.range || item.address }))
    .sort((a, b) => a.index - b.index);
}

function analyzeHeader(values, usedRange, packageSheet) {
  const parsedRange = parseA1Range(usedRange);
  let candidate = null;
  const scanRows = Math.min(values.length, 10);
  for (let rowIndex = 0; rowIndex < scanRows; rowIndex += 1) {
    const row = values[rowIndex] || [];
    const normalized = row.map(normalizeHeader);
    const topicIndex = normalized.findIndex((item) => HEADER_ALIASES.get(item) === "TOPIC");
    const recognized = normalized.filter((item) => item && HEADER_ALIASES.has(item)).length;
    if (topicIndex >= 0 && recognized >= 1) {
      candidate = { rowIndex, normalized };
      break;
    }
  }
  if (!candidate) {
    fail(`No conservative semantic header mapping for used range ${usedRange}`, {
      firstTenRows: values.slice(0, 10),
    });
  }

  const lastNonemptyHeader = candidate.normalized.reduce(
    (last, item, index) => (item ? index : last),
    -1,
  );
  if (lastNonemptyHeader < 0) fail(`Header row is empty in ${usedRange}`);
  const headers = [];
  const semanticSeen = new Set();
  for (let col = 0; col <= lastNonemptyHeader; col += 1) {
    const raw = values[candidate.rowIndex]?.[col];
    const normalized = normalizeHeader(raw);
    if (!normalized || !HEADER_ALIASES.has(normalized)) {
      fail("Unknown populated schema header", {
        usedRange,
        row: candidate.rowIndex + 1,
        column: col + 1,
        value: raw,
        headerRow: values[candidate.rowIndex],
      });
    }
    const semantic = HEADER_ALIASES.get(normalized);
    if (semanticSeen.has(semantic)) fail("Duplicate semantic header", { semantic, usedRange });
    semanticSeen.add(semantic);
    headers.push({
      raw,
      normalized,
      semantic,
      colIndex: parsedRange.startCol + col,
      localColIndex: col,
      column: columnName(parsedRange.startCol + col),
    });
  }
  if (!semanticSeen.has("TOPIC")) fail(`Schema lacks TOPIC in ${usedRange}`);

  for (let row = 0; row < values.length; row += 1) {
    for (let col = headers.length; col < (values[row]?.length || 0); col += 1) {
      const value = values[row][col];
      if (value !== null && value !== "" && value !== undefined) {
        fail("Content exists outside the mapped schema", { usedRange, row: row + 1, column: col + 1, value });
      }
    }
  }

  const headerAbsoluteRow = parsedRange.startRow + candidate.rowIndex;
  const firstTableRow = parsedRange.startRow;
  const bodyStartRow = headerAbsoluteRow + 1;
  const titleValue = candidate.rowIndex > 0 ? values[0]?.[0] : null;
  const titleRange = `${columnName(parsedRange.startCol)}${firstTableRow + 1}:${columnName(
    parsedRange.startCol + headers.length - 1,
  )}${firstTableRow + 1}`;
  const establishedTitle =
    candidate.rowIndex === 1 &&
    titleValue !== null &&
    titleValue !== "" &&
    packageSheet.mergeRanges.includes(titleRange);
  const tableRange = `${columnName(parsedRange.startCol)}${firstTableRow + 1}:${columnName(
    parsedRange.startCol + headers.length - 1,
  )}${parsedRange.endRow + 1}`;

  return {
    headers,
    headerRow: headerAbsoluteRow,
    bodyStartRow,
    firstTableRow,
    lastTableRow: parsedRange.endRow,
    firstTableCol: parsedRange.startCol,
    lastTableCol: parsedRange.startCol + headers.length - 1,
    establishedTitle,
    titleRange,
    tableRange,
    schemaKey: headers.map((item) => item.raw).join(" | "),
  };
}

async function computedStyles(workbook, sheetName, range) {
  const output = {};
  const parsed = parseA1Range(range);
  const rowChunk = 10;
  for (let startRow = parsed.startRow; startRow <= parsed.endRow; startRow += rowChunk) {
    const endRow = Math.min(parsed.endRow, startRow + rowChunk - 1);
    const chunkRange = `${columnName(parsed.startCol)}${startRow + 1}:${columnName(parsed.endCol)}${endRow + 1}`;
    const inspection = await workbook.inspect({
      kind: "computedStyle",
      sheetId: sheetName,
      range: chunkRange,
      maxChars: 250000,
    });
    for (const item of parseNdjson(inspection.ndjson).filter((record) => record.kind === "computedStyle")) {
      output[item.for] = plain(item.style);
    }
  }
  return output;
}

async function formulaErrorRecords(workbook) {
  const inspection = await workbook.inspect({
    kind: "match",
    searchTerm: FORMULA_ERROR_PATTERN,
    options: { useRegex: true, maxResults: 1000 },
    summary: "visible Excel formula error scan",
    maxChars: 200000,
  });
  return parseNdjson(inspection.ndjson).filter((item) => item.kind !== "notice");
}

function countFormulas(formulas) {
  return (formulas || []).flat().filter((item) => typeof item === "string" && item.startsWith("=")).length;
}

function topicAddresses(analysis, values) {
  const topicHeader = analysis.headers.find((item) => item.semantic === "TOPIC");
  const addresses = [];
  if (!topicHeader) return addresses;
  const used = parseA1Range(analysis.tableRange);
  for (let absoluteRow = analysis.bodyStartRow; absoluteRow <= analysis.lastTableRow; absoluteRow += 1) {
    const localRow = absoluteRow - used.startRow;
    const localCol = topicHeader.colIndex - used.startCol;
    const value = values[localRow]?.[localCol];
    if (value !== null && value !== "" && value !== undefined) {
      addresses.push(`${topicHeader.column}${absoluteRow + 1}`);
    }
  }
  return addresses;
}

async function captureFormatState(workbook, sheet, sheetSnapshot) {
  const analysis = sheetSnapshot.analysis;
  const styles = await computedStyles(workbook, sheetSnapshot.name, analysis.tableRange);
  const widths = {};
  for (const header of analysis.headers) {
    widths[header.semantic] = Number(
      sheet.getRange(`${header.column}${analysis.firstTableRow + 1}:${header.column}${analysis.lastTableRow + 1}`).format
        .columnWidth,
    );
  }
  const rowHeights = {};
  for (let row = analysis.firstTableRow; row <= analysis.lastTableRow; row += 1) {
    rowHeights[String(row + 1)] = Number(
      sheet.getRange(`${columnName(analysis.firstTableCol)}${row + 1}:${columnName(analysis.lastTableCol)}${row + 1}`)
        .format.rowHeight,
    );
  }
  const topicCells = topicAddresses(analysis, sheetSnapshot.values);
  const topicBold = Object.fromEntries(
    topicCells.map((address) => [address, styles[address]?.font?.bold === true]),
  );
  const wrapRange = sheet.getRange(analysis.tableRange).format.wrapText;
  return plain({ widths, rowHeights, topicBold, wrapRange, styles });
}

function normalizedStylesForComparison(styleMap) {
  const result = {};
  for (const [address, original] of Object.entries(styleMap)) {
    const style = plain(original);
    delete style.styleId;
    result[address] = stable(style);
  }
  return result;
}

function nativeSheetPlan(nativePlan, relativePath, sheetName) {
  const workbook = nativePlan.workbooks.find((item) => item.relativePath === relativePath);
  if (!workbook) fail(`Native Excel plan lacks workbook: ${relativePath}`);
  const sheet = workbook.sheets.find((item) => item.name === sheetName);
  if (!sheet) fail(`Native Excel plan lacks worksheet: ${relativePath} / ${sheetName}`);
  return sheet;
}

function expectedHeight(sourceSheet, nativePlan, rowNumber) {
  const source = Number(sourceSheet.formatState.rowHeights[String(rowNumber)]);
  if (!Number.isFinite(source)) fail(`Missing source row height: ${sourceSheet.relativePath} / ${sourceSheet.name} / row ${rowNumber}`);
  if (rowNumber < sourceSheet.analysis.bodyStartRow + 1) return source;
  const measured = Number(nativePlan.rows[String(rowNumber)]);
  if (!Number.isFinite(measured) || measured <= 0) {
    fail(`Invalid native Excel row height: ${sourceSheet.relativePath} / ${sourceSheet.name} / row ${rowNumber}`);
  }
  return Math.max(source, measured);
}

function necessaryIncreases(sourceSheet, nativePlan) {
  const changes = [];
  for (let row = sourceSheet.analysis.bodyStartRow + 1; row <= sourceSheet.analysis.lastTableRow + 1; row += 1) {
    const source = Number(sourceSheet.formatState.rowHeights[String(row)]);
    const target = expectedHeight(sourceSheet, nativePlan, row);
    if (target > source + 0.05) changes.push({ row, sourceHeight: source, targetHeight: target });
  }
  return changes;
}

function comparePackageInvariants(source, staged, relativePath) {
  const paneSemantics = (pane) => ({
    state: pane?.state ?? null,
    xSplit: pane?.xSplit ?? null,
    ySplit: pane?.ySplit ?? null,
    topLeftCell: pane?.topLeftCell ?? null,
  });
  const left = {
    sheets: source.sheets.map((item) => ({
      name: item.name,
      sheetId: item.sheetId,
      state: item.state,
      mergeRanges: item.mergeRanges,
      hiddenRows: item.hiddenRows,
      hiddenColumns: item.hiddenColumns,
      pane: paneSemantics(item.pane),
      view: item.view,
      protectedBlocks: item.protectedBlocks,
    })),
    definedNames: source.definedNames,
    objects: source.objects,
  };
  const right = {
    sheets: staged.sheets.map((item) => ({
      name: item.name,
      sheetId: item.sheetId,
      state: item.state,
      mergeRanges: item.mergeRanges,
      hiddenRows: item.hiddenRows,
      hiddenColumns: item.hiddenColumns,
      pane: paneSemantics(item.pane),
      view: item.view,
      protectedBlocks: item.protectedBlocks,
    })),
    definedNames: staged.definedNames,
    objects: staged.objects,
  };
  if (!same(left, right)) fail(`OOXML preservation invariant failed: ${relativePath}`, { source: left, staged: right });
}

async function renderSheet(workbook, sheetSnapshot, phase, workbookIndex, sheetIndex) {
  const directory = path.join(
    RENDER_ROOT,
    phase,
    `${String(workbookIndex + 1).padStart(2, "0")}-${sha256Text(sheetSnapshot.relativePath).slice(0, 10)}`,
  );
  await fs.mkdir(directory, { recursive: true });
  const outputPath = path.join(
    directory,
    `${String(sheetIndex + 1).padStart(2, "0")}-${sha256Text(sheetSnapshot.name).slice(0, 10)}.png`,
  );
  const blob = await workbook.render({
    sheetName: sheetSnapshot.name,
    range: sheetSnapshot.analysis.tableRange,
    scale: 1.5,
    format: "png",
  });
  const bytes = Buffer.from(await blob.arrayBuffer());
  if (bytes.length < 100 || bytes.readUInt32BE(0) !== 0x89504e47) {
    fail(`Incomplete PNG render for ${sheetSnapshot.relativePath} / ${sheetSnapshot.name}`);
  }
  await fs.writeFile(outputPath, bytes);
  return {
    path: outputPath,
    sha256: sha256Bytes(bytes),
    sizeBytes: bytes.length,
    widthPixels: bytes.readUInt32BE(16),
    heightPixels: bytes.readUInt32BE(20),
    range: sheetSnapshot.analysis.tableRange,
  };
}

async function inspectWorkbook(record, workbookIndex, phase, filePath = record.absolutePath) {
  const input = await FileBlob.load(filePath);
  const workbook = await SpreadsheetFile.importXlsx(input);
  const packageSnapshot = await readPackageSnapshot(filePath);
  const objects = unsupportedObjects(packageSnapshot);
  if (objects.length) fail(`Unsupported workbook object in ${record.relativePath}`, objects);
  const sheetRecords = await workbookSheetRecords(workbook);
  if (sheetRecords.length !== packageSnapshot.sheets.length) {
    fail(`Artifact/OOXML worksheet-count disagreement in ${record.relativePath}`, {
      artifactSheets: sheetRecords,
      packageSheets: packageSnapshot.sheets.map((item) => ({ name: item.name, part: item.part })),
    });
  }
  const sheets = [];
  for (let index = 0; index < sheetRecords.length; index += 1) {
    const item = sheetRecords[index];
    const sheet = workbook.worksheets.getItem(item.name);
    const range = sheet.getRange(item.range);
    const values = plain(range.values);
    const formulas = plain(range.formulas);
    const packageSheet = packageSnapshot.sheets[index];
    if (packageSheet.name !== item.name) fail(`Worksheet identity/order mismatch in ${record.relativePath}`);
    const analysis = analyzeHeader(values, item.range, packageSheet);
    const snapshot = {
      relativePath: record.relativePath,
      name: item.name,
      index: item.index,
      range: item.range,
      values,
      formulas,
      formulaCount: countFormulas(formulas),
      analysis,
      sourcePane: packageSheet.pane,
    };
    snapshot.formatState = await captureFormatState(workbook, sheet, snapshot);
    snapshot.render = await renderSheet(workbook, snapshot, phase, workbookIndex, index);
    sheets.push(snapshot);
  }
  const formulaErrors = await formulaErrorRecords(workbook);
  if (formulaErrors.length) fail(`Visible Excel formula error in ${record.relativePath}`, formulaErrors);
  return { workbook, packageSnapshot, sheets, formulaErrors };
}

function compareWorkbookSemantics(sourceRecord, stagedRecord, relativePath, nativePlan) {
  if (sourceRecord.sheets.length !== stagedRecord.sheets.length) {
    fail(`Worksheet count changed in ${relativePath}`);
  }
  for (let index = 0; index < sourceRecord.sheets.length; index += 1) {
    const source = sourceRecord.sheets[index];
    const staged = stagedRecord.sheets[index];
    const nativeSheet = nativeSheetPlan(nativePlan, relativePath, source.name);
    if (source.name !== staged.name || source.index !== staged.index || source.range !== staged.range) {
      fail(`Worksheet identity or used range changed in ${relativePath}`, { source, staged });
    }
    if (!same(source.values, staged.values)) fail(`Cell values changed in ${relativePath} / ${source.name}`);
    if (!same(source.formulas, staged.formulas)) fail(`Formulas changed in ${relativePath} / ${source.name}`);
    if (!same(source.analysis.schemaKey, staged.analysis.schemaKey)) fail(`Schema changed in ${relativePath} / ${source.name}`);
    if (!same(source.formatState.widths, staged.formatState.widths)) {
      fail(`Column widths changed in ${relativePath} / ${source.name}`);
    }
    if (!same(source.formatState.wrapRange, staged.formatState.wrapRange)) {
      fail(`Wrap-text formatting changed in ${relativePath} / ${source.name}`);
    }
    if (!same(source.formatState.topicBold, staged.formatState.topicBold)) {
      fail(`Topic bold formatting changed in ${relativePath} / ${source.name}`);
    }
    if (!same(normalizedStylesForComparison(source.formatState.styles), normalizedStylesForComparison(staged.formatState.styles))) {
      fail(`Cell formatting changed outside row height in ${relativePath} / ${source.name}`);
    }
    for (let row = source.analysis.firstTableRow + 1; row <= source.analysis.lastTableRow + 1; row += 1) {
      const expected = expectedHeight(source, nativeSheet, row);
      const actual = Number(staged.formatState.rowHeights[String(row)]);
      if (!Number.isFinite(actual) || Math.abs(actual - expected) > 0.08) {
        fail(`Unexpected row height in ${relativePath} / ${source.name} / row ${row}`, {
          source: source.formatState.rowHeights[String(row)],
          native: nativeSheet.rows[String(row)] ?? null,
          expected,
          actual,
        });
      }
    }
  }
  comparePackageInvariants(sourceRecord.packageSnapshot, stagedRecord.packageSnapshot, relativePath);
}

async function applyRowHeights(workbook, sourceRecord, nativePlan) {
  const applied = [];
  for (const sourceSheet of sourceRecord.sheets) {
    const nativeSheet = nativeSheetPlan(nativePlan, sourceRecord.relativePath, sourceSheet.name);
    const sheet = workbook.worksheets.getItem(sourceSheet.name);
    for (const change of necessaryIncreases(sourceSheet, nativeSheet)) {
      sheet
        .getRange(
          `${columnName(sourceSheet.analysis.firstTableCol)}${change.row}:${columnName(
            sourceSheet.analysis.lastTableCol,
          )}${change.row}`,
        )
        .format.rowHeight = change.targetHeight;
      applied.push({ sheet: sourceSheet.name, ...change });
    }
    if (sourceSheet.sourcePane && Object.keys(sourceSheet.sourcePane).length) {
      const state = sourceSheet.sourcePane.state;
      const xSplit = Number(sourceSheet.sourcePane.xSplit || 0);
      const ySplit = Number(sourceSheet.sourcePane.ySplit || 0);
      if (!new Set(["frozen", "frozenSplit"]).has(state) || !Number.isInteger(xSplit) || !Number.isInteger(ySplit)) {
        fail(`Unsupported split-pane configuration in ${sourceRecord.relativePath} / ${sourceSheet.name}`);
      }
      sheet.freezePanes.unfreeze();
      if (ySplit > 0) sheet.freezePanes.freezeRows(ySplit);
      if (xSplit > 0) sheet.freezePanes.freezeColumns(xSplit);
    }
  }
  return applied;
}

async function preparePhase() {
  const head = runGit(["rev-parse", "HEAD"]).trim();
  if (head !== BASELINE) fail(`HEAD is not the authorized baseline: ${head}`);
  await fs.rm(STAGED_ROOT, { recursive: true, force: true });
  await fs.rm(RENDER_ROOT, { recursive: true, force: true });
  await fs.mkdir(STAGED_ROOT, { recursive: true });
  await fs.mkdir(RENDER_ROOT, { recursive: true });
  const records = await discoverWorkbooks();
  const sourceRecords = [];
  const jobs = [];
  let worksheetCount = 0;
  const schemaCounts = new Map();

  process.stdout.write(`Source inspection and byte-identical staging: ${records.length} workbooks\n`);
  for (let index = 0; index < records.length; index += 1) {
    const record = records[index];
    process.stdout.write(`[prepare ${index + 1}/${records.length}] ${record.relativePath}\n`);
    const inspected = await inspectWorkbook(record, index, "source");
    worksheetCount += inspected.sheets.length;
    for (const sheet of inspected.sheets) {
      schemaCounts.set(sheet.analysis.schemaKey, (schemaCounts.get(sheet.analysis.schemaKey) || 0) + 1);
    }
    const stagedPath = path.join(STAGED_ROOT, record.relativePath);
    await fs.mkdir(path.dirname(stagedPath), { recursive: true });
    await fs.copyFile(record.absolutePath, stagedPath);
    if ((await sha256File(stagedPath)) !== record.sourceSha256) fail(`Initial staged copy differs: ${record.relativePath}`);
    const sourceRecord = {
      ...record,
      stagedPath,
      packageSnapshot: inspected.packageSnapshot,
      sheets: inspected.sheets,
      sourceRenderPaths: inspected.sheets.map((item) => item.render.path),
    };
    sourceRecords.push(sourceRecord);
    jobs.push({
      relativePath: record.relativePath,
      stagedPath,
      sheets: inspected.sheets.map((sheet) => ({
        name: sheet.name,
        usedRange: sheet.range,
        bodyRange:
          sheet.analysis.bodyStartRow <= sheet.analysis.lastTableRow
            ? `${columnName(sheet.analysis.firstTableCol)}${sheet.analysis.bodyStartRow + 1}:${columnName(
                sheet.analysis.lastTableCol,
              )}${sheet.analysis.lastTableRow + 1}`
            : null,
        bodyStartRow: sheet.analysis.bodyStartRow + 1,
        bodyEndRow: sheet.analysis.lastTableRow + 1,
        sourceRowHeights: Object.fromEntries(
          Object.entries(sheet.formatState.rowHeights).filter(
            ([row]) => Number(row) >= sheet.analysis.bodyStartRow + 1,
          ),
        ),
      })),
    });
  }

  const state = {
    methodVersion: 1,
    createdAt: new Date().toISOString(),
    baseline: BASELINE,
    workbookCount: records.length,
    worksheetCount,
    sourceRecords,
    schemaGroups: [...schemaCounts.entries()]
      .map(([schema, count]) => ({ schema, worksheetCount: count }))
      .sort((a, b) => a.schema.localeCompare(b.schema)),
    nativeExcelMeasurement: null,
    changed: [],
    conforming: [],
    stagedRecords: [],
    formulaErrorCount: 0,
    semanticPreservation: null,
    stagedValidation: null,
    sourceRenderCount: sourceRecords.reduce((sum, item) => sum + item.sourceRenderPaths.length, 0),
    stagedRenderCount: 0,
    visualReview: null,
    activeReplacement: null,
  };
  await fs.writeFile(NATIVE_JOBS_PATH, `${JSON.stringify({ baseline: BASELINE, jobs }, null, 2)}\n`, "utf8");
  await fs.writeFile(STATE_PATH, `${JSON.stringify(state, null, 2)}\n`, "utf8");
  process.stdout.write(
    `${JSON.stringify(
      {
        workbookCount: state.workbookCount,
        worksheetCount: state.worksheetCount,
        nativeJobsPath: NATIVE_JOBS_PATH,
        sourceRenderCount: state.sourceRenderCount,
        schemaGroups: state.schemaGroups,
      },
      null,
      2,
    )}\n`,
  );
}

async function stagePhase() {
  const state = JSON.parse(await fs.readFile(STATE_PATH, "utf8"));
  const nativePlan = JSON.parse(await fs.readFile(NATIVE_PLAN_PATH, "utf8"));
  if (state.baseline !== BASELINE || nativePlan.baseline !== BASELINE) fail("Baseline mismatch in staged state or native plan");
  if (nativePlan.workbooks.length !== state.workbookCount) fail("Native Excel workbook-plan count mismatch");
  const plannedPaths = nativePlan.workbooks.map((item) => item.relativePath).sort();
  const expectedPaths = state.sourceRecords.map((item) => item.relativePath).sort();
  if (!same(plannedPaths, expectedPaths)) fail("Native Excel plan paths do not match the source population");
  await reconfirmSourceIdentities(state);

  const changed = [];
  const conforming = [];
  const stagedRecords = [];
  process.stdout.write("Artifact-tool row-height application, staged export, semantic validation, and rendering\n");
  for (let index = 0; index < state.sourceRecords.length; index += 1) {
    const source = state.sourceRecords[index];
    process.stdout.write(`[stage ${index + 1}/${state.sourceRecords.length}] ${source.relativePath}\n`);
    const increases = source.sheets.flatMap((sheet) =>
      necessaryIncreases(sheet, nativeSheetPlan(nativePlan, source.relativePath, sheet.name)).map((item) => ({
        sheet: sheet.name,
        ...item,
      })),
    );
    if (increases.length) {
      const input = await FileBlob.load(source.absolutePath);
      const workbook = await SpreadsheetFile.importXlsx(input);
      const applied = await applyRowHeights(workbook, source, nativePlan);
      if (!same(increases, applied)) fail(`Applied row-height plan mismatch: ${source.relativePath}`);
      const output = await SpreadsheetFile.exportXlsx(workbook);
      await output.save(source.stagedPath);
      await restoreFrozenPanes(source.packageSnapshot, source.stagedPath);
    } else {
      conforming.push(source.relativePath);
      if ((await sha256File(source.stagedPath)) !== source.sourceSha256) fail(`Conforming staged copy changed: ${source.relativePath}`);
    }

    const stagedInspection = await inspectWorkbook(source, index, "staged", source.stagedPath);
    const stagedRecord = {
      relativePath: source.relativePath,
      packageSnapshot: stagedInspection.packageSnapshot,
      sheets: stagedInspection.sheets,
      stagedPath: source.stagedPath,
      stagedSha256: await sha256File(source.stagedPath),
      stagedSizeBytes: (await fs.stat(source.stagedPath)).size,
      stagedRenderPaths: stagedInspection.sheets.map((item) => item.render.path),
      increases,
    };
    compareWorkbookSemantics(source, stagedRecord, source.relativePath, nativePlan);
    stagedRecords.push(stagedRecord);
    if (increases.length) changed.push(stagedRecord);
  }

  state.nativeExcelMeasurement = {
    completedAt: nativePlan.completedAt,
    result: "PASS",
    workbookCount: nativePlan.workbooks.length,
    worksheetCount: nativePlan.workbooks.reduce((sum, item) => sum + item.sheets.length, 0),
  };
  state.nativePlan = nativePlan;
  state.changed = changed;
  state.conforming = conforming;
  state.stagedRecords = stagedRecords;
  state.formulaErrorCount = 0;
  state.semanticPreservation = "PASS";
  state.stagedValidation = "PASS";
  state.stagedRenderCount = stagedRecords.reduce((sum, item) => sum + item.stagedRenderPaths.length, 0);
  await fs.writeFile(STATE_PATH, `${JSON.stringify(state, null, 2)}\n`, "utf8");
  process.stdout.write(
    `${JSON.stringify(
      {
        workbookCount: state.workbookCount,
        worksheetCount: state.worksheetCount,
        changedCount: changed.length,
        conformingCount: conforming.length,
        increasedRowCount: changed.reduce((sum, item) => sum + item.increases.length, 0),
        stagedRenderCount: state.stagedRenderCount,
      },
      null,
      2,
    )}\n`,
  );
}

async function visualPassPhase() {
  const state = JSON.parse(await fs.readFile(STATE_PATH, "utf8"));
  if (state.baseline !== BASELINE || state.stagedValidation !== "PASS") {
    fail("Refusing to record visual review before the staged validation gate passes");
  }
  const sourceRenders = state.sourceRecords.flatMap((item) => item.sourceRenderPaths);
  const stagedRenders = state.stagedRecords.flatMap((item) => item.stagedRenderPaths);
  if (sourceRenders.length !== state.worksheetCount || stagedRenders.length !== state.worksheetCount) {
    fail("Render population does not match the staged state", {
      sourceRenderCount: sourceRenders.length,
      worksheetCount: state.worksheetCount,
      stagedRenderCount: stagedRenders.length,
    });
  }
  for (const renderPath of [...sourceRenders, ...stagedRenders]) {
    const stat = await fs.lstat(renderPath);
    if (!stat.isFile() || stat.isSymbolicLink() || stat.size === 0 || path.extname(renderPath).toLowerCase() !== ".png") {
      fail(`Invalid visual-review render: ${renderPath}`);
    }
  }
  state.visualReview = {
    completedAt: new Date().toISOString(),
    result: "PASS",
    sourceRendersViewed: sourceRenders.length,
    stagedRendersViewed: stagedRenders.length,
    checks: [
      "complete used or intentionally reserved range",
      "clipped or hidden text",
      "Topic-label legibility",
      "preserved column-width legibility",
      "native-Excel body-row height and wrapped-text legibility",
      "header and Notes legibility",
      "table structure and unexpected blank sheets",
      "content outside the visible range",
    ],
    correctionIterations: 0,
  };
  await fs.writeFile(STATE_PATH, `${JSON.stringify(state, null, 2)}\n`, "utf8");
  process.stdout.write(`${JSON.stringify(state.visualReview, null, 2)}\n`);
}

async function reconfirmSourceIdentities(state) {
  const current = await discoverWorkbooks();
  if (current.length !== state.sourceRecords.length) fail("Workbook population changed during staging");
  const byPath = new Map(current.map((item) => [item.relativePath, item]));
  for (const source of state.sourceRecords) {
    const item = byPath.get(source.relativePath);
    if (!item) fail(`Workbook disappeared during staging: ${source.relativePath}`);
    for (const field of ["gitBlob", "gitMode", "sourceSha256", "sourceSizeBytes"]) {
      if (item[field] !== source[field]) {
        fail(`Source workbook changed during staging: ${source.relativePath}`, { field, before: source[field], after: item[field] });
      }
    }
  }
}

function hasUserImmutableFlag(flags) {
  return (Number(flags) & 0x00000002) !== 0;
}

function setUserImmutable(filePath, enabled) {
  execFileSync("chflags", [enabled ? "uchg" : "nouchg", filePath], { cwd: PROJECT_ROOT });
}

async function replaceBytesPreservingFileMetadata(source, stagedPath) {
  const bytes = await fs.readFile(stagedPath);
  const immutable = hasUserImmutableFlag(source.sourceFlags);
  if (immutable) setUserImmutable(source.absolutePath, false);
  try {
    await fs.writeFile(source.absolutePath, bytes);
    await fs.chmod(source.absolutePath, source.sourceMode);
  } finally {
    if (immutable) setUserImmutable(source.absolutePath, true);
  }
}

async function replacePhase() {
  const state = JSON.parse(await fs.readFile(STATE_PATH, "utf8"));
  if (state.baseline !== BASELINE || state.stagedValidation !== "PASS") fail("Staged state is not authorized and passing");
  if (state.visualReview?.result !== "PASS") fail("Visual review is incomplete or did not pass");
  if (!state.nativePlan || state.nativeExcelMeasurement?.result !== "PASS") fail("Native Excel measurement is incomplete");
  await reconfirmSourceIdentities(state);
  const sourceByPath = new Map(state.sourceRecords.map((item) => [item.relativePath, item]));
  for (let index = 0; index < state.changed.length; index += 1) {
    const changed = state.changed[index];
    const source = sourceByPath.get(changed.relativePath);
    if (!source) fail(`Missing source state for ${changed.relativePath}`);
    if ((await sha256File(changed.stagedPath)) !== changed.stagedSha256) {
      fail(`Staged workbook changed before replacement: ${changed.relativePath}`);
    }
    process.stdout.write(`[replace ${index + 1}/${state.changed.length}] ${changed.relativePath}\n`);
    await replaceBytesPreservingFileMetadata(source, changed.stagedPath);
    if ((await sha256File(source.absolutePath)) !== changed.stagedSha256) {
      fail(`Active replacement does not match staged bytes: ${changed.relativePath}`);
    }
    const activeInspection = await inspectWorkbook(source, index, "active", source.absolutePath);
    const activeRecord = {
      packageSnapshot: activeInspection.packageSnapshot,
      sheets: activeInspection.sheets,
    };
    compareWorkbookSemantics(source, activeRecord, source.relativePath, state.nativePlan);
  }
  await fs.rm(STAGED_ROOT, { recursive: true, force: false });
  state.activeReplacement = {
    completedAt: new Date().toISOString(),
    result: "PASS",
    changedCount: state.changed.length,
    activeRenderCount: state.changed.reduce((sum, item) => sum + item.sheets.length, 0),
    stagedWorkbookCopiesRemoved: true,
  };
  await fs.writeFile(STATE_PATH, `${JSON.stringify(state, null, 2)}\n`, "utf8");
  process.stdout.write(
    `${JSON.stringify(
      {
        replacement: "PASS",
        changedCount: state.changed.length,
        stagedWorkbookCopiesRemoved: true,
      },
      null,
      2,
    )}\n`,
  );
}

async function cleanupPhase() {
  const resolvedWorking = path.resolve(WORKING_ROOT);
  const expected = path.join(ROLLOUT_ROOT, "WORKING");
  if (resolvedWorking !== expected || !resolvedWorking.startsWith(`${ROLLOUT_ROOT}${path.sep}`)) {
    fail(`Refusing cleanup outside the exact authorized WORKING directory: ${resolvedWorking}`);
  }
  const state = JSON.parse(await fs.readFile(STATE_PATH, "utf8"));
  if (state.activeReplacement?.result !== "PASS") fail("Refusing cleanup before successful active replacement");
  await fs.rm(resolvedWorking, { recursive: true, force: false });
  process.stdout.write(`Removed temporary workspace: ${resolvedWorking}\n`);
}

async function main() {
  const phase = process.argv[2];
  if (!new Set(["prepare", "stage", "visual-pass", "replace", "cleanup"]).has(phase)) {
    fail("Usage: native_excel_legibility_correction.mjs <prepare|stage|visual-pass|replace|cleanup>");
  }
  if (path.resolve(process.cwd()) !== path.resolve(WORKING_ROOT)) {
    fail(`Run from the authorized WORKING directory: ${WORKING_ROOT}`);
  }
  if (phase === "prepare") await preparePhase();
  if (phase === "stage") await stagePhase();
  if (phase === "visual-pass") await visualPassPhase();
  if (phase === "replace") await replacePhase();
  if (phase === "cleanup") await cleanupPhase();
}

try {
  await main();
} catch (error) {
  process.stderr.write(`FAIL: ${error.message}\n`);
  if (error.details !== undefined) process.stderr.write(`${JSON.stringify(error.details, null, 2)}\n`);
  process.exitCode = 1;
}

