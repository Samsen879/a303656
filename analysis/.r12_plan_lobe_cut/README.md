# Optimize ranked-lobe partitions under an exact crossing-label budget

**The exact partition optimizer beats greedy on a literal six-lobe packet.** With two crossing-label solves allowed, the optimum visits **27** local profiles and greedy visits **39**. Both give the same exact global coverage cap, **78**. The improvement is in the join cost.

### Optimality

Freeze the R86 ranked menus. A separator label gives a support $E$ consisting of the lobes it touches in positive weight. Keep the two separator sides and count labels with multiplicity, even when their supports agree. Empty supports never cross a cut or trigger a local solve.

For a block $C$, let $f_A(C),f_B(C)$ count nonempty supports contained in it, and set $f=f_A+f_B$. The exact R87 local profile count is
$
g(C)=
\begin{cases}
\prod_{j\in C}r_j,&f_A(C)f_B(C)>0,\\
0,&\text{otherwise},
\end{cases}
$
where $r_j$ is lobe $j$’s retained rank. In a state with remaining lobes $S$, choose the block $C$ containing the least index. This first separates exactly
$
d=f(S)-f(C)-f(S\setminus C)
$
labels. A label already charged at an earlier split has support outside $S$, so it cannot be charged again. Minimizing $g(C)+F(S\setminus C,b-d)$ over $d\le b$ proves optimality by induction. The subset sums take $O(k2^k)$ time after reading the labels. The DP takes $O((b+1)3^k)$ arithmetic operations and $O((b+1)2^k)$ states. This objective counts local profiles under the specified crossing budget, rather than predicting elapsed time.

There is also an independent exact search for small budgets. Delete a proposed set of crossing supports, charging its full label multiplicity, then take the components of the surviving hypergraph. Deleting the true crossing set of an optimal partition gives a refinement with the same cut cost. Refinement cannot increase profile cost here. Each active child has rank product at least two, since a rank-one retained lobe touches neither separator. The product of two or more integers at least two is at least their sum. Inactive children contribute zero. This proves the deletion search is complete for ranked menus.

### Arithmetic results

- **Six-lobe path.** The replay constructs 36 positive remainders from actual $3,5$ powers. CRT gives five adjacent-pair labels on the first separator, singleton supports on the second, and three genuine two-point choices in every lobe. The exact profile frontier for budgets $0,\ldots,5$ is $729,54,27,24,21,18$. Greedy takes the central $3+3$ split for the best immediate reduction. Its remaining cut can only give $3+2+1$, costing 39. The optimal $2+2+2$ costs 27. Exhaustive enumeration of all 203 partitions and the deletion search agree at every budget.
- **New frozen-panel packet.** At $n=55511151231259980715147636353293616712$, separators $71,23$ and lobes $967,167,53^2$ give optimal cost 6 at budget zero and exact cap 58. Total $53$-valuation is one, so $53^2$ has no occupied label. All 19 frozen-panel survivors have $v_3=1$ in this window. The earlier crossing-label packet independently replays the cost reduction $9\to3$ at budget one, with cap 29.
- The ranked prefixes are checked **pointwise** against the literal oracle. The partition optimization concerns **global** join work. The sparse constructed packet and the native window checks give no exponent-height bound for other targets.



Run `python3 -B plan88.py`, `python3 -B verify_random.py`, then `python3 -B verify_panel.py` with the frozen panel and `cut87.py` from #416 on PYTHONPATH. Profile counts are not wall-clock claims.
