# Mixed finite-refinement and stationary observer certificate

`MixedObserver.lean` composes the existing bounded closure verifier and
the existing stationary post-fixed checker. A finite prefix can have
different alphabets and transitions at every layer. A single explicit
layer repeats forever after the prefix. The verifier first checks the
exact prefix frontiers. It then checks that one safe, post-fixed pool
contains every state in the last frontier. An empty final frontier has
no words crossing the seam.

`boundary_checked` exposes the exact handoff theorem for each complete
prefix word. `verified_mixed_run` gives safety at every finite length,
including words stopping inside the prefix. `language_inclusion`
translates this to inclusion of concretely observed reference words in
the target. It leaves any further changes to the tail model to a new
certificate.

## Original D=13 fixture

The original j=1 chart here is the signed key (148417,1), state 58,
from [#3300 at 848372874450d3f24d4aa0ac7b5b35176455e3fc](https://github.com/Samsen879/a303656/blob/848372874450d3f24d4aa0ac7b5b35176455e3fc/analysis/d13-j1-148417-1-owner31/SHA256SUMS.txt).
The exact receipt SHA-256 is
`84709b20d7c31e86d191334dcee864e5198f0b47972bb36379703efb59a169e2`.
The verified F34 archive and #3016 handoff supply the original
receiver, numerator and physical e cut.

Start at the second stride after the published state-58 lower endpoint.
Intersect its band with this u class modulo 728. The resulting closed
physical slice is

| Field | Value |
|---|---:|
| First u | 922457103054520214278177 |
| Last u | 942295795319282131993345 |
| Stride | 25395552 |
| Projected addresses | 781187676675110 |

Lean verifies the phase 1 condition, the physical endpoints, and the
conditional trace under e=E*u and the **exact integer** quotient e*k=N.
The quotient digit is 73 mod 728 and the trace is 228 mod 728 on that
model. The first projected address has nonzero original N mod e.

The prefix uses real joint signed-root tables at precisions 7, 14 and
28. Their padded moduli are 182, 364 and 728, and their complete
shortlists have 4, 4 and 16 pairs. The edges reduce both signed root
labels, and the visible digits change from lower mod 7 to upper
mod 364 to upper mod 728. The conditional original-root theorem
gives a path through all three true precisions. The tail then repeats
fixed precision-28 upper and lower label queries on the same root
pair. The reference uses the independent fine marginal grid.

The independently generated prefix frontiers have sizes 1, 2, 4 and
9. The 41-state post-fixed pool covers every seam state. The test
also checks a smaller pool that is safe and post-fixed from one seed.
It misses the live entry reached by [(0,6),(1,342),(2,706)], so the
mixed verifier rejects it. The accepted certificate continues that
entry through four more fine observations.

This is inclusion for the finite projected tables with the explicitly
frozen precision-28 tail. It does not imply survival at a higher
precision or stock membership. The independent #3300 stock exclusion
is not replayed.

## Cold replay

Use Lean 4.28.0 Std, Python 3, unzip and sha256sum. Pass the directory
containing the six prior immutable source archives named in the script.

```sh
sh replay.sh /workspace/shared
```

The script verifies the input pins, regenerates the exact tables and
certificate, compiles in a fresh directory and audits 21 declarations.
Only `propext`, `Classical.choice` and `Quot.sound` are allowed.
