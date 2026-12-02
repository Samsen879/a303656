# Every fixed physical projection misses a genuine native covariance term

**No fixed finite physical projection can make the normalized covariance residual vanish on this even–even full fiber.** There is a further contribution from every omitted inert prime, regardless of how its exponent periods overlap the visible panel. At the native address, the single read \(n\bmod23\) raises the certified covariance floor from \(0.04787791972\ldots\) to at least \(0.04796795906\ldots\). I also verified a distinct, smaller interaction between the \(43^2\) and \(947\) reads that cannot be obtained by multiplying their separate profiles.

### An obstruction after every fixed projection

Keep the physical cell and full retained label set from the previous calculation. Let \(\mathcal F\) be any refinement by a **fixed** finite modulus supported on the dyadic and inert reads. Write \(B\) for the raw number of true hits, \(\mu=\mathbb E B\), and \(P_{\mathcal F}\) for the limiting value of \(\mathbb E[(\mathbb E[B\mid\mathcal F]/\mu)^2]\).

For a fresh inert prime \(r\), every retained shift \(s=3^c+5^d\) is nonzero modulo \(r\). Both exponents are even, so the two summands are nonzero squares and cannot be negatives of each other. On **every** \(\mathcal F\)-cell \(R\), conditioning on \(n\equiv0\bmod r\) therefore multiplies the leading conditional mean by \(1+1/r\). The other branch, \(n\not\equiv0\bmod r\), has leading multiplier \(1-1/[r(r-1)]\) by subtraction. Their physical weights are \(1/r\) and \(1-1/r\).

The multiplier holds even when \(R\) prescribes nonunit remainders. For each label, factor the forced even valuations at the primes of \(R\) before applying the fixed-modulus one-point asymptotic. If a remainder is zero modulo \(p^e\), factor the smallest even power at least \(p^e\). A forced odd valuation contributes zero. The fresh \(r\)-read is still a unit read after division. Its Euler factor \(1-r^{-2}\) times the conversion from a reduced residue class to a physical class, \(r/(r-1)\), gives \(1+1/r\). This is a one-point argument on the original integer counts. [Delange, fixed-modulus asymptotic input](https://doi.org/10.4064/aa-19-2-105-146)

If \(Z_r=\mathbf1_{r\mid n}\), the two multipliers give the exact leading increment
\[
P_{\mathcal F\vee Z_r}-P_{\mathcal F}
   =\frac{P_{\mathcal F}}{r^2(r-1)}.
\]
The law of total variance then yields
\[
\liminf_{X\to\infty}
\left(\frac{\mathbb E(B)_2}{\mu^2}-P_{\mathcal F}\right)
\ \ge\ \frac{P_{\mathcal F}}{r^2(r-1)}.
\]
The diagonal contributes only \(1/\mu=o(1)\). Iterating over any fixed set of omitted primes multiplies \(P_{\mathcal F}\) by \(\prod_r(1+1/[r^2(r-1)])\). These are limits with the reads fixed first.

For the original three-square projection, \(23\) is fresh. It adds \(P_{\mathcal F}/11638=0.00009003934694\ldots\). Thus subtracting the earlier \(P_{\mathcal F}\mu^2\) leaves a strictly positive signed residual, even on the full label set.

### A genuinely coupled extra read

For the same native cell \(n_0=1339546211\), take \(q=43\) and the fresh inert \(r=947\). The two reduced orders at \(947\) are both \(473=11\cdot43\), so this read shares the \(43\)-clock with the visible \(431\)-test and the omitted \(43^2\)-read.

On the \(473^2\) index grid, keep exactly the points passing the \(431\)-unit test. Let \(C_{\ell,t}\) count retained labels with \(43^2\) digit \(\ell\) and shift residue \(t\bmod947\). Write \(K=\sum C_{\ell,t}\), \(A_\ell=\sum_t C_{\ell,t}\), and \(B_t=\sum_\ell C_{\ell,t}\). All other visible tests factor away from this grid by CRT in the indices. For an aligned \(43^2\) physical child with digit \(\ell\), the joint leading mean ratio at \(n\equiv t\bmod947\) is
\[
(1+1/r)A_\ell/K-C_{\ell,t}/K .
\]
For the unaligned children, it is \((1+1/q)(1+1/r-B_t/K)\). In particular, the joint normalized second moment minus the product of its two separate second moments is
\[
\frac{K^2\sum_{\ell,t} C_{\ell,t}^2
 -(\sum_\ell A_\ell^2)(\sum_t B_t^2)}{q^2r K^4}
 =\frac{3983946884}{1800359225818127481375}>0.
\]
Including the other two hidden prime-square factors, reading \(947\) adds \(1.25231187897\ldots\times10^{-9}\) above the old projection. This is a separate refinement calculation. Its increment is not added to the \(23\) increment here.

Run `python3 -I -B verify.py` for exact one-prime increment and finite two-clock target projection checks.

A variance route to a zero-rate bound now needs a **growing** physical projection, or another way to remove the effect of its omitted reads. One sufficient input is an upper bound for the average true pair count within \(O(\mu^2(\log X)^{-\delta})\) of the growing projection’s second moment of conditional means, together with a lower-tail bound on those means. The present fixed-read identities do not give uniformity for a growing projection or an upper bound on its remaining pair covariance. They also do not imply a positive zero fraction for the full band.

The input fixed-modulus asymptotic concerns the true two-square indicator and the actual conditional mean. The new fixed projection can be arbitrarily large but is frozen before X tends to infinity. A growing projection, or a justified infinite projection, is still needed for a decaying zero-rate argument. This gives no positive zero fraction for the unrestricted labels.