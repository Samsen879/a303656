**The asymmetric Stepanov bound closes \(s=99\).** For every real \(X\ge2^{2^{99}}\), the proportion of actual integers in \(X<n\le2X\) without an A303656 representation is strictly below **224.202330850277 ppm**. The proof lowers the explicit subgroup-energy constant from \(9\) to \(5.1\) in the subgroup range needed by the gate, and lowers the marked log-mass coefficient from \(7\) to \(19/4\). With the original #2057 head instead of the joint 43/127 head, the same proof gives **224.202363996148 ppm** from \(2^{2^{100}}\). [#2057](https://github.com/Samsen879/a303656/pull/2057)

### Asymmetric Stepanov bound

For a multiplicative subgroup \(G\subset\mathbb F_p^\times\) of order \(10^{12}\le n\le p^{2/3}\), the bound is
\[
E^+(G)<\frac{51}{10}n^{5/2}.
\]
To obtain it, let \(r_i\) be the decreasing list of nonzero coset difference counts. For the top \(j\le\lfloor\sqrt n\rfloor\) cosets use
\[
U=n^{2/3}j^{-1/3},\qquad V=n^{1/3}j^{1/3},
\]
and take the three degree bounds and the multiplicity to be
\[
A=\lfloor U\rfloor,\quad
B=\lfloor(999/1000)V\rfloor,\quad
C_0=\lfloor(242/100)V\rfloor,\quad
D=\lfloor(141/100)U\rfloor.
\]
The key change is that \(C_0\) can exceed \(B\). In the nonvanishing proof, after extracting the lowest nonzero power of \((X-1)^n\), only \(AB\le n\) and \(A+nB<p\) are required. The exact count of the derivative conditions is at most
\[
j\bigl(DA+D(D-1)/2\bigr)<ABC_0.
\]
Here \(U\ge10^6,\ V\ge10^4\) control all floors, and \(A+nB<p\) follows from the margin in \(B\), using \(nV<p\), which follows from \(j\le(p-1)/n\) and \(n\le p^{2/3}\). The degree over multiplicity is less than \((243/100)(nj)^{2/3}\). This gives
\(\sum_{i\le j}r_i\le(243/100)n^{2/3}j^{2/3}\).

As in the \(s=100\) proof, majorize the decreasing \(r_i\) by the increments of \(\min(n,(243/100)n^{2/3}v^{2/3})\). Integrating the square of its derivative gives
\[
E^+(G)\le n^2+\tfrac43(243/100)^{3/2}n^{5/2}
<\tfrac{51}{10}n^{5/2}.
\]
[Heath-Brown–Konyagin, Lemma 5](https://doi.org/10.1093/qjmath/51.2.221)

### Asymmetric small-order split and complete tail

For marks with \(pD_p\le H\), put \(P=((51/10)H)^{4/7}\). Use the two small-order cutoffs
\[
k_3(p)\le(11/10)\sqrt P,\qquad
k_5(p)\le(10/11)\sqrt P.
\]
Their product equals \(P\), while their squared costs account for the different base‑3 and base‑5 LCM constants. The primes \(p\le P\) and the two small-order sets have total log mass at most
\[
\left[\tfrac{51}{50}+\tfrac7{20}(11/10)^2
+\tfrac12(10/11)^2\right]P < \tfrac{19}{4}H^{4/7}.
\]
Outside these sets, Fourier Cauchy and the new energy bound give \(\rho_p\le(51/10)P^{-3/4}\). If either subgroup exceeds \(p^{2/3}\), its normalized self-energy is at most \(2/p\), which also satisfies its required bound. Thus \(p\le H\rho_p\le P\), excluding any remaining prime. The replay checks that both order cutoffs exceed \(10^{12}\) at the selection threshold, and therefore also above it. Use the one-base LCM bounds in #2091.

Write \(x=2^s\), retain \(Z=x/16\) and \(W=\lfloor Z^{4/5}\rfloor\), and select the primes \(p>Z\) with
\[
pD_p\le M=(11x/190)^{7/4}.
\]
The selected log mass is at most \(11x/40\). Partial summation in \(pD_p\) with the full cofactor weight \(I(D_p)/(p-1)\) gives
\[
\sum_{\substack{p>Z\\pD_p>M}}\frac{I(D_p)}{p-1}
\le
\frac{Z}{Z-1}\frac{133}{12}M^{-3/7}
\left(\frac9{10}+\frac{16}{5\log Z}\right)
<90x^{-3/4}.
\]
The inequality uses \(\log M<(7/4)\log Z\). The finite-prefix factor \(101/100\) gives \(90.9x^{-3/4}\). The gate still adds \(5/W+5/(4Z)\) for missing valuations, including higher powers of selected primes above \(Z\). Use the whole-cofactor bound in #2057 and #2106.

### Finite-window payment

The larger prime selection raises the certificate for \(\log_2Q\) to \((104/69)(Z+W)+(55/138)x\). Its added log Euler product is at most \((22/5)(Z/(Z-1))/\log Z\). The squared split-product factor remains below \(23/20\), and the full divisor norm is below \((193/100)\log Z\). I kept \(C_{\rm sp}=123/10\), \(t=75/2^{24}\), the exact squared-period formula, and the original signed mixed estimate. Both lattice endpoints and the actual integer denominator are charged. Each row fixes its \(Q\) for all larger real \(X\). The baseline argument is #2057; the soft certificate is independently replayed in #2081.

| \(s\) | Head | Total payment, \(10^{-18}\) ticks | Strict cap, ppm |
|---:|---|---:|---:|
| 99 | Joint 43/127 | 837,571,817 | **224.202330850277** |
| 100 | Original #2057 | 536,912,073 | **224.202363996148** |

At \(s=99\), the signed mixed term accounts for **336,286,412** ticks. The complete gate leaves **38,587,524** ticks below the original target. No signed cancellation is assumed. The joint 43/127 head is #2060.

### Read-only replay

Run from the staged `A303656_P6_2026-11-30` directory.

Run `bash verify.sh` from this evidence directory. The bundled baseline gate is SHA-pinned.

This draft's analytic constants are awaiting independent audit. The verified s=108 bound in #2094 is still tighter wherever applicable; the true-window asymptotic ceiling does not change.
