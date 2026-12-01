# Construct exact false/false high-band cancellation at literal endpoints

A deliberately matched high-conductor test on actual odd inert valuations creates two opposite main-scale physical correlations (both zero over full CRT). Rules out uniform absolute estimates on separated components, not a natural-sign or global improvement. Root exact fixtures passed, independent analytic proof queued.

I found a **main-order high-band interaction on the actual false/false support**. On either native \(71/179\bmod216\) window, a logarithmically wide band of the original Selberg polynomial has a positive physical correlation of order \(\mathcal C_\kappa(h)/\log X\) with an explicitly constructed higher-conductor test. The rest of the original polynomial has the opposite correlation to leading order. Both correlations are exactly zero over a complete period.

This identifies a cancellation that an absolute estimate for the separate bands would lose. The higher frequencies are constructed deliberately, so the result is an obstruction to a uniform endpoint argument. It does not prove that the natural high-band remainder has this sign or give a new subtraction.

### High-band interaction on genuine false/false points

Use the [original native labels](https://github.com/Samsen879/a303656/pull/1819), a distinct pair \(s,t\), and the original hard window. Write \(h=t-s\), \(L=\log X\), and index the \(T\) actual targets in the cell by \(j=0,\ldots,T-1\), shifting the origin to the first physical target. Keep \(D=\lfloor\sqrt T/L^5\rfloor\). The result works on both base cells and their \(n\equiv0\bmod7\) refinements.

Fix the literal gate
\[
             J(n)=\mathbf1_{v_{11}(n-s)=v_{19}(n-t)=1}.
\]
It has row period \(C=11^2 19^2\) and mean \(\mu=(10/121)(18/361)>0\). Every point of its support has both true \(b_2\) indicators equal to zero.

Fix \(0<\delta<1/4\). Let \(F\) be the exact-denominator part of the **original** \(\Lambda_D\) with
\[
 T^{1/2-2\delta}<d\le T^{1/2-\delta},\qquad (d,C)=1.
\]
There is a real trigonometric polynomial \(H\), obtained from the exact coefficients of \(F\), whose reduced denominators lie between \(LT^{1/2+\delta}\) and \(2LT^{1/2+2\delta}+O(T^{1/2-\delta})\), such that
\[
\begin{aligned}
 \langle F,JH\rangle_I
   &= \mu\|F\|_{2,\mathrm{CRT}}^2+o(\|F\|_{2,\mathrm{CRT}}^2),\\
 \langle \Lambda_D-F,JH\rangle_I
   &=-\mu\|F\|_{2,\mathrm{CRT}}^2+o(\|F\|_{2,\mathrm{CRT}}^2).
\end{aligned}
\tag{1}
\]
Here \(\|F\|_{2,\mathrm{CRT}}^2\asymp_\delta\mathcal C_\kappa(h)/L\), uniformly over the native pairs. The corresponding two complete-period mixed products vanish exactly. Thus even requiring the higher test to be supported on **literal odd valuations on both axes** does not make the cross-window errors lower order.

### Proof

**Move each frequency by a determinant-one step.** For a primitive frequency \(\alpha=a/d\) of \(F\), choose \(b\) near \(LT/d\) with
\[
 ab\equiv1\bmod d,\qquad b\equiv1\bmod C.
\]
Since \((d,C)=1\), such a \(b\) exists within \(Cd\) of \(LT/d\). This error is negligible relative to \(LT/d\) throughout the specified band. Put \(c=(ab-1)/d\). Then
\[
 \beta=c/b=\alpha-\frac1{db},\qquad (c,b)=1.
\]
For conjugate frequencies use conjugate replacements. Define \(H\) using these replacements and the coefficients of \(F\) in the row coordinate whose origin is the first physical target. This carries the actual initial phase into the high test.

The small movement is controlled in the physical norm without summing the absolute Fourier coefficients. If \(F(j)=\sum_\alpha f_\alpha e(\alpha j)\) and \(\Delta_\alpha=\beta-\alpha\), then
\[
 H(j)-F(j)=
 2\pi i j\int_0^1\sum_\alpha
      f_\alpha\Delta_\alpha e((\alpha+u\Delta_\alpha)j)\,du .
\]
The interpolated frequencies stay separated by \(\gg T^{-1+2\delta}\), since the original fractions have that separation and \(|\Delta_\alpha|\le1/(LT)\). The physical geometric-sum Gram bound is \(1+o(1)\) for every \(u\). With \(0\le j<T\), this proves
\[
                \|H-F\|_{2,I}\ll L^{-1}\|F\|_{2,\mathrm{CRT}}.
 \tag{2}
\]
The argument uses the exact interval of row indices, without extending either endpoint.

**Preserve the Boolean gate.** Since \(b\) is coprime to \(C\), multiplication by \(J\) leaves every exact denominator of \(JH\) at least \(b\). In particular it exceeds \(D\). This proves the complete-period orthogonality of \(JH\) to both \(F\) and \(\Lambda_D\). Conversely, all denominators of \(JF\) are at most \(CT^{1/2-\delta}<D\), and its exact full-period squared norm is \(\mu\|F\|_{2,\mathrm{CRT}}^2\) by the coprime CRT. The physical geometric-sum estimate transfers this norm, and (2) proves the first line of (1).

For the second line, use the exact avoidance functional \(\nu\) of the native pair. On the space of denominators at most \(D\), the original \(G(D)\Lambda_D\) represents \(\nu\). In particular \(\langle\Lambda_D,JF\rangle_{\rm CRT}=0\), since \(JF\) vanishes at all avoidance addresses. The near-square-root physical Gram comparison gives \(\langle\Lambda_D,JF\rangle_I=o(\|F\|_{2,\mathrm{CRT}}^2)\). Equation (2) gives the same conclusion with \(JH\) in place of \(JF\), proving the cancellation.

Finally, the exact energy of \(F\) is
\[
 \frac{G_C(T^{1/2-\delta})-G_C(T^{1/2-2\delta})}{G(D)^2},
\]
where \(G_C\) omits the primes dividing \(C\). The uniform logarithmic denominator expansion evaluates the numerator as \((1+o(1))A_{h,C}\delta\log T\). Omitting the two fixed primes changes the leading coefficient by fixed bounded factors. This proves the asserted main-order size. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

A useful extension is available if the high denominators must be squarefree. Take the low band \(T^{1/5}<d\le T^{1/4}\) instead. In \([LT/d,2LT/d]\), the required progression modulo \(Cd\) has \(\gg LT/(Cd^2)\) candidates. Deleting nonsquarefree candidates loses at most the fraction \(\sum_{\ell\ge2}\ell^{-2}<1\), plus \(O(\sqrt{LT/d})\) endpoint terms. The latter is smaller than the candidate count in this band. The same construction and proof then use squarefree high denominators. It does not impose that those denominators be supported only on inert primes.

### Exact hard-window control

This replay checks one determinant-one motion and both actual odd-valuation addresses. The product of the masked low character and conjugate high character has zero complete-period mean. On the physical row, the real mixed sum is at least \(34(1-121/1568)\) on each cell: every phase difference is at most \(1/16\), and \(\cos u\ge1-u^2/2\) with \(\pi<22/7\). The check uses integers throughout.

Run `node check.js` in this directory.

Executed output:

```text
71 8192 4287 968 34
179 8192 4287 968 34
```
