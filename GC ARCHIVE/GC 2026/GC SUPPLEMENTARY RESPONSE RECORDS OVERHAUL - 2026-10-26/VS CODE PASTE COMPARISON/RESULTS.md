# VS Code paste comparison results

October 26, 2026. Status: comparison completed with limitations; no preservation method qualified for this response.

## Procedure and command identity

John Blattner reported using the response Copy button in ChatGPT to copy the earlier proto-music Prompt #13 answer. Ordinary Paste (Command-V) was inserted into the empty Markdown source file 01 ORDINARY PASTE.md and saved before a usage-limit interruption. After resumption, Paste as Text initially reported “No paste edits for 'text' found”; no successful result was inferred from that attempt. John then copied the same response again with the Copy button and confirmed readiness.

In the source editor, Shift-Command-V opened Markdown Preview despite the command palette displaying that shortcut beside Paste as Text. The second test therefore invoked **Paste as Text by name through the command palette**, then saved 02 ALTERNATIVE PASTE.md. Incidental navigation keystrokes inserted the word “paste” into the empty test buffer; it was removed before the successful paste. Neither saved response output was corrected or reformatted.

Paste and Match Style was not listed in the inspected Edit menu. This comparison tests ordinary Paste against VS Code's available Paste as Text command; it does not claim to have executed macOS Paste and Match Style or establish universal equivalence between those commands. Because the owner recopied after interruption, the tests do not prove continuity of a single clipboard instance. Their saved outputs are nevertheless byte-identical.

## Results

Both files contain 2,510 bytes and have SHA-256:

`49ac5fc3a3204f4a4f9178082d2089c871852b7cf900fbd0e7fd43f2a25c2081`

| Feature | Both outputs |
|---|---|
| Headings | Markdown headings retained and rendered as headings. |
| Table | Two columns and all four data rows retained and rendered as a table. |
| Numbered list | Both numbered items retained and rendered. |
| Final study link | DOI destination retained as a link. |
| Inline citation | Google favicon URL and “Anton Killin, 2018” label present; no inline article URL. |
| Emphasis | No bold or italic Markdown markers in the saved response. The previously inspected preserved response contains emphasis. |
| Mathematics | Doubled backslash delimiters in source; preview displays the expression and delimiters as literal text rather than typeset mathematics. |

The VS Code Markdown preview of the second file was inspected through its accessibility tree; table cells, heading levels, both list items, the favicon link destination, final DOI link destination, and literal mathematics were observed. Identical bytes establish identical source content between the two files. No external links were opened.

## Conclusion and limitations

Ordinary Paste is simpler but has no fidelity advantage over Paste as Text in this sample. Paste as Text does not restore missing citation destinations, emphasis, or mathematics rendering. Neither result qualifies as a faithful finished companion under the adopted preservation requirements. Keep both test files unchanged as evidence; do not silently repair them or use them as an accepted companion record.

The failure's location is not established: these results do not isolate ChatGPT's copy serialization, clipboard formats, paste providers, or other editor behavior. No new direct live ChatGPT source comparison was performed by Codex, no clipboard-format inspection was performed, and no settings/extensions were changed. Findings concern this response and this installed workflow, not every response or editor.

The next useful test is an owner-performed selection-copy of the same displayed response, saved in new test files, to determine whether the copying method changes the available content. That is a proposed follow-up, not a completed test. Final acceptance of the paste procedure remains pending. Existing template design acceptance remains historical; no template was revised or reapproved by this experiment.
