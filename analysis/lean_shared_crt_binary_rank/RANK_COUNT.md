# Binary rank for signed-window CRT counts

This flat source bundle includes the unchanged Lean modules, fixtures and toolchain marker from [#3077 at 371389ab622b0bc965668ec7a49f3fc241e2b8e0](https://github.com/Samsen879/a303656/tree/371389ab622b0bc965668ec7a49f3fc241e2b8e0/analysis/lean_shared_modulus_signed_window). The mathematical reference for the count-only construction is [#3070 at e951782d93600f9162262a7cd31e1035b27b2432](https://github.com/Samsen879/a303656/blob/e951782d93600f9162262a7cd31e1035b27b2432/analysis/h91_signed_window_shared_crt_count/replay.py). Its `replay.py` SHA-256 is `5d8bd541713d8e14c70f9ac6baf94b6101b6331ccad78673b484fa33663fc6a6`.

## Kernel theorems

- `BinaryRank.rank_spec` proves that the bounded binary search on a nondecreasing natural-number array returns the first index whose entry is at least the key, or the array size if no entry qualifies. Every index before the result contains a value strictly below the key. Both successor widths are at most half the current width.
- `rank_eq_count` identifies this index with the exact number of entries strictly below the key. `slice_eq_take_drop` identifies the old list slice with `drop(rank lo)` followed by `take(rank hi-rank lo)`. This retains multiplicity, excludes the upper boundary and gives zero at equal or reversed boundaries. `cyclicCount_correct` covers the nonwrapped case, the exact seam and the wrapped two-slice case.
- `RankCount.sharedCount_correct` proves equality with the length of the exact #3077 signed join. Under the same canonical, duplicate-free residue-table and quotient inverse hypotheses, the executable count uses the product of the bucket sizes for each full period. The remaining offsets use the binary rank counts. The implementation sorts the scaled right table for a nonzero tail and skips sorting when the tail is zero. It constructs no list of joined addresses. The quotient-modulus-one branches retain the inclusive signed-window convention from #3077.

The implementation uses the #3077 lower-endpoint translation. The residue phase over a full period recurs at the start of its tail. The theorem concerns this Lean array and list model. Python execution, its input normalization, and its external bindings remain outside the proof.

## Controls

- Duplicate boundary entries, an empty array, equal and reversed slice bounds, a cyclic wrap, and a clip ending exactly at the seam.
- The frozen H91 root pair has 16 matches on the signed cut `[-332904757,333015868]`. Both lifted pairs give zero. The root count also runs through the Lean count-only path with a kernel-checked sorted-array witness.
- A nonempty shared-modulus fixture with moduli 6 and 9 and two compatible buckets counts two addresses through upper endpoint 11 and three through endpoint 13.
- Both quotient-modulus-one cases, a signed singleton and a reversed original interval.

The bundled #3077 H91 data is unchanged. Its provenance remains the frozen #1434 source.

## Cold replay

Apply the flat source patch in an empty directory. Use the included Lean 4.28.0 Elan marker or set `LEAN` to a Lean 4.28.0 release binary.

```sh
bash replay_rank_count.sh
```

The script checks hashes, stages source in a fresh temporary directory, and audits 20 new declarations and 30 inherited declarations. It accepts only `propext`, `Quot.sound`, and `Classical.choice`. All closed arithmetic checks use kernel reduction. Replay runs no valuation or stock procedure.
