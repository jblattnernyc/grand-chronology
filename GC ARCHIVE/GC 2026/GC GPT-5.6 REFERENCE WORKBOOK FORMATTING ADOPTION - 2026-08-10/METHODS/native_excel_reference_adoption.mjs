#!/usr/bin/env node
/**
 * Grand Chronology GPT-5.6 reference-workbook formatting adoption.
 *
 * Native Microsoft Excel is the measurement and rendering authority. The two
 * temporary NATIVE workbooks are produced by setting TOPIC to 180 points and
 * applying native AutoFit to the body rows. This method then transplants only
 * the resulting column-width and body-row-height attributes into the exact
 * baseline OOXML packages. This removes unrelated save-time task-pane and
 * metadata changes while preserving every other package part byte-for-byte.
 *
 * Commands:
 *   node --preserve-symlinks-main native_excel_reference_adoption.mjs repair
 *   node --preserve-symlinks-main native_excel_reference_adoption.mjs validate
 *   node --preserve-symlinks-main native_excel_reference_adoption.mjs replace
 *   node --preserve-symlinks-main native_excel_reference_adoption.mjs post-verify
 *   node --preserve-symlinks-main native_excel_reference_adoption.mjs cleanup
 */

import crypto from "node:crypto";
import fs from "node:fs/promises";
import path from "node:path";
import process from "node:process";
import { execFileSync } from "node:child_process";
import JSZip from "jszip";

const PROJECT_ROOT = "/Users/john-blattner/Documents/GRAND CHRONOLOGY";
const BASELINE = "59193a45e74c6f62be58e79ccd8f7163c6f5381a";
const ARCHIVE_ROOT = path.join(
  PROJECT_ROOT,
  "GC ARCHIVE/GC 2026/GC GPT-5.6 REFERENCE WORKBOOK FORMATTING ADOPTION - 2026-08-10",
);
const WORKING_ROOT = path.join(ARCHIVE_ROOT, "WORKING");
const NATIVE_ROOT = path.join(WORKING_ROOT, "NATIVE");
const STAGED_ROOT = path.join(WORKING_ROOT, "STAGED");
const SHEET_PART = "xl/worksheets/sheet1.xml";
const FORMULA_ERROR = /#(?:NULL!|DIV\/0!|VALUE!|REF!|NAME\?|NUM!|N\/A|SPILL!|CALC!|FIELD!|BLOCKED!|UNKNOWN!|CONNECT!|BUSY!)/i;

const WORKBOOKS = [
  {
    label: "GC COSMOLOGY",
    relativePath: "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx",
    sourceSha256: "836974873b9c908e1311082c731cde1fb7beacae97093dd9956876393775f6d9",
    nativePath: path.join(NATIVE_ROOT, "GC COSMOLOGY.xlsx"),
    stagedPath: path.join(STAGED_ROOT, "GC COSMOLOGY.xlsx"),
    bodyStartRow: 3,
    bodyEndRow: 31,
  },
  {
    label: "GC MUSIC",
    relativePath: "GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx",
    sourceSha256: "7dc7eb1d3cb95c39c21e05896f50e6c0fa30ed3e64a0c8b11897096e7d4a9121",
    nativePath: path.join(NATIVE_ROOT, "GC MUSIC.xlsx"),
    stagedPath: path.join(STAGED_ROOT, "GC MUSIC.xlsx"),
    bodyStartRow: 3,
    bodyEndRow: 19,
  },
];

function fail(message, details) {
  const error = new Error(message);
  if (details !== undefined) error.details = details;
  throw error;
}

function sha256(bytes) {
  return crypto.createHash("sha256").update(bytes).digest("hex");
}

async function sha256File(filePath) {
  return sha256(await fs.readFile(filePath));
}

function git(args, encoding = "utf8") {
  return execFileSync("git", args, {
    cwd: PROJECT_ROOT,
    encoding,
    maxBuffer: 64 * 1024 * 1024,
  });
}

function baselineBytes(relativePath) {
  return git(["show", `${BASELINE}:${relativePath}`], null);
}

function getAttribute(tag, name) {
  const match = new RegExp(`\\s${name}=(?:"([^"]*)"|'([^']*)')`).exec(tag);
  return match ? (match[1] ?? match[2]) : null;
}

function setAttribute(tag, name, value) {
  const regex = new RegExp(`(\\s${name}=)(?:"[^"]*"|'[^']*')`);
  if (regex.test(tag)) return tag.replace(regex, `$1"${value}"`);
  return tag.replace(/\s*\/?\>$/, (ending) => ` ${name}="${value}"${ending}`);
}

function removeAttribute(tag, name) {
  return tag.replace(new RegExp(`\\s${name}=(?:"[^"]*"|'[^']*')`, "g"), "");
}

function openingTags(xml, localName) {
  const regex = new RegExp(`<(?:(?:[A-Za-z_][\\w.-]*):)?${localName}\\b[^>]*>`, "g");
  return [...xml.matchAll(regex)].map((match) => match[0]);
}

