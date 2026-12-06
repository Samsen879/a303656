# Condition native CRT reader separators and solve exact residual forests

### What determines frontier width

Let $B_p$ be the union of the admissible masks of row $p$, after computing the complete labels and applying the valuation budgets. Give each packet point $t$ a hyperedge
$
I_t=\{p:t\in B_p\}.
$
For any row order, its point-frontier width is exactly the maximum number of these hyperedges crossing a prefix cut. Each point counts once, including points with identical incidence sets.

The weighted pairwise projection instead charges $|I_t\cap L|\,|I_t\cap R|$ at a cut $L\mid R$. Thus it agrees with the point count when each point has at most two readers. In general it can overcount by a factor up to $\max_t\lfloor |I_t|^2/4\rfloor$.

Here rows 71 and 23 share **16** eligible points. Every unconditioned order separates them at some cut, so width below 16 is impossible. Fifteen of those points have a third reader, forcing a projected graph charge of at least $15\cdot2+1=31$. The order $(179,1223,71,23,67,1951)$ attains both bounds. The exact point width is **16** and the weighted graph projection width is **31**.

The arithmetic controls also rule out using shared factors of periods as a substitute for incidence. Rows 71 and 23 have relatively prime periods on each axis, $(35,5)$ versus $(11,11)$, yet share 16 points. Rows 23 and 67 have identical periods and disjoint eligible supports in this packet.

### Exact separator conditioning

Choose a set of rows $J$, branch on their allowed labels, and let $U$ be the union of the chosen masks. Credit $w(U)$ once and project each remaining mask $A$ to $A\setminus U$. The original admitted label choices and valuation budgets are retained. Components of the projected reader graph then optimize independently because their point supports are disjoint.

The worst residual width for a fixed $J$ equals the optimal width after deleting $J$ from the incidence hypergraph. Projection by $U$ can only shrink a frontier, and the all-empty branch attains the deletion width. On the native packet:

| Conditioned rows | Minimum worst residual width | Attaining choice |
|---:|---:|---|
| 0 | 16 | Unconditioned order above |
| 1 | 9 | $23$ |
| 2 | 4 | $23,71$ |
| 3 | 0 | $23,71,67$ |

For one row, breaking the 16-point overlap requires conditioning on 71 or 23. The other still shares nine points with 1223. For two rows, width below four would require breaking both the 71–23 overlap and the four-point 1951–67 overlap. Those two deletions leave the other central row and 1223, still sharing nine points.

After deleting 23, the graph is the star $179\!-\!71\!-\!1223$ and the separate edge $1951\!-\!67$. In a forest each point has at most two readers, so covered weight is the sum of row weights minus the overlaps along the edges. For a child row $j$ and parent mask $A$, its exact message is
$
  \max_B\{H_j(B)-w(A\cap B)\},
$
where $H_j(B)$ already includes its child messages. Each point belongs to at most one label in either row, so only the sparse overlap table needs penalties. Sorting the child scores gives the best disjoint choice by skipping at most one candidate per overlapping label. The per-edge work after building point ownership is bounded by the label arrays, a child-score sort, and the shared point incidences. It does not grow as $2^{\text{point-frontier width}}$.

All 12 branches agree with the inherited point-frontier solver. Their widths are $7,8,9$ with multiplicities $1,7,4$. The largest cap is **169**, at row-23 label 8. The unchanged third-slice component contributes **36** and is solved once. Across branches the replay uses 2,635 projected point-frontier transitions, compared with 8,376 unconditioned. The forest calculation uses 364 parent-label message entries and 181 penalized label pairs.

The result retains the fixed native target and positive remainders, literal 5/29 checks, and valuation-one exclusions for the squared readers 61 and 89. The cap certifies **148** surviving weight in the frozen panel. The panel survivor $(8,1)$ has a true two-square witness, whereas $(8,3)$ fails at the outside inert prime 22123. The result concerns this prescribed window.


Use the frozen sources pinned in [#378](https://github.com/Samsen879/a303656/pull/378), place `separator81.py` with `frontier80.py` and its imported sources, then regenerate the catalogue and run `python3 -B separator81.py`.
