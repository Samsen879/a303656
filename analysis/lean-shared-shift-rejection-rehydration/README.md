# Sharing certified shift witnesses while preserving exact labels

Lean 4.28.0 Std, using the pinned original finite-menu and sparse rejection modules. A source offer is the existing sparse assignment with an exact exponent label, prime and depth.

## Compose verified offers

`certifiedTable` first verifies each offered assignment at the original label and target. It then retains the first valid entry per numerical shift. `table_distinct`, `table_entry` and `table_shifts` prove distinct numerical keys, provenance, and preservation of exactly the shifts with a valid offered witness. In particular, an invalid earlier offer does not mask a valid later one.

`rehydrate` produces one entry per requested original label occurrence, preserving order and repetitions. A lookup can share a proved prime and depth only across equal values of 3^c+5^d. The reissued assignment has the exact requested label. The proof transports positivity and exact depth through equality of signed residuals, and the old exact-label checker can then verify the reissued assignment. A nonpositive signed residual never receives a reason. A missing reason is recorded explicitly as none.

`batch_correct` characterizes success relative to the offered witnesses and requested rows. `batch_rehydrates` connects it to the existing sparse verifier. `lookup_original_row` proves both original legality and rejection for a numerical-witness lookup at a natural target.

## Coverage and controls

`with_coverage_rejects` takes a separate `Covers n rows` proof that every original label with literal shift ≤ n is in the requested list. This interface requires no exhaustive menu computation. For small instances, `coverageCheck` optionally verifies that property using the complete original menu, and `fullVerdict` combines the two checks. `zero_prevents_fullVerdict` shows that any legal zero-residual label blocks a full rejection verdict.

The n=31 control shares one depth-one witness at p=3 across the distinct shift-28 labels (1,2) and (3,0). The two rows fail, but they do not cover the legal menu. The surviving shift-2 row represents 31=2²+5²+2 and stays in the mixed list after pruning. At n=28 both shift-28 labels pass with zero residual. At n=25 the signed shift-28 residual is negative and no reason is reissued. The n=1 control uses an explicit empty-coverage proof outside the conjecture's n>1 range. At the published #3532 seed n=704 both original shift-28 representations survive after the shift-2 rejection.

These are pointwise certificates. The package makes no existence claim for covered rejecting assignments at other targets. The only executable full-menu controls use the small targets described above.

## Replay

Run `bash replay.sh` with official Lean 4.28.0 and the four pinned ZIPs in the parent directory, or pass their paths in sparse, menu, norm, freshness order. Set LEAN_BIN if using a direct Lean binary. The script checks hashes, builds from source and verifies the declaration-level log. The audit uses at most `propext`, `Classical.choice`, and `Quot.sound`.


Public pinned source directories are also accepted with `bash replay.sh SPARSE MENU NORM FRESHNESS`:
- [SPARSE](https://github.com/Samsen879/a303656/tree/9081fefb8c5184e35d81a613f2eb11518f6532e1/analysis/lean-sparse-inert-rejection-certificates)
- [MENU](https://github.com/Samsen879/a303656/tree/e982c73fd2b6795592c032ac56d265cb161f2b14/analysis/lean-exact-original-finite-menu)
- [NORM](https://github.com/Samsen879/a303656/tree/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion)
- [FRESHNESS](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)
