# Selection-copy comparison — October 26, 2026

Status: completed; no tested route qualifies as a faithful finished companion record.

The owner reported copying the same response by selecting its displayed text. In VS Code, ordinary Command-V was used in the new empty source file 03 SELECTION ORDINARY PASTE.md. The same clipboard was then pasted into 04 SELECTION PASTE AS TEXT.md using the named Paste as Text command in the command palette. No intervening copy operation or clipboard reconstruction was performed by Codex. The owner’s source selection itself was not observed. Both results were saved without correction.

Both selection-copy files are byte-identical: 2,072 bytes each, SHA-256 `45c55a5a6ae0a98e5ad31971015b2dfb25bdf38bd087f21ea89d8d2f5b68a983`.

| Feature | Copy-button pair | Selection-copy pair |
|---|---|---|
| Markdown headings | Present | Heading text present without heading markers |
| Table | Two-column Markdown table | Labels and cells separated into paragraphs; no Markdown table |
| List | Numbered items | Item text without numbering |
| Final study link | DOI URL preserved | Label only; URL absent |
| Inline citation | Favicon URL and author label; article URL absent | Author label only; URL absent |
| Emphasis | Markdown emphasis absent | Markdown emphasis absent |
| Mathematics | Escaped delimiters, literal expression | Fragmented expression across lines followed by a second linear representation |
| Paste-command comparison | Byte-identical within pair | Byte-identical within pair |

The saved selection output contains no HTTP/HTTPS URLs. The formula appears as individual components on successive lines and again as `400,000−40,000=360,000 years`. These observations come from complete inspection of the saved source files. No new rendered-preview or live source-conversation comparison was performed for the selection pair.

The copying method changes the resulting text substantially in this sample; changing from ordinary Paste to Paste as Text does not. The Copy button preserves more usable Markdown structure and the final study URL, but its unresolved deficiencies remain. Selection-copy is not an improvement for this response. Neither test establishes the internal cause or a universally reliable rule.

Recommendation: retain ordinary Paste as a convenient draft operation only; do not finalize a companion or claim faithful preservation from either tested copying method. Keep the four outputs unchanged as evidence. Any next test should explicitly investigate a different clipboard representation or conversion method rather than repeat these identical plain-text results. No extensions were installed, settings changed, or preserved transcripts altered. The accepted blank templates were not changed. Prior reports remain unchanged historical evidence; this report adds the selection-copy outcome.

## File verification

- `01 ORDINARY PASTE.md`: 2510 bytes; SHA-256 `49ac5fc3a3204f4a4f9178082d2089c871852b7cf900fbd0e7fd43f2a25c2081`.
- `02 ALTERNATIVE PASTE.md`: 2510 bytes; SHA-256 `49ac5fc3a3204f4a4f9178082d2089c871852b7cf900fbd0e7fd43f2a25c2081`.
- `03 SELECTION ORDINARY PASTE.md`: 2072 bytes; SHA-256 `45c55a5a6ae0a98e5ad31971015b2dfb25bdf38bd087f21ea89d8d2f5b68a983`.
- `04 SELECTION PASTE AS TEXT.md`: 2072 bytes; SHA-256 `45c55a5a6ae0a98e5ad31971015b2dfb25bdf38bd087f21ea89d8d2f5b68a983`.
