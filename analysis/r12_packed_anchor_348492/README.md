# Disjoint and nested CRT blocks for a 61-row common-parent extension

**61 rows are jointly certified, seven more than the previous 54.** Add \(61,431,607,683,2131,2671,3187\) to the previous set. The same set passes all 180 original target branches with the 5/29 double-sign event retained. The minimum conditional margin is **137,371,154 units of \(10^{-12}\)**, at phase \((1,6)\), branch \(E=\{1,2,7,8\}\), using \(D=\{1,2,8\}\).

With the inherited restoration theorem, this gives **348,492 joint rows through five million**, with 19 gaps, the largest 523. For each fixed phase and each assignment of row targets, the certificate supplies one common parent and preserves the extension to arbitrary finite selections of the inherited \(W_2\) wing with \(L(p)>101\). This gives periodic local avoidance. Exponent height relative to a prescribed \(n\) and true two-square normhood remain unresolved.

### Why the packing works

The ordinary policy keeps the four old coordinate blocks \(3,5,11,17\) and adds eight disjoint blocks:
\[
(7,13,23),\ (19,29),\ (31,37),\ (41,43),\
(47,67),\ (59,79),\ (61,89),\ (73,83).
\]
A base row can move into a block when all prime factors of its odd axis periods lie in that block. Rows touching multiple blocks are charged on the same parent space.

If disjoint blocks have survival bounds \(b_i\), an event with probability cap \(u\) that reads the blocks \(I\) has conditional failure probability at most \(u/\prod_{i\in I}b_i\). Multiplying the conditional union bound by \(\prod_i b_i\) gives the charge \(u\prod_{i\notin I}b_i\). The formula works inside a larger block and again at the root. The 5/29 event reads the blocks containing \(5,7,29\), so it receives no discount from those blocks.

Only phase \((1,3)\) changes the packing. It adds coordinates \(101,53,71,97\) to the blocks containing \(19,31,61,73\), respectively, and uses sharper projected bounds on the 3- and 11-coordinate blocks. In this direct phase the 61 cheapest charges previously exceeded budget by **41,357,776**. After the change they fit with **688,657,276** to spare. The full 180-branch replay then verifies the fixed selection above.

**62 is impossible for this fixed packing and menu ledger.** At the actual phase-\((1,0)\) branch \((\nu_7,\nu_{19})=(4,16)\), the gate leaves \(E=\{1,5,7,8\}\). Over its 15 nonempty subsets, the 62 cheapest charges among all 80 candidates exceed the budget by at least **1,244,090,239**, even with every candidate optional. The closest subset is \(\{5,7,8\}\). Coarsening can also hurt: the recorded broader merge, which groups coordinates \(5,7,13,19,23,29\), makes even the 55 cheapest exceed budget by **21,836,708,362** in this branch. A merger can absorb additional rows while increasing the charge of every remaining row that reads only part of the merged block.

### Exact three-row control

For rows \(547,967,599\), the true period pairs are \((7,91),(161,161),(299,299)\). At phase \((1,0)\) their exact maximum union is **82,350 points out of \(2093^2\)**, attained at targets \((0,0,496)\). The individual caps sum to 82,698.

The first two targets are forced at the maximum. Replacing either zero target loses more in its marginal count than the entire gap between the sum cap and the exhibited union. Their common hit set has 299 points, so their union has 75,049. A histogram of row 599 on that union leaves a maximum of 7,301 additional points over all third targets.

There is a native failure control for subtracting all pair intersections without the triple term. At targets \((4,4,4)\) the pair intersections have sizes \(26,22,6\) and the triple intersection has size 1. Pairwise subtraction gives 25,226, while the literal union is **25,227**.


### Selected rows and tree

The selected set is the previous 54 rows plus **61, 431, 607, 683, 2131, 2671, 3187**. The four inherited coordinate blocks are \((3),(5),(11),(17)\). The other eight blocks are below. The right column applies **only** at phase \((1,3)\), with the listed rows added to the same block.

| Standard coordinate block | Base rows assigned to it | Extra coordinate and rows at \((1,3)\) |
|---|---|---|
| \(7,13,23\) | 547, 599, 967, 11467, 14407, 29303, 41263, 54419, 101063, 2021839, 3754843 | — |
| \(19,29\) | 1103, 20939 | 101 adds 57571, 72923 |
| \(31,37\) | 6883 | 53 adds 3923, 9859 |
| \(41,43\) | 3527 | — |
| \(47,67\) | 6299 | — |
| \(59,79\) | 9323 | — |
| \(61,89\) | 10859 | 71 adds 8663 |
| \(73,83\) | 12119, 109063 | 97 adds 16103, 42487 |

The 3-block additionally absorbs 487, 1459, 39367, and the 11-block absorbs 727, 2179, 2663. At \((1,3)\) their projected bad-mass bounds are \(245689/531441\) and \(1866/14641\). The `COARSE` tree below is the adverse merge control. The verifier checks every original branch and chooses its best admissible \(D\) by integer margin. The 5/29 event keeps its original charge on blocks reading \(5,7,29\).


### Root replay

In a writable directory, first generate the raw catalogue and frozen base with [#239](https://github.com/Samsen879/a303656/tree/c89bbda84d9a7e1b7b16e2dff4fc7e80ec05e21a/analysis/r12_joint_frontier_348437). Put the exact #246 head `41285f8f0b1d94a2275d6179abc6776b793102c9` Python ledger dependencies (menus50.py, frontier48.py, weighted.py and split.cpp) on the same path. Copy these six files into that directory and run `python3 -B triangle.py` and `python3 -B packed61.py`. No solver participates in the proof.

The root replay uses the exact two-anchor cap arithmetic independently published in #259, with a pure importable `pair54.py` interface in place of the archive's original helper name. The other proof dependencies and all cap formulas are unchanged; the root hashes are reported in `replay_log.txt`. In particular the transfer statements use a common parent and do not replace the 5/29 gate by independent marginals. The negative cardinality result concerns this fixed tree and its fixed domain menus, no wider family.
