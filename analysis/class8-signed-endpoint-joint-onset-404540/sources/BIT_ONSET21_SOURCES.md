# Source pins and offline replay

Run `python3 -B bit_onset_verify.py` from this directory with
Python 3.10 or later. It uses the standard library, checks the
inherited manifest, and recomputes the exact adjacent integer
threshold and both original-cut comparisons. The saved stdout is
`ROOT_REPLAY.txt`.

The pinned q=22 source manifest SHA-256 is
`df01dd84bcdfe05c88635ee59220ff135339544cb330f87423dbbabb4eb8e51c`.
The earlier proof, replay, manifest, notes and the three source files
that now accept an integer lower bit length are retained under
`sources/` with prefix `PREFIX22_`. Other inherited sources retain
their paths and bytes. The isolated tree needs no external checkout.
Use `sha256sum -c SHA256SUMS` to check the final package.
