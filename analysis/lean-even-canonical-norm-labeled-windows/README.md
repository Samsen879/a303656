# Exact even-norm transfer for ordinary A303656 witnesses

This Std-only Lean 4.28.0 bundle formalizes the exact arithmetic in the parity split of [PR #2759](https://github.com/Samsen879/a303656/pull/2759). The [pinned proof](https://raw.githubusercontent.com/Samsen879/a303656/6b5027d362666f166e1cb83e7f89b96d172d8be3/analysis/ordinary-moment-even-odd-budgets/PROOF.md) at commit `6b5027d362666f166e1cb83e7f89b96d172d8be3` matches SHA-256 `cb2a964da476625ab7f0050461f5b547d645dcd027a6f9cbf53407ae3a5a245b`.

## Reusable theorems

- `EvenNorm.Pair.double_norm` proves that `(a,b) → (b−a,b+a)` sends norm `k` to norm `2k` for `0 ≤ a ≤ b`.
- `Pair.even_numerators` proves the inverse divisions are exact on any even-norm pair. Both round trips are checked on the corresponding norm fibers. Norm zero has the unique pair `(0,0)`, which both maps fix.
- `finite_bijection` transfers each labelled occurrence at half-value `m` to one at physical value `2m`. The original label is the slot in a supplied list of `(c,d)` labels with shift `3^c+5^d`. The target equation is shift plus norm equals target. Enumeration is exhaustive when each supplied coordinate cap has next square above the target. The theorem is an exact permutation of the enumerated occurrence lists.
- `physical_window` and `initial_window` prove the floor cutoffs by crossing a positive rational denominator. For `X=P/D` and `n=2m`, the window `X < n ≤ 2X` becomes `P/(2D) < m ≤ P/D` with natural-number divisions on the right.

## Exact controls

At `m=14` and `n=28`, the three-label control enumerates both zero-norm occurrences with their original labels and one nonzero occurrence.

| Label `(c,d)` | Pair at half-value 14 | Pair at physical value 28 |
| --- | --- | --- |
| `(1,2)` | `(0,0)` | `(0,0)` |
| `(3,0)` | `(0,0)` | `(0,0)` |
| `(0,0)` | `(2,3)` | `(1,5)` |

The published finite test at `X=107/4` uses the 12 labels selected by its finite cutoff. Lean checks the two zero-norm occurrences at 28 in that list, all 13 even addresses from 28 through 52, and the exact half-to-whole witness count at every address. The squared-count sum is 469 on each side. The integral `X=28` control rejects physical 28 at the open endpoint and accepts physical 56 at the closed endpoint.

## Replay

From a fresh extraction with Lean 4.28.0 Std, run

```sh
LEAN=lean sh replay.sh
```

The script checks source hashes, compiles the four proof modules in a fresh directory, audits the axioms, and runs the finite control executable. The results concern the exact parity transfer and these finite enumerations.
