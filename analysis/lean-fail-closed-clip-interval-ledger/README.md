# Finite half-open clip ledger

A clip record contains a plan number, a clip identifier within that plan,
and natural endpoints `lo,hi`. It covers precisely the integer indices
`lo ≤ i < hi`.

`checkCoverage n reported` sorts by lower endpoint, starts at cursor
zero, verifies that each clip begins at the cursor and has positive
length, and moves the cursor to that clip's upper endpoint. The final
cursor must equal `n`. The checked chain proves that the sorted entries
are pairwise ordered and disjoint, every index below `n` occurs, and no
index at or above `n` occurs. `coverage_end_unique` shows that an
accepted report cannot also cover a different end.

`wholeCertificate n original reported` additionally checks that the
authoritative manifest has unique `(plan,id)` keys and that the sorted
original and reported lists agree entry for entry. `whole_sound` proves
that a true flag implies all of the following.

- The reported clip multiset equals the original manifest, including
  plan, clip identifier, and both endpoints.
- The sorted intervals form the exact partition of `[0,n)`.
- Every index in the range belongs to exactly one reported clip, with
  distinct report keys.

The caller supplies the authoritative end and manifest. The result
concerns their finite interval ledger. The terminal arithmetic and the
existence of any production reports remain external.

## Controls

The synthetic three-plan fixture uses the actual range endpoints
`8472` and `16001`. It contains four clips, with two clips in one plan
separated in the global ordering by a clip from a second plan. The fourth
clip is in a third plan. The input report is deliberately unsorted.

- All four clips pass at `[0,16001)`.
- The first two clips from two plans pass at `[0,8472)` and fail at
  `[0,16001)`, even if the shorter manifest is supplied.
- Stretching one early clip hides an omission geometrically. The whole
  flag rejects it because an original record is missing.
- Gaps, overlaps, and duplicate keys are rejected. An empty report
  covers the empty range.

## Replay

Run `sh replay.sh` from the extracted directory. Elan uses the supplied
Lean 4.28.0 toolchain pin. On the original machine the retained binary
can also be used directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The script checks the source manifest, builds in a fresh directory,
audits 30 declarations, and executes the fixtures. It accepts
only `propext`, `Classical.choice`, and `Quot.sound`. The source uses
Lean Std only.
