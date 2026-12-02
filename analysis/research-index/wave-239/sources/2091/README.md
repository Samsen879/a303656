# Select expensive marked primes in the actual reference modulus

**The full finite gate now passes at \(2^{2^{117}}\).** For every real \(X\ge2^{2^{117}}\), the proportion of actual integers in \(X<n\le2X\) without an A303656 representation is strictly below **224.202311948323 ppm**. This improves the onset from \(2^{2^{123}}\) while keeping the certified \(23/4\) soft threshold. With the original #2057 head instead of the joint 43/127 head, the same proof gives **224.202356135645 ppm** from \(2^{2^{118}}\). [#2057](https://github.com/Samsen879/a303656/pull/2057)

### Put the highest-cost marks into the reference modulus

For each prime \(p>Z\), let \(D_p=\max(k_3(p),1/\rho_p)\), with \(\rho_p\) the exact collision probability of the sum of the two complete power orbits modulo \(p\). Use
\[
W=\lfloor Z^{3/4}\rfloor,\qquad
Y=512Z,\qquad T=\left\lfloor\frac{Z^{2/3}}{8192}\right\rfloor,
\]
and define the reference modulus by
\[
Q=\operatorname{lcm}(1,\dots,Z)\,
  \operatorname{lcm}(1,\dots,W)\!
  \prod_{\substack{Z<p\le Y\\D_p\le T}}p .
\]
The last product includes the primes that were most expensive in the two-base marked tail. It uses the actual joint orbit collision, including the dependence between the two power subgroups.

The \(s=123\) log-mass bound gives
\[
\sum_{\substack{Z<p\le Y\\D_p\le T}}\log p
\le\frac{64}{25}(YT)^{3/5}\le Z/2.
\]
The second inequality follows from \(YT\le Z^{5/3}/16\). Thus the selected primes fit inside the lattice-endpoint budget even though some lie above \(Z\). For the finite gate I moved the base cutoff to \(Z=7\cdot2^{s-5}\) and checked
\[
\log_2 Q<\frac{104}{69}(Z+W)+\frac{50}{69}Z.
\]
The residual separates into missing primes between \(Z\) and \(Y\), all of which have \(D_p>T\), and the far marked tail above \(Y\). [Independent \(s=123\) replay](https://github.com/Samsen879/a303656/pull/2085/files)

### Complete tail, including the new primes’ deep powers

For the near missing primes, the marked integral starts at \(T\). The established two-base bound on reciprocal prime mass, up to \(t=Z/1024\), is
\[
\frac{Z/(Z-1)}{\log Z}\,\frac{32}{5}Z^{-2/5}t^{3/5}.
\]
Integrate this against \(F(t)/t^2\), where \(F(t)\le(6/5)\log t+2/5\) includes the **entire mixed-cofactor mass**. Using \(T\ge Z^{2/3}/8704\) and \(\log T\le(2/3)\log Z\) gives a near bound of \(517Z^{-2/3}\), including the old one-base allowance above \(Z/1024\). The far marked sum is bounded by \((113/20)Y^{-4/7}\) using the verified \(s=123\) estimate at \(Y\).

Deep powers of primes at most \(Z\) still cost at most \(5/W\). A selected prime above \(Z\) is included to exponent one, so its missing higher powers must also be paid. Their total is at most
\[
\sum_{p>Z}\frac1{p(p-1)}\le\frac5{4Z}.
\]
The improved main term permits a finite-prefix factor \(101/100\). In Young’s inequality the corresponding additive cost is \(202(1/L_3+1/L_5)<562/\log X\). The smooth and rough costs together are then below \(20000(1+2\log\log X)/\log X\). The complete budget used in the replay is
\[
R_{\rm new}=
\frac{24\left[
\frac{101}{100}\left(\frac{517}{Z^{2/3}}+\frac{113}{20Y^{4/7}}\right)
+\frac5W+\frac5{4Z}\right]+3936/(25Z)}{\pi^2}
+\frac{20000(1+2\log C)+512}{C},\qquad C=\log X.
\]
The \(2,3\)-overflow, diagonal, squared period, and signed mixed costs are retained. [Packed mixed-tail input](https://github.com/Samsen879/a303656/pull/2057/files)

The added primes increase the log Euler product by at most \((Z/(Z-1))/(2\log Z)\). At \(\log Z\ge78\), the resulting **squared** split-product factor is less than \(101293/100000\). This still permits \(C_{\rm sp}\le23/2\) at both gates. The full divisor norm remains below the old \(15L/8\) budget, where \(L=\max(128,\log Z)\). Thus no larger period or signed mixed allowance is needed. [Split Euler proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Rosser–Schoenfeld, Theorem 7](https://doi.org/10.1215/ijm/1255631807)

For \(s=117\), the exact payment is **818,669,863** ticks at probability scale \(10^{-18}\), including **878,555** for the signed mixed term. With the joint head and both normalization ticks, this leaves **57,489,478** ticks below #2057’s original cap. Both physical endpoints and the actual integer denominator are in the gate. The reference modulus is fixed for each row, so the finite error bounds continue to hold for larger real \(X\). [Finite-window proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Independent joint-head replay](https://github.com/Samsen879/a303656/pull/2060/files)

The same construction gives a transferable exponent gain. Choosing \(Y\asymp Z^{56/51}\) and \(T\asymp Z^{29/51}\) balances the near and far marked terms at \(O(Z^{-32/51})\) while keeping the extra log-modulus cost \(O(Z)\). The finite gates above use the explicit integer choices, rather than this asymptotic bound.


The log-mass bound used on the near segment itself only needs the elementary packing gates, not the integrated large-cutoff theorem at Z≥3^76: even Z≥3^70 guarantees low-axis U>40000, joint H≥100 and literal one-base LCM checks from order 71. The far application at Y meets the stronger 3^76 and log≥82 conditions of #2085. The original full reciprocal divisor Euler product is <(9/5)max(128,log Z) before adding the marked prime support (Rosser–Schoenfeld), so the checked squared split-factor multiplier also safely controls the unsquared divisor product.

### Reproduce

`python3 -I -B verify.py` uses exact integer roots, rational packing comparisons, both fixed-reference finite gates and independent small prime collision histograms. The selected-prime product is a finite mathematically defined set, not numerical enumeration of enormous primes. The 117 and 118 gates are sufficient whole-window upper rates; no true zero rate is asserted.
