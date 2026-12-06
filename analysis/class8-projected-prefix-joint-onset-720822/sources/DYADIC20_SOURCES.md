# Plain-source replay

Run `python3 -B dyadic_support_verify.py` from this directory with
Python 3.10 or later. It needs only the standard library.
It verifies the inherited manifest, derives the new exact bin
envelope, and recomputes the original finite comparator and the
adjacent threshold. Its saved stdout is `ROOT_REPLAY.txt`.

The pinned prior exact bit-onset manifest SHA-256 is
`c648de6e40a6a8ef2079eecbab3fd19c7a8d04204e2d75b637cf4fe96645d6cd`.
Its prior proof, replay, notes and manifest are under `sources/`
with prefix `BIT_ONSET21_`. All inherited Python sources retain
their original bytes. The new proof uses only the two modules
`dyadic_support.py` and `dyadic_support_verify.py` on top.
Run `sha256sum -c SHA256SUMS` to check the package.
