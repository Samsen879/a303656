# Two-cell Cauchy and Jensen gaps

For positive rational first moments `mL,mH` and second moments `zL,zH`,
write `m=mL+mH`, `Z=zL+zH`, `rho=mH/m` and `e=zH-rho*Z`.

| Declaration | Exact gap, fine minus coarse |
| --- | --- |
| `Split.cauchy_gap_identity` | `mH^2/zH + mL^2/zL - m^2/Z = m^2*e^2/(Z*zH*zL)` |
| `Split.third_gap_identity` | `zH^2/mH + zL^2/mL - Z^2/m = e^2*(1/mL+1/mH)` |

The two gaps are strictly positive exactly when their respective cell ratios
differ. The generic identity `square_gap_identity` uses arbitrary rational
numerators and positive rational denominators.

Given `LH ≤ zH`, `Z ≤ U` and `U/2 < LH`, the denominator
`Z*zH*zL` is positive and at most `U*LH*(U-LH)`. The proof first bounds
`zL ≤ U-zH` and then uses the decreasing half of `x*(U-x)`.
Also `LH-rho*U ≤ e`. For any nonnegative `d ≤ LH-rho*U`, the certificates
are `m^2*d^2/(U*LH*(U-LH))` and `d^2*(1/mL+1/mH)`.
When `LH-rho*U ≥ 0`, take `d=LH-rho*U`. The unconditional version uses
the positive part. A matched-ratios control has both gaps zero with
`LH-rho*U=-3/4`, so squaring that negative value would give a false
positive bound. A separate control shows why the half-interval restriction
is needed. A positive fixture attains both directed bounds exactly.

## Source controls

The controls use the arithmetic of [#2813 at the pinned head](https://github.com/Samsen879/a303656/blob/e22d96e20ee7a24acca77ec97621f44e2de02126/analysis/ordinary-targeted-mod120-third-support/PROOF.md).
The exact first profiles are `11/2400` and `1/100` with `rho=24/35`.
The coarse cap is `0.002500443`. The exact light and heavy prefix fractions
are the output of the pinned `prefix(128)` on 45 terms. The two scale
endpoints are the source 24- and 25-term rational sums, also evaluated
inside Lean. In the pinned source directory, the extraction command is

```sh
python3 -B -c 'from verify import prefix, first_split, lower_upper_mu; print(prefix(128)); print(first_split()); print(lower_upper_mu())'
```

The extraction used the source files checked against their pinned
`SHA256SUMS`. The source `verify.py` Git blob is `c0fe722a7ed72daa2c9d846d44b633cb2374dc96`.
The Lean checks treat the prefix fractions as supplied inputs and verify
their printed brackets. They transport the certificate brackets to every
rational scale between the supplied endpoints by exact monotonicity.

| Quantity | Published outward interval |
| --- | --- |
| Directed defect | [0.000156618672662, 0.000156618672663] |
| Relative third certificate | [0.000019874790136, 0.000019874790137] |
| Added support certificate | [0.000273255323, 0.000273255324] |
| Upper enclosure of the heavy capacity floor | [0.001850550825204, 0.001850550825205] |

`instance_gains` converts the two lower endpoints into conditional lower
bounds for the two gaps in a finite rational split with the declared
profiles and directed second bounds. The formal statements concern
finite rational arithmetic. The published analytic inputs are represented
by the supplied rational parameters and hypotheses.

## Cold replay

Run `sh replay.sh` from the extracted directory. Elan uses the included
`lean-toolchain`. To use the retained binary on the original machine, run

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The replay checks the source manifest and the Lean version before building
from a fresh directory and auditing 33 theorem declarations. It then
runs the exact executable controls. The audit allows `propext`,
`Classical.choice`, and `Quot.sound`.
