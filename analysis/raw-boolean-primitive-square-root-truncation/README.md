**The large inert-square parts can be removed from the raw Boolean pair average with a logarithmic saving, uniformly over the growing projection.** The surviving problem is a sum of primitive two-form correlations. I did not obtain the leading constant for that sum. There is a concrete obstacle to treating its remaining large-prime terms as negligible: even in one native unit class, integers with two large inert factors occur on the same scale as the true one-point density.

### A quantitative reduction of the raw pair excess

Use the native full retained fiber in its fixed odd-unit visible cell (each retained remainder (n-s) is (1mod4)); the analytic estimate uses the established uniform off-diagonal native average (langle S(|t-s|)anglell 1). Here the average is in its fixed visible cell \(n\equiv a\bmod M\), with its below-\(\sqrt X\) label band and \(X/(\log X)^C\le Y\le X\). Let \(K\asymp(\log X)^2\) be the number of labels, \(B\) the raw true-hit count, and \(\mu=\mathbb E_a B\asymp K/\sqrt{\log X}\). For a two-square norm \(m\), define its inert square root by
\[
d(m)=\prod_{p\equiv3(4)}p^{v_p(m)/2}.
\]
Let \(B_T\) count only the true hits with \(d(n-s)\le T\). For a fixed \(A>0\) and \(1\le T\le(\log X)^A\), the bounds are
\[
\begin{aligned}
0\le \mathbb E_a(B)_2-\mathbb E_a(B_T)_2
   &\ll \mu^2/T,\\
\mathbb E_a(B-B_T)^2
   &\ll \mu^2/T .
\end{aligned}
\]
In particular, for **any** physical projection \(\mathcal F\), including the growing polylogarithmic one,
\[
\left|
 \mathbb E_a\operatorname{Var}(B\mid\mathcal F)
 -\mathbb E_a\operatorname{Var}(B_T\mid\mathcal F)
\right|\ll \mu^2/\sqrt T .
\]
These estimates concern raw hits on the actual integers. They avoid any uniform two-point asymptotic on the refined cells.

To prove the pair bound, fix two distinct shifts \(s,t\) and write \(\Delta=t-s\). If the first norm is removed by the cutoff, there is an inert-supported \(d>T\) with \(d^2\mid n-s\). Here \((d,M)=1\), because the label has a unit remainder on the visible cell. For \(d\le X^{1/10}\), sieve in the combined progression modulo \(Md^2\). At an inert \(p>5\) outside \(Md\Delta\), true simultaneous normhood excludes exactly \(2(p-1)\) classes modulo \(p^2\), namely the disjoint valuation-one classes for the two remainders. The Selberg square of support \(X^{1/40}\) supplies the upper bound
\[
\ll \frac{Y}{Md^2\log X}\,S(d)S(|\Delta|)+O(X^{1/4}),
\qquad S(v)=\prod_{p\mid v}(1+c/p),
\]
with \(M\) fixed and an absolute choice of \(c\). The error follows from at most \(j^2\) residue classes for a squarefree sieve index \(j\) and weights bounded by \(j^2\). The prime factors of \(d\Delta\) only affect the inverse sieve product.

Now \(\sum_{d>T}S(d)/d^2\ll1/T\). For example, expanding \(S(d)\) over squarefree divisors gives \(\sum_{d\le t}S(d)\ll t\), and partial summation gives the tail. For \(d>X^{1/10}\), the plain progression bound summed through \(O(\sqrt X)\) costs \(O(Y/(MX^{1/10})+\sqrt X)\). The same argument applies to the second norm. Averaging \(S(|\Delta|)\) over the native full fiber costs a bounded factor by the shared-order divisor estimate. Thus the total removed off-diagonal mass is \(O(\mu^2/T)\). The one-shift version uses dimension \(1/2\) and gives removed diagonal mass \(O(\mu/T)\). Since \(0\le B_T\le B\), this also proves the squared-error estimate. Finally, \(I-\mathbb E[\cdot\mid\mathcal F]\) is an \(L^2\) contraction, giving the projected variance bound.

