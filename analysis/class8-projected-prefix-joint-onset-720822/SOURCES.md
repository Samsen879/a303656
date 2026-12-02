# Plain-source verification

Run `python3 -B projected_prefix_verify.py` from this directory
with Python 3.10 or newer. It uses the standard library and
checks the inherited input manifest, the projection tests, the
prefix coefficients, and both adjacent moment thresholds.
The output is `ROOT_REPLAY.txt`.

The pinned dyadic-support manifest SHA-256 is
`8459b9963063eb8b81b6368e85272a1cad979a7c47f20decd35788e0420de56c`.
Its proof, replay, manifest, notes and the original versions of
the two helpers with expanded proved bit ranges are in
`sources/` with prefix `DYADIC20_`. The new projection
and replay modules are `projected_prefix.py` and
`projected_prefix_verify.py`. Other inherited source files
retain their exact bytes. The complete tree is plain local
source. Run `sha256sum -c SHA256SUMS` to verify it.
