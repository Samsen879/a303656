# Private p-adic digits and uniform one-point transfer for the native Euler profile

**I found no finite zero address on the native full fiber.** A private \(p\)-adic digit argument rules out such an address for every finite omitted panel whose primes satisfy a simple nonflatness condition. The replay verifies that condition for all 4,791 relevant primes through \(100{,}000\). This does not decide whether \(H_\infty>0\) almost surely. I obtained a sufficient lower-tail criterion for that limit and, separately, a uniform one-point transfer to growing polylogarithmic physical moduli.

### Finite zero addresses and a criterion for the limit

Use the same eight-row visible cell and chart \(c=10+Lx,\ d=8+Ly\), \(L=2940465204810\). First handle the three exceptional index clocks \(q=43,59,127\), paired with visible primes \(431,827,2287\). Freeze a surviving parent modulo \(9\). At each \(q\), if the physical target is outside the chart’s constant shift residue modulo \(q\), the remainder is a unit. Otherwise match its next digit along the affine line of slope \(-A/B\) in the \(q\times q\) index grid. The two visible characters along this line are distinct, so their nonzero linear combination is nonconstant and some point passes the visible unit test. One more \(q\)-digit sets \(v_q(n-s)=2\) exactly. The resulting restrictions use only the three separate \(q^2\) index clocks and the original clock modulo \(9\).

Now process any finite set of other omitted inert primes in **increasing order**. Call \(p\) good if \(p\nmid L\) and at least one of \(3^{p-1},5^{p-1}\) differs from \(1\bmod p^2\). The earlier prime reads can be preserved with an exponent step prime to \(p\): their orders divide powers of smaller primes times their predecessors, and the already treated visible and special clocks have support in \(\{3,43,59,127\}\). Multiply the step by \(p-1\) to fix the current shift modulo \(p\). On a nonflat axis the first new \(p\)-digit then changes the next shift digit bijectively. If the remainder is divisible by \(p\), match it modulo \(p^2\), then choose the next digit to give exact valuation \(2\). Otherwise it is already a unit.

This proves that **every physical address on any such finite panel admits a positive-measure label cylinder with even valuations**. It holds for every choice of physical depths. In particular, no finite panel of these good primes gives \(H_Z=0\).

The same argument gives a precise candidate for proving positivity of \(H_\infty\). Suppose all remaining omitted primes are good. Start after the three special clocks and expose the other primes in increasing order. Given the preceding reads, let \(m_p(t)\) be the mass of shift residue \(t\bmod p\) under the label distribution reweighted by all preceding Euler factors. The private digit gives the exact update
\[
\frac{H_p}{H_{p-}}=1+\frac1p-m_p(n_p\bmod p).
\]
For matched shifts, the free digit makes the probability of even valuation \(1/(p+1)\). Unmatched shifts have valuation zero. In particular the update lies in \([1/p,1+1/p]\).

A sufficient condition for almost-sure positivity is
\[
\sum_p \frac{\log p}{p}\,
    \mathbb E\!\left[\sum_{t\bmod p}m_p(t)^2\right]<\infty.
\]
Indeed, \(-\log(1-z)\le z+O((\log p)z^2)\) for \(0\le z\le p/(p+1)\). Apply this with \(z=m_p(t)/(1+1/p)\) and average over the physical \(t\). The linear term is at most \(\log(1+1/p)\), leaving the displayed collision cost. Summability gives bounded \(\mathbb E\log^- H_Z\), hence positivity by Fatou and a lower-tail bound \(O(1/|\log u|)\) at \(u\downarrow0\). For example, posterior collision decay \(O((\log p)^{-1-\delta})\) would suffice. The previous \(L^2\) tail controls collisions **weighted by \(H_{p-}^2\)**. Removing that weight at small \(H_{p-}\) is the missing step. I have neither this posterior bound nor a proof that every remaining prime is good.

Run `python3 -I -B verify.py` for the exact native affine clock repair, nonflatness checks through 100000, and update factor controls.

### Uniform one-point transfer

For fixed \(A,C>0\), the one-point asymptotic is uniform for moduli \(4\mid m\le(\log X)^A\) whose odd prime factors are inert, in reduced classes \(1\bmod4\), and in intervals of length at least \(X/(\log X)^C\) at scale \(X\). Here is the uniformity argument.

The squared Dirichlet series of the twisted two-square indicator is \(L(z,\chi)L(z,\chi\chi_4)\) times an Euler product absolutely convergent to the right of \(1/2\). Take the Perron height \(\exp(c\sqrt{\log X})\). The Dirichlet zero-free region, with Siegel’s bound for a possible real exceptional zero, gives a common shift to \(1-c'/\sqrt{\log X}\) for these polylogarithmic conductors. For example, with modulus bound \((\log X)^A\), use Siegel exponent \(1/(4A)\). The nonprincipal twists other than \(\chi_4\) induced modulo \(m\) have no singularity at \(1\) and contribute \(O(Xe^{-c''\sqrt{\log X}})\) after the shift. Near the contour the \(L\)-functions have polylogarithmic bounds, obtained by truncation and partial summation. For the two main twists, the varying factors at odd primes are \(1-p^{-2z}\) for \(p\mid m\). They and their fixed-order derivatives are uniformly bounded near \(1\) by absolute convergence. The usual Hankel expansion thus has a uniform remainder to any fixed log order, enough to subtract the two endpoints. The leading density per physical integer in the class is
\[
\frac{\mathcal K}{\sqrt{\log X}}\,\frac{m}{\varphi(m)}
   \prod_{\substack{p\mid m\\p\equiv3(4)}}(1-p^{-2}),
\]
where \(\mathcal K\) is the Landau–Ramanujan constant. The threshold may be ineffective. [Delange, asymptotic expansion method](https://doi.org/10.4064/aa-19-2-105-146) · [Siegel, real-character bound](https://doi.org/10.4064/aa-1-1-83-86)

For a growing physical projection of modulus \(Q\), factor the forced even powers label by label. At a zero residue modulo \(p^e\), divide by \(p^{2\lceil e/2\rceil}\). The total square divisor is at most \(Q^2\) and the remaining modulus is at most the combined physical modulus. The uniform asymptotic therefore gives exactly the finite-depth Euler factors, up to relative \(O(\log\log X/\log X)\) on nonzero profiles. Forced odd valuations contribute exactly zero. Summing preserves the error bound for the **actual** conditional mean. For the chart’s full fiber, when \(Q\le(\log X)^\eta\) with fixed \(\eta<1\), the empirical exponent residues also approximate their profinite frequencies: each axis period is at most a fixed multiple of \(Q\), giving discrepancy \(O(Q/\log X)\).

Thus the polylogarithmic growing projection has a one-point transfer to raw Boolean counts. The remaining gap for a physical zero-rate theorem is the excess **true-pair** moment above that projection, together with control of the limiting profile near zero.

For the conditional lower-tail criterion, the accumulated negative log expectation is bounded by the stated posterior collision sum, and the expected positive log is bounded by the expectation of the mean-one martingale. This justifies the L¹ negative-log bound before Fatou. The finite-panel compatibility is conditional on nonflatness beyond the explicit tested primes; the uniform one-point transfer does not bound true-pair covariance.