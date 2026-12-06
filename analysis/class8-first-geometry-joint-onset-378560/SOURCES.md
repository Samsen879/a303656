# Plain-source replay

Run `python3 -B first_geometry_verify.py` with Python 3.10 or later.
The standard-library verifier checks the pinned files, two-cut
geometry controls, exact adjacent support test, and the dominant
allowance obstruction. Its saved output is `ROOT_REPLAY.txt`.

The signed-endpoint predecessor manifest SHA-256 is
`2593d38a71e2f49ae88d6a5baab0c5f89f7a627c96a4c6488f2a42d55c280884`.
Its original proof, replay, notes, manifest and active endpoint
helper are under `sources/` with prefix `SIGNED_ENDPOINT_`.
Other inherited sources retain their original bytes. The only
arithmetic change to the active endpoint helper is an optional
support first lower value. The new proof implementation is
`first_geometry.py`. Run `sha256sum -c SHA256SUMS` to check the
sealed, local source-only tree.
