# Exact root counts and a divergent outer fixed-power tail majorant

The frozen determinant gives an **exact order-sensitive root count**, but replacing the actual Pell subgroup by the full subgroup of \(2M\)-th powers loses essential information. The enlarged test has positive prime density and a divergent reciprocal-order majorant. The difference is visible at the genuine frozen prime \(181751\): the enlarged coset has one determinant root, while the actual Pell coset has none. [Frozen H91 data and evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Exact root count and a short-order bound

Put \(\theta^2=250\), \(a=\varepsilon^{2R}\), and \(g=\varepsilon^{2M}\), with \(\varepsilon,R,M\) as frozen in #1400. For an inert prime \(p\equiv3\bmod4\), let \(G_p\) be the norm-one group of the Pell algebra modulo \(p\). It is cyclic of size \(n_p=p-(10/p)\). Write \(T_p=\operatorname{ord}(g\bmod p)\).

For \(\xi=U+Z\theta\) of norm one, \(U=(\xi+\xi^{-1})/2\). Substituting this into \(625W=U^4+88U^2+3036\) gives
\[
P(\xi^2)=16\cdot625\,\xi^4 W(Z),\qquad
P(Y)=Y^4+356Y^3+49286Y^2+356Y+1.
\]
The actual orbit is \(a\langle g\rangle\). Its squaring map has fibers of size \(d_p=\gcd(2,T_p)\). Writing \(t=T_p/d_p\), this gives the exact formula
\[
\boxed{\quad |S_p|
=d_p\deg\gcd\!\left(P(Y),\,Y^t-a^{2t}\right).\quad}
\]
The gcd is taken in a field containing the Pell coordinate, choosing either split projection when the Pell algebra splits. The binomial is separable because \(p\nmid T_p\). In particular \(|S_p|\le8\), with \(|S_p|\le4\) when \(T_p\) is odd. For fixed \(T_p\), this gives a trace-resultant filter in addition to the order filter.

There is also an unconditional bound on the part of the sum with short order. If \(T_p=m\), both coordinates of \(g^m-1\) vanish modulo \(p\), so \(p^2\) divides its nonzero integer norm. Since \(g>1\) in the real embedding and
\[
|N(g^m-1)|=g^m+g^{-m}-2<g^m,
\]
the number of such primes above \(X>1\) is at most \(m\log g/(2\log X)\). Summing with \(|S_p|\le8\) gives
\[
\sum_{\substack{p>X\\T_p\le Y}}\frac{|S_p|p}{T_p(p+1)}
\ \le\ \frac{4\lfloor Y\rfloor\log g}{\log X}.
\]
This controls a prescribed short-order portion only. The constant uses the actual frozen step.

## Why the fixed-power filter cannot close the tail

Enlarge the orbit to \(aG_p^{2M}\). This retains the frozen coset and its fixed-power restrictions, and has size \(n_p/\gcd(n_p,2M)\). The primes at which this enlarged coset meets \(W=0\) have **positive natural density among primes**, by Chebotarev.

To see nonemptiness and check good reduction, take the finite scheme of norm-one points \(r\) with \(W(Z(a r^{2M}))=0\). Over the Pell splitting field its coordinate equation is \(P(a^2r^{4M})=0\) on the multiplicative group. At \(823\), the polynomial \(P\) is separable: the substitution \(Y+Y^{-1}\) gives discriminant \(-70400\), and \(P(1)=50000,\ P(-1)=48576\) are units there. Also \(823\nmid4M\). The scheme is therefore finite étale at \(823\), and the actual witness \(r=\varepsilon^{42}\) gives a rational point there. Frobenius at \(823\) fixes a geometric point and acts nontrivially on \(i\). Those two conditions define a nonempty union of conjugacy classes in the compositum of the splitting field with \(\mathbb Q(i)\), so Chebotarev gives positive density. [Thorner and Zaman, Chebotarev statement in §1.1](https://arxiv.org/pdf/1803.02823)

On this enlarged candidate set, even charging just one root and using the largest period allowed by the fixed-power test gives a divergent sum, since each charge is at least \(p/(p+1)^2\) and the candidate primes have a divergent reciprocal sum. This does **not** establish divergence for the actual orbit. At \(181751\), the enlarged order is \(3635\), the actual order is \(727\), and the unique enlarged-coset root has quotient by \(a\) of order five after raising it to \(727\). It misses the actual subgroup.

More precisely, with \(I_p=[G_p:\langle g\rangle]\), the actual marginal series converges exactly when
\[
\sum_{\substack{p\equiv3\bmod4\\S_p\ne\varnothing}}\frac{I_p}{p}
\]
converges, up to the bounded factors \(1\le |S_p|\le8\) and \(n_p=p\pm1\). What remains is a weighted estimate for **actual coset membership**, or a different argument that accounts for overlaps among primes. The finite-panel densities alone do not supply either.

## Frozen controls

I ran this check with the pinned evaluator. It verifies the good-reduction witness at \(823\) and exhausts all norm-one determinant roots at \(181751\). Run from the [frozen verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


`verify.py` independently checks the actual coset mismatch and good reduction. The divergent majorant is not a divergence assertion for the native prime series.
