# Detect genuine native false/false mass with a signed endpoint test

A two-address signed test gives main-scale mass discarded by both true κ indicators at a reduced Selberg cutoff. Preserves physical windows and mark multiplicities. Isolates a signed endpoint remainder at the original near-square-root cutoff but does not bound it or improve the global rate there. Root exact controls replayed; proof audit queued.

I obtained a main-order lower bound on genuine false/false mass for the native Selberg square at a reduced cutoff. The bound uses the actual endpoints and is uniform over the original open cross-rectangle label pairs. At the original near-square-root cutoff, the same construction isolates **one signed endpoint sum** that would suffice for a main-order deduction. I did not bound that sum there, so the \(\pi/2\) comparison and the actual zero-rate bound are unchanged.

### A signed test supported on genuine false/false points

Keep the [original native rectangles](https://github.com/Samsen879/a303656/pull/1819), with \(s<t\), \(h=t-s\), and \(L=\log X\). Fix \(C\) in either \(71\) or \(179\bmod216\), optionally with a fixed inert-prime refinement of modulus \(M\). Use open labels in \(C\), so the fixed primes dividing \(M\) create no inert obstruction on either axis. Let \(T=|C\cap(x,x+Y]|\), where the window lies in \([X/2,X]\) and \(Y\ge X/L^A\).

For inert primes \(\ell\nmid M\), put
\[
 I_\ell(n)=\mathbf1_{\ell\mid(n-s)(n-t)},\qquad
 g_\ell=\frac{2-\mathbf1_{\ell\mid h}}{\ell},\qquad
 Z_\ell=\frac{g_\ell-I_\ell}{1-g_\ell},\qquad
 w_\ell=\frac{g_\ell}{1-g_\ell}.
\]
Extend \(Z_d,w_d\) multiplicatively to permitted squarefree \(d\), and put \(G(D)=\sum_{d\le D}w_d\). The original optimal Selberg polynomial is
\[
 \Lambda_D=\frac{1}{G(D)}\sum_{d\le D}Z_d.
\]
This follows directly from orthogonality in the CRT average, where \(\mathbb E Z_d^2=w_d\) and \(Z_d=w_d\) at the all-avoid address.

Take inert \(p<q\), with \(pq\nmid M\) and \((pq,Mh)=1\). Write \(J_{pq}=\mathbf1_{p\mid n-s,\ q\mid n-t}\). On that exact address, both actual \(\kappa\) values are zero. Use the signed test
\[
 H_{pq}=-\frac{J_{pq}}{G(D)}
 \sum_{\substack{D/(pq)<a\le D/q\\(a,pq)=1}} Z_a.
\]
Indeed, on \(J_{pq}=1\), both \(Z_p\) and \(Z_q\) equal \(-1\). Grouping terms of \(\Lambda_D\) by the part coprime to \(pq\) gives coefficient \(-1\) on this band, \(+1\) on \(D/p<a\le D\), and zero elsewhere. In particular,
\[
 \mathbb E_{\rm CRT}\Lambda_D H_{pq}
 =\mathbb E_{\rm CRT}H_{pq}^2
 =\frac{G_{pq}(D/q)-G_{pq}(D/(pq))}{pq\,G(D)^2},
 \tag{1}
\]
where \(G_{pq}\) omits \(p,q\). The two root assignments are literal, each with density \(1/p\) or \(1/q\). Equation (1) uses no independence of exponent phases.

### Physical lower bound and the exact remaining estimate

Fix exponents
\[
0<a<b<c<e,\qquad b+e<d,\qquad 2d+b<1,
\]
take \(D=\lfloor X^d\rfloor\), and sum over \(X^a<p\le X^b\), \(X^c<q\le X^e\) as above. Write
\[
 \mathsf A=\sum_{p,q}\sum_{n\in C\cap I}\Lambda_D(n)H_{pq}(n),
 \qquad
 \mathsf B=\sum_{p,q}\sum_{n\in C\cap I}H_{pq}(n)^2,
 \qquad K=\lfloor1/a\rfloor\lfloor1/c\rfloor .
\]
Then the following inequality is exact on the physical window:
\[
 \sum_{\substack{n\in C\cap I\\
             \kappa(n-s)=\kappa(n-t)=0}}\Lambda_D(n)^2
 \ \ge\ \frac{\mathsf A^2}{K\mathsf B}
 \quad(\mathsf B>0).
 \tag{2}
\]
Cauchy–Schwarz runs over the actual marked triples \((n,p,q)\). Each \(n\) occurs at most \(K\) times because each remainder is at most \(X\). This accounts for overlapping marks before any summation over labels.

For the endpoint estimate, the unmarked polynomial in \(H_{pq}\) is the difference of two Selberg polynomials of lengths \(D/q\) and \(D/(pq)\), scaled by their \(G\) values over \(G(D)\). Its divisor coefficients have modulus at most \(2\), and those of \(\Lambda_D\) have modulus at most \(1\). The latter follows by expanding \(\prod_{\ell\mid v}(1-g_\ell)^{-1}=\sum_{u\mid v} w_u\) in the formula for the coefficient at \(v\). Every resulting term on \(C\) has exact count given by two floor endpoints per CRT root, with error less than one per root. There is one specified root at each of \(p,q\), and at most \(2^{\omega(u)+\omega(v)}\) roots from the two divisors \(u,v\). Consequently, with \(\mathsf S\) denoting \(T\) times the sum of (1),
\[
 \mathsf A=\mathsf S+O(D^2X^b L^2),\qquad
 \mathsf B=\mathsf S+O(D^2X^{b-c} L^2).
 \tag{3}
\]
Here \(\sum_{m\le B}2^{\omega(m)}\ll B\log(2B)\) follows from the divisor bound. In the first estimate the length product is \(D^2/q\), and in the second it is \(D^2/q^2\). Summing the first over \(q\) costs a bounded reciprocal prime sum. **The power cost of the signed test is \(X^b\), even though the opposite prime ranges up to \(X^e\).**

For completeness, write \(A_{h,M}\) for the logarithmic coefficient of \(G\). Uniformly at all polynomial arguments used here,
\[
 G(U)=A_{h,M}(\log U+o(L)),\qquad
 G_{pq}(U)=\frac{A_{h,M}}{(1+w_p)(1+w_q)}(\log U+o(L)).
\]
For the fixed base with \(g_\ell=2/\ell\) at all available inert primes, the Dirichlet series of \(n w_n\) is \(\zeta(z)L(z,\chi_4)^{-1}\) times an Euler product absolutely convergent for \(\Re z>1/2\). Fixed-character Selberg–Delange and partial summation give \(G_0(U)=A_0\log U+O_M(1)\). The local coefficient-ratio series for changes at primes dividing \(h\), and for removal of \(p,q\), has absolute mass bounded by \(\prod_{\ell\mid hpq}(1+O(1/\ell))\). Its absolute logarithmic moment costs an additional \(O(1+\sum_{\ell\mid hpq}\log\ell/\ell)\). Splitting these sums at \(L^2\) bounds both by powers of \(\log L\), uniformly for \(|h|\le X\). Convolving the fixed-base estimate thus gives an absolute error \(O_M((\log L)^{O(1)})\), and the Euler factors give \(A_{h,M}\gg_M(\log L)^{-O(1)}\). This establishes the stated uniformity. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

The inert-prime sums and \(b+e<d\) now give
\[
 \mathsf S=(1+o(1))\frac{T A_{h,M}L}{G(D)^2}\,
                   \frac{(b-a)\log(e/c)}4.
\]
Primes dividing \(h\) remove only \(O_{a,c}(1)\) entries from the polynomial bands, uniformly per pair. Using \(A_{h,M}^{-1}=\pi\mathcal C_{h,M}/4\), in the earlier pair-kernel normalization, (2) proves
\[
 \boxed{\;
 \sum_{\kappa(n-s)=\kappa(n-t)=0}\Lambda_D(n)^2
 \ \ge\
 \left(\frac{\pi(b-a)\log(e/c)}{16d^2 K}+o(1)\right)
       \frac{T\mathcal C_{h,M}}{L}.
 \;}
\]
The sum is over the same literal \(C\cap I\). The estimate can be averaged over the native cross-rectangle pairs with their existing nonnegative weights. For example, \(d=.49\) and \((a,b,c,e)=(.005,.01,.20,.40)\) certify a deduction exceeding \(2.8\cdot10^{-6}\mathcal C_{h,M}\) in the normalized pair bound for sufficiently large \(X\). The reduced cutoff raises the starting coefficient to \(\pi/(4d)\), so this example does not improve the original \(\pi/2\).

At \(D=\lfloor\sqrt T/L^5\rfloor\), the second estimate in (3) still gives \(\mathsf B\sim\mathsf S\) for fixed \(b<c\) and \(b+e<1/2\). The first does not. An estimate
\[
 \mathsf A-\mathsf S\ \ge\ -(1-\delta)\mathsf S
\]
for any fixed \(\delta>0\), uniformly per pair or after a nonnegative native pair average with the same \(K\), would suffice for a strict original-cutoff deduction. This is a one-sided discrepancy for the **mixed polynomial on actual cross-root addresses**. The norm of the test is already controlled, so it would be unnecessary to estimate the full four-divisor square on that marked set.

### Exact replay

This standard-library script checks the two CRT bands and independently checks the physical mixed products by both direct evaluation and CRT floor differences. It uses actual labels from the two rectangles and both \(n\equiv0\bmod7\) refinements. The finite window tests the exact identities.

Run `python3 -I -B check.py` in this directory.

Executed output, with the final five columns scaled and floored as in the script:

```text
71 8192 14 108 224 1294234 1320477 3340513
179 8192 14 108 224 544742 575435 4461907
```