function rowTagMap(xml) {
  const result = new Map();
  for (const tag of openingTags(xml, "row")) {
    const row = Number(getAttribute(tag, "r"));
    if (!Number.isInteger(row) || result.has(row)) fail("Invalid or duplicate row tag", tag);
    result.set(row, tag);
  }
  return result;
}

function topicColumnTag(xml) {
  const matches = openingTags(xml, "col").filter(
    (tag) => getAttribute(tag, "min") === "1" && getAttribute(tag, "max") === "1",
  );
  if (matches.length !== 1) fail("Expected exactly one TOPIC column definition", matches);
  return matches[0];
}

function transplantAuthorizedLayout(sourceXml, nativeXml, workbook) {
  const nativeTopic = topicColumnTag(nativeXml);
  const nativeWidth = getAttribute(nativeTopic, "width");
  if (nativeWidth !== "30") {
    fail(`${workbook.label}: native Excel did not serialize the 180-point width as expected`, {
      nativeWidth,
    });
  }

  const sourceTopic = topicColumnTag(sourceXml);
  let output = sourceXml.replace(sourceTopic, setAttribute(sourceTopic, "width", nativeWidth));
  const nativeRows = rowTagMap(nativeXml);
  const rowRegex = /<(?:(?:[A-Za-z_][\w.-]*):)?row\b[^>]*>/g;

  output = output.replace(rowRegex, (sourceRowTag) => {
    const row = Number(getAttribute(sourceRowTag, "r"));
    if (row < workbook.bodyStartRow || row > workbook.bodyEndRow) return sourceRowTag;
    const nativeRowTag = nativeRows.get(row);
    if (!nativeRowTag) fail(`${workbook.label}: native row ${row} is missing`);
    const nativeHeight = getAttribute(nativeRowTag, "ht");
    if (nativeHeight !== "14") {
      fail(`${workbook.label}: unexpected native AutoFit height for body row ${row}`, {
        nativeHeight,
      });
    }
    let patched = setAttribute(sourceRowTag, "ht", nativeHeight);
    const nativeCustomHeight = getAttribute(nativeRowTag, "customHeight");
    patched = nativeCustomHeight === null
      ? removeAttribute(patched, "customHeight")
      : setAttribute(patched, "customHeight", nativeCustomHeight);
    return patched;
  });

  const finalRows = rowTagMap(output);
  if (getAttribute(finalRows.get(1), "ht") !== "24") fail(`${workbook.label}: title row changed`);
  if (getAttribute(finalRows.get(2), "ht") !== "30") fail(`${workbook.label}: header row changed`);
  for (let row = workbook.bodyStartRow; row <= workbook.bodyEndRow; row += 1) {
    if (getAttribute(finalRows.get(row), "ht") !== "14") {
      fail(`${workbook.label}: final body row ${row} is not 14 points`);
    }
  }
  return output;
}

async function loadZip(bytes, label) {
  try {
    return await JSZip.loadAsync(bytes);
  } catch (error) {
    fail(`Unreadable OOXML package: ${label}`, String(error));
  }
}

async function zipPartBytes(zip, partName) {
  const part = zip.file(partName);
  if (!part) fail(`Missing OOXML part: ${partName}`);
  return part.async("nodebuffer");
}

function zipPartNames(zip) {
  return Object.keys(zip.files).filter((name) => !zip.files[name].dir).sort();
}

async function repairWorkbook(workbook) {
  const source = baselineBytes(workbook.relativePath);
  if (sha256(source) !== workbook.sourceSha256) fail(`${workbook.label}: baseline SHA-256 mismatch`);
  const native = await fs.readFile(workbook.nativePath);
  const sourceZip = await loadZip(source, `${workbook.label} baseline`);
  const nativeZip = await loadZip(native, `${workbook.label} native stage`);
  const sourceSheet = (await zipPartBytes(sourceZip, SHEET_PART)).toString("utf8");
  const nativeSheet = (await zipPartBytes(nativeZip, SHEET_PART)).toString("utf8");
  const finalSheet = transplantAuthorizedLayout(sourceSheet, nativeSheet, workbook);
  sourceZip.file(SHEET_PART, finalSheet);
  const output = await sourceZip.generateAsync({
    type: "nodebuffer",
    compression: "DEFLATE",
    compressionOptions: { level: 9 },
  });
  await fs.writeFile(workbook.stagedPath, output);
  return {
    label: workbook.label,
    nativeSha256: sha256(native),
    stagedSha256: sha256(output),
  };
}

