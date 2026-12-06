# Offline replay

Unpack this archive and run `sha256sum -c SHA256SUMS` followed by
`python3 -B verify_wheel_arcs.py`. Only the standard library is required.
Add `--ledger` for the signed interval endpoints, literal factor events,
failed divisor remainders, exact bridge event count and its control.

The original axes are copied from D13_fixed_U_interior_splices.zip.
They are pinned individually by the verifier.
Expected replay receipt `ecca2616d9d29192b95031be8eb7de55729180f87102ec03a7fcbdf34d00cfa8`.
