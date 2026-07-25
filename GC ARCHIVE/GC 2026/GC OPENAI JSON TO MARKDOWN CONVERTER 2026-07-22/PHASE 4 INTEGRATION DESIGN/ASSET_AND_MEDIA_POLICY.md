# Asset and Media Policy

## Policy Objective

Every visible asset must be traceable to unchanged bytes inside the same official OpenAI export, copied without transformation, linked by a package-relative path, and validated independently at the source and destination. No asset may be silently omitted, substituted, reconstructed, downloaded, inferred, repaired, transcoded, recompressed, or replaced.

## Phase 3 Basis

The two tested exports each contain 655 visible asset pointers: 653 present files and two absent files. All present files have matching declared and detected media types: 552 PNG, 99 JPEG, one GIF, and one WebP. The same two pointers are absent from both exports. This evidence validates the current header-signature logic for observed files but does not prove complete internal decoding.

## Existing Fail-Closed Categories

| Category | Condition | Production outcome |
|---|---|---|
| `ASSET_POINTER_SCHEME_UNSUPPORTED` | Pointer scheme is not explicitly supported. | REFUSED |
| `ASSET_SOURCE_MISSING` | The official export contains the pointer but not its file. | REFUSED; no transcript package |
| `ASSET_SIGNATURE_UNRECOGNIZED` | File header does not match a supported media signature. | REFUSED |
| `ASSET_DECLARED_MEDIA_TYPE_MISSING` | Original filename metadata supplies no recognized declared media type. | REFUSED |
| `ASSET_SIGNATURE_MEDIA_TYPE_MISMATCH` | Declared media type and detected header type disagree. | REFUSED |

The two Phase 3 missing-asset conversations must remain refused until a later official export contains the assets and a fresh conversion passes. Superpower evidence, a browser cache, a screenshot, or a visually similar file is not a permissible substitute.

## Production Decoder Gate

Production READY should require full decoder-level verification in addition to header validation. The gate should:

1. Use a locally installed, version-recorded decoder library.
2. Apply resource limits for dimensions, decompressed bytes, frame count, and processing time.
3. Decode the complete image stream, including all animation frames where applicable.
4. Record decoder name, version, result, dimensions, frame count, and warnings.
5. Repeat validation on the copied sidecar, not only the source file.
6. Confirm source and sidecar SHA-256 equality before and after decoding.

Proposed new fail-closed categories are `ASSET_DECODER_UNAVAILABLE`, `ASSET_DECODER_FAILURE`, `ASSET_RESOURCE_LIMIT_EXCEEDED`, and `ASSET_DECODED_METADATA_MISMATCH`. A decoder that silently repairs malformed bytes must not be treated as proof; strict mode should reject warnings that indicate truncated or repaired input.

## Sidecar Rules

- Derive the safe package suffix from detected bytes, not from the export storage name.
- Use a collision-resistant deterministic name containing sequence and checksum prefix.
- Preserve the original filename and generic export filename in the manifest.
- Use only package-relative links in Markdown.
- Record source and destination byte sizes and complete SHA-256 values.
- Never overwrite or deduplicate by deleting an asset instance; repeated visible instances may share bytes but retain separate manifest occurrences.

## Manual Review

The reviewer confirms that each sidecar opens without warning, corresponds to its visible transcript position, and has manifest evidence. Visual review supplements but does not replace checksums, header validation, and decoder validation. The reviewer must not correct orientation, color profile, dimensions, or encoding.

## Missing-Asset Refusal Record

A refusal record may contain conversation ID, ZIP checksum, source shard and hash, pointer, expected export filename, original-name metadata when available, category, converter version, date, and operator. It must not contain a transcript labeled READY and must state that the visible record is incomplete because the preservation master omitted the referenced file.
