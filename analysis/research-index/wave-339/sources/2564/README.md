# Offline replay

Antecedent: draft #2559. The byte-exact predecessor is shipped in `pinned-parent.json`. Run the following from this directory.

```bash
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
python3 -I -B verify_signed_height_phase.py D13_fixed_U_weighted_complement.zip
```

The verifier uses only the Python standard library. Add `--parallel`
to evaluate the four disjoint GCD ledgers in separate processes.
It replays both original anchors, signed endpoint bounds, all four
exact phase lanes and the mandatory-prime joint sign evidence.
