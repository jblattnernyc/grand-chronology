# Validated Phase 3 Source Provenance

**Phase 3 converter version:** `0.4.0-phase3`  
**Package format:** `1.1`  
**Source status:** completed preservation evidence; read-only  
**Copy status at record creation:** not yet copied

## Exact Production Source Set

The validated Phase 3 production conversion source consists of:

| Source path | Size | SHA-256 |
|---|---:|---|
| `scripts/converter_core.py` | 53,091 bytes | `74b1232b83cabf2f97903909b63c8e1bdfd332dcc28325c4adfd037c5d697593` |
| `scripts/gc_openai_json_to_markdown.py` | 3,311 bytes | `b9479806d339ebc7913fb76ea5f2d7a2a8e6e8b65e56f41f4835170ab0c13836` |

The files are located beneath:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22`

The completed Phase 4 preservation inventory records the same hashes. Phase 5
reverified them directly before copying.

## Qualification Evidence

The source is supported by:

- `PHASE3_REPORT.md`;
- `CROSS_EXPORT_REPORT.md`;
- `CENSUS_REPORT.md`;
- `INTEGRATION_REQUIREMENTS.md`;
- `results/phase3_validation_gate.json`;
- `results/phase3_package_validation.json`; and
- `results/test_results.json`.

The recorded Phase 3 test evidence reports 32 of 32 passing tests. Supporting
test-source identities are:

| Qualification source | Size | SHA-256 |
|---|---:|---|
| `tests/test_converter.py` | 22,208 bytes | `ec9cd3dac1ef8733c1949d85e6e39c18f695af68344c54cbf8770aee580b3b58` |
| `tests/test_census.py` | 5,012 bytes | `e839bd4b34c070b16cb202e5f973ee38624878155f2b568091452f5a6c92999b` |
| `results/test_results.json` | 4,797 bytes | `6f6a5cd229d13feaedeeecefe2804a1ca00fe8f512ae54c9c90d2a060d151d0c` |

These qualification files are evidence rather than runtime production source
and will not be copied into the Stager runtime.

## Copy Plan

The two exact production-source files will be copied without alteration into
an immutable application-local `phase3_source_snapshot` directory. A distinct
working production copy of the converter core will then be created from that
snapshot and adapted only inside the new Stager application. The snapshot will
remain checksum-identical to the completed Phase 3 source.

The completed Phase 3 source will not be modified, moved, imported at runtime
from the archive, or executed during Phase 5.

