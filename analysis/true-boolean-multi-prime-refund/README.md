# Suppression of a selected high-lcm block by exact overlapping refunds

I extended #564's single-prime refund to a finite collection of primes. In the selected \(pq\) band and same-label root allocation of #564, let \(S\) be any fixed finite set of inert primes above \(\max(W,20)\). For a literal label-pair difference \(h=|s-t|/4\), take \(S_h=\{r\in S:r\nmid h\}\). Include, besides the original two colocated \(pq\) assignments, all assignments on lcm \(pq\,c\) with \(c\) squarefree and supported on \(S_h\) that keep \(p,q\) together. Every added assignment still has zero actual hits. In the summed arithmetic window, this transforms the initial signed \(pq\) contribution by the per-pair factor
\[
\prod_{r\in S_h}(1-2/r),
\]
up to \(o_S(X M_X^2/\log X)\). This includes the \(2/r\) refund for one prime and all overlap corrections for several. Letting the fixed set grow after taking the large-window limit makes the residual from this selected group arbitrarily small at the natural scale. The opposite \(p,q\) allocations and the full high-lcm remainder remain open. [Single-prime calculation and true-window hypotheses](https://github.com/Samsen879/a303656/pull/564) [Original Selberg upper sieve](https://arxiv.org/pdf/math/0410010)

**Exact finite identity.** Use #564's \(\lambda_d\), \(V_{h,a}\), and \(W_h\). For each \(c\mid\prod S_h\), sufficiently large \(X\) gives \(pc,qc\le Z<pq\). Every divisor pair with lcm \(pqc\) has one divisor containing \(p\) and the other containing \(q\). Therefore
\[
W_h(pqc)=2\sum_{[a,b]=c}\lambda_{pa}\lambda_{qb}.
\]
The two choices of the label carrying \(pq\), and the independent two choices for each prime dividing \(c\), give \(2\cdot2^{\omega(c)}\) distinct roots. A hit at any such root would already be a hit for one of #564's impossible pure \(pq\) assignments. Thus its centered contribution on the true low-modulus fibre is exactly
\[
-\frac{2N_b\,2^{\omega(c)}}{pq\,c}W_h(pqc),
\]
where \(N_b\) is the actual number of targets in that fibre. This counts every selected root assignment once.

**Limit of the weights.** For \(x=Z/p\) and \(a\mid\prod S_h\),
\[
\lambda_{pa}=\mu(a)\lambda_p
\frac{\prod_{r\mid a}(1+v(r))V_{h,pa}(x/a)}{V_{h,p}(x)},
\qquad v(r)=2/(r-2).
\]
The quotient is in \([0,1]\). Partition \(V_{h,p}(x)\) by the part supported on \(a\). Its deficit from the numerator is at most \(V_*(x)-V_*(x/a)\), where \(V_*\) removes no primes of \(h\). All terms in the deficit have total divisor in \((x/a,x]\). Since \(a\) is fixed and \(x\) is between fixed positive powers of \(X\), #564's \(V_*(x)\sim A_W\log x\) gives a uniform \(o(\log X)\) deficit. Multiplying by the remaining weight factor and dividing by \(V_h(Z)\) bounds the absolute error in \(\lambda_{pa}\) by \(o(1)B(h)\), where \(B(h)=\prod_{\ell>W,\ \ell\mid h,\ \ell\equiv3(4)}(1-2/\ell)^{-1}\). #564's audited divisor tail and a fixed finite prefix give \(\mathbb E_{s,t}B(h)=O_W(1)\) on these actual labels. The same proof applies to \(qb\). As all weights have absolute value at most one, the signed weight product may be replaced by \(\mu(a)\mu(b)\lambda_p\lambda_q\) in the selected sum at its natural scale.

For a prime in \(c\), the \([a,b]=c\) sum has choices \(r\mid a\) only, \(r\mid b\) only, or both. Their signs sum to \(-1-1+1=-1\), so \(W_h(pqc)\) becomes \(\mu(c)W_h(pq)\) in this average. Including \(2^{\omega(c)}/c\) from the exact number of roots gives the displayed product. Also
\[
\prod_{r\in S_h}(1-2/r)\le B(h)\prod_{r\in S}(1-2/r).
\]
The original weight is bounded and the \(pq\)-band reciprocal sum is \(O(1/\log X)\). Taking the average of \(B(h)\) gives a residual bound of \(O_W(\prod_{r\in S}(1-2/r))\) in natural-scale units, after the fixed-\(S\) limit. The sum of reciprocals of inert primes diverges, so this bound tends to zero along increasing finite sets. There is no uniform rate proved for a set growing with \(X\).

**Finite native control.** Use \(p=727,q=739,S=\{23,31\}\), \(X=3{,}760{,}771=7pq\), \(Z=526{,}908=q\cdot23\cdot31+1\), and the label pair \(s=32,t=368\) of #564. On the actual permitted fibre \(n\equiv1732\bmod21168\), there are 178 targets. Both scaled remainders are \(5\bmod12\), and neither is divisible by \(pq\) at any target. I enumerated all targets and independently formed the exact optimal weights using only the four indicated primes as sieve support. The \(W(pqc)/W(pq)\) ratios at \(c=1,23,31,713\) are \(1,-1,-1,1\), and the combined ratio is \(609/713\). This finite control uses restricted support. The large-window proof above uses the full good-prime weights from #564.

Run `python3 verify.py`. The standalone replay enumerates every selected root assignment and computes the two finite ratios using exact fractions. It additionally evaluates all good support needed for the finite ratio (the common normalizer cancels), giving approximately 0.867513, different from the restricted-support control. This remains an iterated limit for the selected same-label block, not an estimate for the whole remainder.
