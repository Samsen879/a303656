# Singular determinant lifts from modulo 3 to modulo 9

This Std-only Lean 4.28.0 bundle formalizes the finite local calculation in [PR #2768](https://github.com/Samsen879/a303656/pull/2768). The [published proof](https://raw.githubusercontent.com/Samsen879/a303656/83e0ff78f573fe75723bbbc1846e0d53f963ce1c/analysis/ordinary-mod3-singular-valuation-one-twist/PROOF.md) at commit `83e0ff78f573fe75723bbbc1846e0d53f963ce1c` matched SHA-256 `0b9037f6078d25efd3dceb8ac95dec092549d55be0a7f3673df5c0878e27bb9d`.

## Exact lift

`Affine.lean` solves a single affine congruence for any positive integer modulus given a modular inverse for the coefficient. It proves existence and uniqueness in the canonical interval. In `MatrixLift.lean`, writing a lift as B+3E gives the exact identity det(B+3E) = det(B)+3L_B(E)+9 det(E), where the coefficients of L_B are the four cofactors. An entrywise zero reduction makes the determinant 0 modulo 9.

`LiftChart.lean` selects a nonzero cofactor for each canonical nonzero determinant-zero matrix modulo 3. Three high digits are free and the fourth is uniquely solved. It constructs both directions of a bijection between `Fin 27` and the canonical lift fiber for each target 3 and 6. The liftability theorem characterizes precisely the rank-one classes for these targets. A control uses a negative cofactor and exhibits an explicit lift for each target.

## Finite counts

All profiles are in increasing norm-residue order.

| Counted objects | Counts |
| --- | --- |
| Raw singular matrices modulo 3 | `[1,16,16]` |
| Modulo-3 base matrices liftable to either fixed target | `[0,16,16]` |
| Lifts to each fixed target modulo 9, grouped by norm modulo 3 | `[0,432,432]` |
| Lifts to each fixed target, by Frobenius norm modulo 9 | `[0,144,144,0,144,144,0,144,144]` |
| Vectors by two-square norm modulo 9 | `[9,12,12,0,12,12,0,12,12]` |

There are 32 liftable base matrices and 864 canonical lifts per fixed determinant target. The physical-residue version gives zero when j≡s modulo 3 and 144 for each of the other six residues modulo 9. Lean checks the matrix tables by histogram counts of canonical representatives. The independent Python oracle scans all 6,561 matrices modulo 9 and verifies the fiber sizes individually for all 81 base matrices, without using the affine solver.

## Replay

From a fresh extraction, use Lean 4.28.0 Std and Python 3.

```sh
LEAN=lean sh replay.sh
```

The script checks the source hashes, compiles from scratch, audits 36 declarations and runs the Lean executable and Python oracle. The results concern exact finite local arithmetic.
