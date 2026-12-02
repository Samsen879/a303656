# Native overlap model and conditional interval replay

This standalone Lean 4.28.0 Std bundle applies the rational conditional-branch checker to the **native** 223/727 regression of [A303656 draft #2682](https://github.com/Samsen879/a303656/pull/2682). It uses immutable head `a962fdba303747689836ced0a79daef45cc52710` over frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The upstream draft's separate dense example is synthetic. The model here is the genuine fixed-row native regression.

The model export comes from the hash-verified native projection and private-digit reduction in the [pinned upstream source](https://github.com/Samsen879/a303656/tree/a962fdba303747689836ced0a79daef45cc52710/analysis/overlapping-clock-width-certificate). It records the original orbit labels, projected weighted labels, reduced labels, base cell `(j₀,n₀)=(0,31)` of width 1584, and selected `u` rows 7 and 1. The immutable original orbit label lists are inputs from that source.

## Model identity and finite bounds

`NativeOverlap.lean` rebuilds the projected and reduced models from the typed pinned labels. It checks the projection against the original affine labels at every address in both 182-label blocks. In all 14 row/phase cells it also checks the two marginal weights and their joint moment against the uncompressed source labels. The reduced model represents the two weighted rejection events with four outcome atoms per shared phase. The full model has 56 weighted atoms.

The input model is verified token-for-token against that typed model. ASCII whitespace separates tokens. The input can vary layout, while all values, names and order must match. The certificate supplies only endpoints. `verifyNative_sound` connects acceptance to that exact model identity and to the rational branch bounds. The altered-model control changes the original 223 label 81 to 82. This leaves the projected table unchanged in this base cell. It still fails model identity because the original label is part of the pin.

| Certificate branch | Eligible native quotient rows | Exact conditional survivor proportion |
|---:|---|---:|
| 0 | 7 | 12728353/14839552 |
| 1 | 1 | 224397/264992 |
| 2 | 7 and 1 with equal weight | 25294585/29679104 |

The parent row union has eligible mass 14 and its two disjoint children have mass 7 each. Lean proves its exclusion proportion is 4384519/29679104. This is a finite weighted model on the selected rows.

`ConditionalTree.lean` proves exact binary recombination by eligible mass. It also proves interval recombination for an arbitrary finite binary tree with disjoint exhaustive splits and positive leaf eligible masses. Bounds are converted to absolute survivor mass, added, then divided by the parent mass. The native nested control splits the compatible row again at shared phase zero and recovers the exact parent interval.

The genuine interval file is accepted. The forged interval file parses but lowers the first branch's upper endpoint by 1/14839552, so the checker rejects it. The forged interval and altered original label are separate countercontrols.

## Replay and provenance

Run `LEAN=/path/to/lean ./replay.sh` with Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. The script verifies hashes, rebuilds every Lean module from source, audits theorem dependencies, and uses the same file-based checker for acceptance and both rejections. It requires Lean and standard shell utilities only.

To regenerate the model export from the pinned source, run

```sh
python3 -B export_from_upstream.py /path/to/pinned/upstream/source | diff -u native.model -
```

It verifies the upstream source hashes before importing the upstream exporter. It is a provenance check and is outside the Lean replay dependency chain.

This bundle checks the finite model and exact interval claims on these selected rows. The full upstream graph-width certificate, orbit-label derivation, and any natural sequence-density inference are outside its proof scope.
