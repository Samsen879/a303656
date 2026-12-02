# A global pD_p mark budget gives an effective whole-window onset of 108

**Selecting primes by \(pD_p\) lowers the sufficient onset from \(2^{2^{117}}\) to \(2^{2^{108}}\).** For every real \(X\ge2^{2^{108}}\), the actual exception proportion in \(X<n\le2X\) is strictly below **224.202202345969 ppm**. The new selection pays for both nearby and distant marks with one log-modulus budget and gives a marked-prime tail of order \(O((\log X)^{-2/3})\). With the original #2057 head instead of the joint 43/127 head, the same proof gives **224.202275386794 ppm** from \(2^{2^{109}}\). [#2057](https://github.com/Samsen879/a303656/pull/2057)

### Select by \(pD_p\) across the entire tail

Write \(x=2^s\), and set
\[
Z=x/16,\qquad W=\lfloor Z^{3/4}\rfloor,\qquad
M=(x/10)^{5/3}.
\]
As before, \(D_p=\max(k_3(p),1/\rho_p)\), where \(\rho_p\) is the exact collision probability of the sum of the two uniform power orbits modulo \(p\). Use the reference modulus
\[
Q=\operatorname{lcm}(1,\ldots,Z)\operatorname{lcm}(1,\ldots,W)
  \prod_{\substack{p>Z\\pD_p\le M}}p .
\]

The new counting step is global. For \(D_p\le p/1024\) and \(pD_p\le H\), the certified two-base collision inequality forces
\[
[k_3(p),k_5(p)]\,k_3(p)k_5(p)\le (1024/1023)H.
\]
Split at \(U=(7/5)H^{3/10}\). The small individual orders cost at most \((17/20)U^2\) by the two one-base LCM bounds. For the other primes, the joint order is at most \((1024/1023)H/U^2\). The rank-two relation bound from the \(s=123\) proof pays this whole set at once. Thus
\[
\mathcal A(H):=\sum_{\substack{p>Z,\ D_p\le p/1024\\pD_p\le H}}\log p
\le\frac{64}{25}H^{3/5}\qquad(H\ge M).
\]
Both finite gates satisfy \(1024M<Z^2\), so every selected prime is counted by \(\mathcal A(M)\). Its total log cost is at most \((64/25)M^{3/5}=32x/125\). No separate budget is needed for each prime-size interval. [Independent \(s=123\) packing replay](https://github.com/Samsen879/a303656/pull/2085/files)

### Sum the remaining marked tail in the same coordinate

Let \(\ell=\log Z\), and put \(h=pD_p\). For the remaining primes with \(D_p\le p/1024\), the whole-cofactor bound \(I(D)\le((6/5)\log D+8/5)/D\) gives
\[
\frac{I(D_p)}{p-1}
\le \frac{Z}{Z-1}\frac{\log p}{h}
\left[\frac65\left(\frac{\log h}{\ell}-1\right)+\frac8{5\ell}\right].
\]
Here \(\log D_p/\log p=\log h/\log p-1\). Partial summation over \(h>M\) with \(\mathcal A(H)\) gives an upper bound
\[
\frac{Z}{Z-1}\frac{32}{5}M^{-2/5}
\left[\frac65\left(\frac{\log M}{\ell}-1\right)
       +\frac{17}{5\ell}\right].
\]
The weight is decreasing on this range, and the lower boundary term has the sign that permits discarding it. Since \(x/10=(8/5)Z\), the bracket is at most \(4/5+23/(5\ell)\).

The remaining primes with \(D_p>p/1024\) cost at most \(1300(\ell+3)/Z\), by \(D_p\le p\) and an integral bound for \((\log p)/p^2\). For \(\ell\ge70\) this is less than \(x^{-2/3}/10\). Together the two branches give
\[
\sum_{\substack{p>Z\\pD_p>M}}\frac{I(D_p)}{p-1}
<\frac{263}{10}x^{-2/3}.
\]
Each \(I(D_p)\) retains the full mixed-cofactor mass. The finite-prefix factor \(101/100\) converts the coefficient to \(26563/1000\). Missing valuations of primes at most \(Z\) still cost \(5/W\). Missing higher powers of the selected primes above \(Z\) cost at most \(5/(4Z)\). The resulting complete input is
\[
R_{\rm new}=
\frac{24\left[\frac{26563}{1000x^{2/3}}+\frac5W+\frac5{4Z}\right]
      +3936/(25Z)}{\pi^2}
+\frac{20000(1+2\log C)+512}{C},
\qquad C=\log X.
\]
The finite exponent-box, rough-divisor, diagonal, and \(2,3\)-power overflow costs are all included. [Packed whole-cofactor bounds](https://github.com/Samsen879/a303656/pull/2057/files)

### Euler, lattice, and final gate

The selected primes increase the log Euler product by at most \((512/125)(Z/(Z-1))/\ell\). At \(\ell\ge70\), their squared split-product factor is below \(8/7\), and the full divisor norm is below \(2L\), where \(L=\max(128,\log Z)\). I charged both changes in the verifier. The new lattice upper bound is
\[
\log_2 Q<\frac{104}{69}(Z+W)+\frac{128}{345}x.
\]
Use \(C_{\rm sp}\le49/4\) and \(t=75/2^{24}\). The existing \(23/4\) soft-threshold inequality still passes. [Split Euler proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Verified \(23/4\) soft gate](https://github.com/Samsen879/a303656/pull/2077/files)

The \(s=108\) finite payment is **709,067,509** ticks at probability scale \(10^{-18}\), including **21,900,145** for the signed mixed term. After the frozen joint head and the two normalization ticks, **167,091,832 ticks** remain below #2057’s cap. Both physical endpoints and the actual integer denominator are retained. Each row uses one fixed \(Q\), and the finite error bounds apply for all larger real \(X\). [Finite-window proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Independent joint-head replay](https://github.com/Samsen879/a303656/pull/2060/files)


### Independent replay

Run `python3 -I -B verify.py` to reproduce the rational global packing constants, selected-prime eligibility, amended Euler and lattice bounds, and complete 108 and 109 numerical gates. The mark test is exact even though M need not be integral: compare (p D_p)^3 with (x/10)^5. The log-mass bound controls the entire set and still retains each marked prime's full mixed-cofactor budget. The 108 cap improves the intervening audited finite rows; the earlier #2057 ceiling 224.202168635953 ppm is tighter after its own exponent-178 onset. The overall bound is the lower envelope of certified rows that apply at the requested X. The separate asymptotic record and unresolved zero rate are unchanged.
