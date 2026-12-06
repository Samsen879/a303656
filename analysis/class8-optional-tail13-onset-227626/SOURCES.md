# Plain-source replay

Run `python3 -B optional_tail_verify.py` with Python 3.10 or later.
The standard-library checker verifies the predecessor files, the
optional mod-13 profiles, the directed reciprocal saving and the
exact joint threshold. Its saved stdout is `ROOT_REPLAY.txt`.

The predecessor manifest SHA-256 is
`5df9c6726928678c201aa7a112e2233c1c51d0a982bea7d593f706ec67b6cabf`.
Its proof, replay, notes, manifest and original first-digit helper
are retained under `sources/` with prefix `FIRST_DIGIT_`.
Other inherited sources retain their exact bytes. New components
are `optional_tail.py` and `optional_tail_verify.py`.
Use `sha256sum -c SHA256SUMS` to verify the sealed local tree.
