# Exact fractional marked-prime selection with a genuine lattice budget

The exact prime-selection problem identifies what an advance beyond the \(2/3\) marked-tail exponent requires. It also gives a tighter Euler bound for asymmetric moduli. **I did not certify a lower onset than \(2^{2^{108}}\).** For \(s=107\), the exact finite gate would pass if the unselected marked sum were bounded by \(20.3\,x^{-2/3}\), where \(x=2^{107}\). The proved coefficient is \(26.3\) under the same modulus and soft-threshold budgets.

### Exact selection theorem

For each prime \(p>Z\), use its actual mixed-cofactor weight and log-modulus cost
\[
w_p=\frac{I(D_p)}{p-1},\qquad c_p=\log p,\qquad h_p=\frac{c_p}{w_p}.
\]
The factor \(I(D_p)\) retains the entire odd cofactor. Define \(A_Z(H)=\sum_{p>Z,\ h_p\le H}c_p\). With a log-modulus budget \(B\), the minimum residual over **fractional** prime selections is exactly
\[
\boxed{\displaystyle
E_Z^{\rm frac}(B)=\int_0^\infty\frac{(A_Z(H)-B)_+}{H^2}\,dH.}
\tag{1}
\]
Indeed, \(w_p=c_p\int_{h_p}^\infty H^{-2}\,dH\). Every selection leaves at least \((A_Z(H)-B)_+\) unselected log mass below \(H\). Selecting in increasing order of \(h_p\), with a fractional last prime if needed, realizes this bound at every \(H\). Rounding the last prime out preserves the modulus budget and adds at most its own weight.

In particular, every integer selection satisfies
\[
E_Z(B)\ge \frac{(A_Z(H)-B)_+}{H}.
\]
At \(H=\lambda B^{5/3}\), an exponent \(2/3+\epsilon\) therefore requires
\[
(A_Z(\lambda B^{5/3})-B)_+
=O(\lambda B^{1-\epsilon}).
\tag{2}
\]
This is a condition on the **excess log mass above the actual budget**. Ordinary prime density does not establish it.

Conversely, a uniform bound \(A_Z(H)\ll H^a\) with \(a<3/5\) is sufficient to improve the marked-tail exponent to \((1-a)/a>2/3\), by cutting at \(H\asymp B^{1/a}\) and applying (1). The current two-base estimate gives \(a=3/5\) even in this exact coordinate. For large \(p\), \(h_p\ge pD_p/2\) follows from the bound on \(I\) and \(D_p\le p\). On \(D_p\le p/1024\), apply the existing joint-order count. On the complementary branch, \(h_p\le H\) forces \(p^2<2048H\), whose entire log mass is \(O(H^{1/2})\). Thus a better exponent needs a stronger count on the joint-order branch, or a sharper excess-mass estimate of the form (2). This is a limitation of the available upper bound. It does not prove that actual primes saturate it. [Verified product-mark proof and replay](https://github.com/Samsen879/a303656/pull/2094/files)

### Asymmetric Euler and lattice costs

There is a sharper Euler allowance when \(Z\) is small relative to the available log budget. For any selected set \(P_*\subset\{p>Z\}\) with \(\sum_{p\in P_*}\log p\le B\),
\[
\sum_{p\in P_*}-\log(1-1/p)
\le
\frac{Z}{(Z-1)\log Z}\frac{51}{50}
\log\left(1+\frac{B}{(49/50)Z}\right).
\tag{3}
\]
To prove it, use the cumulative log-mass bound
\(\min(B,(51/50)y-(49/50)Z)\) for \(Z<p\le y\) and Abel summation against \(y^{-2}\). The integral is bounded by the logarithm in (3). The split product obeys the same log bound before squaring, and the full divisor norm pays the factor once. [Packed-prime Abel bound](https://github.com/Samsen879/a303656/pull/2057/files)

For example, \(Z=x/(\log x)^A\) with fixed \(A>0\) and \(B\asymp x\) makes this Euler charge \(O(\log\log x/\log x)\). The two LCM factors then use \(o(x)\) log budget. With \(W=\lfloor Z^\gamma\rfloor\), \(1/2<\gamma<1\), the valuation charges remain \(5/W+5/(4Z)\). Keeping a fixed margin below \((\log 2)x/2\) in the **total** log modulus preserves the original square-root lattice gate. This lets selection use almost the whole admissible lattice budget asymptotically. It does not by itself improve the counting exponent. Also, a stronger marked-tail power would leave the separately charged signed mixed term in place. [Physical finite-window proof](https://github.com/Samsen879/a303656/pull/2057/files)

### Exact \(s=107\) target

Keep the \(s=108\) modulus budget, Euler allowance, \(23/4\) soft certificate, and both endpoint bounds. A certified integer selection with
\[
\sum_{\text{unselected }p>Z}\frac{I(D_p)}{p-1}\le20.3\,x^{-2/3}
\]
would give a finite payment of **873,848,143 ticks**, including **30,971,482** for the signed mixed term. The resulting strict cap would be **224.202367126603 ppm**, below #2057’s original whole-window cap. I replayed this **conditional** gate exactly. The arithmetic bound on the unselected sum remains the missing input.


### Independent replay

Run `python3 -I -B verify.py` to reproduce the conditional 107 payment and a separate exact fractional selection/layer-cake control. The missing 20.3 marked-tail bound is not assumed known and the accepted earliest real onset remains 108. The exact selection theorem distinguishes an information/packing barrier from impossible actual arithmetic; it does not certify saturation.