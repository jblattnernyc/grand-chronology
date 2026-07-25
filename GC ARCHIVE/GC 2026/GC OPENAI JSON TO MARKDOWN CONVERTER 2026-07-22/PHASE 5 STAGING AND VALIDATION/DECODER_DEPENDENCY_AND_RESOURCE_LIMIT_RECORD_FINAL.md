# Final Decoder Dependency and Resource-Limit Record

## Status

`PASS — APPROVED EXISTING LOCAL DECODER REVALIDATED; NO INSTALLATION`

The approved runtime remains Python `3.12.13` with Pillow `12.2.0`, JPEG
backend `6.2`, zlib backend `1.3.1.zlib-ng`, libtiff backend `4.7.1`, and WebP
backend `1.6.0`.

Version `1.0.1-phase5` additionally validates that every supplied limit field
is known, numeric, and no greater than its approved maximum. Decoder limits
must be positive. ZIP limits may be zero to express a deterministic
fail-closed bound.

During `verify-package`, the recorded decoder identity must equal the current
approved runtime identity. Recorded limits must remain within the approved
maximums, and every authoritative source and packaged destination asset is
decoded again under those limits. Independently reconstructed decoder records
must equal the retained records.

No dependency was installed, no network operation occurred, and no external
decoder or converter source was incorporated.
