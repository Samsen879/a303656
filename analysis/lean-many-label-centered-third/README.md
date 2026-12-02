# Finite overlapping label components

A row has rational total `A`, nonnegative weight, and a rational count
`B(i)` for each component in an explicit finite list. Validity requires
all listed counts to be nonnegative and their sum to equal `A) in each
row. The list defines the component occurrences used in every sum.

`project` views any one component through the checked `MixedLabel.Sample`
interface. Its share is the original `MixedLabel.highShare`, which is
`B(i)/A` at positive `A` and zero at `A=0`. The shares sum to the support
indicator. `complement_shares` proves that the sum over the remaining
components agrees with the original `MixedLabel.lowShare` for the chosen
component.

`integral_split` proves exact conservation for every rational integrand that
vanishes at zero. Its specializations cover the support indicator and
every positive moment. `cell_moment` also gives the individual degree
`k+1` contribution as the weighted sum of `B(i)*A^k` for every `k ≥ 0`.

## Centered third-moment gain

Let `m(i), z(i)` be the first and second moments in component `i` and
let `M, Z` be the original first and second moments. Conservation identifies
them with `sum m(i), sum z(i)`. When `M > 0`, the finite identity is

```text
sum_i z(i)^2/m(i) - Z^2/M
  = sum_i (z(i) - (Z/M)*m(i))^2/m(i).
```

`centered_gain_identity` proves the algebra for any finite list and supplied
first/second data, with `m(i)=0` implying `z(i)=0`. In the label model,
`zero_first_moments` proves that a component with zero first moment has
every positive moment zero. Its centered term and third-moment floor are
zero, using Lean's rational zero division convention. Nonnegative first
moments make the centered sum nonnegative.

`centered_third_bound` gives `Z^2/M` plus that gain as a lower bound
for the actual finite third moment. It uses the checked two-point moment
module's Cauchy inequality on each component with positive first moment.

## Exact fixtures

Both positive rows have positive shares in all three components. Their
first moments are `4/3` each, second moments are `23/6, 7/2, 8/3`, and
third moments are `34/3, 10, 20/3`. The centered gain is `13/24`, so the
finite third-moment floor improves from `25` to `613/24` for an actual
third moment of `28`. Appending a fourth component with all counts zero
preserves the floor and gain. The weight-3 zero atom retains its whole
sample weight and contributes zero to every share.

## Replay

`MixedLabel.lean`, `SignedSupport.lean`, and `TwoPoint.lean` are
included verbatim from the checked mixed-label increment. Their source
identities are pinned in `REUSED.sha256`. The argument uses Lean Std only.

Run `sh replay.sh` from the extracted directory. Elan reads the pinned
`lean-toolchain`. A retained binary on the original machine can be used
directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The replay checks source hashes, builds to a fresh directory, and prints the
axioms of 49 declarations. It allows only `propext`,
`Classical.choice`, and `Quot.sound`, then runs the executable controls.
