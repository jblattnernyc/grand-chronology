# Export-Based Alternative Comparison Trial

Date: October 28, 2026

Status: Technically prepared and validated at source-text level; pending owner review. Not a completed companion record or adoption of a general export-retrieval procedure.

## Retrieval and preservation

Retrieved only the identified alternative response from the owner-specified official OpenAI ZIP, member conversations-019.json. Conversation UUID: 6ad6e886-e5e4-83ea-90c2-61b7b101350a. Response message ID: 1b6374f7-7cd7-490c-b666-d6390cbe1e47. The parent is a reasoning recap; traversal to the nearest user ancestor verified the exact question: What was the duration of proto-music? No research or audit script was executed.

01 EXPORTED RESPONSE UNCHANGED.txt preserves the exact decoded content.parts[0] response string in UTF-8, without an added newline. JSON escape serialization is not retained in this text artifact; the original ZIP remains the original serialized source. VALIDATION.json records the member hash, response identity, output hashes, and scoped preservation checks.

## Explicit Markdown conversions

02 MARKDOWN COMPARISON.md makes exactly two reversible substitutions:

1. Convert the final Link element to a conventional Markdown link, retaining the exported title and exact DOI destination. No tracking query was added.
2. Surround the unresolved Cite element with inline-code backticks so it remains visible instead of being treated as an unknown HTML element by a renderer. Its identifier remains unchanged; no author label or destination was inferred or supplied.

The visible internal citation token makes this a comparison artifact, not a polished routine companion. All other response text, emphasis, headings, table content, and mathematical notation remain unchanged. The conversion diff records both substitutions.

## Comparison with the restoration trial

The export already contains the headings, bold and italic spans, four-row Markdown table, equation, and final link data. The existing restoration and the export-derived Markdown agree after explicitly excluding the different inline citation representation, final-link tracking query, table-separator spacing, and whitespace. This is a narrowly defined comparison, not a claim of raw equality.

Differences:

- The restored paste has the visible label Anton Killin, 2018 on a separate line; the export has an unresolved internal Cite reference in the paragraph.
- The restored paste retains the live final URL's ?utm_source=chatgpt.com query; the export uses the DOI without that query.
- The export includes a blank line before the mathematical display block and uses compact table separators. These differences were not normalized in either saved artifact.

No substantive prose discrepancy was found by the stated comparison. The inline citation destination remains unresolved. No additional search for a citation mapping was performed in this trial; the response metadata contains a hidden content_references entry. No claim is made that the destination is absent from every component of the ZIP.

## Validation and boundaries

Confirmed exact source-string preservation, reversibility of both conversions, and the stated normalized comparison. Original pasted sample, restoration trial, and companion draft remained byte-identical under before-and-after SHA-256 checks. The ZIP was read-only; its size and modification timestamp remained unchanged. The relevant ZIP member was read through zipfile, which checks its CRC, and hashed. No archive-wide preservation check or rendered-preview validation was performed.

No companion population, source-conversation operation, regeneration, branching, exporter operation, Git command, workbook work, SQLite work, or archival accession occurred. No templates or canonical guidance changed.

## Review decision

The export is the more complete stored-text source for this particular alternative and avoids most manual formatting restoration. It does not resolve the inline citation destination. Owner review is still required before choosing a preparation source, approving treatment of the unresolved citation, or authorizing use in the companion draft. The original samples and prior trial remain available unchanged for comparison.
