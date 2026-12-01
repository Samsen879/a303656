**Bombieri–Vinogradov improves the actual double-mark upper bound on a compact native cofactor box.** On \([1/5,1/4]^2\) in cofactor log coordinates, the new leading upper envelope is at most **two thirds** of the preceding two-prime Selberg envelope. It distributes one true marked prime on the switched progressions and then upper-sieves the other. It does not give a two-prime asymptotic or settle the full signed comparison.

## The improved coefficient

Keep the native cross pairs \(s,t\) and the retained physical cell \(C^\times\) on either \(71\) or \(179\bmod216\), with the original endpoints and \(Y\ge X/(\log X)^A\). Take \(0<\theta<3/4\), write \(T=|C^\times|\), \(L=\log X\), \(M=1512\cdot43\), and \(h=(t-s)/49\). A true double mark has
\[
 (n-s)/49=pu,\qquad (n-t)/49=qv,\qquad
 p,q>\sqrt{X/49},
\]
with distinct split primes and true Boolean norm cofactors. Let \(D_B\) be its count, averaged over native cross pairs, in a fixed rectangle \(B\) of log coordinates \(\alpha=\log u/L,\ \beta=\log v/L\).

For \(B\) compactly inside \(0<\alpha,\beta<1/2\) and \(\beta<(1-\alpha)/2\),
\[
 \boxed{\quad
 \limsup_{X\to\infty}\frac{L D_B}{T\beta_\times^2H_\times}
 \le \frac12\int_B
 \frac{d\alpha\,d\beta}
 {(1-\alpha)((1-\alpha)/2-\beta)\sqrt{\alpha\beta}} .
 \quad} \tag{1}
\]
Here \(\beta_\times\) is the true one-label mean constant and \(H_\times\) is the normalized limiting projected mixed product on \(C^\times\). The axes can be interchanged to obtain the other envelope. The bound counts actual double marks, so it applies to \(A_{ST}(B)/4\) in the Gaussian formula.

The ratio of the integrand in (1) to the previous two-prime Selberg integrand is
\[
 \frac{(1-x)^2}{4(1/2-x)},\qquad x=\frac{\beta}{1-\alpha}.
\]
It is less than one for \(x<\sqrt2-1\), and at most \(2/3\) on \([1/5,1/4]^2\), where \(x\le1/3\).

## What Bombieri–Vinogradov pays for

