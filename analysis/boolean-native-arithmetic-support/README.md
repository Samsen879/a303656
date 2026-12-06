**The native signed primitive sum can be restricted to squarefree moduli with no split prime below a growing cutoff.** On the surviving genuine inert support, the actual Möbius signs also give a logarithmic gain in one frequency slice and cancel out exactly in another. The full signed remainder is still open. The full nonnegative endpoint majorant admits a separate power-saving bound.

### Arithmetic reduction on the full native boxes

Use the original cell \(N\equiv644012603\bmod W\), \(W=695533608\), shifts \(s=3^{10}+5^8,\ t=3^{12}+5^8\), and divisor boxes
\[
I=(X^{.550},X^{.551}],\qquad J=(X^{.552},X^{.553}].
\]
The physical window is \((X,X+Y]\), with \(X/(\log X)^C\le Y\le X\) for fixed \(C\). Write \(L=\log X\) and
\[
Z=\exp\!\left(\frac{L}{10000\log L}\right).
\]
Let \(F\) indicate the \(W\)-coprime, inert-squarefree integers, \(f=\chi_4F\), \(g\) be its mean on the original residue-and-size cells, and \(h=f-g\).

On either side, against any bounded opposite coefficient on \(W\)-units, deleting from **the actual \(h\)** every nonsquarefree modulus and every modulus divisible by a split prime \(p\le Z\) changes the physical-minus-CRT discrepancy by
\[
O_W(X^{.97}+Y L^{-100}).
\]
Deleting nonsquarefree moduli alone costs \(O_W(X^{.97})\). These bounds transfer to the previously retained signed primitive sum with its existing \(O_W(X^{.9995})\) approximation error, in both orientations. In particular, the shared-prime factor \(d_1\) in the reduced-denominator expansion is now identically one. The estimate controls the deletion of whole moduli from that sum.

