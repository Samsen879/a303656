# Exact greedy allocation under a shared cap

The input is a finite list of triples, treated as a fixed loss-and-cap profile.
The theorem assumes nonnegative rational losses and component caps, losses
listed in nonincreasing order, and a nonnegative rational shared cap `Q`.
The algorithm replaces the input masses and preserves the losses and caps
in their original order, including tied losses.

Proceed down the list. Fill a component to its cap if the remaining mass
exceeds that cap. Otherwise put the remaining mass there, set later masses
to zero, and use the current loss as the threshold. If the list is exhausted
with mass remaining, the threshold is zero.

Lean proves that the allocation is feasible and uses exactly
`min(Q, sum C_i)` mass. The returned threshold is nonnegative. Its value
makes the checked shared-cap inequality exact:

```text
sum L_i q_i = lambda * Q + sum max(L_i - lambda, 0) * C_i.
```

`greedy_optimal` proves that every feasible allocation with the same
ordered loss-and-cap profile has value at most the greedy value.
`greedy_threshold_optimal` proves that the returned threshold minimizes the
right-hand side over all nonnegative rational thresholds. Both reuse the
unchanged `SharedCap.shared_cap_bound`.

## Exact controls

| Case | Cap | Chosen threshold | Optimal value |
| --- | ---: | ---: | ---: |
| Uneven interior cutoff | 13/50 | 2 | 99/100 |
| Cap above total capacity | 1/2 | 0 | 113/100 |
| Zero cap | 0 | 5 | 0 |
| Cutoff inside a tie | 2/5 | 3 | 8/5 |

The first profile has losses `(5,3,2,0)` and caps
`(3/25,11/100,1/10,1/10)`. Its interior cutoff puts `3/100` in the third
row. Its total capacity is `43/100`, so the slack-budget fixture fills every
row. The tied profile has losses `(5,3,3,1)` and fills the two tied rows by
`3/20` and `1/20`.

## Replay

Run `sh replay.sh` from the extracted directory. Elan uses the included
Lean 4.28.0 toolchain pin. The retained binary in the original workspace
can also be used directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The script checks the source manifest, verifies the prior shared-cap
source hash, builds in a fresh directory, audits 24 declarations,
and runs the exact fixtures. Only `propext`, `Classical.choice`, and
`Quot.sound` are permitted. The result concerns finite rational algebra.
