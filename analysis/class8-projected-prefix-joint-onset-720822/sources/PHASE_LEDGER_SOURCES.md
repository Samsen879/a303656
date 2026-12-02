# Source pins and replay

Run `python3 -B verify.py` in this directory with Python 3.10 or later.
The verifier uses the standard library. Its stdout is `ROOT_REPLAY.txt`.
The paths in `SHA256SUMS` are relative to this directory.

The source baseline is the local uniform-repeat certificate, with
predecessor SHA-256 manifest digest
`ba482258600f04b45801dd52633f9af2bfb5d35e2f3295a904049e0fa027a1c2`.
Its manifest and mathematical pins are in `sources/`. The inherited
Python modules are byte-for-byte copies of the corresponding entries.
The new arithmetic is in `phase_bounds.py` and `verify.py`.
`UNIFORM_REPEAT_INPUT.md` and `REPEAT_REPLAY.txt` are the predecessor's
`PROOF.md` and `ROOT_REPLAY.txt`. Other pins retain their names from the
predecessor's `sources/` directory. The pinned signed-prefix replay
supplies the directed three-part linear weighted prefix allowance at
block floor 26. The predecessor repeat replay supplies the directed
weighted second-moment cap for the first-only control at 25.
