# CORE-X76 — Simultaneous physical heights for finitely many rays

## Theorem

Fix an integer $k\ge3$ and a finite nonempty collection of directions $(u_r,v_r)$, with $u_r\ge0$ even and $v_r\ge1$ odd. There are arbitrarily large integers $N$ with $v_2(N)=k$ and odd part $3\bmod4$ such that, on every specified ray, every legal positive odd multiplier $m$ gives a positive residual
$$
N-3^{u_rm}-5^{v_rm}
$$
having an explicitly determined odd valuation at an inert prime. The legal range is the range at this same $N$, including shifts that could a priori equal $N$.

## Chains and height cutoffs

For ray $r$, set $A_r=3^{u_r}$, $B_r=5^{v_r}$, $K_r=\max(A_r,B_r)$, and $F_r(m)=A_r^m+B_r^m$. Use the first-missing-prime chains of [#3905](https://github.com/Samsen879/a303656/pull/3905), with $M_{r,0}=1$. At step $i$, choose an inert prime $p_{r,i}$ with odd $e_{r,i}=v_{p_{r,i}}(F_r(M_{r,i-1}))$, and set $M_{r,i}=p_{r,i}M_{r,i-1}$. For odd $m$, $F_r(m)\equiv6\pmod8$, ensuring an inert prime of odd valuation. Each earlier selected prime has valuation $e_{r,h}+1$ at the current chain multiplier by odd LTE, so primes are distinct within each chain and $p_{r,i}\to\infty$. These applications of LTE hold since the two bases are coprime.

Use common natural-log height units $H_{r,i}=M_{r,i}\log K_r$. Let $t$ count the rays, and fix $C=8t$. There are arbitrarily large $L$ outside every closed interval $[H_{r,i},C H_{r,i}]$. Indeed, in the variable $s=\log L$, each forbidden interval has length $\log C$. For a fixed ray, consecutive left endpoints are separated by $\log p_{r,i}\to\infty$. Thus the number of left endpoints at most $s$ is $o(s)$: after an initial segment consecutive gaps exceed any prescribed $D>0$, so the limsup of the count divided by $s$ is at most $1/D$. A finite union of the intervals therefore covers $o(s)$ length up to $s$. This argument permits arbitrarily unequal chain heights and requires no relationship between primes from different rays.

Take such an $L$, with $L>2\log(3\cdot2^k)$ and $L>\max_r H_{r,0}$. Stop each ray at the first $j_r$ with $H_{r,j_r}>L$. The preceding height satisfies $C H_{r,j_r-1}<L$. Set
$$
N=3\cdot2^k\operatorname{lcm}_{r,\,1\le i\le j_r}p_{r,i}^{e_{r,i}+1}.
$$
The lcm is an odd square. Cross-ray coincidences simply take the largest required even power. Since $p_{r,i}^{e_{r,i}}\mid F_r(M_{r,i-1})/2\le K_r^{M_{r,i-1}}$, each prime power costs at most $2H_{r,i-1}$ in logarithmic height. Successive heights grow by at least three, giving
$$
\log N\le\log$3\cdot2^k$+2\sum_r\sum_{i=1}^{j_r}H_{r,i-1}
<\log$3\cdot2^k$+3tL/C<L.
$$
For every legal $m$, $m\log K_r\le\log N<L<H_{r,j_r}$. Thus $M_{r,j_r}\nmid m$. At the first missing prime $p_{r,i}$, odd LTE gives $v_{p_{r,i}}(F_r(m))=e_{r,i}$ since $M_{r,i-1}\mid m$ and $p_{r,i}\nmid m$. The construction ensures $v_{p_{r,i}}(N)>e_{r,i}$, hence $v_{p_{r,i}}(N-F_r(m))=e_{r,i}$. Equality $N=F_r(m)$ is excluded by the differing two-adic valuations. As $L\to\infty$ through good cutoffs, each stopped chain length tends to infinity and its distinct primes divide $N$, so $N\to\infty$.

## Independent directions at one target

For every $B\ge1$, apply the theorem to all primitive directions $(2x,d)$ with $1\le x\le B$ and $1\le d\le B$ odd. This is a two-dimensional collection with order $B^2$ directions. Before imposing primitivity it contains $B\lceil B/2\rceil$ points. The number removed by common odd divisors is at most
$$
\sum_{p\le B,\ p\text{ odd prime}}\frac{B}{p}\left$\frac{B}{2p}+1\right$.
$$
Here the number of odd multiples of $p$ is at most $B/(2p)+1$. The quadratic coefficient is bounded by $\tfrac12\sum_{n\ge3}n^{-2}<\tfrac12$, and the remaining term is $O(B\log B)$. At a single sufficiently large $N$, every point of this direction set is legal, each ray can have at least $B$ legal odd multipliers, and its entire legal range is covered. Selecting increasing targets as $B$ grows gives unbounded counts within individual targets. The theorem concerns finite direction sets chosen before constructing their target. It leaves the other legal directions and other exponent parities unresolved.

## Finite check

With $k=3$, the prefixes $(3,7)$ on $(0,1)$ and $(7)$ on $(2,1)$ give $N=10584$. The legal odd multipliers are respectively $(1,3,5)$ and $(1,3)$, with witness primes $(3,7,3)$ and $(7,7)$, all of valuation one. The next odd multipliers are illegal by direct comparison and all further shifts increase. The target itself is represented, for example $10584=97^2+33^2+3^4+5$.
