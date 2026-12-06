# Exact sparse CRT wheel joins

For positive moduli `m,q`, supply `inv` with `m*inv % q = 1` and finite tables of canonical residues modulo `m` and `q`. For `[lo,hi]` the width is `hi+1-lo` in natural arithmetic and must be at most `m*q`. `mem_inclusiveJoin_iff` proves exact membership in the inclusive cut and both tables. `inclusiveJoin_nodup` requires both tables to have no duplicate entries. The output is in input left-row order and cyclic order within each row. An empty interval has width zero.

A row starts at `a` and has `floor((n-1-a)/m)+1` indices when `a<n`. The translation by the lower endpoint reduces the inclusive problem to this prefix. Multiplying the right residues by the inverse and sorting once changes the right congruence for `a+m*j` into the cyclic distance `j` from `a*inv % q`. The interval visits either one half-open slice or a tail and a head. The one-period bound makes the wrapped slices disjoint. Distinct left rows have distinct residues modulo `m`. `mem_slice` specifies the two lower-bound cuts via a sorted list. The proof does not depend on Python binary search or verify a particular implementation or its complexity.

`band_height_iff` transfers the exact arithmetic cut to a value coordinate `u=a+D*i` using the first point, last included point and first excluded point. This keeps the executable mathematics separate from the source's band generation.

The generic tool and small fixtures need only Lean Std 4.28.0. Apply the patch in an empty directory, then run

```sh
lean -o SparseWheel.olean SparseWheel.lean
LEAN_PATH=. lean WheelFixtures.lean
```

The fixtures give `[1,4,7,13]` for the wrapped row and `[2,8]` for the nonwrapped row. They also cover an inclusive height endpoint and reject a duplicate left-table input as an instance of unique output.

## Pinned native control

The [#3038 checkpoint](https://github.com/Samsen879/a303656/pull/3038) at `cb142b18c2ef21124aa16a7814f331f4ce094673` supplies band 58 of `(951473,1)`. Lean checks its inclusive height boundary at exactly 257,598,827 indices and the inverse for `m=34757393`, `q=6900259`. In the published half-open local sample `[431201,431713)`, it computes the two clipped tables from the supplied small inherited gate predicates. Their exact join and the sample after the remaining gates both equal `[431457]`. The corresponding product coordinate `u=143896093213873046981393` and its signed exponent satisfy the literal height and phase checks. The two full wheel tables and whole band are outside the local replay. Native gate generation, stock data, and source eligibility remain external. No signed-key exclusion follows from this local control alone.

Replay the native control offline once the following four public files are available. The exporter reads the pinned Python file as syntax only, to extract its three literal gate lists.

| Local file | Source | SHA-256 |
| --- | --- | --- |
| `SHA256SUMS` | [#3038 manifest](https://github.com/Samsen879/a303656/blob/cb142b18c2ef21124aa16a7814f331f4ce094673/analysis/d13_j9_951473_two_gates/SHA256SUMS) | `94e04cacc62e468568293c9abf33e6c1e23f9aae8ac2ce5157d37a89c50080cc` |
| `receipt.json` | [#3038 receipt](https://github.com/Samsen879/a303656/blob/cb142b18c2ef21124aa16a7814f331f4ce094673/analysis/d13_j9_951473_two_gates/receipt.json) | `f211e4d1edda46e6a375e25cd65c1cea2729b64aa0620d2bacce49106450c0de` |
| `signed-route.json` | [#2947 signed route](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/signed_route.json) | `761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551` |
| `singleton-replay.py` | [#3024 gate splits](https://github.com/Samsen879/a303656/blob/f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5/analysis/d13_j9_singleton633313_sparse/replay.py) | `4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386` |

Put the first two files in `CHECKPOINT_DIR` and the other two in `PUBLIC_GATE_INPUTS`. With a pinned Elan installation or `LEAN` set to a Lean 4.28.0 release binary, run

```sh
bash replay_wheel.sh CHECKPOINT_DIR PUBLIC_GATE_INPUTS
```

The replay uses fresh build outputs and checks the axioms of 26 declarations.
