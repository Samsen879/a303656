# Active-row shared-cap certificate

A row has a nonnegative rational loss `L_i`, mass `q_i`, and cap `C_i`
with `0 ≤ q_i ≤ C_i`. Given a common mass cap `Σ q_i ≤ Q`, Lean proves

```text
Σ L_i q_i ≤ λ Q + Σ max(L_i − λ, 0) C_i
```

for every rational `λ ≥ 0`. The row proof bounds the remaining excess
above `λ q_i` by the row cap. The nonnegative threshold then lets the
shared cap replace the sum of actual masses.

`ThirdThreshold.lean` sorts complete triples by decreasing loss using
Lean Std's stable sort and proves that it preserves the sums. With at
least three rows, `thirdCap` uses the third-largest loss as `λ`.
Only the first two sorted occurrences can have positive excess. If a
leading loss ties the threshold, its term is zero. The theorem applies
to every finite list with at least three rows, and the generic threshold
bound also applies to shorter lists.

## Exact controls

For losses `(5,3,2,0)`, caps `(3/25,11/100,1/10,1/10)`, and shared cap
`13/50`, Lean proves that every feasible mass allocation has loss at most
`99/100`. The allocation `(3/25,11/100,3/100,0)` has total `13/50` and
attains that value. Using the stale shared cap `1/5` in the same
threshold formula produces `87/100`, which the feasible allocation
exceeds. Its total violates that old cap.

The unsorted tie fixture has losses `(1,3,3,5)`. Sorting gives
`(5,3,3,1)`, the third threshold is `3`, and only the row of loss `5`
incurs positive excess. The fixture attains the bound `8/5`.

## Replay

Run `sh replay.sh` from the extracted directory. Elan reads the included
Lean 4.28.0 toolchain pin. On the original machine the retained binary
is available as follows.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The replay checks the source manifest, builds in a fresh directory, audits
22 declarations, and runs the exact fixtures.
The permitted axioms are `propext`, `Classical.choice`, and `Quot.sound`.
All statements concern finite rational algebra.
