# Certify H91 factor-six spacing with a reusable signed-cell generator

**The generator certifies the next full band \(4n<\ell\le5n\).** Combined with the previous bands, equal squarefree kernels require \(\ell>5n\). On the frozen orbit this gives
\[
\boxed{t'>6t+5E/S.}
\]
The same generator also replayed the bands \(2n<\ell\le3n\) and \(3n<\ell\le4n\), with the band endpoints as its only changed inputs.

### How the generator covers a band

Write \(q=\gamma^2\), \(\sigma=550^2\), \(u=q^{-n}\), and \(h=q^{-\ell}\). In the original determinant, equal kernels make \(G\) integral. The established expansion is
\[
G/\sigma=h^{-2}f(u)+h^{-1}g(u)+\mathcal E,\qquad
|\mathcal E|<6\cdot10^{12}u^2,\qquad g(u)=-356u(1-f(u)).
\]
Here \(f=1-d^{-2}\), with
\[
d(u)=\frac{Q(u)+\sqrt{Q(u)^2+17600u^2}}2,\qquad Q(u)=1+178u+u^2.
\]
The degree-11 and degree-6 truncations of \(f\) and \(g\) give combined normalized error \(<6\cdot10^{36}q^{-2n}\) for \(\ell\le5n\). This follows from the same \(|f|<4,\ |g|<2\) disk bounds at radius \(10^{-3}\), since the first omitted exponents after division are \(12n-2\ell\) and \(7n-\ell\). [Original determinant, #1895](https://github.com/Samsen879/a303656/pull/1895)

The generator takes a list of integer coefficients and affine exponent lines. It splits \(\rho=\ell/n\) at **zeros and equal absolute values** of those lines. For each open cell and each exact cut, it subtracts the Pell traces of the nonnegative powers. It then aggregates equal residual exponents, including at the cut itself. A positive power contributes its conjugate with the opposite sign, a negative power retains its sign, and a zero power leaves no residual.

It then checks two cases for every cell:

- **Least exponent at least \(K\).** Bound the whole residual below one in magnitude. Separately, normalize by the least power of \(q^{-1}\) and certify that the leading coefficient dominates the remaining terms and the Taylor tail. Endpoint values of each affine exponent difference and its integer divisibility give a uniform lower bound on that difference.
- **Least exponent \(k<K\).** Solve the exact equation \(An+B\ell=k\) within the cell. After substitution, each remaining exponent is constant or affine in \(n\). Enclose the signed constant sum using rational bounds on \(q\), and bound the other terms over the feasible integer \(n\)-interval. The entire interval must lie strictly between two consecutive integers. This step handles residuals far from zero.

For \(4<\rho\le5\), the generated cuts are
\[
17/4,\quad13/3,\quad9/2,\quad14/3,\quad19/4,\quad5.
\]
The twelve cells passed with \(n\ge16\) and \(K=2\). The four feasible exponent-one slices landed in intervals with lower integer endpoints
\[
-29348372192,\quad -41,\quad -1,\quad 29348372191.
\]
All 120 pairs in the new band with \(n<16\) passed a direct nonsquare test on the original product \(625^2W_nW_{n+\ell}\).

**Condition for further finite bands.** For a specified upper slope \(R\), choose the truncation degrees so the omitted exponents after scaling are at least \(2n\). A sufficient condition for the generator to close the band is that every cell has a surviving leading exponent of rate strictly below \(2\), with strict normalized dominance over the terms whose exponent gap can stay bounded near a cell boundary. The remaining finite list of unbounded small-exponent slices must have noninteger constant sums. Then rational refinement of \(q\) and increasing \(N\) eventually certify those slices, and the finitely many smaller \(n\) can be checked directly.

This also identifies a precise barrier: a constant sum on an unbounded slice can be **exactly an integer**, a condition decidable by reducing its Laurent polynomial modulo \(q^2-2X_2q+1\). In that case the interval about the constant cannot close. The certificate must subtract that integer and establish the sign of a later term. The factor-six result does not assume this barrier is absent in later bands.


### Replay

Run `python3 -I -B replay.py protected.py`. The protected fixture is pinned in #1885. Automatic rational-slope cuts, Pell trace aggregation, and exact integer-gap tests reproduce the old bands and cover 4n<ell<=5n. Candidate spacing n'>6n for repeats; root exact replay includes 120 small pairs, four frozen controls and protected 9/47/e73. Finite bands only; independent analytical audit pending.
