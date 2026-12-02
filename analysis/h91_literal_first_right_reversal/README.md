# H91 literal parity: the nearest rightward reversal

For the original signed window `[-332904757,333015868]` of width 665,920,626 and the complete-period comparator from the frozen [#1434 panel](https://github.com/Samsen879/a303656/pull/1434), the first nonnegative shift whose literal finite-panel survivor count exceeds the comparator is **11,939,974**. The comparator lies strictly between 586,413,696 and 586,413,697.

| Integer shift | Inclusive window | Literal survivors |
|---:|---:|---:|
| 0 | [-332904757,333015868] | 586,413,615 |
| 11,939,973 | [-320964784,344955841] | 586,413,696 |
| 11,939,974 | [-320964783,344955842] | 586,413,697 |

Every intermediate shift remains below the comparator. Its minimum survivor count is 586,413,445, first reached at shift 3,309,353. The first leftward reversal in [#3089](https://github.com/Samsen879/a303656/pull/3089) is closer to zero.

The original root ledger and all 221 first lifts are rebuilt from pinned arithmetic. For each first lift, compute the unique depth-three child by a unit-slope step and verify it has zero occupancy in **both** swept boundary strips. Only then use the Boolean test root-without-first-lift. The two sweeps implement the boundary identity separately: one marks failure and root flags on a pair of finite byte arrays, the other merges actual tied residue events without arrays. They agree on the exact endpoint, the early minimum, and 2,690,651 distinct root-event offsets (2,528,260 nonzero updates) through the reversal.

The leaving point -320964784 has the sole root 28579, address 48 modulo 1429, with \(W(Z)\equiv24142\cdot28579\pmod{28579^2}\). Its valuation is therefore one. The entering point 344955842 has no panel roots. Separate full-window CRT counts with exhaustive lift corrections verify the two adjacent windows, independent of both boundary sweeps.

## Replay

Run `python3 -I -B replay.py SOURCE_1434_DIR SOURCE_3074_REPLAY SOURCE_3087_REPLAY`, using the immutable source dependencies linked in [#3087](https://github.com/Samsen879/a303656/pull/3087). The checker verifies their pins. This is a literal result for one finite panel and window width, not an all-prime, natural-density or A303656 conjecture result.
