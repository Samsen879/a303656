# Source pins and cold replay

Run `python3 -B prefix22_verify.py` from this directory with
Python 3.10 or newer. The standard-library verifier audits the
predecessor pins and recomputes the two-cut bounds. Its exact
stdout is in `ROOT_REPLAY.txt`.

The pinned q=23 input manifest has SHA-256
`3148b3b8700715099f8bb04e79be2f210b592db20165a08cd58c70fef48cb20e`.
Its manifest, proof, replay, source notes and original `verify.py`
are preserved under `sources/` with prefix `RANKIN23_`. Other
inherited files retain their paths and bytes. The active
`verify.py` exposes the exact prefix contraction and an optional
weighted prefix budget. The weighted linear constants are
also checked against the original signed-prefix replay text.

The isolated plain-source package includes its predecessor
mathematics and the exact verification output. From this directory,
`sha256sum -c SHA256SUMS` checks the final manifest.
