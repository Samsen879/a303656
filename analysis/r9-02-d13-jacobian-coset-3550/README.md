# R9-02 rational Jacobian coset at depth 3550

For the fixed D=13 receiver, the class `515[η(Q*)−∞]` represents a
nonempty coset of the full rational Jacobian kernel of the two
oriented ternary component maps. The component target is
`(38120,38120) modulo 45220`. Every original integer point in this coset
would have one of two labels.

| Stock label | Phase τ | Depth r | Physical $L,M$ modulo 3 |
|---|---:|---:|---|
| f34 | 3550 | 3550 | 1, 1 |
| f36 | 19060 | 3550 | 2, 2 |

The [pinned phase theorem from #3522](https://github.com/Samsen879/a303656/tree/afc435d09a8298159a741ddc5a7795967ec367af/analysis/r9-02-d13-native-phase-bounds)
excludes both labels. The [coset proof](PROOF.md) gives the exact
representative and proves non-equivalence to the anchor, $r=3710$,
and $r=3570$ under all automorphisms of this same curve. The full rational
curve intersection of the coset remains open.

## Offline replay

Point `PHASE_DIR` to the `analysis/r9-02-d13-native-phase-bounds` directory
at commit `afc435d09a8298159a741ddc5a7795967ec367af`. This packet uses that
directory's authenticated inputs and four vectors in place. With Python
3.10 or newer and assertions enabled, run from this packet's directory.

```sh
PHASE_DIR=/path/to/checkout/analysis/r9-02-d13-native-phase-bounds
sha256sum -c SHA256SUMS
python3 -I -B replay.py --phase-dir "$PHASE_DIR" | diff -u RECEIPT.json -
```

The replay authenticates the dependency with the SHA-256 of its
[commit-pinned manifest](https://github.com/Samsen879/a303656/blob/afc435d09a8298159a741ddc5a7795967ec367af/analysis/r9-02-d13-native-phase-bounds/SHA256SUMS),
`77528cf0a0e8e6baaa88d0ae93f6f993e7996b0bf86dcc23bffeadfb1f8f7bdd`.
It rebuilds the four phase rows and checks their deterministic receipt.
It then recomputes the representative, the two fibre labels, the branch
permutations in characteristic 59, and the exact stock controls. The
replay uses the Python standard library and performs no network calls.

The two stock controls verify the physical window and local lift data.
Both ordinary square-root gates fail modulo 11. The local lifts give
the target ternary components, with no inference about global rational
curve points. The representative itself has quotient images with
different finite $x$-coordinates modulo 59, ruling it out as an Abel
image of a point of the curve.
