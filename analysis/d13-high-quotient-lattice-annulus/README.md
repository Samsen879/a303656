# Offline replay

Unpack this archive and run:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_high_quotient_annulus.py
python3 -B verify_high_quotient_annulus.py --sturm
```

Only the Python standard library is needed.
Add `--ledger` for exact signed endpoints, coefficients, and the
empty integer root and original-square ledgers.

Expected receipt `5e760d01744ca8bda3e2196609d5b7111d18b2e859d20fedf05b76c1ce01e47d`.
