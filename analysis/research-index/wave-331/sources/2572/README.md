# Offline replay

The exact antecedent of #2564 is transported in pinned-parent.json. Run:

```bash
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
python3 -I -B verify_inverse_square_axis.py D13_fixed_U_signed_height_phase.zip
```

Requires only the Python standard library. The checker replays the two
original anchor witnesses, all 49 signed phase height bounds, literal
divisor controls and the exact coupled congruence certificate. It does
not run the predecessor's deep-phase sweep.
