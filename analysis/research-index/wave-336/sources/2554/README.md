# Offline replay

Extract this ZIP and run the following from that directory.

```bash
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
python3 verify_192bit_order_factors.py D13_fixed_U_primitive_divisor_gap.zip
```

Uses only the Python standard library. Both original controls are rebuilt.
The nested predecessor inputs are pinned. The new divisor ledger SHA-256 is
`85585da4ef1f8248f9122d8d69c01b8cb7c00c48e087fe131da878cf0456cb93`.
