# Finite exact branch refinement

The input is a finite list of candidate branches. Each branch has a known eligible weight, known surviving eligible weight, and an ordered list of pending eligible records. A record has a nonnegative integer weight in one common mass unit and a hit bit. A zero-weight record contributes neither mass nor work. The exact score uses Lean's rational arithmetic, with the total eligible weight as denominator. The separate reserve in each returned answer is copied unchanged.

The interval for a branch with positive eligible weight is [known hits / total eligible, (known hits + pending weight) / total eligible]. A branch may be pruned when an eligible rival's lower endpoint is strictly above its upper endpoint. This test preserves every possible maximizer for any simultaneous assignment within the certified intervals. The retained intervals overlap pairwise. Each successful step reveals the first pending atom of the first retained branch with work, narrowing its interval and preserving its exact numerator, denominator and reserve. Eligible weight zero makes a branch ineligible and gives it zero unresolved mass.

## Kernel-checked results

- `stepChoosesOverlap` identifies an actual revealed record, proves overlap with every retained rival, and bounds the new interval by the old one.
- `stepProgress` proves that old unresolved eligible mass equals new unresolved eligible mass plus revealed weight plus the pending weight removed by pruning. Each revealed weight is positive.
- `runBudgetComplete` proves that fuel equal to the initial unresolved mass suffices. `runComplete` proves that the terminal rows are eligible and fully resolved, that the initial mass equals revealed plus pruned mass, and that each terminal answer comes from an original branch.
- `resultExactlyMax` proves that each eligible input answer appears in the result if and only if it attains the exact maximum. All maximum ties are kept. `tiesCannotSeparate` proves that two equal eligible scores cannot strictly prune one another. A third branch can legitimately prune both when its lower endpoint exceeds their upper endpoints.
- `allZeroNoResult` handles the empty list and lists with no positive eligible weight.

Pruned mass measures work that no longer needs to be done. All claims concern finite explicit inputs.

## Pinned synthetic control

The CSV fixes each input record. The keys 10 and 20 have exact counts 3/6 and 2/4, key 30 has 1/5, and key 40 has zero eligible weight. Lean binds the typed rows to the CSV and checks the exact rational endpoints, initial pruning, terminal winners and accounting. Five reveals resolve seven of eight pending quanta. One quantum is pruned with key 30. After four reveals, key 10 is exact and key 20's upper endpoint meets it at 1/2. The deliberately weak pruning predicate removes key 20 at that boundary. The strict predicate keeps both keys. An independent Python standard-library oracle recomputes these outcomes from the CSV.

## Replay

Lean 4.28.0 Std, x86_64 Linux commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Set `LEAN` to an absolute binary path if it is outside `PATH`. The existing Dot binary used to build the bundle is `/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean`. The included `lean-toolchain` also pins the release for Elan.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
python3 check_fixture.py
```

The script verifies source hashes, compiles the Std-only sources in a fresh directory, audits the stated theorems, runs the CLI, and checks CLI rejection of an edited fixture. The executable input is a byte-checked fixture. The generic interface for other jobs is `FiniteRefinement.seed`, `FiniteRefinement.run`, and their theorems. The proof modules and fixture facts are kernel-checked separately from the CLI. The included baseline sources `ConditionalBounds.lean`, `ConditionalTree.lean` and `ConditioningSelection.lean` are byte-identical to the previous certified branch-selection bundle.
