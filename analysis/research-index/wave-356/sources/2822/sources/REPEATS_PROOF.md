# Repeat-shift terms in the ordinary A303656 third moment

Let \(r(k)\) count \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Original labels \(\lambda=(c,d)\), \(c,d\ge0\), have shifts \(s_\lambda=3^c+5^d\). For either \([1,X]\) or \((X,2X]\) on the integers, write \(I=(L,U]\cap\mathbb Z\) with integer cuts and \(W=U-L\). Let \(N\) be the number of eligible labels \(s_\lambda\le U\) and \(M_s\) the number of those labels at the numerical shift \(s\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq) · [Exact cube decomposition and rank split in #2794](https://github.com/Samsen879/a303656/pull/2794)

The all-equal and exactly-two-equal parts of the cube have respective sums
\[
 E_3(I)=\sum_s M_s^3\sum_{n\in I}r(n-s)^3,\qquad
 E_{21}(I)=3\sum_{s\ne t}M_s^2M_t\sum_{n\in I}r(n-s)^2r(n-t).
\]
Here the repeated shift is \(s\) in the second formula, and the two orientations of a pair are distinct. The results are
\[
 E_3(I)\sim \kappa_3 WN(\log U)^3,\qquad
 E_{21}(I)\ll WN^2\log U,\qquad
 \kappa_3=\frac{(\pi/4)^4}{48}\,\mathcal H(1)>0,
\]
where the convergent product \(\mathcal H\) is given below. In particular both ratios to \(WN^3\) tend to zero at rate \(O(1/\log U)\). The diagonal's cubic logarithm is present at its own smaller scale. The exactly-two-equal estimate uses an upper-bound sieve with the actual native gap weights.

## A collision bound for true exponent labels

The eligible labels differ from the full \((c,d)\) logarithmic rectangle by \(O(\log U)\) labels, since requiring both powers to be at most \(U/2\) removes only a fixed number of top rows and columns. Thus \(N\sim(\log U)^2/(\log3\log5)\). Let \(J=1+\log\log(3U)\). Suppose two different labels of one shift have \(c<c'\). Then \(d>d'\) and
\[
 3^c(3^{c'-c}-1)=5^{d'}(5^{d-d'}-1).
\]
Taking both valuations gives
\[
 c=v_3(5^{d-d'}-1),\qquad d'=v_5(3^{c'-c}-1).
\]
The first is zero if \(d-d'\) is odd and otherwise equals \(1+v_3((d-d')/2)\). The second is zero unless \(4\mid c'-c\), and otherwise equals \(1+v_5((c'-c)/4)\). These follow by lifting \(25-1\) at \(3\) and \(81-1\) at \(5\), both of valuation one. Consequently \(c,d'\ll J\). Once \(c,d',d\) are given the equality permits at most one \(c'\), so the number of ordered distinct-label collisions is \(O((\log U)J^2)\). In a fiber, every \(c\) below its largest satisfies \(c\ll J\), and a given \(c\) determines \(d\). Thus \(\max_s M_s\ll J\). For every fixed integer \(j\ge2\) this proves the reusable bound
\[
 \sum_s M_s^j=N+O_j((\log U)J^j).
\]
Indeed \(M_s^j-M_s\ll_j M_s^{j-2}M_s(M_s-1)\). In particular the sum of cubes of the multiplicities is asymptotic to the label count \(N\).

## The canonical diagonal coefficient

Put \(\chi=\chi_4\), the character modulo \(4\), and \(f=1*\chi\). For positive \(k\) the signed ordered two-square count is \(4f(k)\), by factorization in \(\mathbb Z[i]\). A canonical positive-norm representation has eight signed ordered images, except on an axis or the diagonal where it has four. Thus
\[
 2r(k)=f(k)+\mathbf1_{\{k\text{ is a square or twice a square}\}},\qquad k>0 .
\]
Those two positive boundary sets are disjoint. Since \(f(k)\le\tau(k)\ll_\epsilon k^\epsilon\), replacing \(r(k)^3\) by \(f(k)^3/8\) through range \(Y\) costs \(O_\epsilon(Y^{1/2+\epsilon})\). The \(k=0\) atom is kept separately.

The Dirichlet series of the pointwise cube \(f^3\) is
\[
 \sum_{k\ge1}\frac{f(k)^3}{k^s}
   =\zeta(s)^4 L(s,\chi)^4\,\mathcal H(s).
\]
For \(x=p^{-s}\), the Euler factors of \(\mathcal H\) are
\[
 H_p(x)=
 \begin{cases}
 (1-x)^3,&p=2,\\
 (1+4x+x^2)(1-x)^4,&p\equiv1\pmod4,\\
 (1-x^2)^3,&p\equiv3\pmod4 .
 \end{cases}
\]
At split primes \(f(p^e)=e+1\), at inert primes it is one for even \(e\) and zero for odd \(e\), and at \(2\) it is one at every power. This gives the Euler identity and shows that \(\mathcal H\) is absolutely convergent for \(\Re s>1/2\). At \(s=1\) every factor \(H_p(1/p)\) is positive. \(L(1,\chi)=\pi/4\) by the alternating odd harmonic series.

For completeness the leading coefficient can be obtained by convolution with elementary cancellation. Write \(H(n)\) for the coefficients of \(\mathcal H\), \(d_4\) for the fourfold divisor function, and \(g=(\chi d_4)*H\), using pointwise multiplication inside the parentheses. Then \(f^3=d_4*g\). In the sum of \(\chi d_4\) through \(z\), partition ordered four-factor tuples by the largest variable, breaking ties by index. Given the three other variables of product \(P\), the sum of \(\chi\) over the interval of the largest variable is bounded, and \(P\le z^{3/4}\), since their maximum is at least \(P^{1/3}\). Hence
\[
 \sum_{n\le z}\chi(n)d_4(n)\ll z^{3/4}(\log(2z))^2,\qquad
 \sum_{n\le z}g(n)\ll z^{3/4}(\log(2z))^2.
\]
The second bound follows from absolute convergence of \(\sum |H(n)|/n^{3/4}\). Also \(\sum_{n\le z}|g(n)|/n\ll(\log(2z))^4\), by bounding the four divisor variables separately and using \(\sum |H(n)|/n<\infty\).

Use \(Z=(\log Y)^{16}\) for large \(Y\). For \(n\le Z\) insert
\[
 \sum_{a\le y}d_4(a)=y(\log y)^3/6+O(y(\log(2y))^2).
\]
This leading formula follows by successive harmonic summation of the factor variables, approximating \(\sum_{m\le y}m^{-1}(\log(y/m))^j\) by its integral with error \(O((\log(2y))^j)\). Replacing \((\log(Y/n))^3\) by \((\log Y)^3\) in the short part and bounding the divisor error together give \(O(Y(\log Y)^2(1+\log\log Y)^5)\). For \(n>Z\), switch to \(a\le Y/Z\); the signed summatory bound for \(g\) bounds the tail by
\[
 O\!\left(Y^{3/4}(\log Y)^2\sum_{a\le Y/Z}\frac{d_4(a)}{a^{3/4}}
       +Z^{3/4}(\log(2Z))^2\sum_{a\le Y/Z}d_4(a)\right)
 \ll Y Z^{-1/4}(\log Y)^5.
\]
The series \(\sum g(n)/n\) converges to \(L(1,\chi)^4\mathcal H(1)\) by partial summation and continuity from \(s>1\), with tail \(O(Z^{-1/4}(\log(2Z))^2)\). Thus, including the boundary correction and atom,
\[
 \sum_{0\le k\le Y}r(k)^3
 =\kappa_3 Y(\log Y)^3
  +O\!\left(Y(\log Y)^2(1+\log\log Y)^5\right)
\]
as \(Y\to\infty\).

The exact available integer length for shift \(s\) is \(D_I(s)=(U-s+1)_+-(L-s+1)_+\). Comparing both cut sums with the above formula and replacing \(\log Y\) by \(\log U\) gives, uniformly in \(s\le U\),
\[
 \sum_{n\in I} r(n-s)^3
 =\kappa_3 D_I(s)(\log U)^3+O(U(\log U)^2J^5).
\]
For the log replacement use \(Y\log(U/Y)=O(U)\) uniformly for \(1\le Y\le U\); bounded or negative cut arguments are handled by their exact finite values. Changing from continuous to integer availability costs at most two units in length. The sum of the shifts of all eligible labels is \(O(U\log U)\) by geometric summation. Together with the multiplicity estimate it gives
\[
 \sum_s M_s^3 s \ll U(\log U)J^3=o(WN),\qquad
 \sum_s M_s^3 D_I(s)=WN(1+o(1)).
\]
This proves the asserted diagonal asymptotic, and gives \(E_3/(WN^3)\sim \kappa_3(\log3\log5)^2/\log U\).

## A uniform upper bound for either mixed orientation

For integers \(1\le h\le U\), the required positive-norm estimate in either orientation follows from
\[
 \sum_{1\le k\le U} f(k)^2 f(k+h)
 \ll U\log(2U)\,\mathfrak S_C(h),\qquad
 \mathfrak S_C(h)=\prod_{p\mid h}(1+C/p),
\]
where \(C\) is absolute. The same estimate holds for \(f(k)f(k+h)^2\).

Apply Henriot's corrected Theorem 5 to \(Q_1(z)=z-U,\ Q_2(z)=z-U+h\), evaluated for \(U<z\le2U\). They are distinct primitive monic irreducible linears. Their product has degree two, discriminant \(h^2\), and coefficient norm \(O(U^2)\). Thus the length and location conditions hold uniformly for all \(h\le U\) at large \(U\), for example with fixed \(\alpha=1/2,\delta=1/4\). The weight \(F(a,b)=f(a)^2f(b)\) is nonnegative and multiplicative in the theorem's tuple sense. Its growth condition follows from \(f\le\tau\), with a fixed exponential base at prime powers and any fixed arbitrarily small power exponent, so the theorem's small exponent condition can be met. The swapped orientation has the same properties. [Henriot's original definitions and upper-bound theorem](https://arxiv.org/pdf/1102.1643) · [Corrected Theorem 5 and congruence factor](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nair-tenenbaum-uniform-with-respect-to-the-discriminant-erratum.pdf)

For clarity, extend the nonnegative divisor sum in that upper bound to its Euler product over \(p\le U\), retaining the sieve factors \(1-\rho_Q(p)/p\) for \(p>2\). Its local sum has constant term one. For each exponent pair \((i,j)\ne(0,0)\) with maximum \(e>0\), the corrected joint congruence density is at most \(p^{-e}\), since one of the monic linear forms must be divisible by \(p^e\). If \(p\nmid h\), at most one exponent can be positive, giving local sum at most \(1+(f(p)^2+f(p))/p+O(p^{-2})\). All error terms are uniform by \(f(p^a)\le a+1\). If \(p\mid h\), summing the at most \(2e+1\) exponent pairs of maximum \(e\) gives the bound
\[
 1+\sum_{e\ge1}\frac{(2e+1)(e+1)^3}{p^e}\ \le\ 1+C_0/p.
\]
This is an upper bound on the joint factor and uses the corrected theorem's congruence conditions only through necessary divisibilities.

At a good odd prime the sieve has two roots and multiplies its factor by \(1-2/p\). The resulting coefficient of \(1/p\) is \(4\) at split primes and \(-2\) at inert primes. Compare to the positive reference factors \((1-2/p)(1+(f(p)^2+f(p))/p)\) for all odd \(p\). Each bad odd prime costs at most \(1+C/p\) relative to that reference after increasing a fixed \(C\), and \(p=2\) contributes a bounded constant. The reference product is \(O(\log(2U))\) since \(\sum_{p\le U}1/p=\log\log U+O(1)\) and \(\sum_{p\le U}\chi(p)/p=O(1)\). One elementary derivation of the latter two formulas compares the Euler products at \(1+1/\log U\) with the sharp prime cutoff. The error is \(O(1)\) by the Chebyshev estimates for \(\sum_{p\le x}\log p\) and \(\pi(x)\). The real limit at the zeta pole and \(L(1,\chi)=\pi/4\) then give the two sums. This completes the uniform estimate.

For a distinct pair \((s,t)\), put \(k=n-\max(s,t)\). On its physical window \(1\le k\le U\) except for the separate \(k=0\) atom. For positive norms, \(r(k)\le f(k)\), since every canonical representation has at least four signed images. The atom contributes \(r(h)\) or \(r(h)^2\) according to the orientation, bounded by \(O(U^\epsilon)\). Enlarging a nonnegative sum to the full \(1\le k\le U\) therefore supplies the asserted upper bound on each physical cut.

## Averaging the actual gap factors

The following estimate holds for every fixed \(C>0\) over the native eligible labels:
\[
 \sum_{\substack{\lambda,\nu:\\s_\lambda\ne s_\nu}}
    \mathfrak S_C(|s_\lambda-s_\nu|)\ll_C N^2.
\]
To prove it, take \(P=\log(3U)\). The prime factors of any \(h\le U\) above \(P\) contribute a uniformly bounded product, since their reciprocal sum is at most \(\log U/(P\log P)\). Expand the remaining product as a sum over squarefree \(d\mid h\) with all primes at most \(P\), with coefficient \(C^{\omega(d)}/d\).

For \(q=d/3^{v_3(d)}\) and \(\ell(q)=\operatorname{ord}_q(3)\), with \(\ell(1)=1\), fix the second label and the first label's exponent of \(5\). The first exponent of \(3\) is in an available initial interval and at most one class modulo \(\ell(q)\) if \(d\mid h\). Summing these counts gives a normalized bound \(1/\ell(q)+O(1/\log U)\). The error costs at most \(O((\log\log(3U))^C/\log U)\) after summing over the small-prime divisors, by the prime reciprocal sum. The main envelope
\[
 \sum_{d\ {\rm squarefree}} \frac{C^{\omega(d)}}{d\,\ell(d/3^{v_3(d)})}
\]
converges. Indeed the factor \(3\) is harmless. If \(\ell(q)\le V\) for \(3\nmid q\), then \(q\) divides \(B_V=\prod_{j\le V}(3^j-1)\). The relevant reciprocal weight through that order is at most \(\prod_{p\mid B_V}(1+C/p)\ll_C(\log(2V))^C\). Split the prime factors at \((V+1)^2\) to see this. The smaller ones follow from the prime reciprocal sum and the larger ones have bounded reciprocal sum by \(\log B_V\ll V^2\). Dyadic order blocks yield a convergent majorant \(\sum_{j\ge0}2^{-j}(1+j)^C\). This proves the claimed gap average.

To apply it with a repeated side use \(M_s^2 M_t=M_sM_t+(M_s^2-M_s)M_t\). The first term is precisely the original ordered pair count above. For the excess use the uniform bound \(\mathfrak S_C(h)\ll_C J^C\) obtained by the same small and large prime split. The native collision lemma bounds
\[
 \sum_{s\ne t}(M_s^2-M_s)M_t\,\mathfrak S_C(|s-t|)
 \ll_C N(\log U) J^{C+2}=o(N^2).
\]
Therefore the weighted factor sum is \(O(N^2)\) with the actual collided multiplicities. Combining it with the mixed bound gives \(E_{21}\ll U N^2\log(2U)\), as claimed since \(W\asymp U\). The exact ordering and the factor three remain in the count.

## Finite deterministic controls

At \(X=107/4\), the integer cuts are \((0,26]\) and \((26,53]\). The standard-library replay compares the ordered triple enumeration to the three grouped cube terms on both cuts. It checks the two labels at shift \(28\), the exact available integer lengths, and the zero atom at closed and open endpoints. At \(n=52\) the native shifts \(2,52\) have \(r(50)=2,r(0)=1\), so the two mixed orientations, including the multiplicity of placements in the cube, contribute \(12\) and \(6\). The script also checks the two valuations of every collided label in its finite sets, the canonical boundary correction, all three Euler-factor types, and the finite joint-prime and squarefree gap expansions.

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. These are exact finite arithmetic controls. The analytic upper bound uses the corrected sieve theorem cited above.
