# Native 223/727 certified pruning

This standalone Lean 4.28.0 Std replay transfers the finite refinement pruning rule to the pinned native export from draft #2682, head `a962fdba303747689836ced0a79daef45cc52710`, over frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The base cell is `(j₀,n₀)=(0,31)` with width 1584. The original orbit labels, weighted projection and reduced shared-phase labels are part of the pin.

The supplied `native.model` and `valid.cert` are byte-identical to the earlier native overlap bundle. The CLI compares the supplied model bytes before checking any certificate. `verify_sound` binds an accepted Lean result to the same source text and typed orbit labels. The Lean proofs include the projection and reduction checks on the selected finite rows.

## Exact scores on the pinned certificate

Conditional score divides branch survivor mass by that branch's eligible mass. Gross score divides the same survivor mass by the complete exported grid's eligible mass of 14. The certificate supplies conditional bounds. Both endpoints of the gross interval are obtained by multiplying by the positive factor (branch eligible mass)/14. Each interval in the original certificate is a point.

| Certificate index and branch | Eligible mass | Absolute survivor mass | Conditional interval point | Gross interval point |
| --- | ---: | ---: | ---: | ---: |
| 0, row `u=7` | 7 | 12728353/2119936 | 12728353/14839552 | 12728353/29679104 |
| 1, row `u=1` | 7 | 224397/37856 | 224397/264992 | 224397/529984 |
| 2, row union | 14 | 25294585/2119936 | 25294585/29679104 | 25294585/29679104 |

The conditional choice keeps index 0. The gross choice keeps index 2. These are objectives on one fixed finite export.

## Pruning and controls

A branch is pruned only when its upper endpoint is strictly below an eligible rival's lower endpoint. The rule is definitionally the previous refinement rule on refinement jobs. It preserves every maximizer for any simultaneous assignment enclosed by the intervals, and two equally scoring branches cannot eliminate each other. On accepted native input the interval theorem applies to the exact finite scores for the selected normalization.

- `wide.cert` only raises the row-union upper endpoint to the row-7 lower endpoint. Conditional pruning keeps indices 0 and 2 because both can maximize within those intervals alone. The exact native conditional union score is lower.
- A separate kernel control slices the same pinned row `u=7` at shared phases 1, 2 and 0. Phases 1 and 2 each have exact conditional score 1 and both survive. Phase 0 has score 8737/2119936 and is pruned.
- `changed-label.model` changes the original 223 label 81 to 82. The projected weighted table and all original 223 rejection weights over both selected 182-address rows agree with the genuine export. Reusing the exact same bounds still gives `REJECT model` because the original label is part of source identity.
- `forged.cert` reuses the genuine export and lowers an upper bound below the true score. The CLI gives `REJECT bounds`.

## Replay

Use Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. The script checks source hashes, compiles in a fresh directory, audits theorem dependencies, and invokes the executable on the original and edited inputs.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The optional exporter hashes the four pinned upstream Python files before regenerating the model. Its output was checked byte-for-byte against the shipped native model.

```sh
python3 -B export_from_upstream.py /path/to/pinned/analysis/overlapping-clock-width-certificate | diff -u native.model -
```
