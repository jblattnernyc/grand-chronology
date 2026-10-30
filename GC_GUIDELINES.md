# GRAND CHRONOLOGY

For the purposes of compiling an archive of ChatGPT conversations as part of a Grand Chronology. The sessions will follow a fixed 35-prompt template. The chronology will serve as a timeline of the history of everything – encompassing cosmology, astronomy, geology, archaeology, prehistory, and history. Following the examination of eras and timelines related to natural history, the focus will be placed on human history. This effort plans to synthesize the histories of the universe, the Earth, and all of its inhabitants in a concise manner. This Grand Chronology serves as an educational tool that uses generative artificial intelligence to expedite the process of tracing and categorizing the components of our cosmos and the human experience across time. It will track major developments in science and technology that enriched our understanding of matter and everything around us. It will tackle the periodization of eternity and the historiography of millennia.

## PROJECT HISTORY AND RECOGNITION

The Grand Chronology methodology originated in 2023 and developed through a sequence of increasingly standardized AI-assisted research workflows. In 2025, John Blattner developed and submitted a Python software toolchain comprising the Grand Chronology Template Generator, Runner, and Verifier as his Final Project for CS50x, Harvard University's online offering of *CS50: Introduction to Computer Science*.

Grand Chronology was subsequently selected for inclusion in the official [CS50x Gallery of Final Projects](https://cs50.harvard.edu/x/gallery/). The CS50x submission represents a major software-productization and institutional-recognition milestone within the project's longer history; it does not represent the conceptual origin of the Grand Chronology methodology.

## FRAMEWORK

The Grand Chronology will follow a framework that outlines the entirety of the past beginning with the Big Bang. From this starting point, the Grand Chronology will explore the time periods within the following:

- Planck Epoch through the Reionization Epoch (Grand Unification Epoch, Inflationary Epoch, Electroweak Epoch, etc.)
- Epochs of Cosmic Evolution (Particle Epoch, Galactic Epoch, Stellar Epoch, etc.)
- Galaxy Formation and Evolution
- Eras of Planet Formation (Pre-Solar Nebula Era, Asteroid Era. Gas Giant Era, etc.)
- Geologic Time Scale (Hadean, Archean, Proterozoic, Phanerozoic, etc.)
- Prehistory (Stone Age, Bronze Age, Iron Age, etc.)
- History (Antiquity, Middle Ages, Renaissance, Early Modern Period, etc.)
- Future (Degenerate Era, Black Hole Era, Dark Era, etc.)
- Topical History (music, art, technology, etc.)

## DIRECTORIES

There will be multiple directories, each devoted to a particular topic. These folders will contain the `.md` files that make up the current Grand Chronology archive, as well as a spreadsheet listing each conversation’s title, date, ISO 8601 timestamp (serving as a unique identifier), the auto-generated title of the ChatGPT conversation, Conversation ID when applicable, and the file name. As of July 4, 2026, active human-facing spreadsheet indexes should use Microsoft Excel `.xlsx`; legacy Apple Numbers `.numbers` files are preservation originals or historical migration sources rather than the active spreadsheet format. Preserved legacy `.txt` session files remain part of the historical archive. Directories will be grouped based on topic, theme, era, or geographic location.

Topic-only placeholder rows may be retained only in spreadsheet indexes for the project's current default ChatGPT model generation. The current default ChatGPT model generation is the current model-generation tree identified in `AGENTS.md`. Every placeholder row must contain a nonempty Topic field. Spreadsheet indexes for previous ChatGPT model generations must contain only completed session records and must not retain unused placeholder rows. Rows without a Topic field must not be retained as placeholders in any model generation.

Existing archived Grand Chronology transcript files under `GC TEXT FILES`, including official Markdown exports and preserved legacy text exports, are immutable preservation records. They must not be modified, overwritten, renamed, moved, or deleted by applications, scripts, Makefile targets, or agents. Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation.

Examples:

- `GC COSMOLOGY`
- `GC ASTRONOMY`
- `GC GEOLOGY`
- `GC PREHISTORY`
- `GC MUSIC`

Official topic folders are reserved for protocol-compliant Grand Chronology sessions. A transcript should remain in a topic folder only when the session record satisfies the fixed 35-prompt protocol, includes the required Prompt #35 metadata block, and uses the applicable timestamp convention. Protocol compliance is determined from the session record itself and does not depend on the use of any particular application. The Grand Chronology Verifier is an entirely optional advisory tool. Running it, obtaining `PASS`, or generating a Verifier report is never required to complete, classify, archive, index, retain, or recognize a session as official. For new official sessions, the current Prompt #35 timestamp convention remains required independently of whether the Verifier is used.

Each model-generation folder may also include these non-topic folders:

- `GC EXTRA CHATS`: Legitimate duplicate or test conversations that use the complete 35-prompt sequence, usually to compare behavior across the same model or to preserve additional valid runs. `GC EXTRA CHATS` is not the default location for protocol-error sessions.
- `GC SUPPLEMENTARY MATERIALS`: Authentic project artifacts that should be preserved but should not be treated as protocol-compliant official topic sessions.

Within `GC SUPPLEMENTARY MATERIALS`, use these categories consistently:

- `GC DRAFTS`: Incomplete drafts, partial exports, unfinished experimental runs, or other conversations that were not completed as official 35-prompt sessions.
- `GC PROTOCOL ERRORS`: Completed authentic sessions that were intended to be official Grand Chronology sessions but were invalidated by a protocol defect, including an omitted canonical prompt, malformed Prompt #35 metadata, or a prompt wording error significant enough to require the session to be redone. These transcripts must be preserved as exported and must not be corrected in place.

The supplementary response categories `GC PAIRWISE COMPARISONS`, `GC ITERATIVE REFINEMENTS`, and `GC RESPONSE ALTERNATIVES` hold companion records as defined below. Their blank working templates are distinct from accepted records.

`GC TEXT FILES/GC INDEX` contains the official local SQLite index package for searching, auditing, and reviewing archived Grand Chronology session files. The index accounts for current `.md` exports and preserved legacy `.txt` session files, including detailed timestamp convention classifications. Its nullable `conversation_id` field is extracted conservatively from Prompt #35; only when that field is absent may a directly parsed Mark Zhao conversation-header UUID supply the value. Missing, blank, placeholder, or malformed identifiers are never inferred or reconstructed, and absence does not change historical metadata-quality behavior. Its implementation and maintenance instructions are documented locally in that directory. The canonical transcripts, schema, queries, builder, tests, and documentation are version-controlled; the reproducible `gc_text_files.sqlite` catalog is generated locally and excluded from Git. The index package may rebuild generated index artifacts inside `GC TEXT FILES/GC INDEX`; this exception does not authorize changes to archived transcript files elsewhere under `GC TEXT FILES`.

## SUPPLEMENTARY RESPONSE COMPANION RECORDS

Effective October 26, 2026, GPT-6 supplementary response records use minimalist Markdown templates in the corresponding category directories under `GC TEXT FILES/GC GPT-6/GC SUPPLEMENTARY MATERIALS`. They are companion records, not replacement official transcripts or additional official sessions; they do not change the fixed 35-prompt methodology.

| Category | Meaning and record order after identification |
|---|---|
| `GC PAIRWISE COMPARISONS` | An explicit preference comparison presented by ChatGPT: preference-comparison notice, complete response not chosen, complete response chosen. Record an actual choice; continuation from an answer is not a preference vote. |
| `GC ITERATIVE REFINEMENTS` | A response revised following actual user feedback or intervention: complete original response, actual feedback or intervention, complete resulting response. Record only feedback and actions that occurred; no rating is required, and the resulting response is not presumed superior. |
| `GC RESPONSE ALTERNATIVES` | Additional substantive answers reported or established as generated without a user-requested retry, where the occurrence was not presented as an explicit pairwise preference comparison: a brief no-retry statement, complete response not included in the preserved session transcript, complete response included in the preserved session transcript. |

The designations “included in the preserved session transcript” and “not included in the preserved session transcript” describe only the contents of that archival record. They do not establish the availability or deletion of other response versions in ChatGPT. Preliminary plans, progress messages, reasoning recaps, and formatting-only differences are not alternative substantive answers. A technical explanation of the generation trigger is not required to document the owner's observed occurrence. Distinguish owner reports from independently established facts without requiring technical incident metadata or evidence scoring.

Every newly prepared companion record must identify the ChatGPT model, topic, underlying interaction date, category, question number, exact question, and `CONVERSATION ID: [UUID]`, replacing the placeholder with the exact source ChatGPT conversation UUID copied from a verified source identifier. Never infer it from the topic, title, date, or filename; never substitute a response/message ID. If it is unavailable or uncertain, resolve it with John Blattner before finalizing the record. This requirement is prospective and does not authorize retrofitting preserved records.

For all three categories, use an uppercase topic value (`TOPIC: PROTO-MUSIC`), the question-number form `QUESTION NUMBER: #n/35` with the actual canonical question number in place of `n` (for example, `#13/35`), and the label `QUESTION:` followed by the complete question exactly as asked. Blank templates use `TOPIC: [TOPIC]` and `QUESTION NUMBER: #_/35`; replace the placeholders when preparing a record. Uppercasing the topic field does not authorize changing the question or reproduced responses. These identification conventions were owner-directed on October 28, 2026; they apply to maintainable templates and newly prepared working records, not retroactively to preserved records.

Use these filename patterns, with the underlying interaction date in `YYYY-MM-DD` form in both the document and filename, never the preparation date:

- `PAIRWISE COMPARISON - [TOPIC] - YYYY-MM-DD.md`
- `ITERATIVE REFINEMENT - [TOPIC] - YYYY-MM-DD.md`
- `RESPONSE ALTERNATIVES - [TOPIC] - YYYY-MM-DD.md`

For example, `RESPONSE ALTERNATIVES - PROTO-MUSIC - 2026-10-20.md` illustrates naming only; it does not authorize creating that record. The Conversation ID does not change the filename convention. Different-session dates distinguish refinements; the owner does not make multiple refinements of the same question on the same day. Do not introduce repeated-same-day or mixed-category machinery: the owner would not refine a response when response alternatives appear. Stop on exact or case-only filename collisions; never overwrite an existing companion record.

For an authorized new record, copy the appropriate blank template into a separate working record, fill the identification fields, and paste each complete response faithfully into its designated section. Preserve wording, factual claims, citations, links, lists, tables, code, and mathematics; do not silently correct or summarize reproduced responses. Copy the actual preference notice or feedback where applicable. Keep any editorial notes clearly labeled outside the reproduced responses. Check the complete copied content and identification against the available source before acceptance; resolve missing content or uncertain attribution with the owner. Routine records do not require response/message IDs, hashes, elaborate provenance fields, technical incident metadata, or evidence scores. Preservation hashes used for an authorized file operation are separate from the routine record's content.

### Copying and pasting response content

John Blattner copies and pastes the complete responses directly from ChatGPT. Codex may prepare identification fields and blank response sections when authorized, but must not substitute text reconstructed or extracted from audit evidence, account exports, or another transcript for this owner-performed copying without explicit authorization. Keep an unfinished working record outside the preserved-record category directories. Owner completion and acceptance precede final placement and immutable-file protection; creating a draft does not establish acceptance.

The accepted default for these Markdown records is **ChatGPT Copy response followed by ordinary Paste (`Command-V`) in Visual Studio Code’s Markdown source editor**. Markdown structure is represented by literal text, such as heading markers, link destinations, table separators, and mathematics delimiters. A plain-text destination avoids importing rich-text appearance, but cannot recover information absent from the copied text. A `.md` filename alone does not establish that the editor is using source mode.

**Paste and Match Style** (commonly `Option-Shift-Command-V` on macOS) adapts pasted material to surrounding styles. It is not the default preservation method and does not guarantee faithful Markdown conversion. In a plain-text destination the two commands may produce identical text; in a rich-text or visual editor their treatment of links and structure depends on the application and clipboard content. Use Paste and Match Style only when inspection confirms that it preserves the complete response content and structure. Do not select a method merely because its visual appearance is cleaner.

Before acceptance, compare the complete pasted response with ChatGPT, including paragraph order, headings, emphasis, lists, table cells, citations and link destinations, quotations, code, mathematics, and the final paragraph. Inspect Markdown source as well as a preview when available; visible citation labels alone do not establish preservation of their URLs. Check that automatic substitutions or corrections have not changed punctuation, spacing, wording, or code. If either paste method omits or changes content, keep the record unfinished and resolve the discrepancy before placement; do not invent links, silently repair claims, or substitute another source without explicit authorization. Apply the verified-derivative procedure below when an authorized fallback or presentation conversion is needed; any retained citation limitation requires explicit owner acceptance and disclosure. Save actual UTF-8 Markdown, not RTF renamed with a `.md` extension.

Before copying an alternative response, verify the conversation UUID, exact question, and response identity against the preserved transcript and available accepted evidence. If the interface offers See versions, inspect the existing versions; a displayed version number alone does not establish chronological order or inclusion in the preserved transcript. Use the response-specific Copy control only when it is actually available for the identified response. Do not confuse Copy message for the user question with copying the assistant answer. If the versions view offers no response-copy control, stop and establish a separately tested copying procedure or an explicitly authorized source-retrieval fallback with the owner; do not assume that the main conversation’s Copy button copies the version displayed in a separate view. Do not regenerate, retry, edit the prompt, or create a new branch merely to obtain a copy. Viewing versions is not a preference vote or record acceptance.

The owner-accepted preparation method, adopted October 27, 2026, is **ChatGPT Copy response → ordinary Paste (`Command-V`) in Visual Studio Code**. Open the working `.md` file in the text editor, paste the complete response into its designated section, inspect the source, and use **Markdown: Open Preview to the Side** for comparison with ChatGPT. John Blattner performs the copying and pasting. Acceptance of this preparation method does not accept an individual record or waive complete source comparison and explicit resolution of discrepancies before placement.

The proto-music tests found identical text from ordinary Paste and the named Paste as Text command in VS Code. In TextEdit, ordinary Paste and Paste and Match Style also produced identical text and stored formatting, apart from saved window dimensions; their extracted text matched the VS Code Copy-response samples. Paste and Match Style added no source information, and RTF did not restore rendered tables, mathematics, or rich-text hyperlinks. The Copy-response samples retained Markdown structure and the final DOI URL but had recorded citation, emphasis, and mathematical-formatting deficiencies. Selecting displayed text for the VS Code tests lost additional structure and all URL destinations. These findings are specific to the tested response and do not certify other clipboard content, applications, or versions. Neither test sample was accepted as a completed companion record.

Invoke alternate commands by name when shortcuts are ambiguous: in the VS Code test, `Shift-Command-V` opened Markdown Preview even though the palette displayed that shortcut beside Paste as Text. Inspect actual results for paste transformations, formatting extensions, and automatic substitutions. This procedure does not authorize application-setting changes or source-conversation operation.

This owner-accepted preparation method is supported by the recorded comparison tests, not a general certification of clipboard fidelity. The macOS distinction is documented in [Apple's copy-and-paste guidance](https://support.apple.com/en-ie/102553); [TextEdit settings](https://support.apple.com/guide/textedit/change-textedit-settings-txted1063/mac) distinguish plain and rich text and identify automatic text substitutions. No browser or editor operation is authorized by this guidance alone.

### Source preservation and verified Markdown preparation

Effective October 28, 2026, preserve complete response content while distinguishing an unchanged source capture from a readable Markdown derivative. An unchanged paste preserves the clipboard result; an unchanged extraction preserves the specified exported response representation. Neither alone establishes completeness against the identified response. Rendering is the display of Markdown source, not an independent source version, and a successful paste or attractive preview does not establish fidelity.

Direct owner copying remains the default when complete source comparison confirms adequate capture. If copying loses meaningful content or structure, or the identified response lacks a usable Copy control, keep the capture unchanged and establish an explicitly owner-authorized fallback. Retrieval from an existing official OpenAI export ZIP requires authorization identifying the source and intended response; adoption of this preparation approach does not authorize retrieval for other records, a new export, browser operation, or use of the inactive OpenAI Export Stager. Verify the exact conversation and response, including its relationship to the question; do not infer identity from version labels. An export is not presumed universally more complete than the interface.

For an authorized derivative:

1. Preserve the unchanged capture or extraction separately from the preparation copy, retain the original export source when used, and record enough source identification to verify the selected response. Identify a decoded response-string extraction accurately; it is not the original JSON serialization. Keep investigation and conversion evidence outside official transcript directories, within the authorized evidence location. Stop on exact or case-only output collisions.
2. Preserve all wording, claims, qualifications, numbers, table entries, code, and mathematical content. Make only necessary, source-verified presentation conversions in a separate copy. Examples include restoring verified headings or emphasis, representing verified table structure, converting an explicitly supplied link to Markdown without changing its label or destination, and changing display-math delimiters without changing the expression. Never silently rewrite prose, correct claims, substitute numbers, invent links, or add citations.
3. Document the conversions proportionately and verify that they introduce no substantive change; use a direct comparison or reversible transformation where applicable. Preserve original samples and earlier evidence unchanged. Detailed identifiers, diffs, or hashes belong in supporting evidence when needed, not as mandatory fields in every routine companion.
4. Inspect both source text and the rendered preparation in the intended reader. Check complete response content, headings, emphasis, lists, every table cell, quotations, code, mathematical expressions, citation markers, link labels and destinations, and the ending. A successful preview in one application does not certify other renderers or the response's factual accuracy. John Blattner's complete source comparison and acceptance remain required.
5. Preserve unresolved references visibly and disclose the limitation in a clearly labeled editorial note outside the reproduced response. Do not infer an inline citation destination from a separate bibliography or final link. A visible label does not prove a URL. An unresolved citation may be retained in a supplementary companion only under explicit owner acceptance of that limitation and its disclosure; this does not establish complete citation recovery. Missing substantive content or uncertain response identity remains a stop condition.
6. Distinguish acceptance of the preparation source, disclosure, and review copy from completion of the companion record, authorized incorporation into its draft, final placement and protection, and formal archival accession. Apply any owner instruction to leave a companion draft unchanged until further authorization.

For the examined proto-music case, the owner accepted both export-derived response review copies and their citation disclosures, adopted this preparation approach, separately authorized assembly, and subsequently accepted the completed companion and authorized its placement on October 28, 2026. The companion was placed in the GPT-6 GC RESPONSE ALTERNATIVES directory with its exact filename and bytes preserved. Its disclosed inline citation destinations remain unresolved. Approval of a preparation source or review copy alone does not authorize assembly or placement; those steps require their applicable owner authority. Supporting trial records preserve their historical status statements unchanged, with subsequent decisions recorded additively.

These provisions apply only to supplementary response companion preparation. They do not amend the official transcript export workflow, its raw-byte and exact-filename requirements, its rejection of unresolved internal reference tokens, or the immutability of existing transcripts and accepted companions. They do not authorize retrospective conversion, template restructuring, source-conversation changes, application changes, workbook or SQLite work, Git operations, or archival accession.

### Working templates and accepted records

Maintainable blank templates are working aids, not accepted companion records. The operational filenames are `GC PAIRWISE COMPARISON TEMPLATE.md`, `GC ITERATIVE REFINEMENT TEMPLATE.md`, and `GC RESPONSE ALTERNATIVES TEMPLATE.md` in their corresponding categories. They remain editable within authorized maintenance and are excluded from `uchg` protection. Owner review of replacements precedes operational placement and retirement of superseded templates.

Accepted completed companion records are immutable preservation records: do not edit, overwrite, rename, move, delete, or unlock them. After authorized acceptance and placement, verify content read-only, apply and verify `uchg` while preserving other flags and bytes, and report any protection failure. Use additive corrections. Preserve all pre-GPT-6 RTF originals unchanged in their existing locations; no retrospective conversion or reorganization is authorized. Superseded GPT-6 RTF templates may be moved only after confirming that they are unused and accepted replacements are available, retaining exact filenames and bytes under the applicable owner authorization. Preservation in an active overhaul workspace is not formal archival accession.

## HISTORICAL PROJECT ARCHIVE

`GC ARCHIVE` preserves historical project material, superseded documentation snapshots, frozen development evidence, source exports retained for provenance, migration records, and finalized historical reports. It is tracked in the private Grand Chronology Git repository as an append-only preservation tree.

Existing tracked files under `GC ARCHIVE` must not be modified, overwritten, renamed, moved, or deleted. New historical records may be added when their provenance and preservation purpose are clear. Generated output does not become eligible for tracking merely because it exists; it must be deliberately retained under `GC ARCHIVE` as fixed historical evidence.

Active application source is maintained outside `GC ARCHIVE`. The owner-designated private Draft Runner is maintained at its active path under `GC APPS` and remains outside the official application stack. Generated bytecode, caches, application bundles, disk images, and other disposable build products remain ineligible for tracking under `GC ARCHIVE`.

Finder metadata, Python bytecode, dependency caches, and similar disposable filesystem artifacts remain excluded. After an authorized archive addition has been committed and pushed, the private Git remote provides recovery of its tracked file contents and paths; a separate external backup of `GC ARCHIVE` is not required by project policy. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps, and the project does not require a separate metadata-preserving backup of `GC ARCHIVE`. These metadata cannot be inferred from a Git recovery. An archive addition that has not been pushed is not yet protected by the remote.

## ACTIVE GC PROJECT WORKSPACES AND ARCHIVAL ACCESSION

An Active GC Project Workspace is an explicitly owner-authorized, top-level directory in the Grand Chronology repository whose name begins with `GC ` and that is created for one finite project, assessment, report, experiment, remediation campaign, or other defined undertaking. It is distinct from the permanent canonical roots `GC APPS`, `GC ARCHIVE`, `GC TEXT FILES`, and `GC PUBLIC EDITION`. The presence of a `GC ` prefix does not itself grant authority to create, modify, track, archive, or operate a workspace.

An authorization for a new workspace must identify its exact root-level path, purpose, authorized scope, intended deliverables or final disposition, and any canonical active-source destination. The workspace is mutable while active, but it must remain outside `GC ARCHIVE` and must not be staged, committed, or pushed at its development path. Existing transcript, archive, application, spreadsheet, index, exporter, and public-edition boundaries remain controlling outside the authorized workspace. An active workspace is ordinarily untracked, and the private Git remote does not protect its contents before authorized accession and push. Effective September 26, 2026, independent backup is recommended according to the duration and replaceability of the work, but neither backup availability nor backup verification is a prerequisite for owner-authorized workspace creation, development, or closeout. The owner may accept the risk of losing unbacked interim work or use shorter development phases. This backup policy applies only to Active GC Project Workspaces; `GC PUBLIC EDITION` retains its separate backup coverage.

Before archival accession, complete all applicable work and closeout actions at the active path. The closeout record must identify what was attempted, the final status, the outcome, known limitations, the preservation purpose, and any continuing active-source location. A final status may be `COMPLETE`, `COMPLETE WITH LIMITATIONS`, `CEASED`, `FAILED`, `SUPERSEDED`, `ABANDONED`, or another explicit terminal disposition. Remove credentials, caches, dependency directories, generated bytecode, application bundles, disk images, disposable build products, temporary files, and symbolic links. Run proportionate project tests and confirm the exact destination, absence of exact or case-only collisions, and owner acceptance before moving the folder.

When a project produces continuing application source, incorporate the accepted maintainable source into its separately authorized canonical active location under `GC APPS` before accessioning the concluded development workspace. Moving an application-development workspace into `GC ARCHIVE` does not make its archived source active, and an archived source snapshot must never be operated merely because it remains executable.

Archival accession is a one-way status transition. Under a separately authorized accession operation, move the completed directory and its complete accepted contents once into `GC ARCHIVE/GC YYYY`, where `YYYY` is the year in which closeout and accession occur. Do not copy the workspace in a manner that leaves competing active and archival versions. Stop on a missing or ambiguous source, an existing or case-only destination collision, a symbolic link, an ineligible artifact, a destination outside the approved year directory, or any mismatch between the accepted inventory and the placed contents.

After verified placement, the accessioned directory is immutable historical evidence. It must not be edited, overwritten, renamed, moved, deleted, reopened as a workspace, or used as the canonical source for continuing maintenance. Apply and verify `uchg` on eligible preserved files under the standing filesystem-protection rule below. Stage the new archive addition, run `make git-check`, commit, and push only when the applicable authorization expressly includes those operations. Workspace creation does not itself authorize accession or Git operations; flag application is covered by the standing rule after verified placement.

Later work must use a separately authorized successor workspace or the applicable canonical active-source directory. Corrections to an accessioned project are additive: preserve the original accession and create an erratum, addendum, revised assessment, or successor project as a new record. Do not retroactively apply this workflow by relocating or revising existing tracked archive records.

The Git scope safeguard rejects tracked content in noncanonical root-level `GC ` directories, validly leaving active workspaces untracked while permitting new additions under `GC ARCHIVE/GC YYYY`. It also rejects case-only tracked-path collisions, symbolic links under `GC ARCHIVE`, and ineligible archive dependencies, caches, bytecode, and application build products. The ordinary preservation guard continues to reject modification, deletion, renaming, or movement of every existing tracked `GC ARCHIVE` record.

## FILESYSTEM PROTECTION OF PRESERVED RECORDS

Owner decision: October 23, 2026; implemented October 24, 2026. Preserved Grand Chronology session files and finalized historical archive files must carry the macOS user-immutable flag (`uchg`, also named `UF_IMMUTABLE`). This standing authorization covers existing records and future placements in the private repository. Applying and verifying the flag is a required part of an otherwise authorized preservation workflow and does not require another flag-specific approval. A later explicit task restriction still controls.

Protect regular archived `.md` and legacy `.txt` transcript files under `GC TEXT FILES`, including preserved drafts, extra chats, and protocol-error records; exclude the entire `GC TEXT FILES/GC INDEX` package. Protect finalized regular historical files under `GC ARCHIVE`, including archived source snapshots, reports, and historical workbook copies. Git tracking is evidence of existing archive scope, not a prerequisite for protecting an accepted new accession. Do not protect disposable Finder metadata, caches, bytecode, dependencies, or build output merely because they are present in an archive directory. Flag application does not authorize cleanup or establish archival acceptance.

Protect accepted completed supplementary response companion records, including preserved RTF originals and new Markdown records, under the same content-preserving flag procedure. Maintainable blank templates are excluded regardless of extension or location; a template filename alone does not establish that a file is blank. Do not flag or move a file whose working-template status is uncertain.

Keep working spreadsheet indexes, the index package and generated databases, active applications, active workspaces, and live documentation outside this flagging scope. The separate `GC PUBLIC EDITION` is not covered. Do not newly flag shared topic, generation, archive-year, or other directories used for additions; preserve existing directory protections. Protect preserved file contents without changing filenames, bytes, permissions, or other existing flags. Never follow symbolic links or operate through a symbolic-link path component; stop on ambiguous scope or special files.

After accepted placement and read-only content verification, add `uchg` to each eligible file while preserving its other flags, then read the flags back and confirm content preservation. Do not wait for Git publication. An already flagged file needs no mutation. Report failures or unsupported filesystems as an outstanding protection step; do not claim protection from policy text alone. Never clear a flag to edit a preserved record. This rule is an operator workflow requirement, not an installed watcher or scheduled automation.

Git preserves tracked contents and paths, not immutable flags. After an authorized clone or restoration has been validated, reapply and verify these protections on the retained working archive under this standing authority. Disposable recovery-test clones retain their separately defined lifecycle and must not be locked by this rule. Flag application grants no authority for export, placement, accession, workbook or database work, Git operations, installation, or a background service.

## ARCHIVAL IMMUTABILITY OF TRANSCRIPTS

The archived transcript file is the primary evidentiary record of a Grand Chronology session. After a transcript has been placed under `GC TEXT FILES`, it must remain unchanged. Do not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`.

Permitted preservation-safe actions include adding a new transcript through the official archival workflow, adding external errata or annotations, creating a revised session as a separate transcript, updating spreadsheet or index metadata, rebuilding generated SQLite index artifacts inside `GC TEXT FILES/GC INDEX`, and writing supplementary documentation outside the transcript record itself.

## CHAT FORMAT

ChatGPT conversations using this method will follow the 35-prompt template below.

`x` represents the primary topic that is being researched. In the original construction of the template, this topic was usually a period of time or event. Under the universal application of the Grand Chronology template, `x` may represent any subject selected for inclusion in the Grand Chronology.

Chats will begin with the canonical interrogative frame “What is …?” Prompt #1 normally asks “What is x?” but may use a contextually expanded initial-query subject when a qualifier is necessary to distinguish the intended meaning of `x`. For example, a session whose primary topic is “the November Revolution” may begin with “What is the November Revolution in physics?” while prompts #2 through #33 continue to use “the November Revolution.” This controlled Prompt #1 allowance supplies context; it does not authorize a different question form, an empty subject, or unrelated introductory material.

The initial query retains “What is” despite grammatical conventions around plural and collective nouns. Although it is proper to use “are” when referring to collective nouns or plural events (e.g., The Revolutions of 1848), this phrasing has been chosen to prioritize consistency across all conversations and to treat the subject as a singular historical era or unit of inquiry. For instance, asking “What is the Middle Ages?” emphasizes the Medieval period as a unified whole rather than dividing it into the Early, High, and Late Middle Ages, which would be addressed later in the conversation.

The fixed template includes a total of 35 prompts: 33 questions, an outline, and a timestamp.

Chats will conclude with a timestamp in a specific format that preserves metadata about the ChatGPT session for future reference. This metadata includes the auto-generated chat title, the full canonical ChatGPT conversation UUID, an optional custom title or name for the conversation, an optional user name, the AI chatbot and model in use, the developer behind the AI assistant, and multiple live timestamps that serve as archival reference points and unique identifiers.

## UNIVERSAL APPLICATION OF THE GRAND CHRONOLOGY TEMPLATE

Although the Grand Chronology template was initially constructed for examinations of eras, events, and periods of time, the fixed 35-prompt sequence may be applied to any topic selected for inclusion in the Grand Chronology. In this broader use, `x` may represent not only a time period or event, but also a person, place, civilization, society, organization, institution, technology, scientific field, academic discipline, cultural form, artistic movement, religious tradition, philosophical idea, political system, economic system, natural phenomenon, species, object, concept, abstract noun, linguistic term, or other subject of inquiry.

This universal application is intentional. The Grand Chronology seeks to trace and categorize the components of the cosmos and the human experience across time. For this reason, any subject may be examined as a chronological, historical, conceptual, and historiographical object. The template serves not only as a method for researching events, but also as a method for testing how a subject can be situated within the periodization of eternity and the historiography of millennia.

Except for the controlled contextual expansion permitted within the subject of Prompt #1, the canonical prompts must not be rewritten, softened, clarified, merged, shortened, expanded, or adapted on a topic-by-topic basis. Prompt #1 must still use the exact “What is …?” frame, and prompts #2 through #34 remain canonical. Apparent awkwardness or category mismatch is part of the method. Some prompts may not apply literally to certain topics. For example, questions concerning occurrence, beginning, ending, duration, causes, proposal, or naming may be difficult, uncertain, metaphorical, or inapplicable when applied to abstract concepts, natural objects, ongoing fields, institutions, places, or ordinary nouns.

These cases should be preserved rather than corrected in the prompt sequence. A model’s response to an ill-fitted prompt is part of the archival record. Such responses may reveal whether the model can distinguish established fact from uncertainty, avoid unsupported claims, resist false precision, identify ongoing phenomena, distinguish a thing from its name or concept, and preserve clear periodization and historiographic framing.

Category mismatch is not itself a protocol error, nor is an intentional contextual difference between the subject of Prompt #1 and the primary topic used in prompts #2 through #33. A protocol error concerns the structure of the session, such as an omitted canonical prompt, an invalid Prompt #1 question frame, altered wording in prompts #2 through #34, incorrect prompt order, malformed Prompt #35 identity metadata, entirely missing timestamp metadata, or incomplete export. Recognized former timestamp conventions are timestamp convention classifications rather than automatic whole-document failures, although newly created official sessions should still use the current timestamp convention. By contrast, an awkward, qualified, resistant, or even flawed answer to a difficult prompt is a content-quality issue and should normally be preserved as part of the conversation. If necessary, such issues may be addressed through annotations, errata, source review, supplementary notes, or a later revised session, rather than by altering the original transcript.

The fixed 35-prompt template therefore functions as both a research scaffold and an archival instrument. It creates a consistent method for exploring topics across cosmology, natural history, prehistory, history, topical human developments, speculative futures, and other domains, while also preserving evidence of how generative artificial intelligence responds to standardized chronological and historiographical questioning.

## OFFICIAL 35-PROMPT GRAND CHRONOLOGY TEMPLATE

Fixed template for Grand Chronology sessions:

1. What is x?
2. Could you please explain x in depth?
3. Are there any other terms for x?
4. Why is it known as x?
5. What is the history of x?
6. Could you please provide a timeline of the history of x?
7. Where did x occur?
8. Why did x occur?
9. How did x occur?
10. When did x occur?
11. When did x begin?
12. When did x end?
13. What was the duration of x?
14. Could you please provide a timeline of x?
15. What occurred before x?
16. What occurred during x?
17. What occurred after x?
18. What were the causes of x?
19. What were the main events of x?
20. What were the effects of x?
21. What forms our understanding of x?
22. What are the main concepts of x?
23. What are the main theories of x?
24. When was x proposed?
25. Who proposed x?
26. When was x named?
27. What developments contributed to the naming of x?
28. What is the history of the concept of x?
29. Could you please provide a timeline of the history of the concept of x?
30. What is the historiography of x?
31. Could you please provide a timeline of the historiography of x?
32. What is the significance of x?
33. What is the importance of x?
34. Could you please provide a detailed alphanumeric outline of the topics of this conversation?
35. [TIMESTAMP]

Prompt #1 must use the exact frame `What is <nonempty subject>?`. Its subject may include a contextual qualifier that is not repeated in later prompts. Prompts #2 through #34 must follow their canonical wording and use the primary topic consistently.

Prompt #35 must include this metadata structure:

```text
[TOPIC OF CONVERSATION]

AI-GENERATED TITLE: "Auto-Generated Chat Title"

CONVERSATION ID: full canonical ChatGPT conversation UUID

ASSISTANT: ChatGPT (Model Name)

DEVELOPER: OpenAI

USER: User Name

MODEL: Actual composer model selection
THINKING EFFORT: Actual composer effort selection

SETTINGS

GENERAL
LANGUAGE: Actual language selection

PERSONALIZATION

CHATGPT MEMORY
ENABLE MEMORY: OFF or ON

WRITING
REFERENCE MY WRITING STYLE: OFF or ON

CHATGPT CHARACTERISTICS
BASE STYLE AND TONE: Actual selection
WARMTH: Actual selection
ENTHUSIASM: Actual selection
EMOJI: Actual selection
LAYOUT AND VISUALS: Actual selection
HEADERS AND LISTS: Actual selection

CUSTOM INSTRUCTIONS
CHATGPT CUSTOM INSTRUCTIONS: Text or NONE
NICKNAME: Text or NONE
OCCUPATION: Text or NONE
MORE ABOUT YOU: Text or NONE

ADDITIONAL CHATGPT SETTINGS
FAST ANSWERS: OFF or ON
SUGGESTED PROMPTS: OFF or ON
REFERENCE RECORD HISTORY: OFF or ON
WEB SEARCH: OFF or ON
CHATGPT VOICE: OFF or ON
LIBRARY SEARCH: OFF or ON
CONNECTOR SEARCH: OFF or ON

[OPTIONAL AND EXTRA INFORMATION MAY BE PLACED HERE WHEN APPLICABLE]

TIMESTAMP: [Full textual representation of the day of the week, Full textual representation of a month Day of the month with an English ordinal suffix, A four-digit representation of a year at Time in 24-hour format with leading zeros, local time zone abbreviation, and UTC offset] - RFC 2822: [RFC 2822 formatted local date-time with numeric UTC offset] - ISO 8601: [ISO 8601 Extended Format converted to UTC (Zulu) Time at second-level precision] - UNIX TIMESTAMP: [Seconds since the Unix Epoch] - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?
```

For standard ChatGPT sessions, `AI-GENERATED TITLE` is required, must contain a non-placeholder value, and must enclose that value in quotation marks. `CONVERSATION ID` is also required for current and future ChatGPT sessions. It must appear immediately after `AI-GENERATED TITLE` and contain the exact full canonical lowercase, hyphenated ChatGPT conversation UUID. The identifier must be transcribed from the session; it must not be retrieved, inferred, generated, normalized, reconstructed, or fabricated by the Runner or another project application.

An approved local Ollama session replaces the `AI-GENERATED TITLE` line with the following explicit profile line immediately after the bracketed topic:

```text
SESSION PROFILE: LOCAL_OLLAMA
```

Existing preserved local Ollama transcripts created before the profile field was adopted may remain recognizable through their unambiguous local Ollama runtime metadata. A ChatGPT `CONVERSATION ID` does not apply to a Local Ollama session. The title exception and Conversation ID inapplicability do not waive the other required identity and timestamp metadata. Historical Local Ollama records retain their actual assistant and developer identities; the fixed ChatGPT/OpenAI identities apply to the active ChatGPT Runner form.

### Example Template: Big Bang

1. What is the Big Bang?
2. Could you please explain the Big Bang in depth?
3. Are there any other terms for the Big Bang?
4. Why is it known as the Big Bang?
5. What is the history of the Big Bang?
6. Could you please provide a timeline of the history of the Big Bang?
7. Where did the Big Bang occur?
8. Why did the Big Bang occur?
9. How did the Big Bang occur?
10. When did the Big Bang occur?
11. When did the Big Bang begin?
12. When did the Big Bang end?
13. What was the duration of the Big Bang?
14. Could you please provide a timeline of the Big Bang?
15. What occurred before the Big Bang?
16. What occurred during the Big Bang?
17. What occurred after the Big Bang?
18. What were the causes of the Big Bang?
19. What were the main events of the Big Bang?
20. What were the effects of the Big Bang?
21. What forms our understanding of the Big Bang?
22. What are the main concepts of the Big Bang?
23. What are the main theories of the Big Bang?
24. When was the Big Bang proposed?
25. Who proposed the Big Bang?
26. When was the Big Bang named?
27. What developments contributed to the naming of the Big Bang?
28. What is the history of the concept of the Big Bang?
29. Could you please provide a timeline of the history of the concept of the Big Bang?
30. What is the historiography of the Big Bang?
31. Could you please provide a timeline of the historiography of the Big Bang?
32. What is the significance of the Big Bang?
33. What is the importance of the Big Bang?
34. Could you please provide a detailed alphanumeric outline of the topics of this conversation?
35. [TIMESTAMP]

```text
[BIG BANG]

AI-GENERATED TITLE: "Big Bang Explained"

CONVERSATION ID: aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee

ASSISTANT: ChatGPT (GPT-6)

DEVELOPER: OpenAI

USER: John Blattner

MODEL: GPT-6
THINKING EFFORT: HIGH

SETTINGS

GENERAL
LANGUAGE: ENGLISH

PERSONALIZATION

CHATGPT MEMORY
ENABLE MEMORY: OFF

WRITING
REFERENCE MY WRITING STYLE: OFF

CHATGPT CHARACTERISTICS
BASE STYLE AND TONE: PROFESSIONAL
WARMTH: LESS
ENTHUSIASM: LESS
EMOJI: LESS
LAYOUT AND VISUALS: SIMPLE
HEADERS AND LISTS: MORE

CUSTOM INSTRUCTIONS
CHATGPT CUSTOM INSTRUCTIONS: NONE
NICKNAME: NONE
OCCUPATION: NONE
MORE ABOUT YOU: NONE

ADDITIONAL CHATGPT SETTINGS
FAST ANSWERS: OFF
SUGGESTED PROMPTS: OFF
REFERENCE RECORD HISTORY: OFF
WEB SEARCH: ON
CHATGPT VOICE: OFF
LIBRARY SEARCH: OFF
CONNECTOR SEARCH: OFF

TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 EST (-05:00) - RFC 2822: Thu, 01 Jan 2026 04:12:29 -0500 - ISO 8601: 2026-01-01T09:12:29Z - UNIX TIMESTAMP: 1767258749 - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?
```

GPT-6 became the active routine-workflow generation on October 8, 2026, under the owner-invoked activation authorization, with accepted Runner 3.3.0 and private Draft Runner 0.10.0-personal. John Blattner accepted both source interfaces on October 8, 2026. Runner 3.3.0 was subsequently built, packaged, installed at `/Applications/Grand Chronology Runner.app`, and verified; all 36 tests passed against its installed embedded code using synthetic state. The DMG and installed application passed strict ad-hoc signature verification; the application is not notarized. Draft Runner remains an unpackaged script. John Blattner inspected the installed Runner and updated Draft Runner, confirmed that their interfaces and saved settings appeared correct, and explicitly accepted the completed result for GPT-6 activation on October 8, 2026. The active generation tree is `GC TEXT FILES/GC GPT-6`, containing the eleven previously transitioned workbooks. GPT-5.6 closeout remains accepted and closed; retaining GPT-5.6 Sol as a selectable model does not reopen that cohort. No new-session, exporter, workbook, SQLite, Git, or archival-accession authority follows from this activation.

Historical release record: the owner-authorized Runner `3.2.0` source revision (October 1, 2026) uses the supplied October 1 settings screenshots and the approved design. Source validation is complete, and John Blattner accepted the source interface, including the completed-button color, on October 1, 2026. The source phase is complete. Under separate authorization, the 3.2.0 application and DMG were built and validated across October 1–2, 2026. Runner 3.2.0 was installed from the verified DMG on October 2, 2026; installed version, complete file contents, and strict signature verification passed. The application was not launched during installation. On October 2, 2026, John Blattner confirmed that the installed application displays his saved settings and updated interface correctly, completing owner acceptance. The DMG application also passes strict signature verification. The repository build copy retains the documented macOS metadata-related signature limitation. The previously accepted 3.1.0 application was built on September 26 and installed on September 27, 2026.

The completed revision folder was moved and verified on October 2, 2026, at [GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01>). Its contents are immutable historical evidence; continuing Runner maintenance remains in `GC APPS/GC RUNNER`.

Assistant and Developer remain visible in their existing positions as single-option, preselected radio buttons for `ChatGPT` and `OpenAI`. Prompt #35 enforces those identities independently of saved legacy values. The Assistant line retains the selected model in parentheses, matching the separate `MODEL` line. User remains editable. `MODEL` and `THINKING EFFORT` appear after the identity fields and before `SETTINGS`; they describe composer selections. `GENERAL` contains only `LANGUAGE`, which records the app UI language. `PERSONALIZATION` contains these groups, in order:

1. `CHATGPT MEMORY`: `ENABLE MEMORY`.
2. `WRITING`: `REFERENCE MY WRITING STYLE`.
3. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `EMOJI`, `LAYOUT AND VISUALS`, `HEADERS AND LISTS`.
4. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
5. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `SUGGESTED PROMPTS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`.

Runner 3.3.0 preserves the accepted interface conventions: radio buttons, uppercase setting labels, the original None/Custom text controls, two-column layout, and existing navigation. Prompt #35 uses uppercase labels and recognized setting values; model names and custom text retain their capitalization. Higher Intelligence and Canvas are absent from the observed Plus settings and are omitted, not recorded as OFF. The former INTELLIGENCE, ABOUT YOU, RECORD MODE, and ADVANCED groupings are retired from this standard form. Appearance and Pets remain supported pages but are excluded by scope; Account settings are also excluded. Memory summary / Manage is an action, not a toggle.

Enable Dictation is on the separate Voice settings page in the October 1 evidence. That page is excluded from the standard Runner form and new Prompt #35 output. The existing `CHATGPT VOICE` toggle under Additional ChatGPT Settings remains included. Codex custom instructions and both reference-photo controls are excluded; `MORE ABOUT YOU` remains supported and is visible in the October 8 evidence. The approved October 8 presets apply only to fresh state, Hard reset, and missing fields; existing supported selections remain unchanged. Screenshot custom instructions and profile text are not imported as defaults.

The saved `assistant_name`, `developer_name`, and `enable_dictation` values are retained exactly as inactive compatibility data through loading, unrelated edits, ordinary saves, and Reset progress. They do not control the current identities or produce a dictation metadata line. Hard reset deliberately clears retained data and restores defaults. The revised order and LAYOUT AND VISUALS field apply prospectively to Runner 3.3.0 and Draft Runner 0.10.0-personal; earlier session records remain unchanged. Draft Runner also adopts the fixed identity controls, inactive dictation preservation, and completed-button color introduced in Runner 3.2.0, while retaining its six-prompt profile and fixed Notes.

Session-specific values are manually recorded; Assistant and Developer are fixed. Runner 3.3.0 and Draft Runner 0.10.0-personal offer only GPT-5.6 Sol and GPT-6 (preset). Thinking effort offers Instant, Medium, and High (preset). Language retains the owner-selected subset Auto-detect and English (preset), not the complete ChatGPT language catalog. Base style and tone offers Default, Professional (preset), Friendly, Candid, Quirky, Efficient, and Cynical. Warmth, Enthusiasm, Emoji, and Headers and lists offer More, Default, and Less; their presets are Less, Less, Less, and More, respectively. Layout and visuals offers Default and Simple (preset). Web search defaults to On; other supported toggles default to Off. Text inclusion remains None (preset) or Custom with empty initial text. These are the owner's preferred application presets, not universal ChatGPT defaults. Neither application reads or changes ChatGPT settings or accesses an external service.

Saved `English (US)` and `ENGLISH (US)` migrate to `English`, emitted as `ENGLISH`. Recognized setting spellings normalize to their radio values. Unsupported model, thinking-effort, base-style, and layout values are retained exactly, with no selected radio; Copy and Mark asked for Prompt #35 show a warning until the owner selects supported values. Other prompts and navigation remain available. No model alias silently becomes a newer model. Saved GPT-5.5 and retired Nerdy selections require explicit supported replacements before copying or completing Prompt #35. The new saved field is `layout_visuals`; missing values use `SIMPLE`. Unknown language values remain intact and do not become English.

The active Runner provides only the ChatGPT session form. Legacy profile/runtime keys remain inert saved data. Historical Local Ollama metadata rules and preserved transcripts remain unchanged; they do not add a profile selector or local-runtime workflow to the Runner. The dated semantic-contract release remains unchanged. The September 8 semantic contract's General/Advanced ordering is a historical baseline; a separately authorized successor should incorporate this revision.

The example above illustrates the current schema; its values are illustrative, not a preserved historical transcript or a declaration of product defaults.

This first session about the Big Bang will serve as the initial entry in the Grand Chronology, acting as the foundation of the entire project by marking the origin of the universe. This will be followed by entries on the Planck Epoch, Grand Unification Epoch, Inflationary Epoch, Electroweak Epoch, Quark Epoch, and so on.

## HOW TO CREATE LIVE TIMESTAMPS

Beginning with Runner `3.0.0`, each Copy action for Prompt #35 generates the complete terminal timestamp line from one system-clock reading. Eastern Time is derived through `America/New_York`, including automatic daylight saving transitions. The human-readable, RFC 2822, UTC ISO 8601, and Unix fields represent the same instant at second-level precision. The existing archival marker and closing summary request remain on the final line.

Time Stamper is no longer required once you actually use the updated Runner source or application build. Older installed builds retain their previous behavior. The separately maintained private Draft Runner adopts the same copy-time timestamp workflow beginning with `0.8.0-personal`. Use the Runner’s Copy button or its copy-current-prompt shortcut outside text fields, and paste promptly. If delayed before submission, copy again and replace the unsent block. The timestamp records copying time, not submission time. Confirm that the computer clock is correct.

The preview retains an explicit copy-time placeholder. Selecting and copying preview text directly does not generate a timestamp. Generated timestamps are never saved as reusable session state or presented as live previews. Copies within the same second may legitimately agree.

This prospective change was authorized on September 24, 2026. It preserves the canonical 35-prompt protocol, metadata contract, timestamp format, historical records, and adopted ChatGPT exporter policy.

The terminal timestamp line records local Eastern Time (America/New_York) for the human-readable and RFC 2822 fields, while the ISO 8601 field records the same instant converted to UTC with a terminal `Z` at second-level precision. The `UNIX TIMESTAMP` field records seconds since the Unix Epoch.

### Historical Time Stamper configuration

Before Runner 3.0.0, the workflow used the Time Stamper Chrome extension to insert the final line manually. The following former configuration is retained as historical reference, not as a requirement for future sessions using the updated Runner.

The time-zone offset helper was configured as follows:

- During EDT (`-04:00`), set `$1 offset` to `4`.
- During EST (`-05:00`), set `$1 offset` to `5`.
- Set `$1 Format` to:

```text
Y-m-d\TH:i:s\Z
```

Character Format - Custom:

```text
\T\I\M\E\S\T\A\M\P: l, F jS, Y \a\t H:i:s T (P) - \R\F\C 2822: r - \I\S\O 8601: $1 - \U\N\I\X \T\I\M\E\S\T\A\M\P: U - [\T\I\M\E\S\T\A\M\P \A\N\D \C\H\A\T \D\E\T\A\I\L\S \R\E\C\O\R\D\E\D \F\O\R \A\R\C\H\I\V\A\L \R\E\F\E\R\E\N\C\E] - \C\o\u\l\d \y\o\u \p\l\e\a\s\e \p\r\o\v\i\d\e \a \s\u\m\m\a\r\y \o\f \t\h\i\s \c\o\n\v\e\r\s\a\t\i\o\n\?
```

The former keyboard-shortcut configuration used this address:

```text
chrome://extensions/shortcuts
```

Keyboard Shortcuts: Time Stamper

- Insert timestamp: option ⌥ + L
- Former operation: option + L created a timestamp; Enter recorded it.

## HOW TO ARCHIVE CHATGPT CONVERSATIONS

Effective August 25, 2026, the current official Chrome Web Store release of Mark Zhao / ChatGPTExporter.com is the adopted primary Grand Chronology individual-conversation Markdown exporter under a rolling-current-version policy. Version `6.10.0` was documented as current on August 25, 2026. Grand Chronology uses the current official release supplied through Chrome's update process; older versions are historical references, not available operating alternatives. Routine updates do not require separate requalification. Availability of a release does not establish preservation fidelity or acceptance of its output.

**Status: ADOPTED — EACH OPERATION REQUIRES SEPARATE OWNER AUTHORIZATION**

The adopted exporter version and settings policies are documented in:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC MARK ZHAO CHATGPT EXPORTER ROLLING-CURRENT-VERSION OWNER DECISION - 2026-08-24.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC MARK ZHAO EXPORT SETTINGS OWNER DECISION - 2026-08-25.md`

The fixed-version `6.8.1` adoption remains historical evidence in `GC ARCHIVE/GC 2026/GC MARK ZHAO CHATGPT EXPORTER ADOPTION DECISION - 2026-07-29.md`. All existing archival records remain unchanged.

Adoption does not itself authorize installation, activation, browser operation, ChatGPT access, any production export, transcript placement, spreadsheet work, or SQLite-index work. Each operational phase requires separate owner authorization. Eligibility, adoption, installation, activation, and operational use are distinct states.

GPT-5.6 is the exporter transition boundary. Beginning with GPT-5.6, the exact current official Chrome Web Store release of Mark Zhao is the default exporter for a separately authorized Grand Chronology preservation export. Earlier model generations retain their historical exporter and filename conventions unless a future universal conversion receives separate owner authorization. Existing Mark tests, pilots, and regression outputs are inactive historical evidence and are not official preservation exports.

For an accepted Mark export in GPT-5.6 or a subsequent generation, preserve the exact filename emitted by the authorized workflow from download through active placement. Do not reconstruct, normalize, retimestamp, slugify, or rename it. Record that exact filename in the applicable workbook. A filename collision, source-conversation or branch ambiguity, active-directory mismatch, incomplete direct review, or uncertain repository identity is a mandatory stop condition.

### Simplified preservation workflow

Routine preservation uses ordinary human-readable validation rather than a per-export JSON package, checksum manifest, network summary, regression matrix, technical checklist, or separate event directory. This simplification applies whether John Blattner or Codex performs an authorized operational step. It does not waive raw-byte preservation, exact filename retention, direct human source comparison, failure preservation, destination collision review, workbook validation, or transcript immutability.

Distinguish owner attestations from Codex's independent observations. Apply the operator-authority requirements below.

### August 25, 2026, six-source workflow — completed

Status: `COMPLETE — CLOSED AUGUST 27, 2026; NO CONTINUING OPERATIONAL AUTHORITY`.

Authorization `GC-MZ610-OWNER-OPERATED-PRESERVATION-WORKFLOW-AUTHORIZATION-2026-08-25-01` completed all six exports, John Blattner's direct source comparisons and placements, and Codex's read-only transcript and workbook confirmations. The preserved sources, in completed workflow order, are:

| Source | Conversation ID | Preserved classification and counts |
|---|---|---|
| Battle of Cowpens Overview | `6a80b9de-d564-83ea-9c2a-c638c52aeea4` | Draft; 7 user prompts / 7 assistant responses |
| Battle of Guilford Court House | `6a80bd28-9cac-83ea-898d-4aaa9ff42b15` | Draft; 6 / 6 |
| Battle of the Chesapeake | `6a80c107-7f44-83ea-889e-19c8ab05f1f1` | Draft; 6 / 6 |
| Siege of Yorktown | `6a80c4c6-f560-83ea-acb4-3f9987bf5493` | Draft; 6 / 6 |
| Musilanguage Explanation | `6a808e29-ea7c-83ea-9ef6-c5e925634792` | Protocol-conforming official music session; 35 / 35 |
| Proto-music Explanation | `6a830f9d-d004-83ea-826b-381a92cd02dd` | Protocol-conforming official music session; 35 / 35 |

The four drafts are preserved in `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS`; the two music sessions are preserved in `GC TEXT FILES/GC GPT-5.6/GC MUSIC`. Their raw Markdown and exact exporter-emitted filenames are immutable. The confirmed workbook records are rows 14–17 of `GC DRAFTS.xlsx`, sheet `Sheet 1 - GRAND CHRONOLOGY - DR`, and rows 4–5 of `GC MUSIC.xlsx`, sheet `Sheet 1 - GRAND CHRONOLOGY - MU`, in their respective directories. These are completed records, not placeholders.

The archived workflow decision is `GC ARCHIVE/GC 2026/GC MARK ZHAO OWNER-OPERATED STAGING PRESERVATION WORKFLOW DECISION - 2026-08-25.md`. The staging closure and source-specific disposition below remain binding; this completed authorization cannot be resumed.

### Completed four-record GPT-5.6 transition

The exact four-record, manifest-bound exception to ordinary transcript immutability completed on August 2, 2026, under Authorization ID `GC-GPT56-MZ681-CONSOLIDATED-COMPLETION-2026-08-02-PHASE4D`. Its central evidence is `GC ARCHIVE/GC 2026/GC GPT-5.6 MARK ZHAO TRANSITION EVENT MANIFEST - 2026-08-02.json`, and its consolidated transition commit is `bf24be85734c7bfa437348d6609c83e95f35ef6b`. The exception is closed, must not be reused or expanded, and does not authorize replacement of any other transcript or any future exporter, workbook, placement, or SQLite operation. Ordinary transcript immutability remains controlling.

| Order | Replaced Superpower source path | Conversation ID | Superpower archive path | Active Mark successor directory | Classification |
|---:|---|---|---|---|---|
| 1 | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/2026-7-11 15-15-47-Big_Bang_Explanation.md` | `6a529656-9908-83ea-9cc3-b15ee3efdb05` | `GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC COSMOLOGY/2026-7-11 15-15-47-Big_Bang_Explanation.md` | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY` | Official |
| 2 | `GC TEXT FILES/GC GPT-5.6/GC MUSIC/2026-7-17 22-20-4-Musical_Protolanguage_Theory.md` | `6a5ae2cb-6884-83ea-963a-30f9786df86b` | `GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC MUSIC/2026-7-17 22-20-4-Musical_Protolanguage_Theory.md` | `GC TEXT FILES/GC GPT-5.6/GC MUSIC` | Official |
| 3 | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/2026-7-16 14-53-4-Planck_Epoch_Explanation.md` | `6a592882-c6d4-83ea-8f4e-9676cbe94212` | `GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC COSMOLOGY/2026-7-16 14-53-4-Planck_Epoch_Explanation.md` | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY` | Official |
| 4 | `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md` | `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908` | `GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md` | `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS` | Draft |

The exceptional Git validator remains fail-closed and is reserved for auditing the completed transition. It consumed the separately authorized central four-entry manifest and proved the exact base revision and `main` target, owner authorization, the listed source and destination relationships, byte counts and SHA-256 values, byte-identical archived originals, exact workflow-emitted Mark filenames, source conversation and branch identity, the owner-authored changes to the four fixed pre-existing filename cells, completed direct fidelity review, one consolidated four-entry transition commit, complete events, and a valid local SQLite catalog. John Blattner performed the four filename edits in one manual Excel session using ordinary Excel saves; Codex validated but did not author any workbook change. Validation compares workbook semantics rather than raw ZIP packaging, XML serialization, shared-string indexes, relationship identifiers, or numeric style identifiers. The four filename values were the only permitted logical cell changes. Effective styles, formulas, Notes headers, Notes cells, Notes values, schemas, sheet identities and structure, relationships, and all unrelated logical workbook content remained unchanged; no Notes field was added. Whole-file before and after workbook SHA-256 values remain manifest evidence but need not match. SQLite acceptance depended on `PRAGMA integrity_check`, an active-session population of exactly 432, and complete path/checksum agreement with the source transcripts rather than a whole-file database SHA-256. Any collision, unlisted or escaping path, symlink, case-only ambiguity, mode-only change, checksum mismatch, unrelated change, incomplete event, semantic workbook discrepancy, SQLite disagreement, additional transition commit, or missing proof fails an audit. Ordinary immutability remains controlling for every current and future transcript operation.

### Exporter identity and rolling-current version boundary

For any later authorized operation:

1. Use only the current official Chrome Web Store release of Mark Zhao / ChatGPTExporter.com. Older versions are not available operating alternatives.
2. Install only from the official authorized Chrome Web Store distribution with extension ID `ilmdofdhpnhffldihboadndccenlnfll`.
3. Do not sideload, load unpacked source, use an unofficial mirror, or substitute a similarly named extension.
4. Confirm before every operation the exact installed version, identity, official distribution, permissions, disclosures, account and payment requirements, relevant interface state, required settings, output behavior, and filename behavior. Ordinary confirmation in the private Codex task is sufficient unless a later authorization requires a more elaborate record.
5. Stop if identity or official-distribution verification fails, or if permissions, disclosures, account requirements, payment requirements, cloud or remote-processing behavior, relevant interface behavior, network behavior, output format, filename behavior, or visible-conversation fidelity differs materially from the approved operating boundary.
6. Do not create an exporter account, accept a trial, subscribe, pay, grant OAuth, or enable synchronization.
7. Routine updates do not require a separate audit, regression export, decision record, or version approval, and do not by themselves suspend the rolling-current policy. Confirming the installed version during an authorized export provides traceability; it does not require an independent verification exercise for each update. Evaluate substantive changes when they affect the intended workflow or output, and retain the required source comparison before acceptance.

### Dedicated browser environment

Use a dedicated local, nonsynchronized Grand Chronology Chrome profile containing no unrelated extensions. Keep the exporter disabled except during one authorized export event. Do not use the profile for ordinary browsing, email, vendor accounts, or external citation navigation. Keep unrelated ChatGPT conversations closed, do not create a public share link, and do not open external citation links during export or review.

The browser must ask where each download should be saved. The exact staging root must be separately approved before first operational use and must be an ordinary local directory, not a symbolic link, outside the repository and `GC TEXT FILES`, and not synchronized to a cloud service.

John Blattner's current export-staging folder is `/Users/john-blattner/GC EXPORT STAGER`. Its role in review, accepted transcript placement, and subsequent Excel workbook updates is described in [Current export-staging folder](USER_GUIDE.md#current-export-staging-folder). Identifying this folder grants no authority for an export, placement, workbook update, or other operational step; the existing authorization and preservation requirements remain controlling.

### Browser-operator and Computer Use boundary

John Blattner or Codex may inspect or control Chrome, ChatGPT, or the exporter, place accepted new transcripts, and edit specified workbook entries when the applicable owner task authorization covers those actions. Any narrower task-specific operator assignment controls. John remains responsible for mandatory direct human source comparison.

Follow applicable tool instructions and ordinary safe interaction practices within the authorized scope. An inspection or export request does not authorize sending messages, editing the source conversation, regeneration, or branch changes. Exporter, human-review, failure-handling, and archival-preservation requirements remain in force.

These current operator assignments govern where earlier archived assignments differ; see the [operator-policy decision of August 30, 2026](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC STOP-009 OPERATIONAL RESTRICTIONS WITHDRAWAL OWNER DECISION - 2026-08-30.md>). This policy grants no operational authority, guarantees neither tool availability nor successful operation, and does not revive terminated or completed authorizations.

### Exact exporter settings

The table records the current preferred configuration as an evolving baseline. Preserve its intended functions as the extension evolves, and update the active guidance when substantive changes warrant it. Cosmetic interface changes do not require a new settings decision.

| Setting or function | Required value |
|---|---|
| Show / Hide Export Buttons | On |
| Auto-close Selector After Export | On |
| Filename option | `{Timestamp}-{Custom Part}-{Conversation Title}` |
| Custom Part | `ChatGPT` |
| Browser download handling | Ask where each file should be saved |
| Conversation scope | Current open conversation only |
| Output format | Markdown only |
| User messages | Include all visible user messages |
| Assistant messages | Include all visible assistant messages |
| Selected-message mode | Off / not used |
| Assistant-only mode | Off / not used |
| Folder, project, date-range, bulk, or export-all mode | Off / not used |
| Explicit role labels | On when configurable |
| User role label | `Prompt` |
| Assistant role label | `Response` |
| Model name | On |
| Content Title | On |
| User Info — Name | On; `John Blattner` |
| User Info — Email | Off |
| Date & Time | `All` |
| Date order | `Year/Month/Day` |
| Time format | `24h` |
| Message Timestamps | On |
| Conversation link | On |
| Web sources | On |
| Deep Research references | On when applicable and available |
| Thought Process, reasoning, analysis, or hidden process | Off |
| Copy to Clipboard | Off |
| PDF and all parallel formats | Off / not used |
| Cloud, synchronization, upload, Drive, remote conversion, or public sharing | Off / not used |
| External link opening | Prohibited |
| Conversations per operation | Exactly one |

Effective October 13, 2026, the preferred configuration explicitly includes Model name: On, User role label: `Prompt`, and Assistant role label: `Response`. Exporter-generated model names are supplementary metadata; they do not independently authenticate the model or replace the actual settings recorded in Prompt #35. These additions preserve all other settings and do not establish export fidelity or change the unresolved disposition of the affected 6.13.0 staged exports.

Review missing, renamed, moved, combined, or new controls in proportion to their substantive effects on preservation, attribution, privacy, and output. A clear equivalent control may be used within the authorized operation without stopping solely because its label or location changed. Investigate uncertain effects before relying on the control; stop the affected operation when a material uncertainty remains unresolved or the intended preservation requirements cannot be met. This flexibility does not waive source comparison, authorize new external transmission, or accept defective output.

The exporter setting `Year/Month/Day` governs the exporter-generated Date & Time presentation. It does not replace the canonical Prompt #35 timestamp, the workbook Date value in `YYYY-MM-DD` format, or the workbook ISO 8601 value. The `{Timestamp}` filename component must be treated as exporter-supplied metadata whose exact semantics and rendered form are confirmed from the actual output. Preserve the complete workflow-emitted filename exactly; do not reconstruct it from Prompt #35, workbook metadata, or an assumed date separator.

### Authorized preservation sequence

When an owner authorization permits operation, John Blattner or Codex performs the authorized browser, exporter, new-transcript placement, and workbook-editing steps. John retains mandatory direct human source comparison; any narrower task-specific operator assignment remains controlling:

1. Confirm the exact conversation title, full private conversation ID, intended classification, expected user/assistant counts, and intended active path.
2. Confirm the source session is complete to the intended extent, including Prompt #35 and the final summary for an official session or the declared final exchange for an intentionally abbreviated draft.
3. Verify the dedicated profile, exact extension identity and version, permission baseline, disclosures, and settings.
4. Open exactly one intended private conversation without editing, regenerating, branching, renaming, sharing, archiving, or deleting it.
5. Enable Mark Zhao only for the authorized operation.
6. Export exactly one Markdown file to the approved current-export staging directory.
7. Wait for download completion, then disable the extension immediately and confirm disablement in the private Codex task.
8. Codex identifies exactly one newly added regular `.md` file, confirms that it is not a symbolic link, preserves the exporter-supplied filename, and checks for exact or case-only staged and final collisions.
9. Codex inspects the staged raw Markdown read-only for source identity, expected counts, role order, first and final exchanges, response interiors, Prompt #35 or draft-final completeness, complex content, visible citations and links, unresolved internal tokens, hidden-process leakage, duplication, reordering, and cross-conversation content.
10. Codex reports `ACCEPTABLE FOR OWNER SOURCE COMPARISON` or `NOT ACCEPTABLE — OWNER DISPOSITION REQUIRED` in ordinary prose; it does not create a routine technical evidence file.
11. John conducts the direct human review described below while the exporter remains disabled and reports whether the comparison passes.
12. Codex classifies the source, identifies the exact final directory, and confirms that no exact or case-only destination collision exists.
13. John or Codex, as authorized, places only an accepted new file under its exact workflow-emitted filename without editing or renaming it.
14. Codex confirms the placed file read-only, applies and verifies `uchg` under the standing filesystem-protection rule, and confirms that its bytes remain unchanged. The transcript is immutable from placement; flag failures remain an outstanding protection step.
15. Codex identifies the workbook, sheet, row, schema, formatting, and exact transcript-supported values; John or Codex, as authorized, edits and saves only the approved entries; Codex validates the saved workbook read-only.
16. Do not proceed to the next authorized source until placement and workbook validation are complete.
17. Perform SQLite or Git work only under a later separate authorization.

### Mandatory direct human review

Compare the staged Markdown directly with the visible source conversation. File creation, turn counts, correct first and final text, complete Prompt #35, or a complete final summary is not sufficient by itself.

For every export:

- match title and full conversation ID between the source and embedded Markdown link;
- compare the complete first user message and complete final assistant response;
- confirm role counts, order, attribution, and legitimate consecutive assistant fragments;
- compare the opening and ending paragraph of every assistant response;
- compare at least one distinctive interior anchor from approximately the middle of every assistant response;
- compare the five longest or structurally densest responses paragraph by paragraph;
- compare Prompt #35 and the final summary literally for an official session;
- compare the declared final metadata-summary exchange for an intentionally abbreviated draft;
- verify visible citation groups, source labels, and link targets without opening external links;
- verify lists, tables, quotations, code, mathematics, Unicode, punctuation, and long-response interior content;
- reject unresolved internal `turn...` reference tokens, hidden system/tool/reasoning content, unintended branches, duplication, reordering, and cross-conversation content.

Any anomaly or reviewer uncertainty requires expanded review of every paragraph and complex element in the affected response. The Grand Chronology Verifier remains entirely optional and advisory; it is not required and does not prove visible-content completeness or official status.

### Failure, repeat, fallback, and suspension rules

Keep every failed, questionable, incomplete, or unresolved exporter output outside `GC TEXT FILES`. Do not correct raw output in place, update a spreadsheet or SQLite index for it, overwrite it with a repeat, or use it to replace an existing transcript.

A routine passing export must not be repeated. A failed, interrupted, materially discrepant, or ambiguous first export remains unchanged in staging and may be repeated only after John Blattner provides an explicit disposition. Preserve every output under its exact exporter-emitted filename. A first failure followed by an apparent pass requires owner disposition before placement.

Pionxzh version `2.32.3` is the approved fallback candidate, but it and Tampermonkey must not be installed, activated, or used without a separate owner decision. Mark Zhao failure or unavailability does not activate the fallback automatically.

Superpower ChatGPT version `8.3.0` must not be used for Grand Chronology preservation exports. No Superpower version may be substituted without new controlled evidence and a new owner decision. Existing Superpower records and Verifier compatibility remain unchanged historical evidence.

Suspend Mark Zhao operation after a material ChatGPT-interface change, permission or disclosure change, identity or official-distribution mismatch, new account or payment requirement, unexpected cloud, network, output, filename, or remote-conversion behavior, source uncertainty, or mandatory review failure. A routine version-number change alone is not a suspension trigger. Leave staged and archived files unchanged, keep unresolved output outside transcript folders, document the trigger additively, and do not activate a fallback automatically.

### Completed staging-root archival movement

The former staging root is preserved at `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC MARK ZHAO PRODUCTION STAGING` as immutable historical evidence, not an active staging directory. Its contents, filenames, and relative structure remain unchanged; directory modification times changed during relocation and were not restored. The retired root `PLANS.md` is preserved at `GC ARCHIVE/GC 2026/GC MARK ZHAO 6.10.0 REGRESSION AND SOURCE-QUALIFICATION ROADMAP - 2026-08-25.md`; no replacement root roadmap was created.

The former external location `/Users/john-blattner/GC MARK ZHAO PRODUCTION STAGING` is inactive. Do not recreate it, reuse the archived tree, repeat accepted exports, or resume the completed authorization. Historical path references remain unchanged and identify the archived material. Future operations require separate owner authorization and a separately approved ordinary local staging directory outside the repository and `GC TEXT FILES`. SQLite and Git were not operated under the six-source workflow and remain separate, deferred stages.

### Preserved source-specific disposition

`Battle of Cowpens Overview` is the 7/7 GPT-5.6 draft identified in the completed six-source table. Preserve its conversation without further modification and retain its accepted transcript in the originally intended `GC SUPPLEMENTARY MATERIALS/GC DRAFTS` slot. It is not a canonical six-prompt exemplar, an official 35-prompt session, or an exporter failure.

Its workbook entry and complete approved note are confirmed. Preserve the note's original Prompt #35 wording, chronological account, separately identified timestamps at supported precision, and paragraph structure. The archival note supplement and original disposition record remain unchanged; completed note work grants no authority to revise those records or the preserved transcript.

## ARCHIVED OPENAI EXPORT STAGER

Effective July 28, 2026, active development and operational use of Grand Chronology OpenAI Export Stager version `1.0.1-phase5` ceased by owner decision.

- `development_status: CEASED`
- `operational_status: INACTIVE`

The complete application directory is preserved as an unchanged historical snapshot at:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI EXPORT STAGER`

The cessation decision does not invalidate or alter the preserved development, testing, validation, adoption, or operational-use records. Those records document the Stager's historical development and bounded use; they do not make the archived program an active Grand Chronology workflow or authorize its execution. The archived Stager is not used for current session export, archival placement, spreadsheet work, or index work.

## GRAND CHRONOLOGY APPLICATIONS

Application source code is not embedded in this guidelines file. The canonical source for each active Grand Chronology application is maintained in `GC APPS`, with app-specific documentation, changelogs, and builders kept beside the relevant application. Ceased application snapshots are preserved under `GC ARCHIVE`; the owner-designated private Draft Runner remains outside the official application stack.

This file defines the Grand Chronology methodology and operating contract. If application implementation details change, update the relevant application source and app documentation first, then update this guidelines file only when the methodology, required workflow, or canonical commands change.

A source-code-heavy snapshot of this guidelines file is archived for historical traceability at:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC_GUIDELINES_WITH_EMBEDDED_APP_SOURCE_2026-04-27.md`

### Grand Chronology Template Generator

Purpose: reference helper for generating the fixed 35-prompt list and Prompt #35 metadata template.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/grand_chronology.py`

Status: historical/reference helper. The active session workflow is handled by the Grand Chronology Runner.

### Grand Chronology Runner

Purpose: generate and guide the canonical 35-prompt workflow for official Grand Chronology sessions, including the required prompt sequence and Prompt #35 timestamp/metadata preparation.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/CHANGELOG.md`

Current GUI builder:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER`

Recommended command from repository root:

```bash
python3 "GC APPS/GC RUNNER/gc_runner.py"
```

### Grand Chronology Draft Runner

Private purpose: guide an intentionally abbreviated draft sequence containing canonical Prompts #1, #2, #14, #30, #31, and #35. It remains a personal, nonofficial tool, does not amend the canonical 35-prompt protocol, and produces only intentional drafts.

Owner-designated active private source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/CHANGELOG.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/AGENTS.md`

The Draft Runner may be maintained only with explicit owner authorization. It keeps a separate personal state file, cannot use the official Runner state path, performs no ChatGPT or external-service operation, and remains unpackaged unless a later owner authorization establishes a separate packaging workflow.

Recommended launch command:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 "GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/gc_draft_runner.py"
```

### Archived Grand Chronology OpenAI Export Stager

Historical purpose: locally inspect an explicitly supplied official OpenAI export ZIP, select exactly one conversation by exact conversation ID across all shards, and create a deterministic technical-fidelity evidence package for later human review.

Status:

- Version: `1.0.1-phase5`
- Development: `CEASED`
- Operations: `INACTIVE`

Preserved source and documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI EXPORT STAGER`

The archived directory preserves the application source, tests, schemas, release identity, and internal documentation as they existed when development and operational use ceased. It is historical evidence rather than an active application or current export method.

### Grand Chronology Verifier

Optional purpose: analyze Grand Chronology Markdown exports for required structure, prompt/response alternation, canonical prompt stems, Prompt #35 identity metadata, timestamp convention status, timestamp consistency, and protocol indicators. A present `CONVERSATION ID` is validated as a canonical UUID. When a Mark Zhao header UUID and Prompt #35 value are both directly available, a mismatch is reported as an advisory discrepancy. Absence of the newer field in an immutable historical transcript does not by itself alter classification, metadata quality, or document-level status.

Status: entirely optional and advisory. A Verifier result describes how a selected file compares with the application's current rules. It does not determine official status, supersede the canonical methodology, or replace review of the session record. No Grand Chronology workflow requires the application to be run.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/gc_verifier.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/CHANGELOG.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/USER_GUIDE.md`

Current GUI builder:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/GC VERIFIER BUILDER`

Preserved historical Verifier material:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/docs/Old Builds and Builders`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/docs/GC AI`

Optional launch command from the Verifier directory:

```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER"
python3 gc_verifier.py
```

### Grand Chronology NLP

Purpose: provide local retrieval and question-answering over selected Grand Chronology Markdown transcripts, with grounded answers and source citations.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/gc_nlp.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/CHANGELOG.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/USER_GUIDE.md`

Environment setup from repository root:

```bash
mamba env create -f "GC APPS/GC NLP/environment.yml"
mamba activate gc-nlp
```

Recommended command from repository root:

```bash
python3 "GC APPS/GC NLP/gc_nlp.py"
```

### Grand Chronology MCP Server

Purpose: provide read-only Model Context Protocol access to the Grand Chronology SQLite index, archive metadata, search results, timestamp-audit summaries, duplicate checks, bounded transcript excerpts, and optional Verifier-backed Markdown transcript summaries.

Canonical source:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/run_gc_mcp_server.py`

Supporting documentation:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/README.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/CHANGELOG.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC MCP SERVER/USER_GUIDE.md`

Recommended command from repository root:

```bash
python3 "GC APPS/GC MCP SERVER/run_gc_mcp_server.py" --help
```

### Source-Code Policy

1. Do not embed full application source code in this guidelines file.
2. Keep active application source code in the relevant `GC APPS` application directory. The owner-designated private Draft Runner remains separate from the official application stack at its documented active path.
3. Keep build scripts in the relevant application builder directory.
4. Preserve historical source snapshots through archive files rather than active methodology documentation.
5. Update this guidelines file only for workflow, methodology, canonical path, validation-contract, or high-level project-provenance changes.

## EXAMPLES OF VARIATIONS IN METHODOLOGIES OF HISTORIOGRAPHICAL PERIODIZATION

Variations in how time periods are interpreted, classified, and studied across different schools of thought.

Examples:

- “Dark Ages” across historic and cosmic timelines:
  - Cosmic Dark Ages (~380,000 - 100 million years after the Big Bang)
  - Greek Dark Ages (~1200-800 BCE)
  - Dark Ages (also known as the Early Middle Ages, ~476-1000 CE)
  - Dark Era (~1020 years into the future), etc.
- Classification of ancient civilizations in religious and secular historiography:
  - Four Great Ancient Civilizations (Ancient Egypt, Mesopotamia, Indus Valley, Ancient China)
  - Four Empires of Mesopotamia (Sumerian, Akkadian, Babylonian, Assyrian)
  - Four Kingdoms of Daniel (Babylonian, Medo-Persian, Greek, Roman)
- Time periods related to specific domains or topics:
  - Jazz Age (1920s-1930s)
  - British Invasion (1960s)
  - Album Era (1960s-2000s)
- Time periods related to specific fields of study:
  - Scientific Revolution (1543-1687)
  - November Revolution (1974)
  - Golden Age of Cosmology (1992-present), etc.
- Eras defined by distinct historiographical frameworks or periodization methods:
  - Six Ages of the World (Saint Augustine of Hippo, ~413–426 CE)
  - Vaticinium Eliae (the Prophecy of Elijah, 7th-8th century CE)
  - Three Eras - (Joachim of Fiore, 1190s CE), etc.

## CONCLUSION

The Grand Chronology is meant to be a comprehensive archival project that spans the entire history of the universe – encompassing its origins, the development of life, human history, and speculative futures. From the Big Bang through the distant cosmic future, the Grand Chronology will contribute to a continually expanding tapestry of knowledge and data.

This project not only aims to preserve and categorize vast amounts of information, but also to inspire new insights into how these events are interrelated. The Grand Chronology is more than a static record of the past and future – it is a living document, evolving with the discoveries of today and the possibilities of tomorrow.

The Grand Chronology and the ChatGPT sessions archived within it capture a snapshot of the research process during the formative years of the AI Revolution and the Intelligence Age. This template can be employed in educational and pedagogical settings for the research or exploration of time periods, events, concepts, places, organizations, fields, objects, and other subjects of inquiry. Additionally, this method could serve as a preventive tool in plagiarism detection, as many of the template’s questions align with those frequently asked by students to chatbots or search engines.

The Grand Chronology is not meant to be a creation myth or authoritative historiographical claim. This project seeks the concerted effort to develop a cosmological time scale on par with geological stratigraphy. Between the final quarter of the twentieth century and the first quarter of the twenty-first century, disciplines like Big History and Cosmic Evolution have emerged to ponder events well before the written record. Through interdisciplinary studies, these attempts to define, categorize, and catalog the far-distant past are increasingly being taken seriously by scholars of the humanities and academic historians. Simultaneously, recent advancements in artificial intelligence and machine learning (of which the Grand Chronology is in part a product) render the far future not merely speculative but imminent and at our very doorsteps. Through its structured methodology and commitment to rigor, this project will serve as an enduring resource for future generations. These sessions will foster a reflection on the totality of time and space while continuously building upon the foundation of human knowledge as it has existed for millennia. Ultimately, this exploration into the periodization of everything seeks to push the boundaries of historical inquiry and challenges the frontiers of human understanding.

John Blattner. April 2026.

Ocean Gate, Berkeley Township, Ocean County. New Jersey, United States of America, North America, Earth, Solar System, Milky Way Galaxy, Local Group, Virgo Supercluster, Laniakea Supercluster, Observable Universe.
