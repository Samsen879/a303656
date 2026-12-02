# Offline replay

The byte-exact parent certificate of #2572 is in `pinned-parent.json`. Run from this directory:

```bash
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
python3 -I -B verify_residual_classes.py D13_fixed_U_inverse_square_axis.zip --parallel
```

Only the Python standard library is required. Omit `--parallel` for
sequential replay. The package pins the previous evidence, proves the
new factor from one fixed Montgomery curve, and verifies both complete
subclass exclusions, literal controls and the original two anchors.