async function validateWorkbook(workbook, targetPath) {
  const source = baselineBytes(workbook.relativePath);
  const target = await fs.readFile(targetPath);
  const sourceZip = await loadZip(source, `${workbook.label} baseline`);
  const targetZip = await loadZip(target, `${workbook.label} target`);
  const sourceParts = zipPartNames(sourceZip);
  const targetParts = zipPartNames(targetZip);
  if (JSON.stringify(sourceParts) !== JSON.stringify(targetParts)) {
    fail(`${workbook.label}: OOXML part inventory changed`, { sourceParts, targetParts });
  }

  for (const partName of sourceParts) {
    if (partName === SHEET_PART) continue;
    const sourcePart = await zipPartBytes(sourceZip, partName);
    const targetPart = await zipPartBytes(targetZip, partName);
    if (sha256(sourcePart) !== sha256(targetPart)) {
      fail(`${workbook.label}: unauthorized package-part change`, partName);
    }
  }

  const sourceSheet = (await zipPartBytes(sourceZip, SHEET_PART)).toString("utf8");
  const targetSheet = (await zipPartBytes(targetZip, SHEET_PART)).toString("utf8");
  const expected = transplantAuthorizedLayout(sourceSheet, targetSheet, workbook);
  if (targetSheet !== expected) fail(`${workbook.label}: worksheet differs outside authorized layout`);
  const searchable = `${targetSheet}\n${(await zipPartBytes(targetZip, "xl/sharedStrings.xml")).toString("utf8")}`;
  if (FORMULA_ERROR.test(searchable)) fail(`${workbook.label}: visible formula error detected`);

  return {
    label: workbook.label,
    targetPath,
    sourceSha256: sha256(source),
    targetSha256: sha256(target),
    packageParts: targetParts.length,
    topicWidthOoxml: getAttribute(topicColumnTag(targetSheet), "width"),
    bodyRows: workbook.bodyEndRow - workbook.bodyStartRow + 1,
    bodyHeightPoints: 14,
  };
}

async function assertReplacementGate() {
  if (git(["rev-parse", "HEAD"]).trim() !== BASELINE) fail("HEAD changed from the authorized baseline");
  if (git(["symbolic-ref", "--short", "HEAD"]).trim() !== "main") fail("Branch is not main");
  const trackedChanges = git(["status", "--porcelain", "--untracked-files=no"]).trim();
  if (trackedChanges) fail("Tracked worktree changed before replacement", trackedChanges);
  for (const workbook of WORKBOOKS) {
    const activePath = path.join(PROJECT_ROOT, workbook.relativePath);
    if ((await sha256File(activePath)) !== workbook.sourceSha256) {
      fail(`${workbook.label}: active source changed during staging`);
    }
    await validateWorkbook(workbook, workbook.stagedPath);
  }
}

async function replaceActiveWorkbooks() {
  await assertReplacementGate();
  for (const workbook of WORKBOOKS) {
    await fs.copyFile(workbook.stagedPath, path.join(PROJECT_ROOT, workbook.relativePath));
  }
  return Promise.all(
    WORKBOOKS.map(async (workbook) => ({
      label: workbook.label,
      activeSha256: await sha256File(path.join(PROJECT_ROOT, workbook.relativePath)),
      stagedSha256: await sha256File(workbook.stagedPath),
    })),
  );
}

async function postVerify() {
  const results = [];
  for (const workbook of WORKBOOKS) {
    const activePath = path.join(PROJECT_ROOT, workbook.relativePath);
    const activeSha = await sha256File(activePath);
    const stagedSha = await sha256File(workbook.stagedPath);
    if (activeSha !== stagedSha) fail(`${workbook.label}: active file does not match staged output`);
    results.push(await validateWorkbook(workbook, activePath));
  }
  return results;
}

async function cleanup() {
  await postVerify();
  const resolved = await fs.realpath(WORKING_ROOT);
  if (resolved !== WORKING_ROOT || !resolved.startsWith(`${ARCHIVE_ROOT}${path.sep}`)) {
    fail("Refusing unsafe WORKING cleanup", resolved);
  }
  await fs.rm(WORKING_ROOT, { recursive: true, force: false });
  return { removed: WORKING_ROOT };
}

async function main() {
  const command = process.argv[2];
  let result;
  if (command === "repair") {
    result = [];
    for (const workbook of WORKBOOKS) result.push(await repairWorkbook(workbook));
  } else if (command === "validate") {
    result = [];
    for (const workbook of WORKBOOKS) result.push(await validateWorkbook(workbook, workbook.stagedPath));
  } else if (command === "replace") {
    result = await replaceActiveWorkbooks();
  } else if (command === "post-verify") {
    result = await postVerify();
  } else if (command === "cleanup") {
    result = await cleanup();
  } else {
    fail("Usage: native_excel_reference_adoption.mjs <repair|validate|replace|post-verify|cleanup>");
  }
  process.stdout.write(`${JSON.stringify({ command, result }, null, 2)}\n`);
}

main().catch((error) => {
  process.stderr.write(`${error.stack || error.message}\n`);
  if (error.details !== undefined) process.stderr.write(`${JSON.stringify(error.details, null, 2)}\n`);
  process.exitCode = 1;
});
