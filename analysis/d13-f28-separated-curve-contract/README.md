# D13 f[28] curve realization and Hasse contracts

## Available library

The actual baseline is Lean 4.28.0 Std, release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. The installed library
contains `Init`, `Lean`, `Std`, and tooling modules. There is no Mathlib
package on the pinned project's import path. The relevant affine,
primality and enumeration modules are project sources. A search of
the installed `src/lean/Init` and `src/lean/Std` produced no elliptic
curve group law, Weierstrass module, or Hasse theorem. The baseline
audit can be repeated with

```bash
prefix=$(lean --print-prefix)
ls "$prefix/lib/lean"
rg -ni 'elliptic curve|weierstrass|hasse bound|hasse theorem' \
  "$prefix/src/lean/Init" "$prefix/src/lean/Std" -g '*.lean'
```

## Checked contradiction

`CurveCount.lean` enumerates the canonical Weierstrass solutions
modulo `p` using the index `p*x+y` and includes one infinity point.
The kernel proves completeness, coordinate bounds, and absence of
duplicates. `order_le_of_cover` combines the prior exact
prime-annihilator theorem with shift cancellation, proves that
the first `q` multiples are distinct, and derives `q ≤ count` from
list membership.

`CurveContract.lean` separates the remaining statements.

- `RealizesReducedCurves` supplies the multiples on this exact
  curve for a relevant prime divisor `p`. It gives the identity,
  the reduced affine point at index one, shift cancellation,
  membership, and agreement with the checked infinity result at
  the one scalar needed by the proof. The prior
  `checked_row_reduces` supplies the reduced point equation,
  nonsingularity, characteristic restriction, and scalar result.
- `HasseUpper` is the upper half of Hasse on the exact point list.
  For `C` the enumeration length it states
  `max(C-(p+1),0)^2 ≤ 4*p`, expressed using natural subtraction.

The kernel proves `C ≤ (u+1)^2` from this bound and `p ≤ u^2`.
Combining these with the checked `q > (u+1)^2` produces the original
small-prime contradiction. Neither semantic premise contains the
`q ≤ count` conclusion. The general field/group realization and
the Hasse upper bound are still external.

## Exact archived attachment and controls

`ArchivedAttachment.lean` uses the exact original eleven-element
`rows`, `top`, and `leaf`. Its source-only theorem accepts the prior
acceptance and leaf-primality proofs as inputs. `CachedAttachment.lean`
supplies those inputs from the prior kernel-checked
`checked_archived_chain` and `leaf_trial_division` declarations.
This mode loads two previously checked modules by pinned hashes.
No archived inverse data are regenerated, and no archived scalar
evaluation runs during either replay. The bundle contains source
and hashes only.

The small curve `y^2=x^3+3x+2 mod 5` has five enumerated points.
The fixture checks the scalar trace for `5P=∞` at `P=(1,1)` and
instantiates the orbit bound. Removing one point fails the coverage
condition. A separate integer fixture tests the squared-excess
inequality at equality and rejects the next count.

The original eligibility, terminal-capture and receipt assumptions
remain outside this artifact.

## Pins and replay

The exact upstream source copies and their parent ZIP pins are
listed in `UPSTREAM.md`. The replay appends the prior affine lemmas
to the archived checker definitions verbatim. It also reuses the
prior symbolic prime descent, omitting its two closed attachment
declarations so the cold path needs no archived evaluation.

Run `bash replay.sh` from the extracted ZIP with the pinned Std
toolchain. To type-check the fully attached theorem using the exact
already verified cache on the selected host, run

```bash
bash replay.sh --prior-cache DIRECTORY
```

The cache is optional and absent from the source bundle. Both
modes cold-build the new declarations and perform a declaration-level
axiom audit.
