# Exact odd-gap doubling bridge

This Std-only Lean 4.28.0 bundle checks the finite bridge in the A303656 mod-6 moment proof. The checked source was `a303656-stage-aggregate-mod6/PROOF.md`, SHA-256 `be703b91a26e8bcaf921cf07c6031fccb8088caa6ab21bf64a906cff8ba85f8e`, and its native finite controls in `ROOT_REPLAY.txt`. The source directory's manifest verified before replay.

## Arithmetic and occurrence maps

Every odd sum of two squares is 1 modulo 4. For integer shifts u and v with odd gap, an odd target n at doubled shifts would give two odd norms n−2u and n−2v. Their difference is 2 modulo 4, contradicting the fact that both norms are 1 modulo 4. The kernel proves this for arbitrary integer shifts and for the natural-number labels used in the finite witness model.

For any two lists of native witness labels, `Occurrence` preserves both original list slots. The half-shift side uses the original shift divided by 2. The whole-shift side uses the original shift. The forward map doubles the represented point and applies the existing norm-doubling map to both canonical pairs. The inverse halves the point and uses the existing even-norm inverse on both pairs, including the zero pair. `forward` and `inverse` are mutual inverses on the window-and-residue subtypes with odd half-shift gap. The two dependency sources are copied byte-for-byte from the checked even-norm bundle.

For positive denominator D, the exact source window is (L/D,U/D] in class j modulo 3. Doubling transfers it to (2L/D,2U/D] in class 2j modulo 3. The strict lower inequality and the inclusive upper inequality are preserved. Lean also proves (2m) mod 6 = 2(m mod 3).

## Native finite replay

The physical window is (107/4,107/2], with integer points 27 through 53. Its half-window has integer points 14 through 26. The controls take the physical shift pairs (26,28) and (10,28), with odd half-shift gaps 1 and 9. Both labels (1,2) and (3,0) for shift 28 are kept in separate slots.

Each case has ten occurrences at physical points 28, 30, 36, 44 and 46. The source residue counts are `[4,2,4]` modulo 3. The doubled counts are `[4,4,2]` modulo 3 and `[4,0,2,0,4,0]` modulo 6. The finite scans are exhaustive, and Lean verifies the forward and inverse maps on the complete lists. At n=28 each shift-28 label retains its own zero-norm witness. An even-gap control at shifts 8 and 28 has an odd represented point, n=33.

## Replay

Run from the extracted directory with Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`.

```sh
LEAN=lean sh replay.sh
```

The script checks the hashes, builds from a fresh directory, audits 31 declarations, and runs the exact finite controls.
