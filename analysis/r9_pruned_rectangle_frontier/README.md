# Exact two-to-three block rectangle tradeoffs on the 51-row core

The 51 native rows are rebuilt by the same true-order and digit peeling contract as #190. Consider partitions into two or three nonempty blocks. A block period $(X_i,Y_i)$ is the componentwise LCM of its row periods. The cost pair is:

1. the largest block rectangle $A=\max_i X_iY_i$;
2. the common shared rectangle $B=\operatorname{lcm}_{i<j}\gcd(X_i,X_j)\cdot\operatorname{lcm}_{i<j}\gcd(Y_i,Y_j)$.

These costs only describe a design that uses one common shared CRT grid. They are not lower bounds on a recursive tree, a signed-coset representation, or any other algorithm.

## Complete Pareto frontier for either two or three blocks

| Largest local rectangle $A$ | Minimum attainable shared rectangle $B$ |
|---:|---:|
| 102710278125 | 23057409375 |
| 152178901875 | 6288384375 |
| 456536705625 | 2096128125 |
| 513551390625 | 419225625 |
| 37283830959375 | 128334375 |
| 62139718265625 | 18822375 |
| 111851492878125 | 4753125 |
| 559257464390625 | 9 |

The best previous two-block local area is 513551390625. Any two- or three-block design that beats it on local area must increase common shared area to at least 2096128125, five times the previous simultaneous bound. The smallest-local-area three-block design is a different frontier point, and incurs a larger shared area.

## Why the finite search covers every design

For a fixed first-block period, move every additional row whose two orders divide that period into the first block. Its period does not change, and each other block only loses factors on both axes. Thus neither largest local area nor any pair gcd can increase; the LCM of those gcds cannot increase. Repeat for a second block using only the remaining rows. A block can become empty; that case is exactly why the frontier is for either two or three blocks. The first block cannot absorb all rows from an originally smaller-period design unless it already has the full period; such a design cannot improve on the two-block split of any one of its original other rows against the rest. The pair overlap of that split divides the single row period, which divides the original common shared grid because the first block already had the full period.

All period pairs arising as a subset LCM are obtained by starting with $(1,1)$ and, per row, augmenting the state set with its coordinatewise LCMs. The implementation enumerates every first period, saturates its row membership, then repeats on its complement to enumerate each possible second period. The last block is the precise row complement. Every reported point has an actual partition, and no outside unnormalized partition can improve these simultaneously by the saturation argument. No CRT cell sweep or heuristic pruning is used.

Run `python3 partition.py`. It checks all 1,923,415 normalized nonempty three-block cuts, computes the two-block frontier, and verifies every exact combined frontier value. The complementary sparse signed join in #190 does compute two exact counts without expanding either underlying rectangle; this proof does not treat stored signed keys as a dense grid.
