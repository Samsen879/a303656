# The actual index-1 rank-one parents through 11^8

This is a separate stratum from the rank-zero plane. A coefficient-certified graph on 27 unit rows gives 110 distinct original-coordinate mod-121 parents. Of these, 55 first fail at 11^6, 22 at 11^7, and 11 at 11^8. The 22 surviving parents are i=4 and i=9 for all w. For i=9 their 11^8 counts are 11^17 each. For i=4 they are 21*11^18 when w is 4 or 9 and 10*11^18 otherwise. There is no inference at level nine or at the integer level.

The replay reconstructs the fourth-layer parent selection from 56 Newton nodes. For each selected parent a 396-node weighted interpolation certifies the graph residual modulo 11^8 and each row valuation needed for successive scalar carries. The simple-root branches use ambient derivatives along the tangent space left by solved rows. At i=4 the double-root branch has a genuine quadratic correction with a split discriminant; the 99-node certificate gives 10 off-vertex or 21 on-vertex choices per normalization. The replay checks matched full original-coordinate positive and negative lifting systems, not only reduced polynomial values.

Use analysis/r11_seventh_native_rankzero from commit 8efc05583b5128af699a9a5e2e4b63e417edf0ac as the dependency directory (its evaluator datasets are hash-checked by the replay). Set base to that path and run:
`PYTHONPATH="$base" python -B index1_rank_one.py "$base/frozen"`.

Root replay reproduced the full ledger SHA-256 2f8803baf2cc3be0e2247c6822cfd3ecbe0c9c63858db599bb29f387afd036a9 and the matched original control hashes.
