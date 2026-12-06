# Finite signed-root CRT joins

The base precision is explicit. For a finite ordered list of further
precisions, `period_iff` proves membership at their accumulated LCM
exactly when the same signed label passes every component. The
precisions can be large and can share prime factors.

For each step, `checkMerge` checks that every pair in the two supplied
frontiers with equal overlap keys has an agreeing output, and that each
output is admissible. `merge_exact` and `chain_exact` propagate certified
coverage and soundness through any number of steps. Canonical uniqueness
per matched pair is inherited from `SignedDigitCRT.unique_canonical_glue`.
A supplied local frontier must cover every admissible reduction. A list
of passing samples alone cannot supply this premise.

`panel_empty_local` rejects if any local frontier is certified empty.
`panel_empty_pair` rejects if two certified covering frontiers have
disjoint overlap keys. `reject_projected` allows a common additional
physical or signed restriction with its own coverage proof. This is
useful for frontiers smaller than the full local shortlist. The Boolean
checkers visit only supplied lists. Their current pair comparison is
nested, and the code supplies no subquadratic complexity bound.
The synthetic control rejects lowering the same signed root to opposite
labels at precisions 18 and 45 with shared gcd 9, even though each
selected tuple passes individually. A separate check rejects omitting
an output for a matching pair.

## Original D=13 scope

The immutable [#3342 manifest](https://github.com/Samsen879/a303656/blob/9b0c259ad59e5412fea924075ee01b4194c3d651/analysis/d13-j1-1649-17-square-density/SHA256SUMS.txt)
pins the original shallow key (1649,17), receiver 1694572635, state 58.
The reported owner orientations are (31,33) and (33,31). The chart and
signed physical window are read from the original receipts. Lean uses
the separately pinned original receiver from the #3337 F34 bundle,
and the physical e endpoints and denominator from [#3016 at
1a43c693f52966548e453250017e3fd3d3be2db7](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).
The included receipt SHA-256 values and exact receiver source hash are
checked in `export_1649.py`.

The actual product coordinate is e=E*u and the literal quotient premise
is e*k=N. With K=g*N and J=13*F*G, the exact trace is T=g*k-J*e.
Clearing the lower square gives

    e^2*(sigma-T^2) = -J^2*e^4 + (sigma+2*K*J)*e^2 - K^2.

At e=1339 or 2958 modulo 4297, the derivative vanishes and the cleared
value is 7420919 = 4297*1727 modulo 4297^2. Lean proves the depth-two
square obstruction using the trial divisors through 65 and Bézout
cancellation. The original scalar square tests can pass at depth one
(the coarse control gives 0 and 1765^2). The depth-two obstruction
certifies an empty local signed shortlist and therefore a vanishing
panel [4297,17^3,17*19,4297^2]. No enumeration of that panel runs.

The two disjoint exact projected slices have common stride 1199172384.

| e mod 4297 | First u | Last u | Projected addresses |
|---:|---:|---:|---:|
| 1339 | 83025055102512266752200001 | 84810621621529350667345345 | 1488999032033317 |
| 2958 | 83025055102512266218335265 | 84810621621529350133480609 | 1488999032033317 |

The kernel proves the membership equivalence, endpoint counts, and
loss of the last address when the upper cut removes it. Across both
slices the count is 2977998064066634 projected addresses. If an address
has the exact original quotient, the theorem excludes the original
signed A-side roots on that address. Authentic stock membership,
source candidate classification, and the rest of the key are outside
the result. No stock computation or witness inference is used.

## Cold replay

From the unpacked source directory with Lean 4.28.0, Python 3, unzip and
sha256sum on PATH, run with the four prior source archives in order.

```sh
sh replay.sh Q6cSignedDigitCRT-Std.zip Q6cJointReceiverCut-Std.zip \
  Q6cReceiverReconstruction-Std.zip Q6cNativeF34-Std.zip
```

The script verifies input bytes, regenerates the Lean chart input,
compiles from fresh sources, and audits 32 declarations. The axiom
allowlist is `propext`, `Classical.choice`, `Quot.sound`.
