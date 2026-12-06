# Plain-source replay

Run `python3 -B disjoint_tail_verify.py` with Python 3.10 or later.
The checker uses the standard library, audits the frozen files,
checks disjoint reciprocal masses and native projections, and
reports the exact two-cut onset. Its saved stdout is
`ROOT_REPLAY.txt`.

The predecessor optional-tail manifest SHA-256 is
`be2f2f0a4c1e8956616aea52c69fe9da9023fb2e6e011e233b83e6eac21617f7`.
Its proof, replay, notes and manifest are in `sources/` with
prefix `OPTIONAL13_`. All inherited Python sources keep their
pinned bytes. The new logic is in `disjoint_tail.py` and
`disjoint_tail_verify.py`. Verify the sealed package with
`sha256sum -c SHA256SUMS`.
