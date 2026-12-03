# Backward refinement of finite successor ledgers

`BackwardLedger.lean` imports only Std. At the terminal layer,
`refined` groups states by the designated terminal observation.
At each preceding layer it pairs the current observation with the
Boolean set of reachable blocks of the refined next layer.

`refined_sufficient` proves the resulting ledger is sufficient on the
supplied finite rows. `refined_coarsest` proves that every sufficient
ledger refines it. Here sufficiency requires same-key states to have
the same current observation and exactly the same set of next **ledger
blocks**. Multiplicities have no effect. No condition applies to states
outside the supplied rows.

The ledger preserves original observable words, as proved by
`refined_preserves_trace`. Ordinary trace equivalence can identify
more states. A synthetic nondeterministic fixture has one source
offering separate branches for terminal observations 5 and 6, and
another source offering one branch with both observations. Both
sources produce the same words and the backward ledger separates them.
The earlier boundary-key minimum applies when next keys are observable.
The minimum for raw traces can differ once the branching correlations
between possible continuations are hidden.

## Native signed CRT slice

The original D=13 j=1 key (111361,17), state 77, is read from the
[#3323 manifest at b142a5141593ee6ec7c29689f8146ae17dbccfdb](https://github.com/Samsen879/a303656/blob/b142a5141593ee6ec7c29689f8146ae17dbccfdb/analysis/d13-j1-111361-17-cross-owner-order/SHA256SUMS.txt).
Its receipt SHA-256 is
`428acc2d8c633ac91d007ae4fc20439fe947e4fe330fe8734038fd09968bfe95`.
The source supplies the original chart stride 279072.
The [pinned #3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
and F34 source give the actual e cut, denominator, original numerator N,
receiver and signed L window.

Intersect the original state-77 chart with u = 497 modulo 1040.
Its inclusive endpoints are 1229409899911483612165457 and
1255850028770412435397937, with step 18139680 and 1457585186669712
projected addresses. Lean checks the exact window and sign. Under
e = E*u and the exact original quotient e*k=N, the trace
g*k - 13*F*G*e is 716 modulo 1040. At the first address the
quotient digit is 81 modulo 1040, and N mod e is nonzero.

The complete joint signed shortlists at precisions 4, 8 and 40 have
4, 16 and 64 rows. Edges reduce both signed root residues along
104 | 208 | 1040. Lean checks the complete lists, literal inverse
divisions and the two doubled norms, and proves that any original
signed roots on the slice with e*k=N give a path in this graph.

The first and middle observations are lower-root parity. The terminal
observation is the **canonical projected lower label** modulo 3.
Since 3 does not divide 1040, this is a read of the canonical finite
state. No conclusion about the original unprojected root modulo 3 is
drawn. Starting labels (34,34) and (86,34) have the same observed
prefixes and full words (0,0,j) for j in {0,1,2}. Their respective
middle branch blocks carry terminal sets {{1,2},{0}} and
{{0,1},{2}}. A sufficient successor ledger must keep the two starts
separate. The verified block counts are 2, 4 and 3.

This is a local projected result, with no stock computations or
inference of an original witness. The stock result recorded by #3323
is independent of this module.

## Cold replay

Use Lean 4.28.0 Std, Python 3, unzip and sha256sum.

```sh
sh replay.sh Q6cJointReceiverCut-Std.zip Q6cReceiverReconstruction-Std.zip Q6cNativeF34-Std.zip
```

The script checks input bytes, regenerates the chart and shortlists,
rebuilds sources in a fresh directory and audits 23 declarations.
The only allowed axioms are `propext`, `Classical.choice` and
`Quot.sound`.
