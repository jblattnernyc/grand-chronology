# Owner Decision Supplement — GPT-5.6 Mark Zhao Transition

**Decision date:** July 31, 2026  
**Owner:** John Blattner  
**Record type:** Additive owner-decision supplement  
**Status:** POLICY ADOPTED — IMPLEMENTATION AND OPERATION NOT AUTHORIZED

## 1. Purpose and Relationship to Phase 1

This supplement records the simplified owner policy established after completion of the Phase 1 governance and baseline review for the Grand Chronology ChatGPT exporter archive migration. It is additive to the existing Phase 1 record. It does not revise, replace, or invalidate any existing Phase 1 file, checksum, manifest, report, or historical finding.

This supplement establishes the intended policy for a later, separately authorized GPT-5.6 transition. It is not self-executing. Where the intended transition differs from the currently controlling filename, transcript-immutability, repeat-export, or Git-safeguard rules, those rules remain operationally controlling until separately authorized amendments and safeguards have been completed and validated.

## 2. Transition Boundary and Exporter Default

1. GPT-5.6 is the Grand Chronology transition boundary.
2. Mark Zhao / ChatGPTExporter.com version 6.8.1 becomes the default individual-conversation Markdown exporter for Grand Chronology ChatGPT sessions beginning with GPT-5.6.
3. The transition is limited to the four current GPT-5.6 Superpower ChatGPT Markdown records identified in Section 4.
4. Earlier model generations remain unchanged. Conversion of those generations may occur only if the owner separately authorizes a future universal conversion.
5. A later Mark Zhao version, a material exporter change, or a material ChatGPT-interface change is outside this decision and requires the applicable new evidence and owner authorization.

## 3. Workflow-Default Filename Rule

Grand Chronology shall preserve the exact workflow-default filename supplied by the authorized exporter or other authorized source workflow. The filename shall not be reconstructed, normalized, retimestamped, reformatted, or renamed merely to match a different historical naming pattern.

Accordingly:

1. Each accepted Mark Zhao replacement retains the exact filename emitted by the authorized Mark Zhao export workflow.
2. The rule is based on the exact emitted filename, not on a manually assumed or hard-coded prefix.
3. Each archived Superpower original retains its existing timestamp-leading filename.
4. A filename collision is a mandatory stop condition. No suffix, overwrite, automatic renaming, or alternate destination may be improvised.

## 4. Exact Four-File Transition Population

The transition population consists of exactly these four current GPT-5.6 Superpower ChatGPT Markdown files, processed individually in the following order:

