**The double-mark term has a provably small contribution when either true cofactor is subpolynomial.** The opposite cofactor can run through its entire range up to \(\sqrt{X/49}\). The estimate counts actual Boolean hits and uses both physical endpoints. It also gives an exact gcd gate for every remaining double mark.

## Bound on the true double-mark count

Keep the selected native cross pairs \(s,t\), the retained cell \(C^\times\) on either \(71\) or \(179\bmod216\), and the original short window \(Y\ge X/(\log X)^A\). Write \(T=|C^\times|\), \(L=\log X\), and \(z=\sqrt{X/49}\). For this result take \(0<\theta<3/4\), so \(0<h=(t-s)/49<z\) for large \(X\). [Native height rectangles](https://github.com/Samsen879/a303656/pull/1819/files)

For a true double mark write
\[
 (n-s)/49=pu,\qquad (n-t)/49=qv,\qquad p,q>z,\quad p,q\equiv1\bmod4.
\]
Here \(p,q\) are primes, \(u,v<z\), and \(b_2(u)=b_2(v)=1\). Each factorization is unique and \(p\ne q\), since \(p=q\) would imply \(p\mid h\). In the four-term Gaussian formula this count is exactly \(A_{ST}/4\): each marked axis has two unit orbits after the small-direction veto.

Let \(D_{s,t}(U,V)\) count these true targets with \(u\le U,\ v\le V\). For fixed \(\epsilon>0\), uniformly over \(1\le U,V\le z\) with \(UV\le X^{1-\epsilon}\),
\[
 \boxed{\quad
 \frac1{|\mathcal S||\mathcal T|}\sum_{s,t}D_{s,t}(U,V)
 \ll_{\epsilon,\theta,A}
 \frac{T}{L^2}\sqrt{\log(2U)\log(2V)}.
 \quad} \tag{1}
\]
In particular, one may take \(V=z\) and \(U=X^\alpha\) for any fixed \(0\le\alpha\le1/4\), with a constant uniform in \(\alpha\). The normalized upper bound at scale \(T/L\) is \(O(\sqrt{\alpha+L^{-1}})\). Thus one cofactor of size \(X^{o(1)}\) costs \(o(T/L)\), averaged over the native pairs. If both cofactors are bounded by \(X^\alpha\), the corresponding bound is \(O((\alpha+L^{-1})T/L)\).

### Exact gcd gate and proof

Because the two marked primes are distinct and larger than both cofactors,
\[
 \boxed{\qquad
 g=\gcd(u,v)=\gcd(u,h)=\gcd(v,h),\qquad
 \big((u/g)(v/g),h/g\big)=1 .
 \qquad} \tag{2}
\]
Indeed, \(\gcd(pu,qv)=\gcd(u,v)\) and \(pu-qv=h\). Equivalently, writing \(u=ga,\ v=gb\), any prime dividing \(a\) and \(h/g\) would force the marked prime \(q\) to equal that prime. Its size makes this impossible. The same argument applies to \(b\). At inert primes, the minimum of the two cofactor valuations is even, so \(g,a,b\) are all true two-square integers.

For fixed compatible \(u,v\), solve
\[
 ap-bq=h/g,\qquad p=p_0+bk,\quad q=q_0+ak.
\]
On each retained \(43\)-residue, the physical progression gives one class of \(k\bmod1512\cdot43\), or no class. Indeed \(u,v\) are units at \(2,3,7,43\), since both quotients are units there. The two split-prime conditions modulo four are enforced by the actual physical residue and the odd Boolean cofactors. The target \(n=s+49up\) advances by \(49gab\) per unit of \(k\). Thus the exact endpoint interval in the progression parameter has length \(Y/(49\cdot1512\cdot43\cdot gab)\), before its floor error.

Apply the Selberg upper sieve for two prime forms to this interval. At primes outside the fixed modulus and \(ab(h/g)\), the two prohibited roots are distinct. The exceptional local factors cost at most
\[
 F(ab(h/g)),\qquad F(w)=\prod_{\ell\mid w}(1+6/\ell).
\]
For example, the ratio to the two-root reference at an exceptional prime is at most \((1-2/\ell)^{-1}\le1+6/\ell\) for \(\ell\ge3\). The reference denominator is \(\gg(\log D)^2\) at support \(D\), by Mertens and the positive Euler product truncated at a sufficiently small fixed power of \(D\). With \(D=X^{\epsilon/8}\), the true marked primes exceed the sieve support. The floor errors per cofactor pair are \(O(D^2(1+\log D)^5)\), by bounding the squarefree weight times the root count by \(6^{\omega(d)}\). Across \(UV\le X^{1-\epsilon}\) pairs their sum is \(O(X^{1-3\epsilon/4}(1+\log X)^5)=o(T/L)\). In fact it is power-saving relative to \(T/L^2\). [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

Summing the main bound with (2) gives the stronger shift-dependent estimate
\[
 D_{s,t}(U,V)\ll_\epsilon
 \frac{T}{L^2}F(h)\!
 \sum_{g\mid h}\frac1g
      \sqrt{\log(2U)\log(2V)}
 +O_\epsilon\!\left(X^{1-3\epsilon/4}(1+\log X)^5\right).
 \tag{3}
\]
Here the actual cofactor condition is used through
\[
 \sum_{a\le W}\frac{b_2(a)F(a)}a\ll\sqrt{\log(2W)}.
\]
Its Euler majorant has first-order term \(1+1/p+O(p^{-2})\) at split primes and \(1+O(p^{-2})\) at inert primes, where only even powers occur. [Mertens in fixed progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

Finally, the native mean of \(F(h)\sum_{g\mid h}g^{-1}\) is bounded. It is majorized by \(\prod_{\ell\mid h}(1+C/\ell)\) for fixed \(C\). In the positive squarefree expansion one can truncate to \(e\le L^\delta\) with a constant loss: first remove primes above a sufficiently small fixed power of \(L\) by Mertens and \(|h|\le X\), then use the mean log divisor to retain half the remaining weight. For \((e,15)=1\), fixing the other three native exponent indices leaves at most one class modulo \(\operatorname{ord}_e(3^{1176})\), plus the finite interval error \(O(L^{-1})\). The order series converges: on order shell \([B,2B)\) all possible primes divide \(\prod_{j\le2B}(3^{1176j}-1)\), of logarithmic size \(O(B^2)\). Splitting at \(B^4\) bounds the shell Euler product by a fixed power of \(\log(4B)\), summable with the \(1/B\) weight. The fixed primes \(3,5\) cost only a constant. This proves (1) using the actual shared exponent reads.

The excluded part of the four-term formula is therefore small in the stated extreme-prime range. The estimate does not cover \(uv\) near \(X/49\) with a short switched progression, or give the signed main term of the remaining double marks. It does not improve the full \(\pi/2\) comparison.

## Exact controls

The positive finite controls use literal \(3^c+5^d\) labels and actual norm hits, with both exact \(7^2\) valuations. Their common \(343\)-residue differs from the asymptotic selected residue. The final control uses the exact selected phase and exhibits a branch rejected by (2) even though its integer equation is soluble.

Run `python3 -I -B check.py`. Root finite genuine mark and exact selected-phase veto controls passed. Independent analytic review pending. Uses #1950 Gaussian orbit interpretation. Not a full signed or leading estimate.
