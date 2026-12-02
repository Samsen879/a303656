# Direct soft-test moment bound: effective actual window from exponent 145

**A direct quadratic bound on the soft test lowers the sufficient onset to \(2^{2^{145}}\).** For every real \(X\ge2^{2^{145}}\), the proportion of actual integers in \(X<n\le2X\) without an A303656 representation is strictly below **224.202233306763 ppm**. This uses the verified joint 43/127 head and the coefficient‑16 tail. A separate gate using only the original #2057 head and coefficient‑24 tail gives **224.202218309970 ppm** from \(2^{2^{148}}\). Both are below #2057’s original whole-window cap. [#2057](https://github.com/Samsen879/a303656/pull/2057)

### The new soft bound

The finite transfer needs the mean of \(g_t(H)^2=(1-H/t)_+^2\). Bounding the CDF at each positive threshold and then integrating it introduces the head slope. We can bound the squared test directly.

For a nonnegative \(W\) with conditional mean \(s>0\) and conditional variance at most \(V\), put \(b=s+V/s\). For \(0<z\le b\),
\[
(1-W/z)_+^2\le (1-W/b)^2,\qquad
\mathbb E[(1-W/b)^2\mid s]\le\frac{V}{s^2+V}.
\tag{1}
\]
For \(W\le z\), the first inequality follows by comparing the two nonnegative linear factors. For \(W>z\), the left side is zero. The second inequality follows by expanding the square. The two-point law on \(0,b\) with mean \(s\) attains equality throughout, so (1) is sharp under these moment inputs.

Apply (1) inside the existing physical-seed conditioning with \(W=S_A\), \(s=S_Y\), and \(V=\alpha s^2+\beta s\). The finite projection satisfies the same conditional mean and variance bounds as in #2057. Its continuation profile obeys
\[
H\ge \frac{8\kappa_\phi}{225\,C_{\rm sp}}S_A,
\qquad \kappa_\phi\ge1.
\]
Now \(b=As+\beta\ge\beta\). Thus it is sufficient to take
\[
0<t\le\frac{8\beta}{225C_{\rm sp}}.
\]
After averaging (1) in the seed, its right side is exactly the zero-threshold continuation expression already bounded by the frozen inverse-moment envelope \(Q_0(m,a)\). The joint refund lowers that same inverse budget once. Averaging over the original physical winners therefore gives
\[
\boxed{\mathbb E\,g_t(H)^2\le B_{\rm joint}}
\]
throughout the larger threshold interval, with no \(At/3\) charge. This is a bound on the squared soft test. The pointwise CDF may still increase with the threshold. [Staged low-head proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Independent joint-head replay](https://github.com/Samsen879/a303656/pull/2060/files)

The physical inequality is the same as in #2057:
\[
\mathbf1_{\{Y=0\}}
\le g_t(H)^2+\frac{(Y-H)^2}{t^2}
-\frac{2g_t(H)(Y-H)}t .
\]
The signed term uses the original finite label profile, squared period error, and both actual lattice endpoints. Since \(0\le g_t\le1\) and \(\|g_t\|_q^2\le B_{\rm joint}\), the existing endpoint and Cauchy bounds still apply with \(A=0\) in the numerical payment. The true exception event is contained in \(\{Y=0\}\). The final gate uses the exact integer denominator for every real \(X\) above the onset. [Staged finite-window proof, §§2–6](https://github.com/Samsen879/a303656/pull/2057/files)

### Extending the packed tail to the smaller modulus

The original packed constant was certified for reference cutoff \(Z\ge3^{99}\). At \(s=145\), take \(Z=21\cdot2^{139}\), which is above \(3^{80}\). The only new small-order range is \(81\le h\le99\), since a prime \(p>Z\) cannot have \(k_3(p)\le80\). Direct integer LCM and bit-length comparisons give
\[
\log\operatorname{lcm}_{j\le h}(3^j-1)<\frac{343}{1000}h^2
\quad(81\le h\le99).
\]
For \(h\ge100\), the existing \(341/1000\) estimate is stronger. Using \(343/1000\) throughout the same packing integral gives
\[
\widetilde{\mathcal B}(Z)=
\frac{23/20+6/\log Z}{\sqrt Z}
+\frac1{Z\log Z}+\frac{5\cdot3^{40}}{4Z}.
\]
The three upward coefficient comparisons are in the replay below. The deep-prime-power, \(2,3\)-overflow, and actual finite-prefix charges are still included. The split Euler estimate already applies to all \(Z\ge40000\). [Packed mixed-tail proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Split Euler proof](https://github.com/Samsen879/a303656/pull/2057/files)

### Exact gates

Both gates use \(t=14/2^{24}\) and \(C_{\rm sp}\le23/2\). The threshold condition \((225/8)tC_{\rm sp}\le\beta\) is checked exactly. In probability units of \(10^{-18}\):

| Onset parameter | Head and tail inputs | Finite payment ceiling | Final strict cap in ppm |
|---:|---|---:|---:|
| 145 | Joint 43/127, coefficient 16 | 740,028,303 | **224.202233306763** |
| 148 | Original #2057, coefficient 24 | 391,225,895 | **224.202218309970** |

The first row leaves **136,131,038 ticks** below #2057’s original cap after the two normalization ticks. The second row avoids any dependency on later joint refunds or the coefficient‑16 argument. In each row \(Z\) is fixed, and the finite errors used in the gate decrease as \(X\) increases. These are sufficient onsets. [Pinned finite verifier](https://github.com/Samsen879/a303656/pull/2057/files)


### Reproduce

Run `python3 -I -B verify.py` for the independent standard-library replay. It reconstructs the new finite LCM gates, explicitly bounds every rounded tail coefficient, and recomputes both genuine-window payments without executing earlier verifiers. The separate coefficient-16 proof is #2066. The new method bounds the integrated squared soft test, not the pointwise positive-threshold CDF. These are sufficient onsets only; the true zero rate remains unknown.
