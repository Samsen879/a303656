# Joint-prime coverage with rational discounts

### Joint-prime capacity bound

For each row $p^e$, retain its complete label masks $A_{p,\lambda}$ that fit the per-slice valuation budgets from the preceding certificate. The actual target chooses one such mask per row. For point weights $w_i\ge0$, choose rational discounts $0\le d_i\le w_i$. The covered weight is at most
$
\sum_i d_i+
\sum_p\max_\lambda\sum_{i\in A_{p,\lambda}}(w_i-d_i).
$
Indeed, the covered union uses each $d_i$ at most once, and the remaining nonnegative weight is bounded by the sum of the row charges. This is the dual bound for the fractional coverage LP, which allows a probability distribution over each row’s label masks and caps each point’s coverage at one. An integral selection attaining the bound certifies both optima. A fractional selection attaining it certifies the LP optimum.

For two rows, an exact integer fallback is also cheap. For each first-row mask $A$, maximize $w(A)+w(B)-w(A\cap B)$ over second-row labels. Build the nonempty intersections by assigning each point to its label in each row. For the disjoint labels, scan second-row masks in descending weight until the first nonneighbor. This avoids a full Cartesian scan when the overlap table is sparse.

### Native gain on the same target

At $N=18333397067738918378370112$, use the ordered points $A,B,C,D=(14,1),(25,1),(5,2),(25,2)$. All four pass the literal guards, including 25 and 841, and have positive remainders. The exact remainder products expose only the following three residual rows.

| Row | Budgets at $y=1,2$ | Admissible nonempty label masks | Unit-weight cap |
|---:|---:|---|---:|
| 23 | $2,0$ | $AB$ | 2 |
| 307 | $1,0$ | $A,\ B$ | 1 |
| 5167 | $1,1$ | $A,\ BD,\ C$ | 2 |

The three exact pair-plus-single charges are **4, 4, 5**. With $d=(1,1,0,0)$, the three residual row charges are $0,0,1$, giving a joint cap of **3**. The selection $AB,B,C$ covers three points, so the cap is sharp. The pair $307,5167$ also gives a native zero-overlap control: its allowed masks $A$ and $BD$ are disjoint.

The actual target leaves $C=(5,2)$ as the panel survivor. Its remainder has $v_{18859}=1$, so it fails the two-square criterion. The previously verified $(7,2)$ at this same $N$ has the true square coordinates $(1798895832618,738549675216)$. The joint bound certifies the four-point window at the stated target. It gives no uniform height guarantee for other targets.

### Native limit of the fractional dual

At $N'=33945773551385864237598512$, use $A,B,C,D,E=(14,1),(25,1),(14,2),(25,2),(26,2)$, with weights $(2,2,2,2,1)$. These are actual positive-remainder points clearing the literal guards, with the same targets at 7, 19, 25 and 841 as the first fixture.

Row 23 has budgets $(2,2)$ and masks $ABE,CD$. The point $E$ supplies $v_{23}=2$ in the second slice. Row 5167 has budgets $(1,1)$ and masks $AC,BD,E$. The exact two-row integer cap is **7**. The dual $d=(1/2,1/2,0,0,0)$ has value $1+4+7/2=17/2$. Half-mixing $ABE,CD$ and $AC,BD$ covers each of $A,B,C,D$ fractionally to one and $E$ to one half, proving that value optimal for the LP. Even flooring the LP gives 8, above the integer cap.

At $E$, $v_{53}=1$, so the actual reader modulo $53^2$ has zero charge. Replacing it by a reader modulo 53 would record a hit. The five-point gap fixture concerns the two-row subproblem. In the full panel, the rows $23,5167,79,5167,23$ block the five points in order.


Assemble the pinned dependencies of [#368](https://github.com/Samsen879/a303656/pull/368), place jointcap79.py beside multiy78.py and window77.py, and run python3 jointcap79.py after generating the catalogue.
