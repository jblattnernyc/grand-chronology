# Paste-method decision and subsequent workflow clarification

October 26, 2026. Authorized by the owner's request to compare ordinary paste with Paste and Match Style and codify the preferred option, together with the stated preference to copy response text personally from ChatGPT.

Adopted default: ordinary Paste in plain-text or Markdown source mode, followed by complete source comparison. Paste and Match Style is conditional on verified preservation, not the default. Neither command guarantees that clipboard content contains complete links or structure. This recommendation follows the Markdown record format and Apple's documented distinction; no live clipboard or editor test was performed.

Updated GC_GUIDELINES.md and USER_GUIDE.md consistently. Also clarified the owner's direct-copy role, the prohibition on unrequested substitution from audit/export evidence, and completion/acceptance before placement and protection. No template change was necessary. AGENTS.md already routes companion work to the controlling guidelines. Earlier acceptance and completion reports remain unchanged as evidence of their respective stages.

Sources consulted:

- https://support.apple.com/en-ie/102553
- https://support.apple.com/guide/textedit/change-textedit-settings-txted1063/mac

Validation: inspected both additions for consistent defaults, source-mode limitations, full-content comparison, and owner-performed copying. All prior documentation text remains intact; only the following additions were made. No source conversations, preserved records, templates, application settings, workbooks, SQLite, Git, or archive accession were operated or changed. The prematurely populated proto-music record remains absent after its separately authorized removal.

## Exact documentation additions

