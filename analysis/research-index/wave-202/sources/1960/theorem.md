I obtained an explicit leading upper envelope for the **true double-mark count in any compact middle log box**. The switched sieve’s local factors, after averaging the Boolean cofactors, recover exactly the native inert pair kernel. The loss in the upper coefficient comes from the length of the switched prime progression.

For example, on the balanced box with both cofactor exponents in \([1/4,1/3]\), the double-mark contribution is less than **\(0.433\) times the full projected pair benchmark** at leading order. This bounds one marked part of the signed decomposition. It neither evaluates that part asymptotically nor improves the full \(\pi/2\) upper bound.

## Upper coefficient on the middle region

Keep the selected native labels and the retained physical cell \(C^\times\), on either \(71\) or \(179\bmod216\). Write \(T=|C^\times|\), \(L=\log X\), \(z=\sqrt{X/49}\), and \(h=(t-s)/49\). Take the original height parameter \(0<\theta<3/4\), so \(|h|<z\) for large \(X\). The two marked primes are distinct, and each factorization
\[
 (n-s)/49=pu,\qquad (n-t)/49=qv,\qquad p,q>z
\]
is unique. Here \(u,v\) must be genuine Boolean norms. [Native height rectangles](https://github.com/Samsen879/a303656/pull/1819/files)

Let \(D_B\) denote the true double-mark count per native cross pair, averaged over the pair family, with
\[
 (\alpha,\beta)=\left(\frac{\log u}{L},\frac{\log v}{L}\right)
       \in B\Subset(0,1/2)^2.
\]
For any fixed closed rectangle \(B\) in this range,
\[
 \boxed{\quad
 \limsup_{X\to\infty}
 \frac{L\,D_B}{T\,\beta_\times^2 H_\times}
 \le
 2\int_B\frac{d\alpha\,d\beta}
 {(1-\alpha-\beta)^2\sqrt{\alpha\beta}} .
 \quad} \tag{1}
\]
Here \(\beta_\times\) is the true one-label mean constant and \(H_\times\) is the normalized all-inert projected mixed product on \(C^\times\). The estimate is uniform over the specified physical short windows. In the four-term Gaussian identity, \(D_B\) counts the contribution \(A_{ST}(B)/4\), since each genuine double mark has four surviving orbit pairs.

### Switched sieve and the exact local coefficient

Put \(g=(u,v)\), \(a=u/g\), \(b=v/g\). The actual gcd gate is \(g\mid h\) and \((ab,h/g)=1\). On an admissible branch,
\[
 ap-bq=h/g,\qquad p=p_0+bk,\quad q=q_0+ak.
\]
For each retained physical residue modulo \(43\), the target congruence specifies one \(k\)-class modulo \(M=1512\cdot43\). Both cofactors are units at \(M\), and the actual odd Boolean cofactors ensure that \(p,q\equiv1\bmod4\). The two target endpoints give a progression-parameter interval of length \(Yg/(49Muv)\), before flooring.

Outside \(M\), let \(\nu_\ell\) be the number of forbidden roots of the two prime forms. It is two if \(\ell\nmid ab(h/g)\), and one otherwise on a compatible branch. Set
\[
 \mathfrak S(u,v,h)=
 \prod_{\ell\nmid M}\frac{1-\nu_\ell/\ell}{(1-1/\ell)^2}.
\]
On a box with upper endpoints \(\alpha_1,\beta_1\), take Selberg support \(R=X^{(1-\alpha_1-\beta_1)/2-\eta}\). The two-root reference denominator is asymptotic to
\[
 \frac{(\log R)^2}{2}
 \left(\frac{\varphi(M)}M\right)^2
 \prod_{\ell\nmid M}\frac{(1-1/\ell)^2}{1-2/\ell}.
\]
This follows by factoring off a double zeta pole in the positive Euler product and applying the scalar Karamata theorem. Replacing a reference local weight \(w\) by \(w'\le w\) costs at most \((1+w)/(1+w')\), since the two sums have the form \(A+wB,A+w'B\) with \(B\le A\). This gives the displayed \(\mathfrak S\) uniformly in the moving shift and cofactors. The summed endpoint error is \(O(X^{\alpha_1+\beta_1}R^2(1+\log X)^5)\), hence negligible at \(T/L\). Letting \(\eta\downarrow0\) after the window limit gives the switched coefficient \(8/(1-\alpha_1-\beta_1)^2\), before the cofactor normalization. [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) · [Scalar Karamata theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/)

The local cancellation in the cofactor average is exact. At \(\ell\nmid M\), write \(i=v_\ell(u)\), \(j=v_\ell(v)\), and \(t_0=v_\ell(h)\). Compatibility requires \(\min(i,j)\le t_0\), with equality if \(i\ne j\). Under Boolean harmonic cofactor weights, the local law is \(c_\ell\ell^{-i}\), where \(c_\ell=1-\ell^{-1}\) at split primes and \(c_\ell=1-\ell^{-2}\) at inert primes, with only even \(i\) allowed at inert primes. After multiplying both weights by the gcd factor and the prime singular factor, the result is
\[
 \left(\frac{c_\ell}{1-1/\ell}\right)^2
       \ell^{-\max(i,j)}(1-\nu_\ell/\ell). \tag{2}
\]
The last two factors are exactly the physical density of the two prescribed valuations of \(m,m-h\). Summing (2) gives **one at every split prime**. At an inert prime the result is
\[
 (1-\ell^{-2})\sum_{k=0}^{v_\ell(h)}\ell^{-k}.
\]
Thus the switched local factors average to the original inert pair kernel, including the shared cofactor gcd.

### Passing from local factors to (1)

Let \(\widetilde K\) be the Landau constant for norms coprime to \(M\). In a compact log interval the Boolean harmonic measure is asymptotically \(\widetilde K\sqrt L\,d\alpha/\sqrt\alpha\), and \(\beta_\times=2(M/\varphi(M))\widetilde K\). At finitely many primes, the local valuation laws used in (2) follow by dividing out the prescribed split powers and even inert powers in this one-point asymptotic. [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

For the tail, let \(d^*\) round every inert exponent of \(d\) up to the next even exponent. The normalized harmonic cofactor measure of \(d\mid u\), also with any fixed power of \(\prod_{\ell\mid u}(1+C/\ell)\) in the weight, is \(\ll F_1(d^*)/d^*\) for a fixed Euler factor \(F_1\). Expand \(g=\sum_{d\mid u,v}\varphi(d)\) and use \(d\mid h\) on compatible branches. The resulting majorant is bounded by \(\prod_{\ell\mid h}(1+C'/\ell)\). Its terms with a prime above \(Z\) have vanishing native mean as \(Z\to\infty\), by fixing the other three exponent indices and summing the positive divisor expansion in shells of \(\operatorname{ord}_d(3^{1176})\).

For the part of that expansion supported at primes \(\le Z\), a missed compatibility gate above \(Z\) requires a prime to divide two of \(u,v,h\). The cofactor divisibility estimate bounds its cost by \(\sum_{\ell>Z}\ell^{-2}+\sum_{\ell>Z,\ell\mid h}\ell^{-1}\), with the same bounded-moment majorant. The latter sum has vanishing native mean by the one-class order bound and Cauchy–Schwarz. The singular-factor tail is bounded the same way, since a nonreference factor at \(\ell\) differs by \(O(1/\ell)\). At each fixed prime, the cofactor valuation tails are geometric. This justifies passing from fixed local calculations to the mean \(H_\times\), with the actual shared exponent phases.

The factor \(8(M/\varphi(M))^2\widetilde K^2=2\beta_\times^2\) now gives (1) by subdividing the fixed box and taking the Riemann sum. On \(B=[1/4,1/3]^2\) the integral bound is \(18(2/\sqrt3-1)^2<0.433\).

## The remaining arithmetic estimate

For every compatible cofactor pair and physical residue, let \(I_{s,t,u,v}\) be the **real interval in the switched progression parameter**, with both literal endpoints and the imposed \(k\)-class already absorbed into the parameter. The needed estimate is an averaged discrepancy for
\[
 \#\{k\in I_{s,t,u,v}:p(k),q(k)\ {\rm prime}\}
 -
 \left(\frac M{\varphi(M)}\right)^2\mathfrak S(u,v,h)
     \int_{I_{s,t,u,v}}\frac{dk}{\log p(k)\log q(k)}.
\]
An \(o(|\mathcal S||\mathcal T|T/L)\) bound on its sum over the true cofactor box, native pairs, and physical residues would give the leading coefficient
\[
 \frac14\int_B
 \frac{d\alpha\,d\beta}{(1-\alpha)(1-\beta)\sqrt{\alpha\beta}}
\]
in the normalization of (1). A one-sided discrepancy at the same scale could also give a strict comparison. The switched upper-sieve integrand exceeds this reference by the factor \(8(1-\alpha)(1-\beta)/(1-\alpha-\beta)^2\), which is greater than eight throughout the interior. A distribution theorem for one prime in progressions leaves the other prime filter in this discrepancy. I did not establish a bilinear estimate for that filter.

## Exact controls

The first check enumerates the local valuation densities behind (2), including both the split and inert cases. The second replays a genuine double mark with shared cofactor \(41\), literal endpoints, and the physical progression step. This finite native pair uses a different common \(343\)-phase from the asymptotic rectangles.

Run `python3 -I -B check.py` for exact local cancellation and numerical bound controls. Root fixtures passed. Main asymptotic coefficient and moving-label tail argument await independent audit. Builds on #1954 and #1957.
