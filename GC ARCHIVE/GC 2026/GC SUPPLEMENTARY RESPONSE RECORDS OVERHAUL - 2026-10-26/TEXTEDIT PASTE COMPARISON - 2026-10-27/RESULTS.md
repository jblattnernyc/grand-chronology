# TextEdit Paste Comparison Results

Date: October 27, 2026

## Method and completion

John Blattner copied the response using ChatGPT's Copy response button. Ordinary Paste was performed in a new TextEdit rich-text document; the owner saved that result after Codex encountered a disabled Save button. Codex verified the saved file, created a separate blank document, selected Make Rich Text, and executed the named Edit > Paste and Match Style command using the current clipboard. The resulting response text matched the first sample exactly. Codex saved the second RTF in this directory. No response content was supplied or reconstructed by Codex.

Both blank rich-text documents used Helvetica Regular, 12 points. These are test artifacts, not completed companion records or official transcripts. Earlier attempt and save-observation records remain unchanged and describe their respective stages.

## Results

The two RTF files differ only in their saved view-width and view-height control values. After excluding those view controls for comparison, their RTF bytes match. The original files remain unchanged.

Read-only text extraction using macOS textutil produced identical 2,510-byte UTF-8 text from both files. That text is also byte-identical to the earlier VS Code 01 ORDINARY PASTE.md sample from the Copy response button.

Both results contain literal Markdown heading markers, a pipe-delimited Markdown table, numbered-list text, a final DOI link written as Markdown, a favicon link and author label, the literal entity &#x20;, and escaped mathematical notation. Neither saved RTF contains a HYPERLINK field or native RTF table structure. Rich-text bold and italic formatting were not restored. The final DOI URL is present as text; this finding does not establish preservation of every source citation or link from ChatGPT.

## Conclusion and limits

For this response copied with the Copy response button, ordinary Paste and Paste and Match Style are equivalent in TextEdit for both text content and stored formatting. Paste and Match Style provided no additional sources. Saving the pasted Markdown in RTF did not restore rendered headings, table formatting, mathematical rendering, or rich-text citation links.

This comparison does not test selecting displayed ChatGPT text and pasting that selection into TextEdit. It does not establish universal behavior for other responses, clipboard sources, or application versions. It supplies no basis for replacing the accepted Markdown templates with RTF templates. For the tested Markdown workflow, ordinary Paste is sufficient to reproduce the tested clipboard text, but direct owner comparison with the source remains necessary before accepting a completed companion record. No automatic repair or silent correction was performed.

No canonical guidance or template was changed during this test continuation. Owner review of these results and final paste-workflow disposition remain pending. No completed companion record, Git operation, exporter operation, application-code change, workbook change, SQLite operation, or formal archival accession was performed.

## Verification

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| 01 ORDINARY PASTE.rtf | 2925 | `59599b398d8dd185b4f49278c47f4f6074895f71dd7f82fae2ef616d63ef4588` |
| 02 PASTE AND MATCH STYLE.rtf | 2924 | `7a28e3cb29e3c06145f9bbf5f86096ab22cc7c2dec30ce880955fde2cb27a22f` |

Identical extracted text SHA-256: `49ac5fc3a3204f4a4f9178082d2089c871852b7cf900fbd0e7fd43f2a25c2081`.
