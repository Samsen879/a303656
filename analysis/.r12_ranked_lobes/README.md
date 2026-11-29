# Exact ranked lobe menus beyond signature grids

**An exact ranked-lobe join works even when every loss signature is distinct.** It replaces the separator-pair grid with a small menu of lobe choices and one sparse pair optimization per retained choice. In the growing modular control, the $t=64$ instance has **37,249 distinct signature pairs** and needs just **three** lobe choices. The exact cap is **63,455**. Keeping only the two heaviest lobe labels gives **43,359**, so the third choice is necessary even for the global maximum.

Two new native packets also pass, including a literal $53^2$ reader.

| Native packet | Full signature grid | Exact cap | Prescribed target’s covered weight | Join work |
|---|---:|---:|---:|---|
| Separators $211,67$, lobe $199$ | $10\times10$ | 63 | 55 | 2 lobe choices evaluated, 1 skipped, 61 pair probes including baseline |
| Separators $71,5591$, lobes $6299,23,53^2$ | $8\times8$ | 90 | 72 | 1 pair solve, 8 probes |

### Why the compression is exact

Use nonnegative point weights. Each row’s occupied labels are a partition of its support, and the lobe supports are pairwise disjoint.

1. **Certify a ranked menu.** Sort a lobe’s masks by decreasing weight. For its first $r$ masks, let $d_A(r)$ and $d_B(r)$ be the maximum numbers of masks touched in positive weight by any single label of the respective separator. If $r>d_A(r)+d_B(r)$, every separator pair leaves at least one of those $r$ masks untouched. That mask weighs at least as much as any omitted mask could contribute. The prefix therefore preserves the best lobe payoff **for every separator pair**. The sweep uses point incidences and never needs the signature grid. For singleton separator masks, a single lobe needs at most three choices.
2. **Factor one-sided lobes.** If a lobe intersects only one separator in positive weight, its optimal residual weight is a function of that separator label alone. Add it to the corresponding unary score. A lobe meeting neither side contributes a constant. Neither kind enters the tuple product.
3. **Solve and prune the remaining tuples.** Fix the retained lobe masks and let $U$ be their union. Subtract $U$ from both separator masks and count their remaining shared mass only once. For each left label, evaluate the right labels with a nonzero overlap penalty and the best unpenalized right label. After sorting, locating that unpenalized label skips at most the number of penalized pairs in that row. The empty-$U$ pair maximum, plus the weight of all pinned masks and the greatest available weight of each remaining lobe, bounds every descendant. This last cutoff preserves the **global** maximum. It can discard a choice needed for a particular separator pair.

The algorithm stores the incidences and sparse overlap data. Its worst-case number of tuple solves is the product of the retained menu sizes for lobes meeting both separators. On the single-lobe, singleton-separator family below, it uses at most three such solves and $O(t\log t)$ work after the literal masks are built, even with all signatures distinct.

### Exact controls

**Growing sharpness family.** At $y=1$, use the three progressions $x=a+iL$, $a\in\{14,16,8\}$, $0\le i<t$, with $L=4114860750$. These are three complete occupied classes of row 23. Choose distinct inert separator primes outside the guard set that divide none of the finitely many $9^{|x-x'|}-1$ for distinct points. This gives singleton separator masks. The CRT in the replay supplies one positive target, preserves the inherited guards, and admits the complete classes.

Set $W=5t^2$ and $S=W+t(t-1)/2$. The first two classes each have weights $1,\ldots,t-1,W$. The third has weights $5t-1,5t+1,\ldots,6t-1$ and total $S-1$. Within each row every signature is distinct. The two heaviest lobe choices each give cap $S+W+6t-1$, while the lighter third choice gives $S-1+2W$ by leaving both $W$-points for the separators. Those formulas are strict for every $t\ge2$. This family uses a sparse exponent set and can require moving separator primes.

**Native rank check.** At $n=55511151231259980715145386295426937012$, the $199$ menu keeps $94,105,13$ out of 17 choices. Keeping only $94$ gives cap 62. Keeping $94,105$ gives the correct global cap 63, but at separator labels $(34,54)$ it gives **38 instead of 49**. The cutoff skips $13$ only after certifying that its global cap is at most $41+18=59$. At this same target, $(x,y)=(25,3)$ has remainder $6628192^2+26141924^2$. The remainder at $(16,1)$ survives the panel and has $v_{523}=1$, which rules out a sum of two squares.

**Native factorization check.** At $n=55511151231259980715146085842354531912$, all three lobes are one-sided or constant. The $53^2$ row has a nonempty admitted menu because two remainders in the same $y=2$ slice contribute one factor of 53 each. Their residues modulo $53^2$ are 583 and 1908. The only other multiple of 53 has residue 1802, so the actual $53^2$ row covers zero points. Both native checks use phase $(1,0)$, $x\bmod9\in\{5,7,8\}$, literal 5/29 guards, and the exact positive endpoints $39,39,25$ for $y=1,2,3$. Their caps concern those finite windows and admitted labels.


Run `python3 -B rank86.py`, `python3 -B verify_random.py`, then run `python3 -B verify_panel.py` with the frozen catalogue sources and rect85.py from #404 on PYTHONPATH. The core's cutoff preserves the global maximum, not every individual pair.
