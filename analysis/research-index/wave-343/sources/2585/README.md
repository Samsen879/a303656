# Offline replay

The byte-exact antecedent of #2577 is in `pinned-parent.json`. The exact standard-library replay is

```bash
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
python3 -I -B verify_mixed_and_phase49.py D13_fixed_U_residual_classes.zip
```

For the same exact product/GCD checks with GMP acceleration:

```bash
cc -O3 exact_progression.c -lgmp -o exact_progression
python3 -I -B verify_mixed_and_phase49.py D13_fixed_U_residual_classes.zip --native ./exact_progression
```

The heavier checks cover 66,221,964 progression terms. Both modes
rebuild the original two anchors and replay the actual mixed-factor
class checks. The GMP worker is optional.
