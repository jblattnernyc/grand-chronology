# Spreadsheet metadata and TSV preparation

Use this reference only for spreadsheet metadata, workbook, or TSV tasks. Apply the current task authorization; preparation of text does not authorize workbook operation.

### Work on topic spreadsheets

- Treat `.xlsx` files as active human-facing indexes and legacy spreadsheet formats as preservation sources.
- Determine the current default ChatGPT model generation from the current model-generation tree identified in the root `AGENTS.md`.
- Retain topic-only placeholder rows only in spreadsheet indexes for the current default ChatGPT model generation, and require every placeholder row to contain a nonempty Topic field.
- Require spreadsheet indexes for previous ChatGPT model generations to contain only completed session records; do not retain rows without a Topic field as placeholders in any model generation.
- Reconcile topic, Date in `YYYY-MM-DD` format, ISO timestamp, generated title, applicable conversation ID and exact filename against the transcript. Preserve applicable Notes. Compare with the SQLite catalog only under separate index authority.
- Preserve existing workbook style and schema unless the user requests a redesign.
- Recognize documented legacy schemas that predate the filename column; report them as historical limitations rather than inventing values.
- Do not edit a workbook when the user requested only analysis.

#### Validate authorized workbook edits

Follow the [canonical formatting standard](../../../GC_GUIDELINES.md#microsoft-excel-workbook-formatting-standard) and “Maintaining Excel index rows” in `USER_GUIDE.md`. Identify the sheet, headers, affected rows and existing styles before editing. Preserve a comparison baseline that includes any uncommitted local changes.

Verify the effective font and fill colors of affected cells. Resolve indexed colors against the workbook’s own palette. Check for black text on yellow in topic cells and black text on white in other body cells. If a populated cell appears empty, compare the formula bar with the worksheet before considering any data change.

Use native Microsoft Excel AutoFit Row Height on the affected body rows only. Inspect every affected row in Excel at normal zoom, including the last line of each wrapped note. Verify the saved workbook read-only against the baseline and approved changes, including values, formulas, formats, widths and sheet structure. For any formatting-only edit, verify that every value and formula is unchanged. For a height-only edit, preserve all cell contents and styles. Distinguish saved dimensions from observed legibility and report any unverified check.

#### Prepare tab-separated metadata on request

Respond to ordinary requests such as "Please provide the tab-separated line for this session" without requiring a special invocation phrase. Do not generate entries automatically after sessions. Notes remain separate, case-by-case tasks.

- Use the confirmed target workbook, worksheet, column order, and intended paste range. Reuse established, verified task context; use permitted read-only inspection or ask a focused question only when essential information is missing. Do not impose a universal schema, add columns, or assume a destination row.
- Include only requested metadata fields supported by the workbook and source record, such as Topic or Conversation Title, Date, ISO 8601 Timestamp, AI-Generated Title, Conversation ID, and Filename. Preserve distinctions between title fields.
- Preserve exact source-backed identifiers, titles, and filenames. Never reconstruct, normalize, rename, or retimestamp filenames. Use the recorded session timestamp and applicable workbook date convention, not the current time or an assumed timestamp derived from the export filename.
- Distinguish legitimate historical absence from missing or unverified required information. Do not invent values or conceal discrepancies with placeholders. Resolve essential uncertainty before describing an entry as ready to paste.
- Return a plain-text code block using actual tab characters between fields and one physical line per ordinary row. Omit headers unless requested. Keep destination instructions, explanations, and warnings outside the block; include no numbering, Markdown table separators, or unverified placeholders in the data.
- Protect every cell outside the requested paste range. An empty TSV field does not mean "leave the existing cell unchanged." End each row at its last intended field. If an excluded column separates requested fields, provide separate, clearly identified contiguous paste blocks or clarify the destination. Include intentional blanks only when their meaning and exact target are established.
- Respect existing workbook schemas and data conventions. TSV carries no workbook styling and does not guarantee Excel's interpretation of values. Flag embedded tabs, line breaks, or formula-like text that would make a simple paste unsafe; resolve the issue before offering a ready-to-paste block rather than silently changing the metadata.
- Preparing TSV is separate from pasting, saving, or verifying it. A TSV request does not authorize workbook edits, Excel operation, or clipboard manipulation; those actions require applicable task authorization, whether performed by John Blattner or Codex. Producing TSV does not establish that a workbook was updated, a session is official, or an archival workflow is complete.

