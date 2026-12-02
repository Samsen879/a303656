# Rational clipped fourth-moment bounds

For a finite list of nonnegative rational contributions, the module
`ClippedFourth` defines `A = ∑ x`, `D3 = ∑ x^3`, `R4 = A^4 - ∑ x^4`,
and `Y = min(A, B)`.

| Declaration | Exact result |
| --- | --- |
| `positive_iff` | For `B > 0`, `Y > 0` iff `A > 0` |
| `residual_nonneg` | `0 ≤ R4` |
| `clipped_fourth_le` | For `B > 0`, `Y^4 ≤ R4 + B D3` |
| `tail_cube_le` | For `0 < B < A`, `A^3 ≤ D3 + R4/B` |
| `tail_cleared` | For `B ≤ A`, `B A^3 ≤ R4 + B D3` |
| `diagonal_coefficient_sharp` | For `B > 0` and `c < 1`, the singleton `[B]` has `R4 + c(B D3) < Y^4` |

Each contribution is bounded by the total. Multiplying this bound by the
appropriate nonnegative power and summing gives the reusable moment step
`∑ x^(k+1) ≤ C ∑ x^k` for any common entry bound `C`. This yields
`D3 ≤ A^3` and `∑ x^4 ≤ A D3`. For `B ≤ A`, multiply
`B ≤ A` by the nonnegative difference `A^3 - D3` to obtain the cleared
tail inequality. When `A ≤ B`, the moment step with cap `B` bounds the
diagonal directly. The statements concern finite rational arithmetic.

The controls use `[3/2, 1/2]` at caps `3/2` and `5/2`, a singleton at
and above its cap, the zero list `[0,0]`, and the empty list. The mixed
fixture at cap `3/2` has `A^3 = 8` and tail upper bound `43/4`. In the
sharp fixture `[3/2]` with cap `3/2`, `Y^4 = B D3 = 81/16` and
`R4 = 0`. A coefficient of `1/2` gives `81/32`. The fixture assertions
use kernel `decide` or the general theorems.

## Replay

From the extracted directory, run `sh replay.sh`. Elan reads the included
`lean-toolchain`. On the original machine, use the retained binary directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The replay verifies the manifest, checks the pinned Lean 4.28.0 version,
compiles in a fresh directory, audits all 20 theorem declarations,
and runs the executable fixture. It allows only `propext`,
`Classical.choice`, and `Quot.sound` in the axiom audit.
