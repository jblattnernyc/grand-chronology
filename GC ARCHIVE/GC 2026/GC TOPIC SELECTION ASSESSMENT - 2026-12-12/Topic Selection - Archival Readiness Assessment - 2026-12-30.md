# Topic Selection Assessment · Archival readiness

**December 30, 2026 · Active workspace · For John Blattner’s review**

## Decision summary

John accepted the final Directed 7 materials and concluded Stage 7. **Keep the workspace active pending a decision on disclosure and reference preservation.** The file inventory appears suitable for preservation as a unit. A move today would break 443 local links, including six in the two accepted operating documents. The workspace also contains material described as private during the experiments. There is no accepted closeout inventory or authority to move this folder.

I recommend preserving the evidence byte for byte, adding a separate navigation guide under later authorization and deciding whether the complete package is suitable for eventual public access. The guide would preserve a way to find the targets while leaving historical links unchanged. If direct navigation from the original pages is required, resolve that requirement before closeout.

[Inventory](#inventory) · [Historical evidence](#historical-evidence) · [Reference audit](#reference-audit) · [Disclosure review](#disclosure-review) · [Using Directed 7 after accession](#using-directed-7-after-accession) · [Proposed sequence](#proposed-sequence)

## Scope and authority

The assessment used the active folder `GC TOPIC SELECTION ASSESSMENT - 2026-12-12` as its base. The inventory precedes the three authorized status updates and this report. All relocation tests were simulations. No source correction, external account access, application execution, workbook change, index operation, flag change, move or Git operation was part of the assessment.

The governing provisions are the repository’s `GC_GUIDELINES.md` sections on active project workspaces, archival accession and filesystem protection of preserved records, together with root `AGENTS.md` under “Directory and File Policy,” “Git Repository Policy” and “Definition of Done (Project-Workspace Accession).” The [local instructions](AGENTS.md), [workspace overview](README.md) and [roadmap](PLANS.md) record the owner’s narrower scope. Repository paths in code formatting below start at the Grand Chronology root unless described as relative.

The finite assessment can eventually enter the append-only historical archive. Stage completion, workspace closeout, accession and public release are separate decisions. The active development path is ineligible for Git staging. The official 35-prompt protocol continues unchanged. Neither withdrawn proposal authorizes publication of procedure changes in root documentation.

## Inventory

| Original files | Count | Bytes | Preservation purpose |
|---|---:|---:|---|
| Markdown | 98 | 3,632,894 | 27 planning exports and 71 documents |
| HTML | 3 | 348,595 | Presentation editions of assessments |
| SVG | 28 | 138,726 | Figures |
| Mermaid source | 13 | 4,010 | Diagram definitions |
| **Total** | **142** | **4,124,225** | **101 at top level and 41 in assets** |

All files were regular, nonempty and readable as UTF-8. No identical file digests, extra hard links, symbolic links, special files, hidden debris, nested repositories, dependencies, caches, temporary outputs, application bundles or disk images were found. No relative paths collided after Unicode NFC normalization and case folding. No file carried the user immutable flag (`uchg`), consistent with an active workspace.

The pre-review SHA-256 inventory fingerprint was `e9b598dcd962c0afca03fe398890f37b1fbfd6e5aa741f10410619f53e5a7e5f`. It hashes UTF-8 lines made from each lowercase SHA-256 file digest, two spaces, its workspace-relative path and LF, in Python pathlib sort order. This fingerprint describes the starting bytes only. The three status edits and one new Markdown report bring the working set to 143 files. A final per-file manifest must reflect any later approved additions.

The simulated 2026 destination was `GC ARCHIVE/GC 2026/GC TOPIC SELECTION ASSESSMENT - 2026-12-12`. The inspected directories were real and on the same volume. No exact or normalized case-insensitive destination collision appeared. The longest projected original path measured 223 UTF-8 bytes. The accession year controls the destination even if it differs from the year in the folder name. Repeat the checks then.

## Historical evidence

| Evidence | Result and preservation implications |
|---|---|
| Planning conversations | Both recommendation registers contain the 27 export names and corresponding conversation identifiers. The 27 distinct planning identities cover ten seven-pair, two nine-pair and fifteen ten-pair records, totaling 238 pairs by heading count. Attachment markers alone cannot authenticate the attached versions. |
| Selection history | One branch supplied no endorsement. The 26 final recommendations represent 19 distinct subjects. Four subjects had earlier research and 22 endorsements map to 15 Stage 6 investigations. Preserve shared recommendations, near-synonyms, branches, predictions and dated reconsiderations. |
| Official research | The [preliminary verification](<Topic Selection - Stage 6 - Preliminary Archival Verification Report - 2026-12-30.md>) and [accepted assessment](<Topic Selection - Stage 6 - Comparative Research Assessment and Stage 7 Decision Brief - 2026-12-30.md>) each contain 21 matching SHA-256 values for the 15 research exports and six workbooks. The 525 official exchanges remain outside the workspace in the research archive. The three additional workspace digests in the latter report describe earlier document states. Preserve those historical values. |
| Decision history | Retain the earlier templates, competing procedures, experimental controls, accepted analyses, both withdrawn proposals with their notices and the definitive pair. The final owner decision governs use. Earlier recommendations retain their original evidentiary value. |
| Visual editions | All 28 SVG files parsed as XML. Each of 13 Mermaid sources has an SVG peer. Two additional figures belong to Experiment 2. All 39 embedded payloads in the three HTML editions matched local assets by decoded bytes, comprising 26 SVG and 13 Mermaid instances. Keep both presentation files and source assets. |

This was a continuity check. It did not repeat the scholarly assessment, authenticate the original chats online or test interactive rendering. The HTML contains local interaction and print behavior. Static inspection found no remote fetch requirement for the embedded figures. Viewer restrictions may disable scripts. Preserve Markdown and standalone figures for access in those circumstances.

## Reference audit

**All 419 previously identified Markdown occurrences were reproduced.** They span 63 files and reach 145 distinct locations, comprising 141 files and four directories. The HTML editions add 24 occurrences in three files and reuse 13 of those destinations. The total exposure is **443 occurrences in 66 files**.

| Repository target | Markdown | HTML | Combined | Distinct locations |
|---|---:|---:|---:|---:|
| GC TEXT FILES | 204 | 19 | 223 | 114 |
| GC_GUIDELINES.md | 156 | 5 | 161 | 1 |
| GC ARCHIVE | 35 | 0 | 35 | 27 |
| USER_GUIDE.md | 11 | 0 | 11 | 1 |
| Root AGENTS.md | 8 | 0 | 8 | 1 |
| GC APPS | 5 | 0 | 5 | 1 |
| **Total** | **419** | **24** | **443** | **145** |

The 114 research-tree targets comprise 81 Markdown files, 14 text files, 15 workbooks and four directories. The HTML contribution is nine links in Experiment 0’s completed assessment, ten in Experiment 1’s completed assessment and five in its preliminary assessment.

| Local references before status updates | Within workspace or same page | Outside workspace | Total |
|---|---:|---:|---:|
| Markdown | 1,483 | 419 | 1,902 |
| HTML | 100 | 24 | 124 |
| **Total** | **1,583** | **443** | **2,026** |

Every counted path resolved in place. All 789 fragment occurrences matched explicit identifiers or normalized headings, including 127 Markdown and five HTML fragments outside the folder. Heading matching approximates renderer behavior. The scan decoded local inline Markdown destinations outside fenced examples and inspected HTML and SVG link and source attributes. Remote addresses, embedded data, prose paths and example text are outside the local navigation totals. These counts describe occurrences, including repeated links to one location. They do not measure evidentiary independence.

### Effect of moving the folder

The 1,583 internal references retain their relative geometry if the entire tree moves intact. From a top-level document, `../GC_GUIDELINES.md` currently reaches the repository root. After accession the same path would look in the archive year directory. **Zero of 443 outward occurrences resolved as written at the simulated destination.** Modeling `../../../` in place of the leading `../` reached the original targets for all 443. This calculation assumes the surrounding repository remains available. It cannot ensure that later revisions retain today's headings or wording.

The accepted Stage 6 assessment accounts for 49 of the 419. The three status documents account for 15 (README 7, PLANS 3, AGENTS 5). The four Stage 7 documents account for 13, including seven in withdrawn proposals. None of the 27 original planning exports requires an outward relative-link change.

### Recommended treatment

Preserve the original files. Under separate authority, prepare one companion reference guide inside the workspace. Index each affected source by filename and link order, record its original destination including any fragment, and give the repository-relative path and a tested route from the intended archive location. Group duplicate destinations while retaining every occurrence. Cover the HTML editions alongside Markdown. Put the six routine Directed 7 references first and link the guide from the workspace overview if authorized.

Plain repository-relative paths remain useful at either depth. Test any archive-depth links virtually before movement and again at placement. A companion leaves original clicks broken. John should explicitly accept that limitation or request a separate proposal for navigable derivative editions. Avoid blanket replacements, changes to accepted evidence, absolute machine-specific links and symbolic links. No reference changes or companion were made in this review.

## Disclosure review

**Decide whether the entire preserved folder may eventually be public before committing to an immutable destination.** The canonical main branch is public. Local placement and publication require separate authority. The word “private” describes information withheld from trial conversations and does not settle the owner’s publication preference.

Review these passages first, then check quotations and summaries in later assessments and presentation editions.

- [Experiment 2 · Intent inside the comparative trial plan](<Topic Selection Experiment 2 - Comparative Trial Plan - 2026-12-15.md#private-statement-of-research-intent>)
- [Experiment 3 · Private research intent](<Topic Selection Experiment 3 - Naming of Cosmological Epochs - Private Research Intent - 2026-12-22.md#private-statement-of-research-intent>)
- [Experiment 4 · Private statement and historical comparison](<Topic Selection Experiment 4 - Gerald Ford - Private Research Intent and Historical Comparison - 2026-12-22.md#approved-private-statement>)

The initial inventory contained 392 UUID-shaped strings in 55 files (131 distinct values), 87 ChatGPT conversation-address occurrences in 38 files (30 distinct identifiers) and ten local user-directory references in seven documents. These categories overlap. A conversation address alone does not establish public access. Review names, personal observations, conversation metadata, attachment labels and local workflow details in the exported text itself. Public readers could read the included text regardless of their access to the original chats.

A text scan for common private-key blocks, token formats, password assignments, bearer credentials, credentials in URLs and sensitive query parameters found no high-confidence credentials. No email addresses or ChatGPT share links were detected by the patterns used. Pattern checks cannot certify absence of secrets or establish consent. The scan did not attempt authentication.

Extended attribute names included Apple provenance on 142 files, access metadata on 81 and download-origin and quarantine attributes on 27 each. Origin metadata may contain URLs. Attribute names alone do not establish the contents. Preserve local metadata in place. Git cannot be relied upon to reproduce these attributes, creation times or protection flags.

If public suitability remains unresolved, retain the complete active folder pending owner direction. Do not silently remove evidence, redact originals, split the package or assume a private exception to the archive policy. Until separately authorized publication, the remote provides no backup of this active folder. Confirm local backup coverage if preservation depends on it.

## Using Directed 7 after accession

Open the [workspace overview](README.md), then the [accepted template](<Topic Selection - Stage 7 - Directed 7 - Seven-Prompt Template - 2026-12-30.md>) and [operating instructions](<Topic Selection - Stage 7 - Directed 7 - Operating Instructions - 2026-12-30.md>). Those internal routes survive a complete move. The template has one outward guidelines link and the instructions have four guidelines links and one user-guide link. These six are included in the audit above.

For ordinary use, read the fixed text and copy the prompts into a separate planning conversation. Vary only the inquiry. At prompt 5 attach the **current** repository-root `GC_GUIDELINES.md`, located manually if needed. Consult the current root `USER_GUIDE.md` for the referenced guidance. Stop after response 7. A standalone copy of this folder lacks the live guidelines dependency. Research continues under the separate official 35-prompt protocol.

At closeout, explicitly identify the accepted pair as fixed reference editions if that is John’s intention. Reading and copying from a preserved edition requires no edits. The canonical protection rule excludes maintainable blank templates. Resolve any uncertainty about the template’s classification before placement and protection. If continuing editorial maintenance is required, settle a separately authorized successor within the side project first. An accessioned folder cannot serve as an editable master. No root documentation entry or application change is needed.

## Proposed sequence

1. **Owner review.** Decide on eventual public suitability, the companion-guide approach and the fixed reference status of the accepted documents. Keep the workspace active while any material question remains.
2. **Separately authorized preparation.** If approved, build and verify the companion against all 443 occurrences and 145 destinations. Test both depths, fragment resolution, the six operational references and local access to the figures. Record any deliberate remaining limitations and preserve the originals.
3. **Separately authorized closeout.** Prepare a terminal record covering outcome, owner decisions, limitations, preservation purpose, tests and any continuing active-source location. Confirm no further development is intended here. Repeat eligibility and disclosure checks. Freeze a per-file inventory of exact relative paths, sizes and SHA-256 values after final edits, avoiding a self-referential manifest. Obtain John’s acceptance of the complete package.
4. **Separately authorized accession.** Recheck the actual accession-year parent, exact and case-only collisions, symbolic links and inventory immediately before the single move. Stop on any discrepancy. Verify the old path is absent and all destination paths, counts and bytes match. Treat the verified placement as immutable. Apply and verify the standing protection rule for eligible preserved files and confirm unchanged bytes. Verify navigation read-only.
5. **Separate Git decisions.** Only the verified archive location is eligible. Confirm public disclosure authority and scope, follow the required hook and precommit checks including `make git-check`, and verify any separately authorized staging, commit and push. No Git status or remote backup was verified here.

**Disposition on December 30, 2026.** Stage 7 is concluded. The workspace is active. This assessment awaits John Blattner’s review and grants no further authority.
