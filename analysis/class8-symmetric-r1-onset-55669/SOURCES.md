# Plain-source replay

Run `python3 -B symmetric_linear_compare_verify.py` with Python
3.10 or later. It uses the standard library, verifies all
predecessor bytes, and recomputes the native conditional rows,
adjacent comparator signs and early/later support floors.
The saved stdout is `ROOT_REPLAY.txt`.

The predecessor signed-parity manifest SHA-256 is
`089483615bfd95fc023647c152bfd44a46cbd18fd7e039c6a14e95325e2fde83`.
Its proof, replay, manifest, notes and the original versions of
the three helpers with wider proved ranges are in `sources/`
with prefix `SIGNED_PARITY_`. All other source bytes are inherited
unchanged. The new files are `symmetric_linear_compare.py` and
`symmetric_linear_compare_verify.py`. Run `sha256sum -c SHA256SUMS`
to verify the sealed local tree.
