# Safe Fixture Policy

The Phase 5 test suite generates all mutable ZIP, media, corruption, symlink,
archive-replica, and spreadsheet-authority fixtures inside program-created
temporary directories under the authorized Phase 5 evidence root.

`tests/fixture_factory.py` is the canonical deterministic fixture definition.
It creates:

- exact-ID and duplicate-ID conversation shards;
- no-asset and draft conversations;
- all six citation-quarantine categories;
- recognized non-source tool annotations;
- same-export PNG, JPEG, GIF, and WebP assets;
- missing, unsupported, mismatched, truncated, and resource-limited assets;
- materially new schema shapes;
- corrupt ZIP copies; and
- safe protected-root and immutable-record replicas.

The fixtures contain no official export, archived transcript, real
spreadsheet, real SQLite database, authentication material, or private
conversation content. Test cleanup is restricted to the temporary directory
created by the test harness.

