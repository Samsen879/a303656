# Detect genuine both-nonnorm mass at the original native sieve cutoff

At the original Selberg cutoff gives lower-order mass ≫ C_{h,M} T log log X/(log X)^2 on pairs where both true sum-of-two-squares indicators vanish, via valuation-one tests summed before Cauchy–Schwarz, with exact physical endpoint errors. No leading π/2 or global-rate change. Exact fixture replay passed; analytic audit queued.

At the original cutoff \(D=\lfloor\sqrt T/(\log X)^5\rfloor\), I proved that the Selberg square assigns at least
\[
 c\,\mathcal C_{h,M}\,\frac{T\log\log X}{(\log X)^2}
\]
to points where **neither remainder is a sum of two squares**. This holds uniformly over the original open cross-rectangle label pairs in the \(71/179\bmod216\) cells, including fixed inert-prime refinements. The proof sums signed tests before taking their norm and controls their overlaps. The deduction is lower order than \(T/\log X\), so it leaves the leading \(\pi/2\) constant and the zero-rate bound unchanged.

### Original-cutoff theorem

Use the [native label rectangles](https://github.com/Samsen879/a303656/pull/1819). Fix an open pair \(s<t\), \(h=t-s\), and a physical cell \(C\) of fixed modulus \(M\). Let \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/(\log X)^A\), \(T=|C\cap I|\), and \(L=\log X\). For inert \(\ell\nmid M\), use the original Selberg coordinates
\[
 g_\ell=\frac{2-\mathbf1_{\ell\mid h}}{\ell},\qquad
 Z_\ell=\frac{g_\ell-\mathbf1_{\ell\mid(n-s)(n-t)}}{1-g_\ell},
 \qquad w_\ell=\frac{g_\ell}{1-g_\ell}.
\]
Extend \(Z_d,w_d\) multiplicatively over the permitted squarefree integers. Then \(G(D)=\sum_{d\le D}w_d\) and \(\Lambda_D=G(D)^{-1}\sum_{d\le D}Z_d\).

Take inert \(p,q\nmid Mh\) in the bands
\[
 L^2<p\le L^3,\qquad X^{3/25}<q\le X^{4/25}.
\]
Write \(J_{pq}=\mathbf1_{v_p(n-s)=v_q(n-t)=1}\), and set
\[
 H_{pq}=-\frac{J_{pq}}{G(D)}
 \sum_{\substack{D/(pq)<u\le D/q\\(u,pq)=1}}Z_u,
 \qquad H=\sum_{p,q}H_{pq}.
\]
Every point of the support of \(H\) fails both true two-square tests by the odd inert valuations. If \(F\) is the actual event that both \(b_2(n-s)\) and \(b_2(n-t)\) vanish, physical Cauchy–Schwarz gives
\[
 \sum_{C\cap I}\Lambda_D^2\mathbf1_F
 \ \ge\
 \frac{\big(\sum_{C\cap I}\Lambda_DH\big)^2}{\sum_{C\cap I}H^2}.
 \tag{1}
\]
There is no multiplicity factor for the count of small primes dividing a remainder.

### Why the two moments close

Write \(A_{h,M}\) for the coefficient of \(\log U\) in \(G(U)\), and \(G_E\) for \(G\) with primes in \(E\) omitted. The normalization is \(A_{h,M}^{-1}=\pi\mathcal C_{h,M}/4\). One needs a *difference* of \(G_E\) at polynomial arguments, since the band has logarithmic width only \(\log p\). Uniformly for \(X^\eta\le U\le X\) with fixed \(\eta>0\), and for the sets \(E\) of at most four omitted marks here,
\[
 G_E(U)=A_{h,M}\prod_{\ell\in E}(1+w_\ell)^{-1}\log U
       +B_{h,M,E}+o(A_{h,M}).
 \tag{2}
\]
To justify this precision, the fixed base with \(g_\ell=2/\ell\) has Dirichlet series for \(n w_n\) equal to \(\zeta(z)L(z,\chi_4)^{-1}\) times an Euler product absolutely convergent for \(\Re z>1/2\). Fixed-character Selberg–Delange at exponent \(1\) and partial summation give \(G_0(U)=A_0\log U+B_0+O_N((\log U)^{-N})\) for arbitrary fixed \(N\). The higher mean coefficients vanish because \(1/\Gamma(1-j)=0\) for \(j\ge1\). The coefficient-ratio series for changes at \(\ell\mid h\) and removal of \(E\) has absolute moment \(\sum_v |c(v)|v^{1/\log L}\le(\log L)^{O(1)}\). In the corresponding Euler product, split the primes at \(L^2\). Below it, \(\ell^{1/\log L}\le e^2\). Above it, the number of prime divisors of \(h\) is \(O(L/\log L)\), and each contributes \(O(L^{-2+o(1)})\). Convolve the fixed-base expansion for \(v\le \sqrt U\) and use the moment for the remaining terms, including the logarithmic intercept. This gives (2) since \(A_{h,M}\gg_M(\log L)^{-O(1)}\). [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

For the numerator, exact CRT orthogonality on the specified mark addresses gives
\[
 \mathbb E_{\rm CRT}(\Lambda_D H_{pq})
 =\mathbb E_{\rm CRT}H_{pq}^2
 = (p^{-1}-p^{-2})(q^{-1}-q^{-2})\,
   \frac{G_{\{p,q\}}(D/q)-G_{\{p,q\}}(D/(pq))}{G(D)^2}.
\]
Indeed, the coefficient after setting \(Z_p=Z_q=-1\) is \(-1\) on the test interval. By (2), the sum of these CRT terms times \(T\) is asymptotic to
\[
 S=\frac{TA_{h,M}}{G(D)^2}\frac{\log L\,\log(4/3)}4 .
 \tag{3}
\]
Primes dividing \(h\) remove at most \(L/L^2\) from the \(\sum (\log p)/p\) weight in the first band and \(O(LX^{-3/25})\) from the reciprocal weight in the second. Thus (3) is uniform in the actual native differences.

For the denominator, consider two tests \((p,q)\), \((p',q')\). On the common marked address, substitute \(Z_\ell=-1\) for the at most two extra primes that the other test reads. Each restricted polynomial becomes a signed sum of at most four orthogonal-band polynomials, each with logarithmic width \(\log p\) or \(\log p'\), respectively. All shifted endpoints are polynomial: the shortest is at least \(D/(pp'qq')=X^{9/50-o(1)}\). By (2) and Cauchy–Schwarz the absolute conditional mixed moment is
\[
 \ll \frac{A_{h,M}}{G(D)^2}\sqrt{\log p\,\log p'} .
\]
The common address density is at most \(1/[p,p'][q,q']\). Repeated primes cost \(1/p\) or \(1/q\) once. Since each reciprocal prime sum over its band is bounded, summing these overlaps gives \(T\mathbb E_{\rm CRT}H^2\ll S\). For instance, bound the square root by the arithmetic mean and use
\(\sum_{p'}1/[p,p']\le (1+\sum_{p'}1/p')/p\). This retains the shared native roots throughout.

Finally, each term in the moment expansion is counted at the two literal endpoints of \(C\cap I\). Implement \(v_p=1\) as the difference of the two progression counts for \(p\) and \(p^2\), and likewise for \(q\). This costs at most a fixed number of root counts per term, even though their moduli increase. The divisor lengths are \(D\) and \(D/q\) in the numerator and \(D/q,D/q'\) in the denominator. The divisor coefficients have modulus at most \(1\) for \(\Lambda_D\) and at most \(2\) for the unmarked part of each \(H_{pq}\). Using \(\sum_{u\le B}2^{\omega(u)}\ll B\log(2B)\), the aggregate physical errors are
\[
 O(D^2 L^5)=O(TL^{-5}),\qquad
 O(D^2 L^8)=O(TL^{-2})
\]
respectively. Both are \(o(S)\): the second uses \(A_{h,M}\ll_M1\), which follows by comparison with the fixed base. Thus the actual numerator is \((1+o(1))S\) and the actual denominator is \(O(S)\). Inserting into (1) proves the claim. The proof works pair by pair, so the same conclusion survives any nonnegative native pair average. It does not require a joint distribution assumption for the exponent labels.

### Exact finite replay

This checks both native mod-\(7\) refinements, the valuation-one endpoint subtraction, and the contribution of simultaneous probes. The positive difference between the norm and its diagonal is substantial in both cells.

Run `python3 -I -B check.py` in this directory.

Executed output:

```text
71 341 27113633 34842647 24999623 54607133
179 344 23210656 31988059 21025314 46375756
```

The remaining main-order step is to enlarge the smaller mark from logarithmic to fixed-power scale in the **signed numerator**. The candidate norm already accommodates a polynomial opposite mark. The literal endpoint estimate for the numerator grows with the number of smaller marks and loses control before that enlargement.
