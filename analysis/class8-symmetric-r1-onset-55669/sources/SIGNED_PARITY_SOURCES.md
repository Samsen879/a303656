# Plain-source replay

Run `python3 -B signed_parity_compare_verify.py` with Python 3.10
or later. The standard-library checker audits the source pins,
reconstructs the exact two signed order caps, verifies genuine
native and algebraic controls, and locates the finite adjacent
threshold. Its stdout is `ROOT_REPLAY.txt`.

The parity-order predecessor manifest SHA-256 is
`d8625d9d578ebed2bc55db08dcf5a9ba8617320b849966c27706232461b7a285`.
The prior proof, replay, notes, manifest and original versions of
the three helper files with a wider arithmetic range are under
`sources/` with prefix `PARITY_ORDER_`. The new proof controls
and runner are `signed_parity_compare.py` and
`signed_parity_compare_verify.py`. Other inherited sources retain
their exact bytes. Use `sha256sum -c SHA256SUMS` for the sealed tree.
