# Sparse two-row adhesion for the unconditioned native double-cycle packet

### Sparse two-row adhesion

Fix the two separator masks $A_a,B_b$ and write $U=A_a\cup B_b$. Removing the separator rows leaves components with disjoint point supports. The exact score is $w(U)$ plus each component’s maximum additional weight outside $U$. Both components use the **same** labels $a,b$.

In this native graph the two components attached to the separator are singleton-choice rows 179 and 1223. For either row, let $t_1>\cdots>t_d>t_{d+1}=0$ be the positive weights of its eligible points, and let $T_j$ contain the points of weight at least $t_j$. Its best additional weight is
$
 h(U)=t_1-\sum_j(t_j-t_{j+1})\,\mathbf1[T_j\subseteq U].
$

Each prefix $T_j$ induces a sparse penalty.

- A label covering the prefix alone gives a unary penalty. There is at most one such label per separator row.
- When both labels cover it alone, add back one penalty at their intersection.
- When neither covers it alone, there are at most **two** completing pairs. Fix a point in the prefix. Its unique owner in either row determines one label, and any point still uncovered then determines the other. The remainder of the prefix only tests that candidate.

The same pivot stays in every descending-weight prefix, so the two candidates can be maintained in one scan after sorting. Together with the ordinary overlap term $-w(A_a\cap B_b)$, this gives
$
   c+u_a+v_b+\Delta_{ab},
$
where the pair table has at most $|B_{71}\cap B_{23}|+2\sum_i d_i$ nonzero entries. Here $B_p$ denotes the union of row $p$’s admissible masks. For each $a$, the solver checks its signed exceptions and the highest-scoring $b$ outside them.

### Native controls

At the frozen target $N_3=55511151231259980715144679934730566837$, the two singleton rows have ten weight levels in total. Their scan gives two unary penalties, three mixed-pair penalties, and one addback. The final table has **19 signed exceptions**. Labels $(43,8)$ attain the core cap 133.

- **Joint loss despite disjoint masks.** At $(43,15)$, the two masks are disjoint. Each separately leaves a weight-24 choice for row 1223, but together they remove both such choices and leave only 16. Pair overlap plus the separate lobe terms gives 137 for that pair. Its true score is **129**. Omitting the signed lobe corrections raises the core maximum from 133 to 137.
- **Equal separate summaries, different joint values.** Give weight two to $(8,1),(14,1)$ and weight one everywhere else. Pairs $(69,22)$ and $(43,22)$ have the same two mask weights, pair overlap, and all four separate one-mask lobe optima. Their true joint scores are **7 and 8**. Those scalar summaries are therefore insufficient for an exact join.

The replay retains the original allowed labels, positive remainders, both literal 5/29 guards, and valuation-one exclusions at squared readers 61 and 89. The cap certifies **148** surviving panel weight in this fixed window. At the same target, $(8,1)$ has a genuine two-square witness, while the panel survivor $(8,3)$ has odd valuation at the outside inert prime 22123.


Use the frozen sources of [#388](https://github.com/Samsen879/a303656/pull/388) and its pinned dependencies; place `adhesion83.py` beside the imported sources, regenerate the catalogue and run `python3 -B adhesion83.py`. The compression is for singleton-choice lobes, not arbitrary multi-point lobes.
