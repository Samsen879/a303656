# Exact signed-coset joins on the 51-row native core

This counts local sieve survivors at two specified real targets. It is not an all-target claim, a representation theorem, or a true two-square correlation.

Regenerate the core by removing $W=\{p:p<L(p)^2\}$ using the true native exponent orders, then peeling any row belonging to a highest-prime-power digit panel with fewer rows than digit values. The remainder is empty through cutoff 12250 and has 51 rows at 12251. Its global exponent periods are $70,945,875$ and $7,882,875$ (559,257,464,390,625 points). The bounded dense method in #186 is ineffective on this tightly connected panel.

## Sparse signed join

The two enforced splits have local period pairs $(2027025,225225)$ and $(2149875,238875)$, in either order; saturating the first block gives two distinct row partitions. Both share period $(g,h)=(61425,6825)$.

For a shared $x$ residue $x_0\bmod g$, visit only the block-local $x$ lifts of $x_0$. A row has an injective $y$ cycle of true period $b$, so at each fixed $x$ it forbids at most one $y\bmod b$ class. Inclusion–exclusion over compatible classes gives signed CRT intersections $y=r\bmod d$. In the projected table on $y\bmod h$, each such intersection is its sign times $Y/\operatorname{lcm}(d,h)$ on the class $r\bmod\gcd(d,h)$ and zero elsewhere, with $Y$ the block's full $y$ period. This is the generalized CRT count of actual lifts, not averaging marginal probabilities.

Collect identical signed keys, leaving terms $(d,r,w)$ interpreted as $w1_{y=r\bmod d}$. Two terms $(d,r,w)$ and $(e,s,v)$ contribute $wvh/\operatorname{lcm}(d,e)$ if $r=s\bmod\gcd(d,e)$, and zero otherwise. Summing over $x_0$ and term pairs gives the full exact count. At any target the keys in one block are bounded by $\sum_{d\in\mathcal D}d$, where $\mathcal D$ is the finite LCM closure of $\{\gcd(b_i,h)\}$. The two combined-block budgets are 26,384 and 27,659 before numerical cancellation. This bounds keys, not the worst-case inclusion–exclusion work.

## Independent full-$x$ cross-check

For each of the 70,945,875 actual $x$ residues, independently build the graph of compatible active forbidden $y$ classes. A set of classes has a nonempty intersection exactly when all pairs agree modulo their gcd; hence only graph cliques contribute to inclusion–exclusion. The $y$-period LCM is represented by the union of prime-power digit masks, so an intersection has exactly $Y/\operatorname{lcm}(b_i)$ points without walking the $y$ period. This second implementation never uses the two-block decomposition or signed boundary keys.

| Phase | Integer target | Full count | Nonzero keys at peak, cut 0 / 1 |
|---|---:|---:|---:|
| (0,0) | 160524943211843567078224692 | 518416924413672 | 153 / 142 |
| (1,0) | 160524943211843567078185326 | 515771567038436 | 180 / 146 |

Both cuts and the independent full-$x$ approach agree for both targets. No dense 419,225,625-cell boundary table is allocated. The small holdout moduli 7,169,11,19 give 36,608 by the independent method, agreeing with #171.

Run `sh replay.sh` for both signed cuts at both targets. Use `sh replay.sh --independent` to additionally walk every $x$ residue in the direct cross-check. This is a fixed native C++20/Python 3 replay; the counts exceed 32-bit precision.
