# CORE-X73 — Successive witnesses close the physical height on a fixed ray

Fix even \(u\ge0\) and odd \(v\ge1\). Write \(A=3^u,\ B=5^v,\ K=\max(A,B)\), and \(F(m)=A^m+B^m\). The multipliers are positive and odd. For every such \(m\), \(F(m)\equiv6\bmod8\), so \(F(m)/2\equiv3\bmod4\).

## Closing one ray

Start with \(M_0=1\). At step \(i\ge1\) take any prime \(p_i\equiv3\bmod4\) for which \(e_i=v_{p_i}(F(M_{i-1}))\) is odd, and set \(M_i=M_{i-1}p_i\). This choice always exists and is fresh. In fact, for each earlier prime \(p_h\) the odd quotient \(M_{i-1}/M_{h-1}\) contains \(p_h\) exactly once. Since the bases are coprime, LTE gives valuation \(e_h+1\), which is even. Induction proves distinctness.

Fix \(k\ge3\) and set \(N_j=3\cdot2^k\prod_{i=1}^j p_i^{e_i+1}\). Its odd part is \(3\bmod4\) and its two-adic valuation is \(k\). For every positive odd \(m\) with \(M_j\nmid m\), let \(i\) be the first index with \(p_i\nmid m\). Then \(M_{i-1}\mid m\), and LTE gives \(v_{p_i}(F(m))=e_i\). As \(v_{p_i}(N_j)\ge e_i+1\), the same odd valuation holds for \(N_j-F(m)\). This uses the first missing prime even when earlier primes divide \(m\) to arbitrarily high powers.

Write \(M=M_{j-1}\). Because \(p_i^{e_i}\mid F(M_{i-1})/2\le K^{M_{i-1}}\) and \(e_i\ge1\),
\[
\log_K N_j\le \log_K(3\cdot2^k)+2\sum_{i=1}^j M_{i-1}
<\log_K(3\cdot2^k)+3M.
\]
The geometric sum uses successive ratios at least 3. As \(M\to\infty\) and the distinct primes \(p_j\) are eventually at least 7, for all sufficiently large \(j\), \(\log_K N_j<4M<M_j\). Every legal \(m\) satisfies \(m\le\log_K N_j\). Thus every legal ray shift is obstructed at the actual \(N_j\). A zero residual is impossible since \(v_2(F(m))=1\). The number of legal odd multipliers grows unboundedly since \(N_j\to\infty\). The theorem quantifies over any fixed ray, with the targets allowed to depend on that ray.

## Reuse across distinct directions

For an inert prime \(p\ne3\) with \(p^2\mid N\), write \(c=2x,d=2y+1\) for \(x,y\ge0\). Take \(T=\operatorname{lcm}(\operatorname{ord}_p(9),\operatorname{ord}_p(25))\). In a hit class \((x,y)=(a+Ti,b+Tj)\bmod T\), meaning \(9^a+5\cdot25^b\equiv0\bmod p\), let \(\alpha=(9^T-1)/p\) and \(\beta=(25^T-1)/p\). Modulo \(p\), the shift divided by \(p\) equals
\[
(9^a+5\cdot25^b)/p +9^a\alpha i+5\cdot25^b\beta j.
\]
This follows by the binomial expansion modulo \(p^2\), taking the representatives and the lifts nonnegative. Every legal point where this expression is nonzero has residual of valuation exactly one at the same prime.

For the axial ray \((0,1)\) we can start with \(p_1=3,p_2=7\) since \(F(1)=6\) and \(F(3)=126\). The same 7 then obstructs the genuine two-dimensional class \(x=1+3i,\ y=3j,\ i-j\not\equiv1\bmod7\), since \(T=3\) and both powers \(9^3,25^3\) are \(43\bmod49\). This applies at all subsequent chain targets and hence to unboundedly many legal primitive directions (already \(j=0\) in the class formula, where \(d=1\)). For a small exact example, \(k=16\) gives \(N_2=86{,}704{,}128\). The legal odd axial multipliers are \(1,3,5,7,9,11\), witnessed respectively by \(3,7,3,3,7,3\), each of residual valuation one. The lift formula for 7 checks over the 49 pairs of lift residues.

There is a necessary height condition for full coverage by primes dividing the target. For a finite palette \(P\) of inert prime divisors of \(N\), let \(L\) be the lcm of \(\operatorname{ord}_p(9)\) over \(p\in P\setminus\{3\}\), with empty lcm 1. The shift \(9^L+5\) is \(6\bmod p\) for every such \(p\), and \(2\bmod3\). If \(N\ge9^L+5\), this legal shift has no prime divisor of its residual in \(P\), by reducing \(N-S\) modulo each prime. Consequently a full complementary-class certificate by this palette requires \(N<9^L+5\). This condition does not decide coverage below that bound or the status of the unhit residual.

The ray theorem closes the full physical range in one chosen direction. The reused seed gives a growing two-dimensional subfamily at the same actual targets. Full complementary-class coverage, or a representation of every target, remains open here.

Source: [#3902](https://github.com/Samsen879/a303656/pull/3902).
