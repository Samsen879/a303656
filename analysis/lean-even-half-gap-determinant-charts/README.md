# Even-half-gap determinant charts

This standalone Lean 4.28.0 Std bundle checks the exact two-chart reduction in [PR #2773](https://github.com/Samsen879/a303656/pull/2773). The [pinned proof](https://raw.githubusercontent.com/Samsen879/a303656/a4e56267fb257f807531df2977ebb01d36592f57/analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md) at commit `a4e56267fb257f807531df2977ebb01d36592f57` matches SHA-256 `c1143ff0a031ecbf0a8d77bb4bca9354761153721130e8fbd2e4f5746560c3a1`.

## Chart bijections

Write the squared-norm gap as 2H with H even, and put J=H/2. The Lean parameter is J, so the gap is 4J. If D=U−V and S=U+V, all four coordinates have one common parity. The checked charts are disjoint and exhaustive.

- The even chart uses D=2(a,b) and S=2(d,−c), with det M=J. Its inverse gives U=(d+a,b−c) and V=(d−a,−c−b). Every integer matrix of determinant J is allowed.
- The odd chart uses D=(a+b,a−b) and S=(d−c,d+c), with det M=2J. Each row has exactly one odd entry, in the same column in both rows. The inverse gives U=(S+D)/2 and V=(S−D)/2.

The bundle checks both inverse equations in each chart and for their disjoint union. The shared signed-vector identities are bundled as source in `SumDiff.lean`.

## Exact cuts and finite controls

For n=s+‖U‖² and t=s+4J, Lean proves n−t=‖V‖². The even chart has Frobenius square n−s−2J and the odd chart twice that value. Subtracting 2 det M gives n−t in the even chart and 2(n−t) in the odd chart. The squared lower cut is strict and the upper cut is closed, including for rational endpoints with positive cleared denominator. The odd chart cannot attain n=t because its Frobenius square is 2 modulo 4.

At shifts 2 and 6, the n=6 zero-norm example is in the even chart and n=7 has an odd-chart witness. At n=19 the canonical pair U=(1,4), V=(2,3) is in the odd chart, but its 64 distinct signed ordered images split evenly between the two charts. The bounded controls also keep the two labels (1,2) and (3,0) for shift 28 separate, and test witness membership in the native fractional window (107/4,107/2].

## Replay

From a fresh extraction with Lean 4.28.0 Std, run

```sh
LEAN=lean sh replay.sh
```

The script verifies hashes, compiles in a fresh directory, checks kernel axiom dependencies, and runs the finite controls. The results are exact integer arithmetic and finite checks.
