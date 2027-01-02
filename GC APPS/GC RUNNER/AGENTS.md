# AGENTS.md

## Scope
This file governs agent behavior for:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER`

This local policy inherits and specializes:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`

If conflicts occur, follow the canonical guidelines first, then root `AGENTS.md`, then this file.

## Component Mission
`gc_runner.py` is the session-execution tool for Grand Chronology.

Primary responsibilities:
1. Preserve the canonical 35-prompt workflow.
2. Generate a Prompt #35 metadata block consistent with project standards.
3. Support efficient session execution with stable state persistence.

## Non-Negotiable Invariants
1. Prompts #1 to #34 must remain canonical and in exact order.
2. Prompt #35 must preserve the required metadata structure and canonical timestamp format. Generate the entire timestamp line from one clock reading on each Prompt #35 Copy action; retain only an explicit copy-time placeholder in previews and never persist generated timestamps as reusable state.
3. Field labels in Prompt #35 must remain stable and parseable by `gc_verifier.py`.
4. State-file compatibility must be preserved for:
   - `~/.grand_chronology_state.json`
5. Any change that alters prompt text, field names, or ordering is a breaking change and requires explicit approval.

Verifier compatibility is a technical interoperability requirement for Runner output; it does not make use of the Verifier application necessary for any session.

## Read-Only Archive Policy
The Runner generates and guides prompt workflows; it must not modify, overwrite, rename, move, or delete existing archived transcript files under `GC TEXT FILES`. Once a transcript has been archived, corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation rather than by altering the preserved transcript record.

## Accepted Notes behavior · January 1, 2027

John Blattner accepted Runner 4.1.0 from source and after installation. Preserve the [canonical optional section](../../GC_GUIDELINES.md#optional-session-notes-in-prompt-35) and the following official Runner behavior.

- Keep NOTES permanently below CONNECTOR SEARCH and above the numbering control. Match MORE ABOUT YOU in appearance, wrapping and None/Custom interaction.
- Default to None. Retain disabled text in gray. Omit the entire section and its spacing for None and blank Custom input. Place one populated section immediately before the automatic timestamp. The four profile fields retain their existing NONE output.
- Preserve text and mode for all five controls through navigation, completion, Reset progress, Start new run, ID changes and restart. Hard reset clears all five and selects None. Missing `notes_mode` defaults to `NONE`. Keep retired experimental keys inert.
- Preserve general final-action checks without adding Notes-specific confirmation, ID binding or content validation. Verify omission, multiline output, saved state, reset behavior and Verifier compatibility when changing this behavior.
- Both Runners have the editor. Private Draft Runner 0.14.0-personal keeps separate state and always emits its declaration. Exactly one blank line separates it from populated Custom text within the same field. Preserve existing records without retrofitting notes or transferring them automatically to workbook entries.

## Allowed Work
1. UI/UX improvements that do not alter canonical protocol semantics.
2. Reliability, accessibility, and quality-of-life improvements.
3. Builder and packaging script improvements for macOS app distribution.
4. Documentation updates in:
   - `README.md`
   - `USER_GUIDE.md`
   - `CHANGELOG.md`

## Out of Scope
1. Transcript auditing logic (belongs to Verifier).
2. Retrieval or question-answering over archives (belongs to NLP).
3. Modifying, overwriting, renaming, moving, or deleting existing archived transcript files under `GC TEXT FILES`.

## Edit Discipline
Apply the [canonical Runner and Verifier release versioning rule](../../GC_GUIDELINES.md#runner-and-verifier-release-versioning) to each future Runner release. Record the increment rationale and any owner-designated exception in the [Runner changelog](CHANGELOG.md).

When changing Runner logic:
1. Keep the prompt template and #35 schema deterministic.
2. Preserve backward compatibility where practical.
3. Add changes in an additive way when possible.
4. Keep default values aligned with current project conventions unless explicitly instructed otherwise.

## Validation Before Completion
1. For Runner source changes, prefer the local Makefile checks. Select checks appropriate to the change and run only those permitted by the applicable task authorization.
2. A GUI smoke test is optional and should be performed when an application launch is explicitly requested or relevant to the software change, within the applicable authorization.
3. When prompt generation or metadata behavior changes, confirm through source-level checks that Prompt #35 output remains verifier-compatible; launching or using the Verifier application is not required.
4. For documentation-only changes, compare the edited passages with the governing instructions and relevant component documentation, and confirm that changes remain within the approved scope. Application execution is not required solely because documentation changed.
5. If metadata fields changed, update user docs and changelog in the same work unit. Report the checks performed and any material validation limitations.

## Definition of Done (Runner Changes)
A Runner change is complete only when:
1. Canonical prompts remain intact.
2. Prompt #35 remains structurally valid for verifier parsing.
3. State persistence still functions without data loss.
4. Documentation and changelog reflect behavioral changes.

## October 8, 2026 prospective alignment

Runner 3.3.0 and Draft Runner 0.10.0-personal implement the owner-authorized GPT-6 presets and revised metadata order, including `LAYOUT AND VISUALS`. Preserve supported saved selections and exact retired values; GPT-5.5 and Nerdy require explicit supported replacements for Prompt #35. Preserve fixed ChatGPT/OpenAI identities, inactive dictation data, and the separate state paths. Packaging follows owner visual acceptance; formal GPT-6 activation follows installation and final owner acceptance. Archival accession remains separately authorized.

Shared interface policy (owner-confirmed October 8, 2026): Draft Runner must match official Runner in shared appearance and behavior. Differences are limited to the six-prompt workflow and its identification, the draft-specific final prompt, and required state and operational separation. The October 1 accepted Runner conventions remain the baseline. Radio groups retain their established maximum columns and reflow only when necessary to fit; long custom-instruction captions wrap at narrow widths. Prompt viewers fit the available right pane. The common closing guidance retains its explicit sentence break. The applications remain independently maintained; regression checks compare their shared controls without importing Runner into the Draft application at runtime.

## December 19, 2026 compatibility update

Preserve one GPT-6.2 Sol radio and two effort rows (Instant and Medium, then High and Extra High). Fresh state and Hard reset use Extra High and automatic On. Keep `observed_higher_intelligence` and emit `AUTOMATIC HIGHER INTELLIGENCE` after LANGUAGE. Keep GPT-6.2 Sol permanently selected like ChatGPT and OpenAI. Treat saved model strings as inactive, with no model warning or final-action restriction. Both ASSISTANT and MODEL must identify GPT-6.2 Sol. Require a supported effort independently. This supersedes earlier model replacement rules. Require valid selections at both final actions. The manual merger experiment handoff is external to the application.
