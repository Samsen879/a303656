# Plain-source replay

Run `python3 -B parity_row_order_verify.py` with Python 3.10 or
later. The checker verifies the source pins, computes the exact
parity order envelopes, checks literal native controls and both
adjacent comparison inequalities. Its stdout is `ROOT_REPLAY.txt`.

The disjoint-tail predecessor manifest SHA-256 is
`23ac5827ce94379e868816408d25e7e7cf3ec68fbe9a4018f47394579f985898`.
Its original proof, replay, notes, manifest and active endpoint
helper are kept under `sources/` with prefix `DISJOINT_`.
All other inherited sources retain their original bytes.
The new bound is implemented in `parity_row_order.py`.
Run `sha256sum -c SHA256SUMS` for the local plain-source tree.