Here is the mechanism. Every deleted modulus has \(f=0\), so its weight is exactly \(-g\). For a cellwise bounded \(\gamma\), completion for \(\gamma(n)1_{d\mid n}\) costs \(O_W(X^{.924+o(1)})\), uniformly in \(d\). A cell intersects \(d\mid n\) in one progression modulo \(\operatorname{lcm}(M,d)\). Its additive-character expansion is a normalized average, so the extra progression modulus contributes no multiplicative loss. With \(H=\lceil X^{.180}\rceil\), the two contributions have exponents
\[
.8295+.003+.010+.078=.9205,\qquad 1.104-.180=.924.
\]
These are respectively the completed nonzero modes, including the moving endpoint, and the constant term of the approximation error. Completion uses the actual multiplier \(k(t-s)\overline W\bmod u\) and the exact two endpoint floors. [Vaaler](https://doi.org/10.1090/S0273-0979-1985-15349-2), [Composite Weil bound, Pascadi Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0)

For the squarefree condition, truncate \(\sum_{r^2\mid n}\mu(r)\) at \(r\le X^{.04}\). The tail has total multiplicity \(O(U/X^{.04})\) on an outer dyadic block \((U,2U]\). One-sided completion of the unweighted opposite interval bounds each physical row by its CRT count plus \(O(X^{.373+o(1)})\). This controls the positive square tail, even against absolute opposite weights.

For the joint deletion, use the square truncation at \(r\le X^{.01}\) and the even Bonferroni polynomial of order \(k=2\lceil50\log L\rceil\) for avoiding split primes \(\le Z\). Its error is bounded by the sum of the divisibility indicators of the \((k+1)\)-prime products \(d\), all \(d\le X^{.011}\). The overlap with the square truncation is controlled using the **actual merged modulus**
\[
\sum_{r\ge1}\frac1{\operatorname{lcm}(r^2,d)}
\le \frac{\zeta(2)}{d}\prod_{p\mid d}(1+1/p).
\]
Consequently the reciprocal sum for the joint error is at most a constant times
\((3e\log L/(k+1))^{k+1}\ll L^{-190}\). The signed approximation and its error each use at most \(X^{.021}\) progression terms. This treats the intersection of the two deleted sets without giving its divisors independent weights. [Williams, Mertens in arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

There is also a stronger support statement **in one dyadic rectangle**. Each entire forbidden-support contribution \(h1_{F=0}\) has discrepancy
\[
O_{C,W}\!\left(Y\frac{(\log L)^2}{L^{3/2}}+X^{.9995}\right)
\]
against any opposite weight bounded by \(F+|g|\). Outside the clipped last bin, the same Bonferroni count on a cell gives \(|g|\ll(\log L)/\sqrt L\), using split primes that are coprime to \(M\). On a dyadic interval, the harmonic mass of a positive majorant for the screen is \(O((\log Z)^{-1/2})\). The same bound holds for \(F+|g|\), since \(\sum_{\rm cell}|g|=\sum_{\rm cell}F\). One-sided completion of the positive screen against the opposite weight thus gives the \(Y/\log Z\) bound before the extra factor \(|g|\). The clipped bin costs \(O(YL^{-6}+X^{.97})\). This controls individual forbidden-support contributions at scale \(o(Y/L)\) on one dyadic rectangle. Summing over the full power boxes can cost \(O(L^2)\), so the dyadic estimate does not establish a full-box bound at that scale.

### What the actual Möbius signs do on the primitive slice

On the genuine \(f\) term write \(u=dq,\ j=db,\ (b,q)=1\), where \(u\) is inert-squarefree. Fix \(b/q\) in the retained primitive set and put \(k=dm\) with \(m\ne0\) fixed. The \(q\)-Kloosterman factor is
\[
q^{-1}S\!\left(m(t-s)\overline W,-b;q\right).
\]
The smooth endpoint factor is \(e(m(T-t)/(Wqv))\). The phases modulo \(W\) are also independent of \(d\), because \(dm\,j_0(dq)\equiv m(a-s)\bar q\bmod W\). These statements hold at both exact endpoints and keep the sign of the determinant when the orientation is reversed.

On \(d\asymp D\ge X^\eta\), for fixed \(\eta>0\), the remaining signed coefficient, after pulling out \(f(q)\), is
\[
\sum_{\substack{d\in K\\(d,q)=1}}
 f(d)\frac{\varphi(d)}d\,c_H(dm)
\ \ll_{\eta,W}\ \frac{\log L}{|m|L^{3/2}} .
\]
Here \(c_H\) is the signed sawtooth coefficient, and \(K\) is an interval: the central and projection-grid residuals scale by \(d\), the rational-center test depends only on \(b/q\), and the original block and frequency cutoff each impose interval conditions.

For the bound, \(A(n)=f(n)\varphi(n)/n\) is bounded by one and has prime mean \(-1/2\); its \(O(1/p)\) prime-value correction preserves the fixed-progression prime mean estimate. Selberg–Delange gives \(\sum_{n\le x}A(n)\ll_W x/(\log(2x))^{3/2}\). Deleting primes dividing \(q\) convolves \(A\) with a function on powers of those inert primes, with local coefficients \((1-1/p)^j\) at \(p^j\). Its reciprocal mass is \(O(\log L)\), uniformly in native \(q\), by splitting the Euler product at \(L^2\). The part of the convolution above \(X^{\eta/2}\) has reciprocal mass \(X^{-\eta/(2\log L)}(\log L)^{O(1)}\) by Rankin at \(1-1/\log L\). Partial summation on \(K\) with the bounded-variation sawtooth profile proves the displayed coefficient bound. [Granville–Koukoulopoulos, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

There is an exact obstruction to using the same sign argument on the rest. For squarefree inert \(d\), with \(g_0=(d,k)\),
\[
f(d)c_d(k)=\mu(g_0)\varphi(g_0).
\]
In particular this product is **\(+1\) throughout \((d,k)=1\)**. The varying Kloosterman and endpoint phases remain there, but the cofactor Möbius signs have already canceled against the Ramanujan factor. The resonant bound is for the \(f\) summand of \(h=f-g\) and for the grouped coefficient before summing over \(q,b,m\). It leaves the \(g\) summand on that individual slice and the aggregate signed remainder unresolved.

### Positive majorant and replay

The **full nonnegative** Vaaler error at each endpoint is \(O_W(X^{.999+o(1)})\) for the original dyadic cutoff \(H=\lceil(UV/X)X^{.001}\rceil\). Dominate the absolute weights pointwise by constants **before** expanding the positive polynomial. Unweighted inner completion bounds its nonzero part by \(X^{.8295+.003+.001+o(1)}\), and its constant term is \(O(UV/H)\) per dyadic block. This bound uses positivity of the full polynomial, which does not extend to arbitrary selections of its dual modes. [Vaaler](https://doi.org/10.1090/S0273-0979-1985-15349-2)


`python3 -I -B support.py` reproduces the literal 23-point projection cell, both orientations, physical half-open endpoints, joint support expansion, and both Ramanujan sign cases. The analytic estimates are supplied with derivations for independent audit; these finite receipts do not prove them alone. The true aggregate signed correlation is open.
