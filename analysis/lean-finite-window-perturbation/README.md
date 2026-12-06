# Finite-window moment perturbation certificate

This is the finite algebraic interface of [#2829 at head ce021cc1](https://github.com/Samsen879/a303656/blob/ce021cc1f470daadd988b0160204946336227942/analysis/phase-score-explicit-finite-interface/PROOF.md).
The data are finite rational rows of original height, weighted height, and
nonnegative row mass. Both heights use the same row mass. Validity requires
nonnegative heights and the same positive set. `of_counts_valid` proves
this automatically from nonnegative component counts and strictly positive
scores. In particular, the source height is zero exactly when the weighted
height is zero.

## Bound and numerical gate

Write `A` and `A_v` for the original and weighted heights, respectively.
`Verified` means that the supplied numbers satisfy

```text
m_low <= E[A_v]
E[A^2] <= U + E_Z
d - E_D <= E[A^2] - E[A_v^2].
```

Set `C = U + E_Z`, `B = C - (d - E_D)`. A positive verified `m_low`
forces `E[A_v^2] > 0`, and hence `B > 0`. The previously checked finite
Cauchy theorem then yields the bound on original positive support mass

```text
p >= m_low^2 / B = m_low^2 / (U - d + E_Z + E_D).
```

`Budget.check` returns a floor only when the first lower bound and
denominator are positive and both errors are nonnegative.
`certified_floor` combines a successful numerical check with
`Verified`. The measured inequalities are separate proof inputs.

## Coarse-floor comparison

Given a coarse floor `m_0^2/K` with `K > 0`, the new floor improves it
exactly when

```text
K*m_low^2 > B*m_0^2
```

or, equivalently, `m_0^2*(K-B) > K*(m_0^2-m_low^2)`. A smaller second
cap can be insufficient when the first lower bound has fallen.
`finite_coarse_floor` certifies the error-inclusive comparison with
`K = C` when the source first lower bound is verified.
`nominal_improvement_iff` specializes the arithmetic comparison to
`K = U`. Certifying a nominal floor in a given finite window requires
its own source first and second premises.

## Exact controls

The source's three-atom sample has heights `0,1,3`, weighted heights
`0,2,2`, and masses `1/2,1/4,1/4`. Both first moments are one, the old
second is `5/2`, and the directed drop is `1/2`. With
`m_low=39/40` and both errors `1/20`, the certified floor `507/1120`
beats the sample's verified nominal floor `2/5` and error-inclusive
floor `20/51`.

An over-budget drop error leaves a valid but weaker floor. A thin positive
reduction also fails the comparison once first-moment loss is charged.
Zero and negative denominators are rejected and are inconsistent with
the measured premises. A score with positive height on a source-zero
row fails the support hypothesis.

## Replay

Run `sh replay.sh` from the extracted directory. Elan reads the pinned
`lean-toolchain`. On the original host the retained binary is available
as follows.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The source package uses Lean 4.28.0 Std and reuses the four pinned source
modules listed in `REUSED.sha256`. The script checks hashes, builds from
fresh sources, audits 39 declaration axiom lists, and runs the
executable fixtures. It allows only `propext`, `Classical.choice`, and
`Quot.sound`. Analytic error sizes and any finite onset are external.
