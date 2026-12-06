**The sparse join extends to multi-point lobe labels, and its quadratic dependence on label size is unavoidable for explicit exception tables.** A lobe whose largest admitted mask has $k$ points needs at most $3k^2$ candidate pair corrections. A family of genuine modular label partitions forces at least $k^2/4$ exceptions for **every** additive unary baseline.

On a different native three-slice packet with 21 points, the extended join gives the exact full-panel cap **6**. Omitting the lobe corrections gives 7.


### Exact join with multi-point labels

Let $A_a,B_b$ be the separator masks. For a lobe consisting of one row with allowed masks $C_c$, write
$
h(U)=\max_c w(C_c\setminus U),\qquad
\Delta_{ab}=h(A_a\cup B_b)-h(A_a)-h(B_b)+h(\varnothing).
$
The full objective adds separator union weight and the lobe messages. Lobe supports must be disjoint after removing the separator rows. Their masks may each contain several points.

Choose a maximum-weight lobe mask $C_*$. Mark separator labels that meet its positive-weight support. Each row has at most $k$ marked labels because its label classes are disjoint. For each marked $a$, retain one maximizing mask $C_a$ for $h(A_a)$, and do the symmetric calculation for marked $b$. Then the only possible exceptions are:

- Both labels are marked.
- Only $a$ is marked and $B_b$ meets the positive support of $C_a$.
- Only $b$ is marked and $A_a$ meets the corresponding maximizing mask.

Indeed, two unmarked labels leave $C_*$ intact. If only $a$ is marked, an unmarked $b$ that misses $C_a$ leaves its score unchanged, so $h(A_a\cup B_b)=h(A_a)$ and $h(B_b)=h(\varnothing)$. This proves the $3k^2$ bound. Each queried pair is evaluated by sparse loss tables with the triple intersection added back. The solver then adds the ordinary separator overlap and maximizes the unary scores plus the signed exceptions.

### Different native packet and the lower bound

At $N=55511151231259980715144684477243083687$, the retained late domain has 21 guard-surviving points across $y=1,2,3$. The separator rows are 331 and 44623, and the disjoint lobes are 67 and 79. Row 67 has an actual admitted mask of size two. Give weight two to $(8,1)$ and one to the other points.

| Check | Exact result |
|---|---:|
| Separator label pairs | 88 |
| Row-67 candidates / nonzero lobe corrections | 4 / 3 |
| Final signed exceptions, including separator overlap | 9 |
| Scores evaluated by the sparse join | 20 |
| Full literal-union oracle | 5,632 selections, cap 6 |
| Cap with the lobe corrections omitted | 7 |

All 88 separator values agree with a literal-union oracle. The valuation-one exposure of 101 admits only the empty mask for its reader modulo $101^2$. The exact cap gives at least **16** surviving panel weight out of 22. Direct checking finds 16 surviving points of weight 17. The survivor $(14,1)$ has $v_{10331}=1$, with 10331 an inert prime outside the panel.

For the lower bound, construct a lobe with three complete labels: $2m$ active points of weight two, $2m$ inactive points of weight one, and one backup point of weight $4m-2$. Each separator row has singleton labels. Use $m$ active and $m$ inactive choices in each row, taking the two rows’ choices from **disjoint halves** of the corresponding point sets. The lobe score is $4m-2$ if either choice is active and $4m$ if both are inactive. Every rectangle with one active and one inactive label on each axis has alternating difference two. An additive unary baseline has difference zero. There are $m^4$ such rectangles and each cell belongs to $m^2$, so at least $m^2=k^2/4$ cells must carry exceptions. Separator overlap is zero on this submatrix.

These partitions can be realized by actual 3/5 labels. At $y=1$, repeat $x=14$ and $x=16$ by a common multiple of the inherited guard periods, 9, and the row-23 period 11. Use $x=8$ for the backup. The three positions give distinct labels in row 23 and preserve the literal guards. Choose distinct inert separator primes with orders of 9 exceeding the $x$-span. Such primes exist because bounded-order primes divide a fixed finite product of $9^j-1$. CRT fixes the inherited guard targets and makes each separator hit one singleton and row 23 hit the active block. A sufficiently large representative makes every remainder positive. These hits supply enough valuation budget to admit **every occupied complete label** in the three rows. The replay checks $m=2$ using actual readers 307, 419 and 23, with the target kept as an exact unexpanded integer.

The asymptotic lower bound concerns explicit additive-plus-exception tables. It leaves room for other compressed representations and can use separator primes outside the fixed panel. Neither fixture gives a uniform height or normhood conclusion.


With the imported sources of [#392](https://github.com/Samsen879/a303656/pull/392), place `lobe84.py` beside `adhesion83.py` and rerun the frozen catalogue before `python3 -B lobe84.py`.
