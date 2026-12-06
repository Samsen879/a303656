**Bombieri–Vinogradov gives an explicit cumulative bound for the true one-axis marked term.** It also bounds double marks in boxes that touch the upper cofactor boundary, where integrating the two-prime envelope can diverge. For example, when both cofactor exponents lie in \([2/5,1/2]\), the double-mark contribution is below **\(0.289\)** times the full projected pair benchmark.

The bound controls the magnitude of part of the signed Gaussian correction. It does not determine the centered sign or improve the full \(\pi/2\) bound.

## Cumulative marked bound

Keep the native cross-label pairs, the divided \(v_7=2\) cell with the common \(43\)-root removed, and either physical slice \(71,179\bmod216\). Use the original window \((x,x+Y]\), \(Y\ge X/(\log X)^A\), and \(0<\theta<3/4\). Write \(T\) for the retained target count, \(L=\log X\), and \(z=\sqrt{X/49}\).

Let \(N_S([a,b])\) count, **per native cross pair on average**, actual targets with
\[
 (n-s)/49=pu,\qquad p>z\text{ a split prime},\qquad
 b_2(u)=b_2((n-t)/49)=1,\qquad
 a\le\frac{\log u}{L}\le b .
\]
The opposite norm may also be marked. With the existing one-point constant \(\beta_\times\) and normalized all-inert projected product \(H_\times\),
\[
 \boxed{\quad
 \limsup_{X\to\infty}\frac{L N_S([a,b])}{T\beta_\times^2 H_\times}
 \le \frac{\pi}{2}
 \left(\sqrt{\frac b{1-b}}-\sqrt{\frac a{1-a}}\right),
 \qquad 0\le a<b\le \tfrac12 .
 \quad} \tag{1}
\]
The same bound holds with the axes exchanged. In particular, the double-mark count in a rectangle is bounded by the smaller of its two marginal bounds from (1) and the available jointly integrated envelopes.

## Prime-in-progression proof

**Exact square extraction and modulus multiplicity.** Fix \(s,t,u\), write \(h=(t-s)/49\), and let \(d\) be the complete inert square root of \(up-h\). First take \(d\le X^\eta\). Since \(p>z>|h|\), the inert part of \(\gcd(u,d^2)\) is determined by \(u,h\). Write it as \(g\). A branch with an odd exponent in \(g\) has no true hit.

Enforce the exact positive valuations at primes dividing \(d\) by inclusion–exclusion over \(e\mid\operatorname{rad}(d)\), imposing \(d^2e\mid up-h\). Every soluble term has \(\gcd(u,d^2e)=g\). Indeed, an extra read that increases the gcd would have \(v_\ell(u)>v_\ell(d^2)=v_\ell(h)\) and would be insoluble. Sieve the remaining inert divisors \(k\) outside \(Mduh\), where \(M=1512\cdot43\). The prime \(p\) is then read in one class modulo
\[
 M(d^2/g)e k
\]
on each fixed physical residue. A nonreduced class contributes no marked prime at this level. Both endpoints are the literal endpoints in \(p\), obtained from \((x-s)/(49u)\) and \((x+Y-s)/(49u)\) and intersected with \(p>z\).