```diff
--- before/GC_GUIDELINES.md
+++ after/GC_GUIDELINES.md
@@ -77,6 +77,18 @@
 For example, `RESPONSE ALTERNATIVES - PROTO-MUSIC - 2026-10-20.md` illustrates naming only; it does not authorize creating that record. The Conversation ID does not change the filename convention. Different-session dates distinguish refinements; the owner does not make multiple refinements of the same question on the same day. Do not introduce repeated-same-day or mixed-category machinery: the owner would not refine a response when response alternatives appear. Stop on exact or case-only filename collisions; never overwrite an existing companion record.
 
 For an authorized new record, copy the appropriate blank template into a separate working record, fill the identification fields, and paste each complete response faithfully into its designated section. Preserve wording, factual claims, citations, links, lists, tables, code, and mathematics; do not silently correct or summarize reproduced responses. Copy the actual preference notice or feedback where applicable. Keep any editorial notes clearly labeled outside the reproduced responses. Check the complete copied content and identification against the available source before acceptance; resolve missing content or uncertain attribution with the owner. Routine records do not require response/message IDs, hashes, elaborate provenance fields, technical incident metadata, or evidence scores. Preservation hashes used for an authorized file operation are separate from the routine record's content.
+
+### Copying and pasting response content
+
+John Blattner copies and pastes the complete responses directly from ChatGPT. Codex may prepare identification fields and blank response sections when authorized, but must not substitute text reconstructed or extracted from audit evidence, account exports, or another transcript for this owner-performed copying without explicit authorization. Keep an unfinished working record outside the preserved-record category directories. Owner completion and acceptance precede final placement and immutable-file protection; creating a draft does not establish acceptance.
+
+The default for these Markdown records is ordinary **Paste (`Command-V`) into plain-text or Markdown source-editing mode**. Markdown structure is represented by literal text, such as heading markers, link destinations, table separators, and mathematics delimiters. A plain-text destination avoids importing rich-text appearance, but cannot recover information absent from the copied text. A `.md` filename alone does not establish that the editor is using source mode.
+
+**Paste and Match Style** (commonly `Option-Shift-Command-V` on macOS) adapts pasted material to surrounding styles. It is not the default preservation method and does not guarantee faithful Markdown conversion. In a plain-text destination the two commands may produce identical text; in a rich-text or visual editor their treatment of links and structure depends on the application and clipboard content. Use Paste and Match Style only when inspection confirms that it preserves the complete response content and structure. Do not select a method merely because its visual appearance is cleaner.
+
+Before acceptance, compare the complete pasted response with ChatGPT, including paragraph order, headings, emphasis, lists, table cells, citations and link destinations, quotations, code, mathematics, and the final paragraph. Inspect Markdown source as well as a preview when available; visible citation labels alone do not establish preservation of their URLs. Check that automatic substitutions or corrections have not changed punctuation, spacing, wording, or code. If either paste method omits or changes content, keep the record unfinished and resolve the discrepancy before placement; do not invent links, silently repair claims, or substitute another source. Save actual UTF-8 Markdown, not RTF renamed with a `.md` extension.
+
+This is a documentation-based default, not certification of a particular ChatGPT interface, clipboard representation, or editor. The macOS distinction is documented in [Apple's copy-and-paste guidance](https://support.apple.com/en-ie/102553); [TextEdit settings](https://support.apple.com/guide/textedit/change-textedit-settings-txted1063/mac) distinguish plain and rich text and identify automatic text substitutions. No browser or editor operation is authorized by this guidance alone.
 
 Maintainable blank templates are working aids, not accepted companion records. The operational filenames are `GC PAIRWISE COMPARISON TEMPLATE.md`, `GC ITERATIVE REFINEMENT TEMPLATE.md`, and `GC RESPONSE ALTERNATIVES TEMPLATE.md` in their corresponding categories. They remain editable within authorized maintenance and are excluded from `uchg` protection. Owner review of replacements precedes operational placement and retirement of superseded templates.
 
--- before/USER_GUIDE.md
+++ after/USER_GUIDE.md
@@ -470,6 +470,12 @@
 5. Use the underlying interaction date in both the document and filename, not the preparation date. Use `PAIRWISE COMPARISON - [TOPIC] - YYYY-MM-DD.md`, `ITERATIVE REFINEMENT - [TOPIC] - YYYY-MM-DD.md`, or `RESPONSE ALTERNATIVES - [TOPIC] - YYYY-MM-DD.md`. The UUID does not alter naming. Stop on exact or case-only collisions; never overwrite a record.
 6. Under applicable acceptance and placement authority, place the completed record in its category, verify it read-only, and apply and verify `uchg` without changing bytes or other flags. Report protection failures. Accepted records are immutable; corrections are additive.
 
+For these records, John Blattner copies and pastes the complete responses directly from ChatGPT. Codex may prepare metadata and blank response sections when authorized; it must not fill them from audit evidence, account exports, or other transcripts without explicit authorization. Keep the working file outside preserved-record category directories until you have completed, reviewed, and accepted it.
+
+Use ordinary **Paste (`⌘V`) in plain-text or Markdown source mode** as the default. Paste and Match Style (`⌥⇧⌘V` in many Mac applications) changes presentation to match surrounding text; it is not a guarantee of Markdown fidelity. The commands may be equivalent in plain-text mode, while visual editors may handle them differently. Use the latter only after verifying equivalent preservation of content and structure.
+
+Compare the complete pasted answer against ChatGPT, including headings, emphasis, lists, table cells, citations and actual link destinations, code, mathematics, and the final paragraph. Inspect source text and a preview when available. Neither command can restore a URL or structure missing from the clipboard. Check for automatic text substitutions; keep incomplete or altered copies unfinished until resolved. Save UTF-8 Markdown, not renamed rich text. See [Copying and pasting response content](GC_GUIDELINES.md#copying-and-pasting-response-content) for the controlling procedure and its application-specific limitations.
+
 The designations “included in the preserved session transcript” and “not included in the preserved session transcript” describe only the contents of that archival record. They do not establish the availability or deletion of other response versions in ChatGPT. Continuation from an answer is not a preference vote. Alternatives may be documented from the owner's reported occurrence without a verified technical generation trigger; distinguish reported and independently established facts. Preliminary plans, progress messages, reasoning recaps, and formatting-only differences do not qualify.
 
 Record only feedback and actions that occurred. Do not require ratings or presume a resulting answer is superior. Different-session dates distinguish refinements; no repeated-same-day refinement structure or mixed-case workflow is needed. Apart from the required Conversation ID, routine records do not require response/message IDs, hashes, technical incident metadata, elaborate provenance fields, or evidence scoring.
```
