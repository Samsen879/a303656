**An explicit subgroup-energy bound and a tighter signed-error allowance give a sufficient onset of \(2^{2^{100}}\).** For every real \(X\ge2^{2^{100}}\), the proportion of actual integers in \(X<n\le2X\) without an A303656 representation is strictly below **224.202358531333 ppm**. With the original #2057 head in place of the joint 43/127 head, the same proof gives **224.202369163740 ppm** from \(2^{2^{101}}\).

The finite gate uses an explicit version of the classical Heath-Brown–Konyagin energy bound. It does not assign an unverified constant to Shkredov’s stronger asymptotic theorem. [#2057](https://github.com/Samsen879/a303656/pull/2057)

### Explicit subgroup-energy bound

For a multiplicative subgroup \(G\subset\mathbb F_p^\times\) of order \(n\) with \(10^6\le n\le p^{2/3}\), I obtain
\[
E^+(G)<9n^{5/2}.
\tag{1}
\]

Here are the constants in the Heath-Brown–Konyagin argument. Sort the nonzero coset difference counts \(r_i=|G\cap(G+u_i)|\) in decreasing order, using one representative \(u_i\) per multiplicative coset. For the top \(j\le\lfloor\sqrt n\rfloor\) counts, put
\[
U=n^{2/3}j^{-1/3},\quad V=n^{1/3}j^{1/3},\quad
A=\lfloor U\rfloor,\quad B=\lfloor 99V/100\rfloor,\quad
D=\lfloor59U/100\rfloor.
\]
The Stepanov polynomial \(\Psi(X)=\Phi(X,X^n,(X-1)^n)\) has \(AB^2\) free coefficients and at most \(Dj(A+D)\) linear conditions for vanishing to order \(D\) on the scaled difference sets. The conditions follow by multiplying derivative \(r\) by \([X(X-1)]^r\) and fixing the values of \(X^n,(X-1)^n\) on each set. Those sets are disjoint across the selected cosets.

The inequalities \(U\ge1000,\ V\ge100,\ UV=n,\ V^2=jU\) give
\[
Dj(A+D)<AB^2,\qquad AB\le n,\qquad A+nB<p.
\]
For the last inequality use \(j\le(p-1)/n\) and \(n\le p^{2/3}\). The polynomial is nonzero: its first nonzero coefficient in powers of \((X-1)^n\) has at most \(AB\le n\) distinct monomials of degrees below \(p\), so it cannot vanish to order \(n\) at 1. This follows from the Vandermonde matrix of the falling-factorial derivatives. The degree bound \(A+2nB\) therefore yields
\[
\sum_{i\le j}r_i\le \tfrac72 n^{2/3}j^{2/3}.
\]

The total of the \(r_i\) is \(n-1\). Their partial sums are consequently bounded by \(F(j)=\min(n,\tfrac72 n^{2/3}j^{2/3})\) for every \(j\), since \(F\) has already reached \(n\) by \(j=\lfloor\sqrt n\rfloor\). Convex majorization by the increments of \(F\), followed by Cauchy on each unit interval, gives
\[
\sum_i r_i^2\le\int_0^\infty F'(v)^2\,dv
=\tfrac43(7/2)^{3/2}n^{3/2}.
\]
Now \(E^+(G)=n^2+n\sum_i r_i^2\), proving (1). [Heath-Brown–Konyagin, Lemma 5 and its proof](https://doi.org/10.1093/qjmath/51.2.221)

### Effective marked tail and reference modulus

For \(pD_p\le H\), put \(P=(9H)^{4/7}\). The primes \(p\le P\) cost at most \((51/50)P\) in log mass. Those with either \(k_3(p)\le\sqrt P\) or \(k_5(p)\le\sqrt P\) cost at most \((17/20)P\) by the verified one-base LCM bounds. In the remaining range, both normalized self-energies are at most \(9P^{-3/4}\) by (1). If a subgroup exceeds \(p^{2/3}\), its normalized energy is at most \(2/p\) by the Gauss-sum bound, which is stronger here. Fourier Cauchy gives \(\rho_p\le9P^{-3/4}\), so \(p\le H\rho_p\le P\). Thus, when \(\sqrt P\ge10^6\),
\[
\sum_{p>5,\ pD_p\le H}\log p < 7H^{4/7}.
\]
The one-base LCM estimates follow the finite proof archived in #2091.

For the finite gate write \(x=2^s\), \(Z=x/16\), \(W=\lfloor Z^{4/5}\rfloor\), and \(M=(x/28)^{7/4}\). Use the two LCM factors through \(Z,W\) and include all primes \(p>Z\) with \(pD_p\le M\). The extra log-modulus cost is at most \(x/4\). Partial summation in \(h=pD_p\), using the **entire** cofactor weight \(I(D_p)/(p-1)\), bounds the unselected marked sum by
\[
\frac{Z}{Z-1}\frac{49}{3}M^{-3/7}
\left(\frac9{10}+\frac{16}{5\log Z}\right)
<191x^{-3/4}\qquad(\log Z\ge64).
\]
The \(9/10\) uses \(\log M<(7/4)\log Z\). After the finite-prefix factor \(101/100\), the gate uses \(192.91x^{-3/4}+5/W+5/(4Z)\) inside the coefficient‑24 tail. The last two terms retain the deep powers, including those of selected primes above \(Z\). The whole-cofactor bound is invoked before summing over marked primes; compare #2057 and #2094.

### The signed mixed term now matters

The selected primes increase the log Euler product by at most \(4(Z/(Z-1))/\log Z\). The squared split-product factor is below \(23/20\), so \(C_{\rm sp}\le123/10\) is valid. For the **full divisor norm**, use
\[
S<\frac{1921}{1000}\log Z,\qquad
\Phi\le S\left(\frac{25}{3C}+\frac{1475}{216C^2}\right),\quad C=\log X.
\]
The first bound uses the actual \(\log Z\) in the full Euler product. The floor of 128 in the split estimate is unnecessary here. The second is the original exact period estimate before rounding it to \(9S/C\).

At \(s=100\) this charges **238,480,660** ticks for the signed term. The coarser \(S=2L,\ \Phi=9S/C\) would charge **350,402,319** and fail the gate. The improvement comes from a smaller certified bound on the norm in the same signed estimate. No sign cancellation is assumed. This uses the same physical finite-window proof as #2057, §§3–6.

Both rows use \(t=75/2^{24}\), the verified \(23/4\) soft certificate, and the lattice bound \(\log_2 Q<(104/69)(Z+W)+(25/69)x\). The literal endpoints and true integer denominator remain in the gate.

| \(s\) | Head | Total finite payment, \(10^{-18}\) ticks | Strict cap, ppm |
|---:|---|---:|---:|
| 100 | Joint 43/127 | 865,252,873 | **224.202358531333** |
| 101 | Original #2057 | 542,079,665 | **224.202369163740** |

The two rows leave **10,906,468** and **274,061** ticks, respectively, below #2057’s original whole-window cap. The soft certificate is the one checked in #2081 and used in #2094; the joint 43/127 head is from #2060.

### Read-only replay

Run from the staged `A303656_P6_2026-11-30` directory.

Run `bash verify.sh` from this evidence directory. The bundled baseline gate is pinned by SHA-256. This replay verifies the arithmetic gate; the analytic estimates are proved above.

The earlier onset supplies a weaker finite ceiling than #2094 at its later onset \(X\ge 2^{2^{108}}\); use the tighter ceiling whenever both apply. The asymptotic bound is unchanged.
