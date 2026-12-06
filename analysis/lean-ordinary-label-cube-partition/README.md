# Exact third-cube decomposition by numerical shift

This isolated Lean 4.28.0 Std bundle formalizes the finite label
decomposition used in
[pinned #2802](https://raw.githubusercontent.com/Samsen879/a303656/e4c61bab55977dc17265de6605c2e5bc82a7168a/analysis/ordinary-third-moment-repeat-terms/PROOF.md).

For any finite ordered list of labels, any integer-valued shift map, and
any natural-valued label weights, write \(g_s\) for the sum of the
weights at numerical shift \(s\). The list is used as an occurrence
list throughout. Label equality and label sorting are unnecessary.
The list of numerical shifts used for the grouped sums has one entry
per shift. Lean proves the componentwise identity between the original
ordered triples and the following three sums:
\[
 \sum_s g_s^3,\qquad
 3\sum_{s\ne t}g_s^2g_t,\qquad
 6\sum_{s<t<u}g_sg_tg_u .
\]
The mixed term distinguishes the repeated side. Its three slot
placements are proved equal by swapping coordinates in the weighted
sum. The distinct term uses the six strict orders of three integer
shifts and the same swap identities. The proof also gives the
pushforward of the weighted ordered-triple sum for an arbitrary
coefficient depending on the three shifts.

When the weight depends only on the shift, the group factor is
\(g_s=M_s r_s\), where \(M_s\) counts label occurrences. The bundle
also proves that the sum of the three parts is the cube of the total
weight. Both statements extend to finite sums with time-dependent
weights on cuts \((L/D,U/D]\) with positive integer denominator \(D\).
The cut enumerates exactly the integers from \(\lfloor L/D\rfloor+1\)
through \(\lfloor U/D\rfloor\).

## Native controls

- The labels \((1,2)\) and \((3,0)\) are distinct and have shift \(28\).
  At \(n=28\), each has the single canonical zero-norm witness. The
  fractional cut \((111/4,112/4]\) contributes eight ordered
  all-equal-shift choices from those two labels. The next cut
  \((112/4,113/4]\) excludes the atom.
- The pinned cut \((27,28]\) with the source's three labels for
  shifts \(26,28,28\) gives \((9,18,0)\), with an empty control on
  \((28,28]\). The mixed orientations at \(n=52\) for shifts \(2,52\)
  give \(12\) and \(6\).
- The executable independently evaluates both formulations on the
  native cuts from \(X=107/4\). They agree at \((70,468,252)\) for
  \((0,26]\) and \((333,2460,2166)\) for \((26,53]\). The theorem
  proves agreement in every window. The literal totals for these
  two full windows are executable controls.

The native enumerator reuses the canonical pair and original label
definitions from the previous #2782 bundle. Completeness and absence
of duplicates are checked for the native fibers and label list. The
scope is exact finite counting.

## Replay

Run `./replay.sh` with the bundled Elan pin, or use the verified binary.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script verifies both source manifests, builds from scratch, audits 46
declarations, and runs the native controls.
