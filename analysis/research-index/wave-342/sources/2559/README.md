# Offline replay

Antecedent: draft #2554. The exact predecessor archive is transported byte-for-byte in `pinned-parent.json`. Reconstruct and verify it before running:

```bash
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
python3 -I -B verify_weighted_complement.py D13_fixed_U_192bit_order_factors.zip
```

The verifier uses the Python standard library and pins the previous archive.
It replays both original anchors, the six full quotient lanes, the weighted
height counts, the fixed-part interval and exact original-square controls.
