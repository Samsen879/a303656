# CORE-X65 — Simultaneous odd witnesses for selected even-column pairs

Use the refined targets and notation of #3893. Write $M=4\cdot49\cdot121\cdot 3^{L+1}$ for the offset modulus. Let $r_0$ be the least positive representative and let $X$ count the refined offsets $r=r_0+Mt$ in $0<r\le P/4$. At the admissible growing corners,
$$
\log X=(\log 3)c/2+O(1).
$$
All residuals $R_{i,j}=T+P+r-3^i-5^j$ on the physical menu are positive. The excluded endpoint $r=0$ has the zero residual at $(c,d)$. Even $i$ are excluded modulo 4, while odd $i$ and even $j$ give $R_{i,j}\equiv1\pmod {12}$.

## Uniform obstruction to a prescribed set of candidates

Fix $0<\varepsilon<(\log 3)/2$. For every sufficiently large admissible corner, prescribe any set of $K$ legal pairs with odd $i$ and even $j$, where
$$
K\le \left((\log 3)/2-\varepsilon\right)c/\log c.
$$
The set may depend on the corner. There are at least $\exp(\varepsilon c/2)$ actual refined offsets at which all the prescribed pairs fail the two-squares criterion, with distinct exact odd witnesses.

By the prime number theorem in the fixed residue class $3\bmod4$, the interval $[c,3c]$ has $(1+o(1))c/\log c$ such primes. Assign a distinct prime $p_s$ to each pair and set $Q=\prod_s p_s$. Each condition $p_s\mid R_{i_s,j_s}$ fixes one class of $t\bmod p_s$ since $p_s\nmid M$. Their simultaneous class $t=t_0+Qu$ gives an interval of $N=X/Q+O(1)$ consecutive integers $u$, with $\log Q\le ((\log 3)/2-\varepsilon)c+O(c/\log c)$. Thus $N\ge \exp(3\varepsilon c/4)$ for large $c$. In this class the coefficient of $u$ in each residual is $MQ$, which has valuation one at $p_s$. Exactly one class of $u\bmod p_s$ raises the valuation to two or higher. The union of these bad classes removes at most $NK/c+K$ points. This leaves at least $\exp(\varepsilon c/2)$ offsets. The lifting step uses only one factor $p_s$ in the position modulus and derives exact valuation one inside the interval.

For example, put $h=\lfloor\sqrt{((\log 3)/2-\varepsilon)c/\log c}\rfloor$. Take the $h^2$ pairs $(c-1-2a,d-1-2b)$ for $0\le a,b<h$. On the offsets above, any even-column representation must have $i\le c-1-2h$ or $j\le d-1-2h$. In particular its residual is at least
$$
H+\min\{3^{c-1}(1-3^{-2h}),5^{d-1}(1-5^{-2h})\},
\qquad H=r+2T/3+4P/5.
$$
This is conditional on using an even column. Odd interior columns retain the restrictions of #3893.

## Obstruction to a fixed exact product identity

Consider any offset-independent product of residuals from the legal menu, grouping equal shifts $S=3^i+5^j$ with multiplicity. Assume at least one shift $S_*$ has odd multiplicity. Even after prescribing a nonempty class of $t$ modulo a fixed positive integer, some actual refined offsets in that class make the product fail the two-squares criterion.

In fact choose a prime $p\equiv3\pmod4$ in $[c^4,2c^4]$ avoiding all nonzero $S_*-S$. Their absolute values are $O(3^c)$, so each excludes $O(c/\log c)$ primes in that interval. The $O(c^2)$ legal shifts together exclude $O(c^3/\log c)$ primes. The same prime number theorem supplies $\asymp c^4/\log c$ primes in the interval. For large $c$ it also avoids the fixed extra modulus and $M$. Along the prescribed class enforce $R_*=p\pmod{p^2}$. The resulting position period is polynomial in $c$, and hence fits many times in the actual interval of $X$ positions. Every other grouped residual is prime to $p$. The product has odd $p$-valuation. Thus any fixed product identity asserting a norm uniformly on the entire class must use even multiplicities after grouping; the corresponding product is already a square. This excludes fixed identities of this form and leaves offset-dependent selections open.

## Exact check

For the four pairs $(c-1,d-1),(c-3,d-1),(c-1,d-3),(c-3,d-3)$, assign $19,23,31,43$ in that order. At $(52,35)$ the simultaneous divisibility class has 20 physical offsets and 18 survive the exact valuation checks. At $(58,39)$ the counts are 160 and 138. The first surviving offsets are respectively 32730024796615327973511 and 2388438968012512503528207.

This forces exponent movement for even-column selections of the stated form. It leaves the remaining even columns and odd interior columns available for the original representation question.