| Order | Current active record | ChatGPT conversation ID | Active classification retained by the successor |
|---:|---|---|---|
| 1 | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/2026-7-11 15-15-47-Big_Bang_Explanation.md` | `6a529656-9908-83ea-9cc3-b15ee3efdb05` | `GC GPT-5.6/GC COSMOLOGY` |
| 2 | `GC TEXT FILES/GC GPT-5.6/GC MUSIC/2026-7-17 22-20-4-Musical_Protolanguage_Theory.md` | `6a5ae2cb-6884-83ea-963a-30f9786df86b` | `GC GPT-5.6/GC MUSIC` |
| 3 | `GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/2026-7-16 14-53-4-Planck_Epoch_Explanation.md` | `6a592882-c6d4-83ea-8f4e-9676cbe94212` | `GC GPT-5.6/GC COSMOLOGY` |
| 4 | `GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md` | `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908` | `GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS` |

The draft remains classified as a draft. Replacement of its export format does not promote it to an official completed chronology session.

## 5. Existing Mark Zhao Tests and Pilots

Existing Mark Zhao tests, pilots, and their associated Phase 1 evidence remain inactive historical evidence. They do not count as official Grand Chronology preservation exports, do not become active transcripts, and do not substitute for any of the four newly created official Mark Zhao exports required by this transition.

The four official exports contemplated by this policy are new, individually controlled preservation exports. The historical tests and pilots do not require an exception to the future rule against repeating a passing official preservation export because they are not classified as official preservation exports. Their existing records remain unmodified and retain their historical wording and evidentiary role.

## 6. Preservation and Active-Record Disposition

For each separately authorized successful replacement:

1. The Superpower original shall be relocated to:

   `GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS`

2. Below that archive root, the original shall retain its former path relative to `GC TEXT FILES/GC GPT-5.6`, together with its exact existing filename and byte content.
3. The accepted Mark Zhao file shall occupy the corresponding active classification under `GC TEXT FILES/GC GPT-5.6` and shall retain its exact exporter-emitted filename.
4. The original and successor shall be bound to the same verified source conversation before any relocation or placement occurs.
5. The archived Superpower original shall remain outside ordinary active SQLite search and shall remain preserved as historical evidence.
6. The active corpus shall retain one active transcript record for the conversation, represented by the accepted Mark Zhao file.

No archived original may be overwritten, renamed, edited, or used as an ordinary active-search duplicate.

## 7. One-Conversation-at-a-Time Replacement Rule

Each conversation shall be handled as a separate preservation event. A later operational plan must require, at minimum, verified source-conversation and branch identity, a newly created official Mark Zhao 6.8.1 Markdown export, direct human comparison with the visible source, byte-count and SHA-256 identity checks at the required custody boundaries, collision checks, and confirmation of the exact source and destination paths.

The operation shall stop without replacing the current active Superpower record upon any:

- export failure;
- mandatory review failure;
- source-conversation or conversation-branch uncertainty;
- byte-count or checksum discrepancy;
- filename or destination collision; or
- other condition that prevents exact, unambiguous preservation.

A failure for one conversation does not authorize work on the next conversation. No failed or questionable Mark Zhao output may enter `GC TEXT FILES`.

## 8. Successful-Replacement Follow-Through

For each later, separately authorized successful replacement:

1. Update only the existing applicable workbook's filename and Notes fields as needed to identify the active Mark Zhao filename and the archived Superpower path. No workbook schema redesign is planned.
2. Rebuild the active SQLite index so that ordinary search resolves to the active Mark Zhao file and excludes the archived Superpower original.
3. Preserve the transition in one preservation commit for that conversation. Do not combine two conversation replacements in one preservation commit.

The completed four-file transition shall have one concise central event record rather than per-file checksum sidecars or separate technical reports. Its implementation and sequencing must comply with the repository's append-only historical-evidence rules.

## 9. Narrow Preparatory Implementation Scope

Any later separately authorized preparatory implementation is limited to:

1. Mark Zhao Markdown-format compatibility needed by the affected Grand Chronology applications and active SQLite indexing workflow;
2. adoption of the workflow-default filename rule; and
3. a narrow, manifest-bound Git relocation safeguard restricted to the four identified source records and their exact approved archive destinations.

No normalized rendition database, workbook redesign, broad migration framework, or universal legacy-conversion system is planned for this four-file transition. The existing physical-file-centered archive and active SQLite model remain the intended design.

## 10. Express Nonauthorization

This supplement records owner policy only. Its creation does **not** authorize or begin:

- Phase 2;
- any application, script, Makefile, hook, guideline, or documentation change;
- installation, activation, browser operation, or use of Mark Zhao or any other exporter;
- access to ChatGPT or any source conversation;
- creation of an official export;
- transcript relocation, replacement, placement, renaming, editing, or deletion;
- workbook work;
- SQLite work or index rebuilding;
- creation of the central migration event record;
- staging, committing, pushing, tagging, or any other Git write;
- network access; or
- any part of the four-file migration.

Every preparatory change and every operational stage remains subject to later, explicit owner authorization. Until that authority is granted and the applicable safeguards are in place, all four current GPT-5.6 Superpower Markdown files remain unchanged in their present active locations.

## 11. Decision Summary

The owner adopts a simple prospective policy: GPT-5.6 marks the transition to exact, workflow-default Mark Zhao 6.8.1 Markdown exports; the four existing GPT-5.6 Superpower records will later be replaced one at a time while their originals are preserved in a dedicated mirrored archive; prior Mark tests and pilots remain inactive evidence; active workbook and SQLite references will follow each accepted successor; and all earlier generations remain undisturbed unless a future universal conversion is separately authorized. This policy does not itself authorize implementation or migration.
