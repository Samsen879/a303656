# Fixed gap 24: direct omitted-prime correction for the growing Boolean panel

**The omitted-prime correction can be counted directly.** In either original phase, a panel survivor that fails the two-square test must have two distinct large inert primes at the same endpoint. Keeping the *other* endpoint’s exact even-valuation tests gives a uniform bound on the correction, including at \(H=CX^{2/3}\).

### Parity-aware minorant and signed correction

Use the original half-open window \(Z<m\le Z+H\), with \(m\equiv\alpha\pmod{216}\) and \(\alpha\in\{73,181\}\). These are the phases obtained from target residues \(179,71\), respectively, by subtracting \(3^c+25\) for even \(c\ge4\). Write \(b(n)\) for the two-square indicator. [Original fixed-gap window](https://github.com/Samsen879/a303656/pull/2213/files)

Let \(F_Y(n)\) indicate that every inert prime \(p\le Y\) has even valuation in \(n\). For \(n\le U<Y^3\), let \(E_Y(n)\) indicate that
\[
n=apq,\qquad Y<p<q,\qquad p,q\equiv3\pmod4,\qquad b(a)=1.
\]
For \(n\equiv1\pmod4\), **\(b(n)=F_Y(n)-E_Y(n)\)**. The number of odd inert valuations is even. A surviving endpoint that fails has at least two distinct bad primes above \(Y\). The size bound forces exactly two, each to the first power. Removing them leaves a norm. Conversely, a factorization counted by \(E_Y\) gives precisely those two obstructions.

Write \(N_Y=\sum_m F_Y(m)F_Y(m+24)\), with all sums in the original phase and window. Then the exact signed formula is
\[
 B_\alpha=N_Y-\sum_m E_Y(m)F_Y(m+24)
               -\sum_m F_Y(m)E_Y(m+24)
               +\sum_m E_Y(m)E_Y(m+24).
\]
Dropping the last, positive term gives a pointwise lower minorant. The overlap is real: at \(m=10981\equiv181\), \(Y=23\), both endpoints pass the panel and both fail globally, since \(10981=79\cdot139\) and \(11005=5\cdot31\cdot71\). The overlap term adds one back.

**Uniform bound.** Fix \(1/2<\theta\le1\), put \(\epsilon=\theta-1/2\), and take \(0\le\delta\le\epsilon/4\) and \(Y=X^{1/2-\delta}\). Uniformly for all sufficiently large \(X\), all \(X/3\le Z\le X\), all \(X^\theta\le H\le X\), and each phase,
\[
\boxed{\quad
 0\le N_Y-B_\alpha
 \ll_\theta \frac{H}{\log X}
       \left(\delta+\frac1{\log X}\right)^{3/2}.
 \quad}
\]
In particular, \(\delta=o(1)\) gives an \(o(H/\log X)\) transfer from the exact panel count. A uniform lower bound for that growing panel count remains a separate input.

**Proof.** Count one of the two negative terms. Write its failed endpoint as \(N=apq\), \(p<q\), and its other endpoint as \(N'=apq+s\), \(s=\pm24\). Here \(a\le3X^{2\delta}\). Since \(F_Y(N')=1\), its entire inert part from primes at most \(Y\) is \(d^2\). With \(D=X^{\epsilon/8}\), the cases \(d>D\) contribute at most
\[
 \sum_{D<d\le\sqrt{3X}}(H/d^2+1)
 \ll H/D+\sqrt X.
\]
For \(d\le D\), the genuine cases have \((d,6ap)=1\). The original phase of \(N\), together with \(d^2\mid apq+s\), fixes one \(q\)-class modulo \(216d^2\). Write \(q=q_0+216d^2v\). The \(v\)-interval has length \(T=H/(216apd^2)\gg X^{\epsilon/2}\), because \(ap\le\sqrt{3Xa}\le3X^{1/2+\delta}\).