For fixed \(u,h\), \(g\) is fixed. A modulus has only divisor-power many routes \((d,e,k)\): the divisor \(d^2/g\) determines \(d\), after which the remaining factors split into \(e,k\). On a compact band with upper exponent \(b<1/2\), choose Selberg support \(R=X^{(1-b)/4-2\eta}\). Since \(d^2e\le X^{3\eta}\), every modulus is below the Bombieri–Vinogradov level at prime height \(P\asymp X/u\). The maximal theorem with divisor-power weights follows by Cauchy–Schwarz against the trivial progression error; it retains arbitrary logarithmic saving. Summing over \(u\) costs \(O(X\log X)\) before that saving. The branches with \(d>X^\eta\) cost \(O(YX^{-\eta}+\sqrt X)\) by direct square-multiple counting in the physical window. The marked prime is unique for each target and left label, so this error has no representation multiplicity. [Bombieri, *On the large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

**Half-dimensional sieve and exact local recovery.** Among unit prime classes, a generic inert prime contributes one forbidden class of density \(1/(\ell-1)\) for the opposite norm. The reference Selberg weight is \(1/(\ell-2)\), and the denominator is asymptotic to \(C_{1/2}\sqrt{\log R}/\Gamma(3/2)\). This follows from its positive Euler product by factoring off \((\zeta(1+s)/L(1+s,\chi_4))^{1/2}\). Decreasing a local weight from \(w\) to \(w'\) costs at most \((1+w)/(1+w')\), by comparing the two sums \(A+wB,A+w'B\) with \(B\le A\). The exact valuation gates at \(d\) are already in the prime-progression main term. Summing those gates over \(d\) gives the full local even-valuation probability for the opposite norm. [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) · [Scalar Karamata theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/)

In the Boolean harmonic cofactor average, \(v_\ell(u)=j\) at an inert prime has weight \((1-\ell^{-2})\ell^{-j}\) for even \(j\). Multiplying \(u\) by a local unit \(p\) gives precisely the normalized even-valuation law for the first quotient. Averaging the opposite norm gate therefore produces \(\ell/(\ell+1)\) times the true inert pair kernel. The product of these kernels averages to \(H_\times\) with the original common exponent periods.

This passage can first be made at finitely many primes and depths. For the tail, the normalized local factors have a generic \(1+O(\ell^{-2})\) term and an exceptional \(O(1/\ell)\) term when \(\ell\mid uh\). A zero from an incompatible odd valuation requires \(\ell\mid u,h\). On the Boolean harmonic measure, an inert divisor \(\ell\mid u\) costs \(O(\ell^{-2})\). The remaining \(h\)-tail has vanishing weighted native mean by the one-class order bound and the summable Euler-product majorant. Thus the limit does not require independence of the native labels.

Explicitly, with \(T_0=\{3,7,43\}\) and \(\mathcal I\) the other inert primes, the reference constant satisfies
\[
 \frac{\Gamma(3/2)}{C_{1/2}}
 \prod_{\ell\in\mathcal I}
 \frac{\ell/(\ell+1)}{1-1/(\ell-1)}
 =\frac{\pi}{4}\beta_\times .
\]
This follows from \(L(1,\chi_4)=\pi/4\) and
\(\beta_\times^2=2\prod_{\ell\in T_0}(\ell+1)/(\ell-1)
 \prod_{\ell\in\mathcal I}(1-\ell^{-2})^{-1}\).
The prime mean supplies \(1/((1-\alpha)L)\); the sieve support supplies \(2/\sqrt{(1-\alpha)L}\) after \(\eta\downarrow0\). The harmonic cofactor measure supplies \(\widetilde K\sqrt L\,d\alpha/\sqrt\alpha\), with \((M/\varphi(M))\widetilde K=\beta_\times/2\). The normalized upper density is consequently
\[
 \frac{\pi}{4\sqrt\alpha(1-\alpha)^{3/2}}.
\]
Integrating gives (1). [Boolean harmonic measure via Selberg–Delange](https://arxiv.org/abs/2010.12929)

The compact-band proof extends to the endpoints. For \(u\le X^\delta\), the integer prime-plus-norm upper sieve and the broad Boolean harmonic bound cost \(O(\sqrt{\delta+L^{-1}})T/L\) on average. For \(u\ge X^{1/2-\delta}\), the dyadic one-axis shoulder bound costs \(O(\delta+L^{-1})T/L\). Both use the exact inert-square gate and are uniform for sufficiently small fixed \(\delta>0\). Take \(X\to\infty\) first, then \(\delta\downarrow0\).

## What this buys in the signed decomposition

For double marks in a box \(I\times J\), use the smaller of the two cumulative bounds (1) and the integrated joint envelopes. In particular,
\[
 D_{[2/5,\,1/2]^2}
 \ \le\ \left(\frac{\pi}{2}(1-\sqrt{2/3})+o(1)\right)
            \frac{\beta_\times^2 H_\times T}{L}
 <(0.289+o(1))\frac{\beta_\times^2 H_\times T}{L}.
\]
This is a finite coefficient at the corner where the joint switched envelope is singular.

There is also an exact way to use the marginal bound in the signed accounting. If extra Gaussian orientations are permitted only for marks with cofactor exponent in \(I\), the excess of the orbit-pair count over the Boolean pair count is
\[
 N_S(I)+N_T(I)+D_{I\times I}.
\]
Each genuine target contributes the product of its two orbit multiplicities, each either one or two. Thus the marginal and joint bounds control this excess on any specified band, and the endpoint estimates control its discarded tails. On the full band the inclusive singleton upper coefficient integrates to \(\pi/2\). A strict full signed improvement still needs a lower comparison for the excess, or an upper estimate for the orbit count that retains its correlation with the excess.

## Exact controls

The replay checks a native split-prime hit with an actual \(19^2\) inert square on the opposite axis. It verifies the extra \(19\)-lift modulus and the shared-gcd branch where that extra read is impossible. The finite witness has a different common \(343\)-phase from the asymptotic selected rectangles.

Run `python3 -I -B check.py`. Root exact finite controls passed using a sharpened rational enclosure for sqrt(2/3). Analytic proof awaits independent review.
