#!/usr/bin/env node

import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

function columnName(index) {
  let value = index + 1;
  let result = "";
  while (value > 0) {
    const remainder = (value - 1) % 26;
    result = String.fromCharCode(65 + remainder) + result;
    value = Math.floor((value - 1) / 26);
  }
  return result;
}

let inputText = "";
for await (const chunk of process.stdin) {
  inputText += chunk.toString("utf8");
}
const request = JSON.parse(inputText);
if (!Array.isArray(request)) {
  throw new Error("Workbook request must be a JSON array.");
}

const results = [];
for (const item of request) {
  const input = await FileBlob.load(item.path);
  const workbook = await SpreadsheetFile.importXlsx(input);
  const cells = [];
  const sheets = workbook.worksheets.items;
  for (const sheet of sheets) {
    const used = sheet.getUsedRange(true);
    if (!used) continue;
    const values = used.values;
    for (let row = 0; row < values.length; row += 1) {
      const rowValues = values[row] || [];
      for (let column = 0; column < rowValues.length; column += 1) {
        const raw = rowValues[column];
        if (typeof raw !== "string") continue;
        const value = raw.trim();
        const isFilename = /\.(?:md|txt)$/i.test(value);
        const isIso = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$/.test(value);
        if (!isFilename && !isIso) continue;
        cells.push({
          sheet: sheet.name,
          cell: `${columnName(column)}${row + 1}`,
          row: row + 1,
          column: column + 1,
          kind: isFilename ? "filename" : "iso8601",
          value,
        });
      }
    }
  }
  results.push({ path: item.path, cells });
}

process.stdout.write(`${JSON.stringify(results)}\n`);
