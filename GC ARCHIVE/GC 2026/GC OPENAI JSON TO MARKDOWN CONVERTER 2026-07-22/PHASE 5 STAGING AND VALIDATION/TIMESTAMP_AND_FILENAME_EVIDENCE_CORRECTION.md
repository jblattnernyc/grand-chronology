# Timestamp and Filename Evidence Correction

## Additive Correction

The preserved post-remediation AT-039 and AT-040 fixtures used UNIX timestamp
`1784929200` alongside ISO 8601 value `2026-07-24T19:00:00Z`. Those values do
not identify the same instant. The correct UNIX timestamp for the stated ISO
8601 value is `1784919600`.

The original evidence remains unchanged as historical implementation evidence.
Version `1.0.1-phase5` replaces it for effective Phase 5 acceptance with
additive tests and manual surfaces that:

1. use `1784919600`;
2. parse and compare the human-readable Eastern, RFC 2822, ISO 8601 UTC, and
   UNIX representations;
3. derive the filename month number from the reviewed month name rather than a
   hardcoded numeric month;
4. demonstrate a unique synthetic candidate; and
5. demonstrate refusal of an archive-acceptance request when a safe existing
   filename replica collides.

These fixtures remain method-neutral human-review evidence. They do not
authorize automatic timestamp adjudication, filename approval, archival
placement, or a live pilot.