Sieve \(q(v)\) for primality and \((apq(v)+s)/d^2\) for small inert divisors. At each sieve prime \(r\nmid6ad\), below \(Y\), there is one forbidden class for \(q\) and a second for the other form if \(r\equiv3\pmod4\). The two classes are distinct because \(r\nmid s\). Thus the sieve count is
\[
 \ll_\theta \frac{T\,G(a)G(d)}{(\log X)^{3/2}},
 \qquad G(u)=\prod_{\substack{r\mid u\\r\ge5}}(1-2/r)^{-1}.
\]

Here is the short-interval error check. Use Selberg weights of support \(R=X^{\epsilon/100}\), with sieve primes up to \(R^\kappa\) for a sufficiently small fixed \(\kappa>0\). If \(g(r)\) is the forbidden fraction and \(\gamma(r)=g(r)/(1-g(r))\), the optimized quadratic main term is \(T/J\), with \(J=\sum_{\ell\le R}\gamma(\ell)\) on the supported squarefree integers. Indeed, diagonalizing by \(y_\ell=\sum_{\ell\mid j}\lambda_jg(j)\) gives \(\sum_\ell y_\ell^2/\gamma(\ell)\). Taking \(y_\ell=\mu(\ell)\gamma(\ell)/J\) gives \(\lambda_1=1\) and \(|\lambda_j|\le j\). Each modulus \([j,k]\) has at most \(jk\) forbidden classes, so the summed floor error is \(O(R^6)\). To bound \(J\), normalize the full finite Euler product of \(\gamma\). The expected logarithm of a divisor under these weights is \(\sum g(r)\log r\ll\log(R^\kappa)\). At least half the product weight is therefore on divisors at most \(R\). Mertens’ theorem now gives \(J\gg_\theta(\log X)^{3/2}/(G(a)G(d))\). The \(R^6\) error is absorbed using the lower bound on \(T\). [Williams, Mertens’ theorem for arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

Finally, Chebyshev’s prime bound and partial summation give \(\sum_{Y<p\le\sqrt{3X}}1/p\ll\delta+1/\log X\). The sum \(\sum_d G(d)/d^2\) converges. The norm condition on \(a\) gives \(\sum_{a\le A}b(a)G(a)/a\ll\sqrt{\log(2A)}\): in its Euler-product upper bound, split primes contribute \(1+1/r+O(r^{-2})\) and inert primes contribute \(1+O(r^{-2})\). Substituting \(A=3X^{2\delta}\), and absorbing \(H/D+\sqrt X\), proves the claim for both negative terms.

### Portable descent identity and exact CRT replay

For the preceding descent identity, let \(k(m)\) count the odd inert primes across both endpoints. It is even. Set \(c_0=1\) and \(c_j=-\sum_{i<j}c_i\binom{2j}{2i}\). The pointwise remainder after rank \(J\) is
\[
 \sum_{j\le J}c_j\binom{k(m)}{2j}-\mathbf1_{k(m)=0}
 =
 \begin{cases}
 (-1)^J\,\#\{\pi\in S_{k(m)}:\operatorname{Des}(\pi)=\{2,4,\ldots,2J\}\},
       & k(m)>2J,\\
 0,& k(m)\le2J.
 \end{cases}
\]
For \(k>2J\), inclusion–exclusion over permitted cut sets counts permutations increasing inside each cut block. Grouping by their last cut \(2j\) gives \(c_j\binom{k}{2j}\) by the recurrence. The CRT replay below checks the exact odd powers and both half-open endpoints. It also checks new cases with a left failure, right failure, double failure, and a harmless omitted inert square.


## Exact scope

Use the literal phases 73 and 181 with every half-open window in the stated ranges. The correction upper bound uses the parity-forced two distinct large inert primes, counts both endpoints, and does not assume independence of the two endpoints. Under the specified `delta <= (theta-1/2)/4`, every integer encountered is at most 3X and below Y^3 for sufficiently large X. Sieve primes are much smaller than Y, so they do not coincide with the large prime p in the parameterization; primes sharing 6ad are paid by the fixed local factor. The CRT arithmetic controls and the overlap control check the sign, not the uniform analytic estimates by themselves.

Run `python3 -I -B verify.py`. The transfer gives a sufficient panel target when delta tends to zero. It does not provide a growing-panel lower bound, an asymptotic leading constant, or a pointwise solution to the full conjecture.
