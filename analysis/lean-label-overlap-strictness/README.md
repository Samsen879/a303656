# Strict support improvement from a positive overlap edge

This increment reuses the checked finite many-label model and pair-energy
identity. The sample weights are nonnegative rationals, and the component
counts in each row sum to the original total. Support, first moments and
second moments retain their original weighted normalization.

## Edge criterion

For the overlap matrix `M(i,j)=E[B(i)B(j)]`, a separating edge is a pair of
listed labels with `M(i,j)>0` and unequal scores. `energy_zero_iff` and
`energy_positive_iff` prove the exact zero and positive alternatives.
The corresponding Laplacian statements use a list of distinct labels.
`edgeScan` checks the finite list, and `edge_scan_true` proves its
equivalence with existence of a separating edge.

For a symmetric matrix, `edge_le_energy` gives the full contribution
`M(i,j)*(s(i)-s(j))^2` of one distinct unordered pair as a lower bound.
`overlap_positive_of_row` lets a single positive-weight row with both
component counts positive certify that its edge is present. A component
with zero first moment has a zero matrix row and column and zero
fractional score. Its positive moments vanish by the earlier checked
many-label theorem.

## Fractional-score strictness

For the explicit scores `s(i)=m(i)/z(i)`, put
`F=sum_i m(i)^2/z(i)`, `Q=s^T M s`, and let `E` denote the paired
energy. Lean proves `s^T m=F` and `F-Q=E`. The polynomial certificate
exceeds `F` by exactly `E`. If `Q>0`, the ordinary score ratio
`R=(s^T m)^2/Q` satisfies the exact formula

```text
R - F = (F/Q) * E.
```

Thus both certificates improve strictly exactly when a positive overlap
edge separates the fractional scores. The ratio theorem requires a
positive denominator. The polynomial theorem uses the earlier rational
zero convention and does not require positive total mass.

## Exact controls

Both samples have original heights `(0,1,2)` and row weights `(3,1,1)`.
The two nonzero components have first moments `1,2` in both.

- Disconnected counts at the positive rows are `(1,0)` and `(0,2)`.
  Scores `1,1/2` differ, the cross overlap is zero, and the fractional
  and ratio bounds both equal `2`.
- Bridged counts are `(0,1)` and `(1,1)`. The second row certifies edge
  `(0,1)` of weight `1`. Its energy `1/36` gives the exact polynomial
  gain from `11/6` to `67/36`; the ratio is `121/65`.
- Appending the zero component leaves the scan and ratio unchanged.
  The original support is `2` and total row mass is `5` in both samples.

## Replay

The reused modules are byte-for-byte from the checked
`A303656-label-pair-energy.zip` and pinned in `REUSED.sha256`.
Run `sh replay.sh` from the extracted directory. Elan uses the included
`lean-toolchain`. The original machine can use the retained binary.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The replay verifies hashes, builds in a fresh directory, audits
37 declaration axiom lists, and runs the executable controls.
It accepts only `propext`, `Classical.choice`, and `Quot.sound`.
