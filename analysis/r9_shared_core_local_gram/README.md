# Exact all-power local pair matrices with one common core

This extends the finite local-average tools from #177. It computes the product over **all powers of a specified finite prime panel** exactly, rather than truncating each prime independently. It does not estimate actual integer counts of two squares.

Take finitely many label families $A_i^c+B_i^d$, with fixed odd bases greater than one and all exponent coordinates independently uniform on expanding consecutive boxes. For a fixed finite set $P$ of primes $p=3\bmod4$, retain the Haar local norm-pair kernel $K_P(h)=g_2(h)\prod_{p\in P}g_p(h)$. The normalized factors are $g_2(h)=1$ for odd $h$ and $2-3/2^{v_2(h)}$ for nonzero even $h$ ($g_2(0)=2$); $g_p(h)=(1+1/p)(1-p^{-v_p(h)-1})$ with the last power zero at $h=0$. See [Smilansky's local pair calculation and its distinction from the true correlation](https://arxiv.org/abs/1208.2419).

## A shared finite period can be chosen without assuming independent prime rows

For a unit base $u$ at an odd prime $p$ write $o_{u,p}=\operatorname{ord}_p(u)$ and $s_{u,p}=v_p(u^{o_{u,p}}-1)$. Let $E_{u,p}$ be the largest $v_p(o_{u,q})$ over *other* odd primes $q$ in the panel at which $u$ is a unit, or zero for the empty set.

* Choose a single $t_p$ for the whole matrix: for each family with a unit axis at $p$ take the minimum $s_{u,p}+E_{u,p}$ over its unit axes, then take the maximum of these minima over such families. With no unit family, any positive depth works. Thus any pair of families that has at least one unit axis contains a base with $s_{u,p}+E_{u,p}\le t_p$. Do not use the minimum over all axes across all families.
* For 2 take $k=\max_i\min_{u\in\{A_i,B_i\}}v_2(u^2-1)$.
* Compute each base's eventual cycle on the **common residue modulus** $m=2^k\prod_p p^{t_p}$ but condition its exponent on **its own** actual period. Nonunits at an odd prime are zero in the eventual cycle. No extra digits may be frozen for the proof.

At an odd $p$, the chosen unit $u$ has $v_p$ of its own actual period $L_u$ equal to $\max(E_{u,p},t_p-s_{u,p},0)$. Thus $v_p(u^{L_u}-1)=t_p$. The corresponding fresh exponent coordinate maps bijectively to uniform additive lifts in the residue tag coset modulo $p^{t_p}$, by the unit order at every subsequent power. For 2, the odd panel periods have $v_2$ at most one, and the chosen $u$ has $v_2(u^{L_u}-1)=k$ by the same lift rule for even exponents. Distinct prime digits of each free exponent remain independent after the finite period is fixed; a different prime can use a different axis. This concerns high digits, not independence of the low prime rows.

Compute actual joint histograms of each family's tags on $m$. In each paired cell use the exact local factor at a nonzero residue valuation. In a zero residue cell replace $g_p$ by $1+1/p-p^{-t_p-1}$ and $g_2$ by $2-2^{1-k}$: these are geometric averages on a uniform deeper coset. If *all four* axes are nonunits at $p$, there are no varying digits; use the constant $1+1/p$ instead. Increasing the core depths cannot change this exact stationary answer. For the panel $\{3,7\}$ the 3/5 family needs $t_3=2$ while 7/13 alone can use $t_3=1$. The global minimum is the wrong promise: extending the shallow 3/5 mixed branch by the deeper geometric rule misses $11/40824$.

## A cross-family error tool, not entrywise monotonicity

For every actual finite list with the integer diagonal included, $g_p$ is the Gram kernel of the translated Haar norm indicator divided by its mean, and $g_p-1$ is the same kernel of the centered indicator. Tensor products show $M(P')-M(P)\succeq0$ whenever $P'\supset P$; this passes to the fixed-panel stationary averages just computed. Consequently for the incremental off-diagonal error
$$
|\Delta_{ij}|^2\le \Delta_{ii}\Delta_{jj}.
$$
The same applies to the full local tail once its limit is independently justified; #177's order-tail argument applies also to the native 3/5 vs 7/13 cross differences by holding three exponents fixed and using one unit base, and removing actual zero values contributes nothing in the finite-box limit at fixed panel. The order of limits matters: adding all primes to a fixed finite diagonal would diverge. Neither PSD nor the transfer is a true integer correlation theorem.

In fact the native cross entry decreases from 1 to $1763/1764$ upon adding 7, while the two diagonals increase. At panel $\{3,7\}$ the native 3/5 diagonal is $616297/571536$ and cross entry $267997/254016$. This is a strict arithmetic control against entrywise monotonicity, using complete powers, not a finite sample.

## Replay

`python3 panel.py` verifies the full folded matrix and every principal minor for the tested panel increments, uses both a transferred 7/13 family and a new 9/81 family (both bases nonunits at 3), increases every core depth and checks exact invariance, and compares a literal unfolded divisor-sum truncation against its analytic error. The declared budget rejects oversized dense histograms rather than implying scalability to all panels.
