Two more parts of the unresolved middle region can be included without closing the tested \(s=75\) budget. Their combined periodic contribution is below **\(5.170\times10^{-19}\)**, including mixed products with the previously bounded layers. Using the earlier **unrounded** budget, the enlarged family has physical refund below **\(4.7034\times10^{-16}\)**. The required refund is greater than \(4.7039\times10^{-16}\), leaving a strict gap of **\(5\times10^{-20}\)**.

### New parts of the middle region

Keep \(Y=4Z/3\). For \(Y<p\le Z^2\) failing both previous order tests, write \(m=\min(k_3(p),k_5(p))\) and \(k=\max(k_3(p),k_5(p))\). The new bound admits either of these two classes:

- **Short orbit:** \(m\le p^{1/9}\).
- **Asymmetric Gauss bound:** \(k^2m\ge p^{19/10}\).

The classes are disjoint because the remaining primes have \(k<p^{5/6}\). The bound allows all depths at the admitted primes, every retained cofactor, and their mixed products. It uses the actual adaptive weight \(b\), which preserves orthogonality of the target layers because it is measurable modulo \(q\). After that decomposition, \(b\le1\) gives an upper bound. All collision probabilities below retain the shared literal exponents.

**Short orbit.** For a base \(a\), the log-LCM estimate with \(c_3=7/20,\ c_5=53/100\) gives
\[
\sum_{\substack{Y<p\le x\\ k_a(p)\le p^{1/9}}}\log p
 \le c_a x^{2/9},\qquad
\sum_{\substack{Y<p\le x\\ k_a(p)\le p^{1/9}}}\frac{\log p}{k_a(p)}
 \le 2c_a x^{1/9}.
\]
The second inequality follows by partial summation in the order, up to \(x^{1/9}\). For the literal collision, fixing the other three exponents gives \(\rho_X(p)\le1/k_a(p)+1/L_a\). Partial summation in \(p\), with \(\log p>50\), then gives a reciprocal mass bound \(P_S\) and an absolute-kernel mean bound \(M_S\):
\[
P_S=\frac{22/25}{50(7/9)Y^{7/9}},\qquad
M_S=\frac{44/25}{50(8/9)Y^{8/9}}
       +\left(\frac5{3C_0}+\frac1Y\right)P_S .
\]
Here \(C_0=(693147/10^6)2^{75}\). The \(P_S/Y\) term pays the primitive kernel on pairs whose difference is a nonmultiple of \(p\). [N1 log-LCM constants](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

**Asymmetric Gauss bound.** Use the Gauss estimate on the larger subgroup and Parseval on the smaller. The complete two-base sumset collision satisfies
\[
\rho(p)\le\frac1p+\frac{p}{k^2m}\le\frac1p+p^{-9/10}.
\]
The finite-prefix loss is small enough when split at \(B=2^{85}\). Below \(B\), both orders are at most \(2^{71}\), so the exact cyclic remainder and Young’s inequality bound the squared prefix error by \((325/162)2^{71}/C^2\). Above \(B\), use \(50/(9C)\), but start the complete-orbit prime tail at \(B\). The two reciprocal prime masses are bounded by \(21/100\) and \(3/5\), respectively.

In each band apply Minkowski in the direct sum of the residue probability vectors, with weight \(1/p\). Thus the finite collision contribution is at most \((\sqrt{m_i}+\sqrt{d_i})^2\), where \(m_i\) bounds the weighted complete collision and \(d_i\) bounds the weighted squared prefix error. The important cancellation is between scales: the near band has small cyclic remainder, and the far band has small complete collision. [N1 exact cyclic remainder](https://github.com/Samsen879/a303656/pull/2138) (`PREFIX_L2_REFINEMENT.md` in the attached archive)

### Combined refund and physical endpoints

Take the already admitted layers through \(Z^2\) first. Their absolute kernel product is below \(9/4\). Expanding the product for the asymmetric class costs at most \(3/2\) times its mean increment, since its reciprocal prime mass is below \(3/4\). For the short-orbit class, put the asymmetric class into the preceding product, at cost at most \(17/8\), and use \(1/(1-P_S)<101/100\) for the short-class increment. This pays all the mixed products and gives the following ceilings in raw-square units:

| Added class | Periodic contribution, including mixed products |
|---|---:|
| Asymmetric Gauss bound | \(1.79950\times10^{-19}\) |
| Short orbit | \(3.37022\times10^{-19}\) |

The far-prime increment is still below \(1.07\times10^{-20}\). Its preceding-product bound used the reciprocal mass of **all** primes between \(Y\) and \(Z^2\), so admitting the two classes does not increase it. The previous shell, retained-depth, and long-order arithmetic gives a periodic bound below \(4.69805\times10^{-16}\) before that far-prime increment.

The physical transfer still uses the same cutoff \(d\le2^{2^{64}}\), periods \(qd\) and \(q[d,e]\), and the original half-open window \(X<n\le2X\). Its linear and quadratic errors are at most \(2^{-300}\|G\|_b\) and \(2^{-300}\|G\|_b^2\). Completing the square gives the claimed physical ceiling uniformly for every real \(X\ge2^{2^{75}}\). [Shaped lattice transfer](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached archive)



The unresolved primes now satisfy \(p^{1/9}<m<p^{2/3}\), \(k<p^{5/6}\), and \(k^2m<p^{19/10}\) in \(Y<p\le Z^2\). The result gives a smaller remaining region for the projection argument. It supplies neither a sufficient lower refund nor an obstruction for that last region. No onset change is certified.

Run `python3 verify.py` for the exact arithmetic replay, beginning with the unrounded middle-sector comparison from [#2163](https://github.com/Samsen879/a303656/pull/2163). The ceiling is not a lower refund and does not establish a new onset.
