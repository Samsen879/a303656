**The trace-minimum rule gives an exact pruning test on a new 3,840-body \(D=1\) sector.** The sector uses the internal split \(64570081=1871\cdot34511\) and independently reallocates the blocks \(5,7,13,19\). It is disjoint from the J/K family because that family allocates \(64570081\) intact. The full plus29 check excludes this sector at ordinary height. The unrestricted seventh remains open.

### When a bucket minimum is exact

For a fixed pair of buckets \(X,Y\), let the two axis traces be \(f(x),g(y)\), and let \(C(x,y)\) be an additional condition. If the restricted bucket pair is nonempty, its optimum equals \(\min_X f+\min_Y g\) **if and only if** some pair of individual minimizers satisfies \(C\). If storing one representative per bucket, the chosen minimizers must satisfy \(C\); ties can matter.

This gives two practical rules.

- **Additional additive congruence.** Refine each axis label by its contribution modulo the new modulus. The condition is then constant on each refined bucket pair, so one minimum per bucket is exact. The old buckets suffice when the new compatibility condition is already constant on their pairs, or when the minimizer criterion is checked for the particular data. A coarse minimum remains a valid lower bound even when its representative fails the new condition.
- **Loose budget coupling** \(w(x)+z(y)\le D\). Within each congruence label, retain the undominated \((w(x),f(x))\) pairs. In weight order, store the prefix minimum of \(f\) and query it at \(D-z(y)\). One representative suffices for **all** remaining budgets exactly when it minimizes both weight and trace. For a literal failure, take both axis products to be 12 and both coordinate sets to be \(\{2,3\}\). Each axis minimizes its trace at 3, but the pair \((3,3)\) violates \(a+d\le5\). The constrained minimum is \(25+40=65\).

### Native test

For each #2058 anchor, I stripped \(2,956353,5301533,64570081,5,7,13,19\) from its non-3 minus body. The ten distinct resulting bodies each have 384 allocations. Exactly one of \(1871,34511\) goes to the first minus factor. The other released exponents range over their full allowed sets.

For every resulting core \(c\), the exact necessary height interval \([L,H]\) on \(a\) satisfies
\[
c\,s_{\max}<L,\qquad c\,s_{\min}3^{22610}>H .
\]
This excludes both minus endpoints for the entire multiplier interval, even before the dyadic test. The mod-3 head therefore forces a plus endpoint. Exchanging the plus factors lets the complete plus29 catalog use phase zero.

| Gate on the complete plus endpoint catalog | Retained plus minima | Minus phase states admitting a plus coordinate |
|---|---:|---:|
| Ordinary height and both heads | 1 | 1,049 |
| Add row 73 modulo 73 | 19 | 530 |
| Require exact row 73 modulo \(73^2\) | 1,242 | 530 |
| Require both exact rows 73 and 29 | 8,158 | 358 |
| Instead require both large-row base residues, with height and heads | 8,749 | **0** |

These are counts of minus states admitting a plus coordinate. The equal counts at the two row-73 stages are specific to this sector. The full large-prime signature gives no plus compression here, but its join is empty even before comparing the matched traces with the remaining height budget.

**Literal failure of the coarse rule.** Use anchor `1462114907`, multiplier \(2\cdot5301533\cdot1871\) on its stripped core, and minus phase 270. All three controls below pass ordinary height, both heads, and both original Gaussian identities. Every control was checked against all seven exact rows and all 42 inert comparisons.

| Plus word code | \(U\bmod2^{32}\) | Exact rows passed | Inert failures |
|---:|---:|---|---|
| `464286529`, coarsest minimum | `1657913947` | None | \((11,1),(11,5)\) |
| `463816730`, minimum after the row-73 refinement | `2769149531` | 73 | \((11,1),(11,5)\) |
| `463195870`, minimum after both row refinements | `2616099163` | 73, 29 | None |


### Replay

Extract the SHA-256-pinned N6 archive from [#2140](https://github.com/Samsen879/a303656/pull/2140), enter its `n6` directory, check `sha256sum -c SHA256SUMS.txt`, and run `python3 -B -u /absolute/path/to/verify.py`. The original N6 manifest SHA-256 is `9ca3d70468cb01d6914eb3ed42e2d30f3a2d15fc5c05c25b6594c0941ee8e7f9`. The earlier J/K-sector separation is relative to [#2155](https://github.com/Samsen879/a303656/pull/2155).
