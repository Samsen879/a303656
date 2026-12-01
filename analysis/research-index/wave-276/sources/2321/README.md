The remaining low-image branch can be restricted to assigned primes with
\[
|\langle3,5\rangle\bmod p|<p/2^{17}.
\]
The complementary large-order class costs at most **72,311,185 limiting primitive ticks** in the existing ledger, leaving **53,531,111 ticks** for the small-order class. This pays every mixed cofactor and every omitted power in the class. It includes the earlier native inversion family.

There is also a **73,203,317-tick one-sided bound** for an arbitrary selection of its \(p\)-active signed terms, including the terms between distinct folded orbits. These are two estimates for the same class. The ledger uses the first only. **The \(s=67\) gate remains open.**

### A bound independent of the shared-clock index

Keep the previous assignment of an omitted prime \(p>Z=19\cdot2^{61}\) to each unpaid conductor, and write \(d=p^\nu r\). Put
\[
N_p=|\langle3,5\rangle\bmod p|
=\operatorname{lcm}(\operatorname{ord}_p3,\operatorname{ord}_p5).
\]
Call a shift \(p\)-active when \(a=3^h-1\) and \(b=5^k-1\) are both units at \(p\). For a fixed active shift, the native initial ratio \(3^c5^{-e}\bmod p\) is uniform in a group of size \(N_p\). A hit at \(p\) specifies one ratio value. Consequently, with \(T=3^ca+5^eb\), for every \(e\mid r\) and \(j\ge1\),
\[
\Pr[p\text{-active},\ p^je\mid T]
\le \min\{1/N_p,\rho(e)\}
\le \min\{1/N_p,1/\operatorname{ord}_e3\}.
\tag{1}
\]
The two bounds apply to the same event. They require no independence between the prime and cofactor coordinates. In particular the bound still holds when the private image after fixing the cofactor is much smaller than \(N_p\).

Let \(P\) contain the frozen low-prime exclusions together with \(5\) and \(17\), and define
\[
I_P(K)=\sum_{(e,P)=1}\frac1{e\max(K,\operatorname{ord}_e3)}.
\]
For \(N_p\ge p/B\), equation (1) prices the complete positive active-hit sum by
\[
U(B)=\sum_{p>Z}\frac{I_P(p/B)}{p-1}.
\tag{2}
\]
Here \(1/(p-1)=\sum_{\nu\ge1}p^{-\nu}\) pays every exponent. The actual smooth support is kept in the target sum. Extending the positive majorant gives (2).

For the ledger, apply (1) only to the **remaining low-image active shifts** with \(N_p\ge p/B\). The earlier diagonal and large-private-image payments stay in their existing compartments. This bounds a disjoint part of the positive majorant in \(A(d)\le\beta d\rho(d)\), where \(\beta=5/4-\Theta\).

### Signed control after folding

Where the verified inversion symmetry applies, fold both increment axes by summing their weights on each inversion orbit. A selection of folded cells pulls back to a selector \(0\le S_d\le1\) on the native shifts. The following bound holds for any such selector supported on \(p\)-active shifts. It also holds on conductors where no folding is available.

Let \(W\) be the exact centered phase multiplier, so \(-\Theta\le W\le\beta\), and let \(F_d(T)=c_d(T)/d\) be the normalized primitive Ramanujan kernel. Keep the full-hit term in the identity
\[
F_d(T)=
\left(\mathbf1_{p^\nu\mid T}-p^{-1}\mathbf1_{p^{\nu-1}\mid T}\right)
\sum_{e\mid r}\mu(r/e)\frac er\,\mathbf1_{e\mid T}.
\]
Its one-sided coefficient is \(\beta\). For the proper-cofactor terms in the first factor, use (1) with \(|W|\le\Theta\) and sum \(r=es\) with \(s>1\). This costs at most \(\Theta(J_2-1)U(B)\), where \(J_2\le1.011241206\) is the frozen reciprocal-square bound. The second factor’s \(p^{-1}\) subtraction costs at most \(\Theta J_2 I(1)\sum_{p>Z}1/[p(p-1)]\). Thus the restricted **signed** sum satisfies
\[
\sum_d\frac1d\mathbb E[S_dWF_d(T)]
\le
[\beta+\Theta(J_2-1)]U(B)
+\Theta J_2\frac{41}{25}\frac{1.0003}{Z\log Z}.
\tag{3}
\]
Selecting just the non-inverse distinct folded orbits is allowed in (3). The bound pays the signed corrections explicitly and uses no claim about cancellation between those orbits.

### Exact price

For \(K\ge35801\), the frozen Euler-product estimate gives
\[
I_P(K)\le C\frac{a\log K+b}{K},
\qquad
(a,b)=\left(\frac{297}{250},\frac{86}{125}\right),\quad
C=\frac{161}{400}\frac45\frac{16}{17}.
\]
The factors \(4/5\) and \(16/17\) remove the Euler factors of \(5\) and \(17\). Both primes occur in the bounding LCM throughout this range. This is an exclusion in the cofactor upper bound. It leaves the separate physical 17-tower charge in place. [Frozen cofactor proof](https://github.com/Samsen879/a303656/pull/2284)

Let \(L=\log Z\), \(c=a\log B-b\), \(g=a-c/L\), and \(\epsilon=9/100000\). The two mod-\(3\) prime estimates give \(|\vartheta(y)-y|<\epsilon y\) for \(y\ge Z\), including the contribution of \(3\). Apply partial summation to
\[
\frac{a-c/\log y}{y(y-1)}.
\]
The kernel is positive and decreasing at the stated parameters. Use \(a-c/\log y\le g+c\log(y/Z)/L^2\) in the integral and retain the lower-endpoint term. This gives
\[
U(B)\le
\frac{Z}{Z-1}\frac{CB}{Z}
\left[(1+3\epsilon)g+(1+\epsilon)\frac{c}{L^2}\right].
\tag{4}
\]
The same calculation with \(1/\log y\) in the numerator gives the prime sum used in (3). [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

At \(B=2^{17}\), equations (3)–(4) give the two charges above with the frozen tick scale. The remaining class needs a separate estimate. There is no inference here that its small joint orders have small total weight.

These are limiting primitive estimates. The finite-prefix error is still charged once under the existing whole-window comparison, with the adaptive weight, both endpoints of \(X<n\le2X\), and denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). No remote writes were made.


### Independent replay and accounting

`python3 -B verify.py` checks the exact outward-rounded charges. The Euler factor removal is applied to the totient-product bound over the enlarged LCM, not by assuming statistical independence or by removing a finite reciprocal-product proportion. The large joint-order payment applies on the **previously unpaid low-image** active shifts only. The alternative signed estimate is not an extra payment. No s=67 conclusion is inferred.
