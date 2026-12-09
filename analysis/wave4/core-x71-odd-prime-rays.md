# CORE-X71 — Odd-prime obstruction on growing families of exponent rays

Put $S(c,d)=3^c+5^d$. For even $c$ and odd $d$, $S(c,d)\equiv6\pmod8$. Therefore $S(c,d)/2\equiv3\pmod4$ and has a prime $p\equiv3\pmod4$ of odd valuation.

For $H\ge2$, let $T_H$ consist of primitive pairs $(u,v)$ with $0\le u\le H$ even and $1\le v\le H$ odd. Put $P=\prod_{(u,v)\in T_H}(S(u,v)/2)$. For each pair choose a prime $p\equiv3\pmod4$ with $e=v_p(S(u,v))$ odd. For every integer $k\ge\max(16,\lceil\log_2(3P)\rceil)$ put $n=3\cdot2^kP^{2k}$. This target is divisible by 24, has two-adic depth $k$, and has odd part $3\bmod4$.

For every pair in $T_H$ and every legal positive odd multiplier $m$, meaning $S(mu,mv)\le n$, we have $S(mu,mv)<n$ and
$$
v_p(n-S(mu,mv))=e+v_p(m).
$$
Equality of the shift and target is excluded by their different two-adic valuations. The bases $3^u,5^v$ are coprime, so odd-prime lifting the exponent gives $v_p(S(mu,mv))=e+v_p(m)$. Since $p^e\mid P$, we have $e\le\log_2P<k$. Legality and $v\ge1$ imply $m\le\log_5 n\le\log_2 n<3k^2<3^k$. Consequently $v_p(m)<k$ and $e+v_p(m)<2k\le v_p(n)$, proving the formula.

Every legal odd multiplier with even $v_p(m)$ is therefore obstructed, including all legal odd squares and all legal odd multipliers coprime to the selected prime. The selected witness is neutralized exactly when $v_p(m)$ is odd. The formula applies unchanged after dividing the residual by 2.

There are at least $\lfloor H/2\rfloor+1$ distinct primitive rays, using $v=1$ alone. For fixed $H$ the number of blocked legal points on each ray grows without bound with $k$. This leaves the directions outside $T_H$ and multipliers that neutralize their selected prime open. It gives neither a full complementary-class obstruction nor a conjecture settlement.
