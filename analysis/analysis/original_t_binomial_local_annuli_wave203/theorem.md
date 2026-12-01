**The negative phases at \(29\) and \(37\) both lift to actual local ordinates at every depth.** The new obstruction is at \(11\): in the degree-seven chart an ordinate exists over \(\mathbb Q_{11}[X]/(X^7-k)\) **exactly when \(v_{11}(k)>0\)**. Combined with the earlier full Kummer words, a degree-seven candidate for the rank-one generator test must have \(11\) in its reduced numerator and \(29\cdot37\) in its denominator. This excludes every pure reciprocal \(\pm1/(29^a37^b)\) in that chart. **The original \(T\) remains UNKNOWN.**

### Simultaneous denominator conditions

Put \(H(X)=(t-X)G(X)J(X-t)\) and \(K_0^2=\operatorname{lc}(J)\). If \(v_p(k)<0\), every root \(\alpha\) of \(X^n-k\), \(n=5,7\), has negative valuation. For \(p\nmid 2K_0\) the leading term gives
\[
H(\alpha)=-K_0^2\alpha^{34}(1+\varepsilon),\qquad v_p(\varepsilon)>0.
\]
Thus at \(29,37\) there is a square root in every local factor, even when a factor is ramified. At an inert odd prime with \(p\nmid K_0\), the norm of \(H\) has nonsquare unit part, so the negative phase is impossible. The verified factorization
\[
K_0=4\cdot673\cdot863\cdot694635737\cdot45456921049
\]
leaves **\(863\) as the only possible odd denominator prime congruent to \(3\bmod4\)**. [Hensel lifting and local fields](https://math.mit.edu/classes/18.785/2025/lectures.html)

At \(11\), a unit \(k\) has a unique seventh root \(r\) in the residue field. The two cubic factors of \(\Phi_7(X/r)\) pass their ordinate tests simultaneously only at \(r=2\). The linear factor then gives \(H(2)\equiv6\bmod11\), a nonsquare. Positive valuation gives \(H(\alpha)\equiv H(0)\equiv1\bmod11\), and negative valuation is excluded by the leading term. The control \(k=11/(29\cdot37)\) therefore has actual local ordinates at all three primes, but its exact rational norm is nonsquare. For comparison, the degree-five chart \(X^5=5\) has a nonzero square ordinate in the irreducible local algebra at \(11\), so the degree-seven numerator obstruction does not transfer to degree five.

### Exact norm parity at \(2\) and \(863\)

For \(n=5,7\), let \(N_n(k)=N(H(X))\) in the binomial algebra and set \(Z_n(s)=s^{34}N_n(1/s)\). Its constant coefficient is \(-K_0^{2n}\), and its linear coefficient \(a_1\) is a unit at both primes. Write \(1/k=p^d u\), \(d>0\), with \(u\) a unit.

| Prime | Below the tie | Above the tie |
|---|---|---|
| \(2\), tie \(d=4n\) | \(d\) must be even. At \(d=2\), require \(u\equiv7\) for \(n=5\) or \(3\) for \(n=7\). At \(d=4n-2\), require \(u\equiv3\). At other even depths require \(u\equiv7\). All residues are mod \(8\). | Only \(d=4n+1\) survives, with \(u\equiv3,7\bmod8\). |
| \(863\), tie \(d=2n\) | \(d\) must be even and \(u\) must be a nonsquare unit modulo \(863\). | Every depth fails. |

At a tie \(d=h\), \(p^{-h}Z_n(p^h u)\) has a unique simple unit root \(\eta\). Its quotient by \(u-\eta\) is \(a_1\) modulo \(8\) at \(2\) and modulo \(863\) at \(863\). Thus away from the root the exact square test is even \(v_p(u-\eta)\), together with the square-unit test on its normalized unit times \(a_1\). The initial roots are \(7\bmod8\) at \(2\), and \(473,537\bmod863\) for degrees five and seven, respectively. These annulus conditions decide the **norm** locally. The full ordinate test can still be stronger.

### Compact inline replay

This uses the two previously handed-off Python files, `rank7_theta_good_reduction.py` and its import `rank7_theta_trace_corestriction.py`. The determinant interpolates \(\operatorname{Res}(X^n-k,J(X-t))\), which has degree six in \(k\) by taking the product over the six roots of \(J(X-t)\).

Run `python3 -B binomial_local.py`. Root exact controls pass. Independent proof review pending. Local norms are necessary, not sufficient for actual rational ordinates. Builds on #1949 and #1944.
