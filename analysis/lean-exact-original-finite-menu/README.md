# Complete pointwise A303656 finite menu

Lean 4.28.0 Std. The original representation is n = a²+b²+3^c+5^d with a,b,c,d natural. The formal equivalence holds for every natural target n, including 0 and 1. The archived application is separate from the standalone kernel.

## Executable kernel

`A303656Menu.check n` returns a Boolean. `check_correct` proves its equivalence, at each n, with the original representation. `represents_iff_residual` states the equivalent local criterion on legal exponent labels. `no_representation_iff_all_residuals_fail` requires every legal row to fail for a negative answer. `decideRepresentation` also exposes this as a Lean `Decidable`.

- The exponent loops take 0 ≤ c,d < n.log2+1. Each base is at least 2, so the literal bound 3^c+5^d ≤ n proves that every legal exponent lies in the loops. `mem_menu` proves that the filtered menu contains exactly the legal labels.
- For residual t, a proved binary search returns the floor square root, with r² ≤ t < (r+1)². The checker tests x from 0 through r and checks the complementary square exactly with the same root function. `square_cutoff` proves this bound for either coordinate.
- The literal shift guard runs before natural subtraction. The equality endpoint gives residual zero, represented by (0,0). Labels remain separate when they have equal numerical shifts. The arbitrary-list checker and prune theorem allow repeated rows.

Lean checks the zero-residual endpoint, rejects an oversized shift even though truncated subtraction would give zero, and retains both original labels (1,2) and (3,0) at shift 28. A separate executable smoke check agreed with independent exact Python arithmetic for targets 0 through 255, including their root, menu size, square-sum decision and full decision.

## Archived pruning

`ArchivedMenuPruning.archived_prune_preserves` uses the six exclusions from pinned #3626 only as a filter on the archived modulo-30 progression j=347536890+89256597474000·r. Its target is the original N(j)=70uⱼ²+4. Removing labels whose numerical shift is 2, 6, 10, 34, 52 or 754 preserves the exact Boolean decision for the full menu at each archived target. `keeps_both_shift28_labels` proves that the retained menu still includes both shift-28 labels at every such target.

The result is symbolic about the archived targets. Their full retained menus were not executed. The test range and the six pruned rows give no conclusion about the universal conjecture.

## Replay

Run `bash replay.sh` to check the standalone module with the official Lean 4.28.0 release. For the archived transfer, run `bash replay.sh --archived` with the five pinned dependency ZIPs in the parent directory, or pass their paths after the flag in the order literal-six, norm, nested, classification, freshness. Set LEAN_BIN if needed. Both modes verify source hashes, build in a fresh temporary directory, and compare the declaration-level logs.


Public source directories are also accepted with `bash replay.sh --archived SIX NORM NESTED CLASSIFICATION FRESHNESS`:
- [SIX](https://github.com/Samsen879/a303656/tree/a81f762c03197af4e56dceff4648d7b0377cb65e/analysis/lean-literal-six-finite-split-list)
- [NORM](https://github.com/Samsen879/a303656/tree/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion)
- [NESTED](https://github.com/Samsen879/a303656/tree/0068f858c69aa084b13c7b4e2dc87563ed259612/analysis/lean-common-split-lock-progression)
- [CLASSIFICATION](https://github.com/Samsen879/a303656/tree/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification)
- [FRESHNESS](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)
