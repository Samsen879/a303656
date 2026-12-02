# Plain-source replay

Run `python3 -B first_digit_tail_verify.py` with Python 3.10 or
later. This standard-library replay checks predecessor files,
constructs the exact eight type profiles, checks small native
controls and reports the adjacent joint threshold. Its exact
stdout is in `ROOT_REPLAY.txt`.

The predecessor first-geometry manifest SHA-256 is
`f65d39a18b0d34b2d007987719aecfe102f15421fe61ed61d8efe4dd7a0da8dc`.
Its proof, replay, notes, manifest and the original versions of
the two active helpers are preserved under `sources/`
with prefix `FIRST_GEOMETRY_`. Other inherited source files
retain the same bytes. The new profile and replay are in
`first_digit_tail.py` and `first_digit_tail_verify.py`.
Run `sha256sum -c SHA256SUMS` to check the sealed local tree.
