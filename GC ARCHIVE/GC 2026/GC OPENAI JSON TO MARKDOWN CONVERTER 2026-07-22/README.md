# Grand Chronology OpenAI JSON-to-Markdown Converter

## Status

This is preservation-safe Phase 3 version `0.4.0-phase3`, dated July 22,
2026. It is an isolated replacement foundation, not an integrated Grand
Chronology exporter. It is not authorized to write to `GC TEXT FILES`.

The converter treats the official OpenAI ZIP and extracted JSON as read-only
sources. It reconstructs the visible active branch from `current_node`,
preserves ordered user and assistant content, resolves supported citations,
packages visible assets with checksums and relative links, validates declared
media types against file-header signatures, and records all provenance and
validation evidence in a manifest.

The Phase 3 censuses examined 2,436 conversations from July 6 and 2,465 from
July 21, 2026. All selected visible content round-tripped exactly in both
exports. All July 6 IDs were retained, 29 were added, observed schema-key sets
remained stable, and no structural or media-signature failure occurred. In the
July 21 export, 2,211 conversations (89.70%) pass every strict gate; 252
require citation review; and two reference assets absent from the export.

See `PHASE3_REPORT.md`, `CROSS_EXPORT_REPORT.md`, `CENSUS_REPORT.md`, and
`INTEGRATION_REQUIREMENTS.md`.

## Safety boundary

All generated files are confined to this workspace. Output-path guards reject
other locations. The code does not update transcripts, exports, spreadsheets,
SQLite, applications, methodology, Git, or external services.

## Preferred atomic package command

Run from this workspace:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/gc_openai_json_to_markdown.py \
  --conversation-id 6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908 \
  --package-dir staging/example-package
```

The destination must not exist. A completed package contains:

```text
example-package/
├── transcript.md
├── manifest.json
└── assets/                 # present only when the conversation uses assets
```

Strict mode fails before commit if content, citation, or asset validation does
not pass. `--allow-review-output` may create a diagnostic package marked
`QUARANTINE`; it is never archive-ready. Every manifest records
`authorized_for_gc_text_files: false`.

The earlier `--output` and `--manifest` interface remains only for Phase 1
compatibility. Atomic package output is the preferred interface.

## Reproducible validation

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/run_tests.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/run_phase3_pilot.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_phase3_packages.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/run_census.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/run_cross_export_validation.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/analyze_assets.py
```

`run_phase3_pilot.py` is intentionally non-overwriting. Its fixed pilot
destinations already exist in this preserved workspace; rerunning it without a
new authorized staging root will correctly refuse those destinations.

## Output interpretation

- `content_fidelity: EXACT` means the selected visible role sequence and
  rendered message content round-trip exactly through the converter parser.
- `citation_fidelity: PRESERVED` means visible citations have usable resolved
  links and no internal reference remains.
- `package_status: READY` means the tested conversion gates passed.
- `package_status: QUARANTINE` identifies a diagnostic derivative with precise
  evidence that requires review.
- `signature_validation_status: MATCH` means that the declared original-file
  media type agrees with the detected file-header format.
- `authorized_for_gc_text_files` is always `false` in this workspace.

Grand Chronology protocol conformance, factual accuracy, filename placement,
and spreadsheet metadata remain separate validation dimensions. Official
OpenAI JSON is the visible-content authority, and the preserved official ZIP
is the package master. Superpower Markdown should not be used as a preservation
master.
