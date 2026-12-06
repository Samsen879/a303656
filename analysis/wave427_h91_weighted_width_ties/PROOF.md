# Exact weighted width choice by a feasible LCM lattice

The objective is to reduce individual row events, not the number of addresses in a Boolean union or measured runtime. Keep the outgoing band [1000000003000000,1000000004048575] and the incoming band translated by W. Give a synchronized row credit for its exact odd event count on the two bands minus its two next-depth hit counts. Unsynchronized rows have zero credit. Authenticated Pell rows, threshold periods and congruence lifts are fixed by [#3107](https://github.com/Samsen879/a303656/pull/3107). The meaning of the synchronization and repair is as in [#3126](https://github.com/Samsen879/a303656/pull/3126).

The valid widths are the integers in [1999999990000001,2000000010000001]. Every width W has a complete synchronization signature, with representative M the least common multiple of all relevant threshold periods that divide W. Then M divides W and M preserves precisely that signature: any listed period dividing M would already divide W. Construct the feasible subset-LCM states by adjoining one period at a time. Discard any state with no multiple in the width band, since every descendant is also a multiple of that state. This retains a state for every possible complete signature.

For any row whose depth d aligns, write C for the outgoing count of clipped odd valuations; it also equals the incoming clipped count. If d is even, each next-depth hit can add at most one incoming odd event, so after its charge the incoming term is at most C. If d is odd, incoming actual odd events cannot exceed C, and every next-depth root contributes at least floor(band length / its period) hits. Subtract that lower bound together with the exact outgoing hit charges. Summing these valid row bounds gives an upper bound for the score of a complete signature. Inspect states in descending upper bound and exactly score their feasible multiples, deduplicating widths. Even if a multiple has a higher alignment signature than the current state's, it occurs at its own complete signature state as well. Once all unvisited complete-signature bounds are below the second best exact result, no unvisited width can tie either leader.

The fixed panel has 134 relevant threshold periods and 3,407 feasible states. The 13 explicit width scores and the remainder upper bound 99,928 certify the unique optimum 1999999996826844 (121,375 saved row events) and runner-up 2000000008047767 (109,728). Width 1999999990946788 also synchronizes five rows, but saves only 46,896. Any width in the band with depth-two alignment is bounded by 83,244. The optimum's counts are 265,394 raw visits and 144,019 after the charged substitution, a 45.73% reduction in this particular objective. No wall-time or Boolean-union ordering follows from that figure.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_width_lcm_optimum.py | sed -E 's/ seconds [0-9.e+-]+$//' | cmp ROOT_REPLAY.txt -
```
