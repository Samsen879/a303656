# Weighted fourth-power grouping

For a finite list of labels, give each label an integer shift and a natural-number
weight. The same label may occur multiple times in the list. Let `G(s)` be the
sum of the weights of every list occurrence whose numerical shift is `s`.
The group support contains each occurring shift once.

| Numerical-shift pattern | Coefficient | Weighted sum before applying the coefficient |
| --- | ---: | --- |
| `(4)` | 1 | Sum of `G(s)^4` over shifts `s` |
| `(3,1)` | 4 | Sum of `G(s)^3 G(t)` over `s ≠ t`, with `s` the triple shift |
| `(2,2)` | 6 | Sum of `G(s)^2 G(t)^2` over `s < t` |
| `(2,1,1)` | 12 | Sum of `G(s)^2 G(t) G(u)` over `t < u` with `s ≠ t` and `s ≠ u` |
| `(1,1,1,1)` | 24 | Sum of `G(s) G(t) G(u) G(v)` over `s < t < u < v` |

`LabelFourth.exact_partition` equates the five entries with their ordered,
weighted occurrence counts on the original list. In each of the four slots,
`order4_group` expands the grouped weight as a sum over the original label
occurrences. `LabelFourth.label_fourth` identifies the total with the fourth
power of the original weight sum. `exact_partition_multiplicity` specializes
to `G(s) = m(s) * r(s)` when each of the `m(s)` occurrences at shift `s` has
the same weight `r(s)`.

The proof derives 4 singleton placements for `(3,1)`, 3 pairings and 2 pair
orders for `(2,2)`, and 6 repeated-slot placements and 2 singleton orders for
`(2,1,1)`. For four distinct shifts it selects the unique minimum in one of
4 slots, then uses the previously checked factor of 6 on the greater shifts.
The sum has finite scope.

The executable fixture uses synthetic weights and two distinct labels at shift
28. Its five counts are 898, 5912, 3654, 9312, and 960, totaling 20736. The
`(2,1,1)` row on shifts 2, 8 and 28 has weight 1200 with repeated shift 28
and 960 with repeated shift 8. Using the `(2,2)` coefficient on both
orientations gives 7308 in place of the exact 3654. The assertions in
`Controls.lean` use kernel `decide`. `Replay.lean` prints the corresponding
values as an executable check.

## Replay

From the extracted directory, use the pinned Lean 4.28.0 toolchain.

```sh
sh replay.sh
```

With Elan, the included `lean-toolchain` selects `leanprover/lean4:v4.28.0`.
On the original machine one can also use the retained binary directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The script checks the manifest, builds to a fresh directory, audits
64 individual declarations, and runs the fixture. The audit allows
`propext`, `Classical.choice`, and `Quot.sound`. The archive includes the
unchanged `Weighted.lean` and `Partition.lean` from the cubic bundle, pinned by
`REUSED-CUBE.sha256`. It depends only on Lean Std.