**The modulus is \(Mbd\), including shared factors of \(b,d\).** Put \(g=(u,v)\), \(a=u/g\), \(b=v/g\), and \(h'=h/g\). The actual gate is \(g\mid h\) and \((ab,h')=1\). In the switched equation \(ap-bq=h'\), the physical residue fixes \(p\) modulo \(M\), and the equation fixes it modulo \(b\). To sieve \(q\) with a squarefree divisor \(d\) coprime to \(Mah'\), use
\[
 q\equiv0\bmod d \quad\Longleftrightarrow\quad
 ap\equiv h'\bmod bd .
\]
This equivalence holds when \((b,d)>1\). The resulting prime class modulo \(Mbd\) is reduced, since \(a\) is a unit modulo \(bd\) and \((h',bd)=1\). Both physical endpoints are read in the \(p\)-variable through \(n=s+49up\).

**The averaged error is small before sieving the second prime.** First restrict \(g\le G\), with \(G\) fixed. On a subbox with upper endpoints \(\alpha_1,\beta_1\), take square-weight support
\[
 R=X^{\frac12((1-\alpha_1)/2-\beta_1-\eta)},\qquad \eta>0.
\]
All arising \(Mbd\), \(d\le R^2\), lie below the Bombieri–Vinogradov level at prime height \(P\asymp X/u\). For fixed \(s,t,u\), sum over \(v,d\) before charging the error. A modulus \(Mk\) has at most \(G\tau(k)\) routes \(k=bd,\ v=gb\), before the square-sieve weights. Those weights add at most a fixed divisor power. The usual maximal Bombieri–Vinogradov bound tolerates this weight: Cauchy–Schwarz against the trivial error \(O(P\log P/\varphi(k))\) loses only a fixed logarithmic power. It therefore pays both endpoints with arbitrary logarithmic saving. Summing over \(u\) costs at most \(O(X\log X)\) before that saving, since \(P\asymp X/u\). This is negligible on the specified physical short windows. [Bombieri, *On the large sieve*](https://doi.org/10.1112/S0025579300005313)

The restriction \(g\le G\) can be removed after the window limit. The previous two-prime Selberg upper bound on the compact box majorizes the \(g>G\) part by the positive cofactor weight \(gF(uvh)/(uv)\), where \(F(w)=\prod_{\ell\mid w}(1+C/\ell)\). For \(g>G\ge4\),
\[
 g\le4\sum_{\substack{e\mid g\\ e>\sqrt G}}\varphi(e).
\]
On the native Boolean harmonic measures, \(e\mid u,v\) costs \(O(F_1(e^*)^2/(e^*)^2)\), where \(e^*\) rounds inert exponents up to the next even exponent. Also \(e\mid h\). The resulting weighted divisor tail has vanishing native mean as \(G\to\infty\). One can see this by first cutting its primes, using the one-class order bound for \(e\mid h\) and bounded moments of the Euler majorant, then cutting the powers of the remaining finite set of primes by geometric tails. Thus no \(\tau(h)\) loss is charged to Bombieri–Vinogradov.

## The remaining sieve loss

With the first prime distributed, a prime \(\ell\nmid Mah'\) has conditional \(q\)-root density \(1/(\ell-1)\) when \(\ell\nmid b\), and \(1/\ell\) when \(\ell\mid b\). In the second case the prime class already fixes \(p\bmod\ell^{v_\ell(b)}\), and precisely one of its \(\ell\) lifts gives the extra \(q\)-divisibility. This is a dimension-one sieve with reference weight \(1/(\ell-2)\).

The exceptional local factors recover the **same** prime-pair singular series as the two-prime switch. For example, at \(\ell\mid b\), the first-prime factor \(\ell/(\ell-1)\) times the change in the second sieve factor gives
\[
 \frac{\ell}{\ell-1}\,
 \frac{1-1/\ell}{1-1/(\ell-1)}
 =\frac{\ell-1}{\ell-2}.
\]
That is exactly the one-root correction to the two-root reference. The Boolean cofactor averaging therefore retains the same \(H_\times\), with the full gcd gate and shared native periods. The reference denominator is asymptotic to \(C_1\log R\), with
\[
 C_1=\frac{\varphi(M)}M
       \prod_{\ell\nmid M}\frac{(1-\ell^{-1})^2}{1-2/\ell}.
\]
This is the simple-pole Euler product calculation for the positive Selberg denominator. [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) · [Scalar Karamata theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/)

The first prime contributes \(1/((1-\alpha)L)\). The second sieve contributes the reciprocal of \(\tfrac12((1-\alpha)/2-\beta)L\). Averaging the two Boolean harmonic cofactors contributes \(\widetilde K^2L\,d\alpha\,d\beta/\sqrt{\alpha\beta}\), where \(\beta_\times=2(M/\varphi(M))\widetilde K\). Subdivide the compact box and let \(\eta\downarrow0\) after the window limit to obtain (1). [Boolean harmonic constants via Selberg–Delange](https://arxiv.org/abs/2010.12929)

The remaining loss relative to the two-prime reference coefficient is
\[
 \frac{2(1-\beta)}{(1-\alpha)/2-\beta}>4.
\]
Bombieri–Vinogradov pays the first-prime progression errors, including the shared modulus. The missing estimate is a signed comparison for the **second prime filter after this switch**, beyond its dimension-one upper sieve. I have no such estimate, and (1) gives no full \(\pi/2\) or centered-sign improvement.

## Exact native control

This finite double mark uses literal \(3^c+5^d\) labels and two genuine norm cofactors. Its common \(343\)-phase differs from the asymptotic selected phase. The replay checks both the shared-prime lift and the new-prime read in the same switched progression.

Run `python3 -I -B check.py`. Root finite actual double mark and exact shared-modulus control passed; averaged analytic proof and leading coefficient await independent review. Depends on #1960 and #1954.
