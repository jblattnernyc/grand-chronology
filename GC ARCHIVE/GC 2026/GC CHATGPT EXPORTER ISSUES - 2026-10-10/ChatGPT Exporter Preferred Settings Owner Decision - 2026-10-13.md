# ChatGPT Exporter Preferred Settings Owner Decision

**Project:** Grand Chronology  
**Owner and decision authority:** John Blattner  
**Decision date:** October 13, 2026 (America/New_York)  
**Status:** ADOPTED — DOCUMENTATION UPDATE ONLY  
**Scope:** Additional preferred settings for Mark Zhao / ChatGPTExporter.com

## Decision and authorization

John Blattner concluded brainstorming and expressly authorized updating `GC_GUIDELINES.md` and `USER_GUIDE.md` to include the following defaults in the preferred exporter configuration, together with this dated decision record:

| Setting | Adopted preferred value |
|---|---|
| Model name | On |
| User role label | `Prompt` |
| Assistant role label | `Response` |

All previously adopted settings remain unchanged. These are Grand Chronology preferences, not a claim about extension factory defaults. The authorization covers documentation and documentation validation only; it does not authorize changing extension settings, operating the exporter, modifying application code, or staging, committing, or pushing Git changes.

## Interpretation and evidence

The inspected 6.13.0 interface already displayed these values. Existing staged exports contain `Prompt` and `Response` headings and the exporter-supplied identifier `gpt-6-thinking` beside response timestamps. Earlier staged exports also contain model identifiers; the interface's “new” labels do not establish the features' introduction version.

Model-name output is supplementary exporter metadata. It does not independently authenticate the generating model or replace the actual session settings in Prompt #35. A discrepancy requires investigation, not silent alteration of the source or preserved export. The exact role-label defaults supplement the existing requirement for explicit role labels; they do not change the canonical session sequence or certify downstream application compatibility.

## Preserved fidelity disposition

Adopting these settings does not resolve the documented 6.13.0 citation, entity, URL-conversion, or work-area boundary findings. The affected staged exports retain their existing disposition: **NOT ACCEPTABLE — OWNER DISPOSITION REQUIRED**. No citation-only exception, manual-repair workflow, additional export, or archival acceptance is authorized by this decision.

The detailed evidence remains in the [defect report](<ChatGPT Exporter Defect Report - 2026-10-10.md>) and the [October 13 comparison report](<ChatGPT Exporter and Native Copy Comparison Report - 2026-10-13.md>). The six staged artifacts remain in `/Users/john-blattner/GC EXPORT STAGER`. Existing reports, staged exports, historical decisions, and the sent support message are preserved unchanged. The existing correspondence boundary remains in force.

## Documentation scope and preservation

The active configuration is recorded in [GC_GUIDELINES.md](<../GC_GUIDELINES.md#exact-exporter-settings>) and [USER_GUIDE.md](<../USER_GUIDE.md#required-settings>). This decision supplements the [August 25 settings decision](<../GC ARCHIVE/GC 2026/GC MARK ZHAO EXPORT SETTINGS OWNER DECISION - 2026-08-25.md>), which remains unchanged historical evidence.

The authorized validation consists of checking the three added defaults and explanatory text for consistency, reviewing the document changes and references, and verifying that the bounded existing evidence remains unchanged. No application execution or exporter operation is required. This record does not close or accession the active investigation workspace, which remains ineligible for Git staging at its development path.