### The primitive correlation left over

Let \(u(m)\) indicate that positive odd \(m\) has only split prime factors. The exact decomposition is
\[
b(m)=\sum_{\substack{d^2\mid m\\d\ {\rm inert\text{-}supported}}}u(m/d^2),
\]
where \(b\) is the two-square indicator. On a true hit exactly one summand survives, so truncating the sum does not introduce representation weights.

For each \(d,e\le T\), the simultaneous square-divisibility constraints are consistent precisely when \(\gcd(d,e)^2\mid t-s\). When consistent, write \(n=n_*+Vk\), with \(V=M\operatorname{lcm}(d^2,e^2)\). The raw pair term is exactly a correlation of \(u\) on the two integer forms
\[
\frac{V}{d^2}k+\frac{n_*-s}{d^2},
\qquad
\frac{V}{e^2}k+\frac{n_*-t}{e^2}.
\]
Their determinant is \(-M(t-s)/\gcd(d,e)^2\). Thus the required analytic input can be stated with **polylogarithmic square parameters and progression coefficients**. The native determinants \(t-s\) still vary, and an estimate for consecutive pairs or an unweighted interval of shifts does not supply this average.

There is an exact signed decomposition at any cutoff \(z>(2X)^{1/3}\). On odd \(m\equiv1\bmod4\), after removing all inert primes below \(z\), the number \(\Omega_{3,\ge z}(m)\) of remaining inert factors, counted with multiplicity, is either zero or two. Hence
\[
u(m)=\mathbf1_{\{m\text{ has no inert prime below }z\}}
       \left(1-\frac{\Omega_{3,\ge z}(m)}2\right).
\]
Multiplying the two identities leaves a **positive joint term** \(\Omega_{3,\ge z}(m_1)\Omega_{3,\ge z}(m_2)/4\) on the simultaneously sifted pair. The inert-square truncation does not remove this term, since the large factors can be distinct.

In fact, fix \(1/3<\theta<1/2\) and take \(z=X^\theta\). In any retained native unit class, there are
\[
\gg \frac{Y}{\varphi(M)\sqrt{\log X}}
\]
literal one-point remainders that pass the cutoff and have exactly two distinct inert factors above it. To see this, take \(m=vpr\), with \(v\le X^\varepsilon\) split squarefree, and choose inert \(p\in[X^\alpha,X^\beta]\) for fixed \(\theta<\alpha<\beta<1/2\). Choose \(\varepsilon\) so that the final prime \(r\asymp X/(vp)\) is larger than \(X^\beta\). The residue required of \(r\bmod M\) is reduced and \(3\bmod4\). Prime Siegel–Walfisz gives \(\gg Y/(vp\varphi(M)\log X)\) choices. The reciprocal mass of \(v\) is \(\gg\sqrt{\log X}\), and that of the \(p\)-band is bounded below. The distinct size ranges and prime factorization make the count injective. Thus even on the literal native class, simply discarding the rough parity correction loses a main-order one-point mass. This argument does not determine the simultaneous two-remainder correction. [Walfisz, prime distribution in arithmetic progressions](https://doi.org/10.1007/BF01218882)

The primary-source comparison is consistent with that gap. Freiberg–Kurlberg–Rosenzweig distinguish the proved correct-order pair bounds from the conjectural shifted-pair leading constant, and describe an Elliott–Halberstam-type input that would give the consecutive-pair asymptotic through Iwaniec’s half-dimensional sieve. Their singular-series average is an average of the predicted constants. The input still needed here is a constant-sharp upper bound for the **actual weighted sum of the primitive two-form correlations above**, after summing over the native shift pairs and \(d,e\le T\). Taking \(T\) to be a large fixed power of \(\log X\) makes the square-part and projection errors smaller than any proposed fixed logarithmic saving. It leaves the primitive parity correlation as the leading-order issue. [Freiberg–Kurlberg–Rosenzweig, §2.1](https://people.kth.se/~kurlberg/eprints/sots.pdf)

Run `python3 verify.py` for the elementary integer identities and CRT controls (not a test of the analytic asymptotics).
