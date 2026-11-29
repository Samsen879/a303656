# Sparse closing signatures for a native unicyclic reader graph

### Sparse closing signatures

The solver applies when each connected component of the reader graph has at most one cycle. Peel trees with the previous sparse messages. In a remaining cycle, cut the edge between anchor $s$ and terminal $t$, leaving a path.

A point can have three readers only on a triangle. Thus the coverage score is the sum of row weights, less pair overlaps, plus the triple overlaps on that triangle. If $u$ precedes $t$ on the path, an anchor label $a$ determines two sparse tables:

$
 I_a(b)=w(A_s(a)\cap A_t(b)),\qquad
 T_a(b,c)=w(A_s(a)\cap A_t(b)\cap A_u(c)).
$

The **closing signature** is $(I_a,T_a)$. For any one signature, initialize the path DP with all its anchor labels and retain their separate scores on the first edge. Run the sparse path messages, replace the last-edge penalty $w(A_u(c)\cap A_t(b))$ by that penalty minus $T_a(b,c)$, and finally subtract $I_a(b)$. This is exact because these two tables describe all terms omitted by opening the cycle. On longer cycles $T_a=0$.

For each receiver label, the message checks the sparse list of penalized source labels and the highest unpenalized source score. Sorting the source scores lets the latter search skip at most one entry per penalty. The number of path runs is the number of distinct signatures, bounded by **one plus the number of anchor labels meeting the closing edge**. All labels missing that edge share the zero signature. The method can therefore stay sparse even when a cycle row has many admissible labels.

### Native results and failure controls

| Check | Exact outcome |
|---|---:|
| Actual branch, anchor labels → signatures | $16\to8$ |
| Actual branch, message entries | 156 merged vs. 308 unmerged |
| Actual branch, penalized comparisons | 61 merged vs. 109 unmerged |
| All ten conditioned branches | 1,608 message entries vs. 3,039 unmerged |
| Independent Cartesian oracle | 368,640 selections, agreement in every branch |
| Maximum cap including the conditioned mask | 169 |

The native triangle really needs triple terms. In branch 1220, one admissible selection of its three masks has pair-only score **16** and actual union weight **20**. A synthetic triangle also makes the *maximum* wrong if the triple correction is dropped, with pair-only maximum 30 versus exact 32. The replay checks a separate four-cycle and rejects the unconditioned native graph, which has two cycles in one component.

The computation projects the original admitted masks after conditioning. It keeps their valuation budgets, positive remainders, both literal 5/29 checks, and the valuation-one exclusions at squared readers 61 and 89. The cap certifies **148** surviving weight in the frozen panel. At the same target, $(8,1)$ has a true two-square witness and $(8,3)$ survives the panel but fails at inert prime 22123.


Use the frozen sources of [#383](https://github.com/Samsen879/a303656/pull/383), place `cycle82.py` beside `separator81.py` and dependencies, regenerate the catalogue with `orders.py`, then run `python3 -B cycle82.py`.
