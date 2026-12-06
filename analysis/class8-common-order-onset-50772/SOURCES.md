# Plain-source replay

Run `python3 -B common_order_verify.py` with Python 3.10 or later.
The checker uses the standard library, audits the pinned files,
builds the exact signed block matrices and transportation duals,
checks both native cuts, and produces the adjacent comparison and
support-ablation results in `ROOT_REPLAY.txt`.

The exact signed-prefix predecessor manifest SHA-256 is
`43fa37538afdb6849c5747eac02593eb812b308fc3544ca4ec1dfdeff2bcf3c0`.
Its proof, replay, manifest and notes are in `sources/` with
prefix `SYMMETRIC_LINEAR_`. All inherited Python sources retain
their exact bytes. New components are `common_order.py` and
`common_order_verify.py`. Use `sha256sum -c SHA256SUMS` to check
the sealed local package.
