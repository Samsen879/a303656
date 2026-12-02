# Paired squared differences for overlapping label counts

This increment uses the checked finite many-label model. In each rational
weighted row, the nonnegative component counts `B(i)` sum to the total
`A`. The same list of component occurrences is used in each sum.

## Matrix identity

Write `M(i,j) = E[B(i)B(j)]` and `z(i) = E[A B(i)]`, where
`E` is the sum with the supplied nonnegative row weights.
`row_sum_eq_second` identifies `z(i)` as the row sum of `M` and
as the second moment of component `i` under its `B(i)/A` share.
For any signed rational scores `s(i)`, the exact identity is

```text
s^T (diag(M 1) - M) s = (1/2) sum_(i,j) M(i,j) (s(i)-s(j))^2.
```

The factor `1/2` accounts for ordered pairs. The right side is
nonnegative. `matrix_gap_identity` independently proves the form identity
for any symmetric matrix on a finite list. `laplacian_identity` expresses
the result for the entrywise matrix on a list of distinct labels.
`moment_laplacian_psd` specializes positive semidefiniteness to the sample.

## Support certificates

The row score `ell = sum_i s(i) B(i)` vanishes at `A=0`. On positive
atoms, `2 ell - ell^2 ≤ 1` by the nonnegative square `(1-ell)^2`.
Thus the polynomial certificate `2 s^T m - s^T M s` is at most the positive
support mass, with `m(i)=E[B(i)]`.

Set `s(i)=m(i)/z(i)`, using rational value zero when `z(i)=0`.
`linear_minus_fractional` proves that the polynomial certificate
minus the fractional Cauchy bound `sum_i m(i)^2/z(i)` equals the
paired squared-difference form at these scores. Therefore
`fractional_le_linear_le_support` holds for every valid sample. For positive
quadratic denominator, `fractional_le_ratio_le_support` gives the same
dominance for the ordinary score ratio `(s^T m)^2/(s^T M s)`.
The ratio proof uses scalar rescaling of the polynomial certificate.

## Exact controls

The two positive rows have component counts `(1,1,1)` and `(3,2,1)`,
with unit weights. A weight-2 zero atom is included. The signed score
`(-1,0,2)` has paired energy `55`. Constant scores give zero energy.
A nonconstant score that differs only at an appended zero component also
has zero energy. The zero component has a zero matrix row and preserves
both certificates and the signed-energy fixture.

The fractional bound is `569/315`. The explicit polynomial certificate is
`35969/19845`, with gain `122/19845`, and the score ratio is
`323761/178625`. The original support mass is `2`.

## Cold replay

The four reused sources are byte-for-byte copies of the checked
`A303656-many-label-third.zip`, with hashes in `REUSED.sha256`.
Run `sh replay.sh` from the extracted directory. Elan reads the included
`lean-toolchain`. On the original machine the retained binary can be used
directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The script checks the source manifests, builds in a fresh directory,
audits 43 declarations, and executes the finite rational fixtures.
The permitted axioms are `propext`, `Classical.choice`, and `Quot.sound`.
