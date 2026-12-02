# Overlapping label-subcount split

A sample row consists of total value `A`, subcount `B`, and a rational
weight. `Valid` requires nonnegative row weights and `0 ≤ B ≤ A`.
The expectation `E` in the formulas is the weighted sum using the supplied
weights. Each positive row retains height `A` in both cells, with its
weight multiplied by `B/A` and `1-B/A`, respectively. Both fractions
are defined to be zero at `A=0`.

| Contribution | Subcount cell | Complement cell |
| --- | --- | --- |
| Support | `E[(B/A) 1_(A>0)]` | `E[(1-B/A) 1_(A>0)]` |
| First | `E B` | `E(A-B)` |
| Second | `E(AB)` | `E[A(A-B)]` |
| Third | `E(A^2 B)` | `E[A^2 (A-B)]` |

`integral_split` proves conservation for every rational integrand
vanishing at zero, including the support indicator and positive powers.
`moments_exact` gives the two contributions in every positive degree.
A row with `0 < B < A` contributes to both cells.

For positive first and second moments in both cells, call their values
`mH,mL,zH,zL`, and write `m=mH+mL` and `Z=zH+zL`. Define the signed
contrast `H=E[A(B-rho A)]` with `rho=E B/E A`. Lean identifies
`H=zH-rho Z` and proves the cross-multiplied identity
`m * H = mL*zH - mH*zL`.

The two-cell identities give the exact increase in each finite lower bound.

- Cauchy support has coarse value `m^2/Z` and gain
  `m^2*H^2/(Z*zH*zL)`.
- Weighted Jensen third has coarse value `Z^2/m` and gain
  `H^2*(1/mL+1/mH)`.

Each gain is positive exactly when `H ≠ 0`. `original_contrast_floors`
proves that the coarse value plus its gain is at most the original sample's
support mass or third moment, respectively.

## Exact controls

Both samples have `A=(0,1,3)` and weights `(3,1,1)). The two subcounts
are `(0,1/2,3/2)` and `(0,1/4,7/4)`. Both first masses are `2` in
each sample. The respective contrasts are `0` and `1/2`, giving respective
pairs of gaps `(0,0)` and `(8/495,1/4)`. In the second sample the
fractional support shares are `5/6` and `7/6`, and the third contributions
are `16` and `12`. The weight-3 zero atom contributes zero to both cells.

The bundled `TwoCell.lean` is reused unchanged from the #2813 finite
two-cell increment. `SignedSupport.lean` and `TwoPoint.lean` are reused
unchanged from the #2809 finite signed-support increment.
`REUSED.sha256` verifies their source identities.

## Cold replay

Run `sh replay.sh` from the extracted directory. Elan reads the included
`lean-toolchain`. On the original machine the retained binary can be used
directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The replay validates the source manifests, builds to a fresh directory,
audits 43 declaration axiom lists, and runs the executable controls.
The audit allows `propext`, `Classical.choice`, and `Quot.sound`. The
argument concerns finite rational samples.
