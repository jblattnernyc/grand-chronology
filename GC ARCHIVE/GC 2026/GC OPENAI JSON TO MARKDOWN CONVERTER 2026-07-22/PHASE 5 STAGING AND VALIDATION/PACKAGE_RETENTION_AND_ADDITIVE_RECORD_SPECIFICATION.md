# Package Retention and Additive Record Specification

Each completed Stager package is an immutable evidence unit containing:

- staged Markdown;
- a versioned manifest;
- unchanged copied assets and decoder sidecars, when applicable;
- an immutable lifecycle-creation record;
- a complete pre-inventory content inventory;
- a complete checksum inventory; and
- immutable source links through the official ZIP path, ZIP hash, complete
  member inventory, extraction recipe, shard identity, and canonical JSON
  identity.

The checksum file intentionally excludes itself. The package inventory is
included in the checksum file but, because it inventories the content existing
immediately before it was written, does not list itself. Package verification
enforces this explicit construction order.

The package directory and every contained file become owner-read-only before
the atomic no-overwrite commit. The manifest is never reopened for update.

Later lifecycle, human-review, optional-advisory, reconciliation, correction,
acceptance-request, or archival-decision evidence must be a new additive record
outside the immutable package. Such a record must identify its source package
or transcript by SHA-256. A correction is a relationship to an immutable
original, never an in-place edit.

Phase 5 creates no archive request by default and authorizes no write under
`GC TEXT FILES` or to a spreadsheet.

