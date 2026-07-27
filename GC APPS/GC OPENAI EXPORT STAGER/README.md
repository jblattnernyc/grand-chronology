# Grand Chronology OpenAI Export Stager

Version 1.0.1-phase5 is a bounded, local command-line application for selecting
one exact conversation from an explicitly supplied official OpenAI export ZIP,
reconstructing its active visible branch with the validated Phase 3 conversion
engine, and creating a checksum-backed technical evidence package.

The Stager has four commands:

- `inspect`
- `stage`
- `verify-package`
- `prepare-review`

The application does not place files in `GC TEXT FILES`, edit spreadsheets,
adjudicate the Grand Chronology protocol, classify a session as official, assess
factual accuracy, or authorize archival placement. A technical `READY` result
means only that the official-export transformation and all mandatory technical
fidelity gates passed.

## Runtime

The standard-library portions run on Python 3.11 or later. Asset-bearing
conversations additionally require the already approved local Pillow decoder.
Phase 5 validation used:

```text
/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3
Python 3.12.13
Pillow 12.2.0
```

No runtime network access or external service is used. No new dependency was
installed for Phase 5.

## Basic Use

All output records and packages must be new paths beneath:

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION
```

Run help:

```bash
python3 -B gc_openai_export_stager.py --help
```

Inspect one exact conversation:

```bash
python3 -B gc_openai_export_stager.py inspect \
  --source-zip /absolute/path/to/official-openai-export.zip \
  --conversation-id EXACT-CONVERSATION-ID \
  --record /absolute/authorized/phase5/path/inspection.json
```

Create a new evidence package:

```bash
python3 -B gc_openai_export_stager.py stage \
  --source-zip /absolute/path/to/official-openai-export.zip \
  --conversation-id EXACT-CONVERSATION-ID \
  --package-dir /absolute/authorized/phase5/path/new-package
```

Verify an immutable package:

```bash
python3 -B gc_openai_export_stager.py verify-package \
  --package-dir /absolute/authorized/phase5/path/new-package \
  --record /absolute/authorized/phase5/path/package-verification.json
```

Verification independently re-extracts the retained ZIP and reruns the copied
Phase 3 transformation. It compares the exact regenerated Markdown,
role-and-content evidence, citations, selected conversation, source and
destination assets, approved decoder identity and complete decoder results,
lifecycle, package inventory, checksum inventory, directory set, symlink
absence, status fields, read-only file modes, and macOS deny ACLs.

Prepare an incomplete-by-default human-review record:

```bash
python3 -B gc_openai_export_stager.py prepare-review \
  --package-dir /absolute/authorized/phase5/path/new-package \
  --record /absolute/authorized/phase5/path/review.json
```

Every destination is no-overwrite. A refused staging attempt produces a sibling
`<package-dir>.refusal.json` record and no transcript package.

## Technical Outcomes

- `READY`: exact visible-content round trip, clear citations, complete
  authoritative assets, and package construction gates passed.
- `QUARANTINE`: conversion was exact enough to preserve evidence, but one or
  more of the six mandatory citation-quarantine categories remains.
- `REFUSED`: a gate failed; no transcript package is created.

The separate status dimensions are documented in [USER_GUIDE.md](USER_GUIDE.md).
The JSON schemas in `schemas/` describe the package manifest, refusal record,
and review bundle.

## Validation

Run all local tests with the approved bundled runtime:

```bash
PYTHONDONTWRITEBYTECODE=1 \
/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 \
  -B -m unittest discover -v -s tests -p 'test_*.py'
```

Tests create and deterministically remove only program-owned temporary fixtures
beneath the authorized Phase 5 evidence root. They do not use real transcripts,
spreadsheets, official export masters, or network access.
