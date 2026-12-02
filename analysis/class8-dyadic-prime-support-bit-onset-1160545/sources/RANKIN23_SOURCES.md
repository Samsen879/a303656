# Source pins and replay

Run `python3 -B rankin_verify.py` with Python 3.10 or newer.
The standard-library verifier checks the pinned phase-ledger manifest
and every listed byte before applying the short split. Its output is
`ROOT_REPLAY.txt`. From this directory `sha256sum -c SHA256SUMS`
checks the final source-only package.

The pinned input is the prior phase ledger, with manifest SHA-256
`6ad7e8c1d9efbde6e81a471ac9c9087de2dccf543d54d118499483e3c97b7c67`.
The original versions of the two active modules that take the new
optional cutoff are preserved in `sources/PHASE_LEDGER_phase_bounds.py`
and `sources/PHASE_LEDGER_verify.py`. Their active versions default
to the predecessor calculation. The verifier compares the live
legacy block-23 support and room to the pinned replay, then checks
the exact difference after replacing the two targeted charges.
Every other inherited Python module matches its upstream digest.
The source tree includes the pinned mathematical proofs and replay
text, and has no dependency on neighboring directories.
