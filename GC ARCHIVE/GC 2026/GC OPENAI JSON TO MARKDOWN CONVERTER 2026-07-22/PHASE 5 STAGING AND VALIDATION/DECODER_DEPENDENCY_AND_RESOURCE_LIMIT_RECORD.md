# Decoder Dependency and Resource-Limit Record

## Status

`PASS — APPROVED EXISTING LOCAL DECODER USED; NO DEPENDENCY INSTALLED`

## Validated Runtime

- Python executable:
  `/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3`
- Python: `3.12.13`
- Decoder: `Pillow`
- Pillow: `12.2.0`
- JPEG backend: `6.2`
- zlib backend: `1.3.1.zlib-ng`
- libtiff backend: `4.7.1`
- WebP backend: `1.6.0`

The default system Python 3.14.5 did not provide Pillow. No installation was
performed. Asset-bearing operation under a runtime without Pillow is required
to refuse with `ASSET_DECODER_UNAVAILABLE`.

## Enforced Limits

| Limit | Value |
|---|---:|
| Maximum source bytes per asset | 104,857,600 |
| Maximum width | 20,000 pixels |
| Maximum height | 20,000 pixels |
| Maximum pixels per frame | 100,000,000 |
| Maximum frames | 1,000 |
| Maximum estimated decoded bytes | 419,430,400 |
| Maximum decode time | 30.0 seconds |

The decoder opens the complete stream, visits and loads every frame, enforces
dimensions and estimated decoded bytes, rejects warnings in strict mode,
compares decoded media type to the signature-derived expected type, and records
source and destination results. It does not repair, transcode, or recompress.

## Validated Controls

The automated evidence covers decoder availability refusal, resource-limit
refusal, truncated-but-recognizable stream refusal, PNG/JPEG/GIF/WebP controls,
source and destination complete decoding, and injected copy corruption.

