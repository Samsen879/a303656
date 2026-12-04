# Sparse exact rejection certificates for A303656

Lean 4.28.0 Std. This module reuses the original finite menu and the checked general odd inert-prime obstruction. It checks only the requested exponent labels and supplied assignments.

## Interface

An `Assignment` has the original label (c,d), a natural prime p, and a natural depth e. `verify n cd assignment` checks the exact label, the signed integer residual r=n−(3^c+5^d), r>0, ordinary primality, p≡3 mod 4, and the exact odd depth p^e ∣ r and p^(e+1) ∤ r. Primality uses a proved trial-divisor cutoff at floor(sqrt(p)). Depth uses repeated exact division, so the evaluator never needs to construct p^e. An oversized shift has negative residual and cannot be certified. A zero residual is a legal row represented by (0,0) and is rejected as a certificate target.

`findReason` returns the first valid supplied assignment for a requested label. Its soundness theorem checks membership in the supplied list and its completeness theorem is relative to that list. `verifyRows` accepts exactly when every requested row has a valid supplied assignment. For natural n, all accepted rows belong to the original legal menu and cannot represent n. Two distinct labels with the same numerical shift are checked separately.

`keepUncertified_preserves` proves that deleting the certified rows preserves the original checker on any supplied row list. `no_representation_if_covered` has a separate premise that the supplied list contains every legal row at that target. Neither the sparse evaluator nor the controls generate the full menu. The package proves certificate validity and makes no existence claim for assignments on every large target.

## Controls

- At n=28, both (1,2) and (3,0) have shift 28 and zero residual. Both representation rows pass and neither supplied rejection passes. At n=31, one valid assignment rejects its own label only. Supplying both assignments checks both labels.
- A prime 59 assignment succeeds. An even depth, an inaccurate odd depth, a composite 15, and a negative residual are rejected.
- At the pinned #3532 seed n=704, the witness 10²+24²+28 survives at both shift-28 labels. The supplied valid p=3, e=3 reason removes shift 2 because its residual is 702=27·26. The two unsuccessful shift-28 assignments leave both positive rows in place.

## Cold replay

Run `bash replay.sh` with official Lean 4.28.0 and the three pinned ZIPs in the parent directory, or pass their paths in menu, norm, freshness order. Set LEAN_BIN if using a direct Lean binary. Replay checks archive and source hashes, compiles the required modules from scratch, and checks the declaration-level log. The audited declarations use at most `propext`, `Classical.choice` and `Quot.sound`.


The three public pinned source directories can be passed to `bash replay.sh MENU NORM FRESHNESS`:
- [MENU](https://github.com/Samsen879/a303656/tree/e982c73fd2b6795592c032ac56d265cb161f2b14/analysis/lean-exact-original-finite-menu)
- [NORM](https://github.com/Samsen879/a303656/tree/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion)
- [FRESHNESS](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)
