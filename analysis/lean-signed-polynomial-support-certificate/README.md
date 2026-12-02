# Signed-square support certificate

The inputs are a finite list of atoms with nonnegative rational heights and
weights. Weights may have any total mass. Moments and positive support use
the same weights, so the theorem applies to any single finite class.

`q_square` proves that the expanded polynomial `Q` is
`1 - (1 - alpha*x - beta*x^2)^2`. At zero, the polynomial is zero. At a
positive height, the square proves `Q ≤ 1`. The theorem
`q_le_indicator` gives the pointwise inequality for any rational coefficients
and nonnegative height. `integral_q` turns it into an exact moment evaluation.

For exact first and second moments `m,z > 0`, a lower bound `L` on the
third, and an upper bound `D` on the fourth, set `g = zD - L^2`. The
theorem `support_lower` assumes `g > 0` and `mL > z^2` and uses

```text
alpha = (mD - zL)/g
beta  = (z^2 - mL)/g
pmin  = (m^2 D - 2mzL + z^3)/g
```

`coefficient_signs` shows `alpha > 0` and `beta < 0`.
The cubic coefficient is therefore positive and the quartic coefficient
is negative. Evaluating at the lower third and upper fourth gives a lower
bound on the weighted polynomial, which in turn is at most positive support.
`eval_certificate` identifies that lower bound with `pmin`.
`bound_eq_cauchy_plus` and `cauchy_lt_bound` give the equivalent form
`m^2/z + (mL - z^2)^2/(z g)` and its strict improvement over `m^2/z`.

`TwoPoint.lean` proves the universal lower bounds `m^2/z` for support and
`z^2/m` for the third. For any class mass `q ≥ m^2/z`, it constructs the
measure with weight `m^2/z` at height `z/m` and the remaining weight at
zero, attaining both bounds with the prescribed first two moments. This
measure meets every upper third cap that admits those first two moments.

## Exact fixtures

- The source fixture has heights `0, 1, 3` and weights `1/2, 1/4, 1/4`.
  Its moments are `1, 5/2, 7, 41/2`. The coefficients are `4/3, -1/3`,
  and the certificate contacts the support indicator on all three heights.
  The bound and positive mass both equal `1/2`.
- The two-point Cauchy fixture has the same first two moments. Its third
  `25/4` satisfies an upper cap of `7`, and its fourth `125/8` satisfies
  the upper cap of `41/2`. Its positive mass is `2/5`, so an upper third
  bound of `7` would fail as a substitute for the lower third bound.
- The fixture with heights `0, 2, 4` and weights `9/16, 3/8, 1/16` has
  the same first three moments, fourth `22`, and positive mass `7/16`.
  It rejects interpreting `41/2` as a lower fourth bound.

The finite scalar formula and sharp fixture are pinned to commit
`917e1fa0d3abe76ac3ce64e3b8bd1bab1d77ed88`.
[Proof](https://github.com/Samsen879/a303656/blob/917e1fa0d3abe76ac3ce64e3b8bd1bab1d77ed88/analysis/ordinary-coupled-support-clipped-moment-interface/PROOF.md)
and [source fixture](https://github.com/Samsen879/a303656/blob/917e1fa0d3abe76ac3ce64e3b8bd1bab1d77ed88/analysis/ordinary-coupled-support-clipped-moment-interface/verify.py).

## Replay

Run `sh replay.sh` from the extracted directory. Elan uses the pinned
`lean-toolchain`. On the original machine the retained binary can be used
directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The script checks the source manifest and Lean version, builds from sources in
a fresh directory, audits 26 theorem declarations, and runs the exact
fixture executable. The audit allows `propext`, `Classical.choice`, and
`Quot.sound`. All modules use Lean Std.
