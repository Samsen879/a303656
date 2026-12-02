# Refined two-base packing with extra reference prime powers

**The full finite gate passes at \(2^{2^{123}}\).** For every real \(X\ge2^{2^{123}}\), the actual exception proportion in \(X<n\le2X\) is strictly below **224.202367352581 ppm**. This beats #2057’s original whole-window cap by **2,085,220 ticks** at probability scale \(10^{-18}\). The proof keeps the \(23/4\) soft-threshold certificate and coefficient‑24 shifted-kernel weights. It improves two different costs: the log-mass bound for marked primes, and the deep-power tail of the reference modulus. With the original #2057 head in place of the joint head, the same proof gives **224.202222924039 ppm** from \(2^{2^{125}}\). [#2057](https://github.com/Samsen879/a303656/pull/2057)

### Sharper marked-prime packing

Keep the certified two-base collision bound from the \(s=127\) work. For a prime \(p\), write \(a=k_3(p)\), \(b=k_5(p)\), \(g=[a,b]\), and \(D_p=\max(k_3(p),1/\rho_p)\), where \(\rho_p\) is the collision probability of the sum of the two uniform power orbits. If \(Z<p\le y\), \(D_p\le t\), and \(t\le Z/1024\), then
\[
gab\le (1024/1023)yt.
\]

Two changes sharpen the log-mass bound on these marks.

1. **Use the base‑5 LCM.** For \(h\ge40000\), the cyclotomic product gives
   \[
   \log\operatorname{lcm}_{j\le h}(5^j-1)
   \le (\log5)\sum_{j\le h}\varphi(j)+5h/16
   <h^2/2 .
   \]
   Here the correction uses \(\sum_{j\ge1}1/(5^j-1)\le5/16\), and the existing totient estimate is \(\sum_{j\le h}\varphi(j)<(61/200)h^2\). Combined with the base‑3 LCM bound, the marks with \(a\le U\) or \(b\le U\) cost at most \((17/20)U^2\).
2. **Sum the sizes of the joint relations.** Set \(H=\lfloor\sqrt G\rfloor\). For primes with \(g\le G\), choose one vector from each sign pair in the box \([-H,H]^2\). For \(i,j>0\), the relation integer at \((i,-j)\) costs at most \(\max(i\log3,j\log5)\) in log size, saving at least \(\log3\min(i,j)\) from the sum bound. The exact sum \(\sum_{i,j=1}^H\min(i,j)=H(H+1)(2H+1)/6\) gives total log mass at most
   \[
   \left(\log5+\tfrac23\log3\right)\frac{(2H+1)H(H+1)}2
   <\frac{12}{5}G^{3/2}\qquad(H\ge100).
   \]

Take \(U=(7/5)(yt)^{3/10}\). For \(Z\ge3^{76}\), both cutoff ranges above apply. The two log masses together are at most \((64/25)(yt)^{3/5}\). Abel summation, also retaining the original one-base packing branch, now gives
\[
\sum_{\substack{p>Z\\ D_p\le t}}\frac1{p-1}
\le\frac{Z/(Z-1)}{\log Z}
\min\left\{\frac{7t^2}{20Z},\,\frac{32}{5}Z^{-2/5}t^{3/5}\right\},
\qquad t\le Z/1024.
\]
Integrating against \(F(t)/t^2\) keeps the full mixed-cofactor mass. Split at \(8Z^{3/7}\), integrate the first logarithmic term exactly, and use \(8^{-2/5}<7/16\) in the second integral. The rational comparison in the replay, including the \(t>Z/1024\) allowance, gives **\((113/20)Z^{-4/7}\)** for the marked sum. The original finite-prefix factor \(11/10\) makes the coefficient \(1243/200\). Both power axes and all cofactor orders are retained. [Packed mixed-tail inputs](https://github.com/Samsen879/a303656/pull/2057/files)

### Paying for the extra prime powers

Put \(W=\lfloor Z^{3/4}\rfloor\) and use the reference modulus
\[
Q=\operatorname{lcm}(1,\ldots,Z)\ \operatorname{lcm}(1,\ldots,W).
\]
The **product** pays for extra valuations and adds no new prime to the support. For \(p\le\sqrt Z\), use \(p^{v_p(Q)}>ZW/p^2\) in the deep-power bound. For \(\sqrt Z<p\le W\), the exponent is at least two. For \(W<p\le Z\), it is at least one. Using \(I(k_3(p))<1\) over all three ranges and summing the reciprocal bounds gives a total deep-power charge below \(5/W\).

The lattice bound now uses \(\log_2Q<(104/69)(Z+W)\), which is checked in the replay. The split Euler product is exactly unchanged because it depends only on the prime support. The divisor norm \(S\) is still bounded by the full Euler product over \(p\le Z\), so the squared period and signed mixed bounds keep their previous allowances. The binary and ternary overflow costs can only decrease. [Split Euler proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Rosser–Schoenfeld, Theorem 7](https://doi.org/10.1215/ijm/1255631807)

The resulting input to the physical finite gate is
\[
R_{\rm new}
=\frac{24\left(\frac{1243}{200Z^{4/7}}+\frac5W\right)+3936/(25Z)}{\pi^2}
+\frac{2300(1+2\log C)+512}{C},\qquad C=\log X.
\]
At \(s=123\), \(Z=21\cdot2^{117}\) and \(t=80/2^{24}\). The verifier charges **874,074,121** ticks, including **109,820** for the signed mixed term. The final cap adds the verified joint head and both normalization ticks. Both lattice endpoints and the true integer denominator are retained. The fixed-\(Z\) estimates apply to every larger real \(X\). [Finite-window proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Independent joint-head replay](https://github.com/Samsen879/a303656/pull/2060/files)


For the deep-power budget below sqrt(Z), bound (p^2/(p-1)) by (5p/4) and sum over integers through sqrt(Z). Between sqrt(Z) and W sum (5/(4p^3)), and after W sum the telescoping (1/(p(p-1))) bound. These estimates are below (5/W) on the stated domain. In the packed integral the first log-mass term is only present for order at least 77, so integrating its elementary antiderivative up to the split can omit the subtractive positive lower endpoint. The original strictly positive large-t payment is retained.

### Independent replay

Run `python3 -I -B verify.py`. It computes both full exact gates and reconstructs the finite LCM and rounding comparisons without running previous verifiers. The prior exact two-base collision bound is #2081. The strict cap at 123 is an earlier-onset bound and is not asserted to be tighter than available rates at larger thresholds.
