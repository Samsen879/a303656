# Gap-24: growing rational-direction wedges via unimodular completion

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Extends the exact [near-diagonal completion #3641](https://github.com/Samsen879/a303656/blob/e1bc7f293e5428824b6b4d4e42a270178d4c0535/analysis/gap24-near-diagonal-nonunit-completion/README.md), in the same fixed-13 residual geometric slice. All powers refer to original physical X; fixed comparability constants do not affect them.

The unimodular short-coordinate argument pays a **growing union of rational wedges away from the axes and diagonal**. At primitive norm \(B=X^{9/20}\), take primitive directions \(u=(a,b)\) with \(1/3\le a/b\le2/3\) and
\[
 X^{1/100}\le \|u\|\le2X^{1/100}.
\]
For each direction retain the one-sided wedge \(1\le\det(r,u)\le X^{9/25}\) of primitive rows \(r\) pointing along \(u\). The wedges are disjoint for sufficiently large \(X\). Their union has angular measure \(\asymp X^{-2/25}\) at each primitive radius in \([B,2B]\), and its original fixed-\(13\) residual geometric contribution is
\[
 \boxed{O_{C,\epsilon,\xi}(Ha_vX^{-1/300+\xi}).}
\]
The estimate holds at every admissible real start, separately for both original phases. It retains both literal endpoints, the original four-disk smoothing, and the original signed Brun coefficients. The argument also permits the hard physical-coordinate prefix.

### Exact chart and denominator dependence

Write \(R=\|u\|\). Choose \(v\in\mathbb Z^2\) with \(\det(v,u)=1\), and adjust it by a multiple of \(u\) so that \(\lambda=\langle v,u\rangle/R^2\) lies in \([-1/2,1/2]\). Write the primitive bottom row and the top row as
\[
 r=tv+wu,\qquad A=\ell v+bu .
\]
For a bottom gcd fibre \(d\mid24\), the determinant equation is \(w\ell-tb=k=24/d\). The original Frobenius form uses the exact quadratic form
\[
 Q=\|r\|^2=R^2(w+\lambda t)^2+\frac{t^2}{R^2}.
\]
Thus the available \(w\)-interval has length \(O(P)\), where \(P=B/R\). The actual angular aperture at radius \(\rho\) is determined by \(\sin(\arg u-\arg r)=t/(R\rho)\). An upper cut \(t\le L\) has aperture \(\asymp L/(RB)\) on the shell. Neither the coordinate length nor the aperture is a primitive-norm cutoff.

The original residue gates modulo \(M=216\cdot13^2\) transfer bijectively under the unimodular chart. There is no growing modulus factor from the denominator. On a compatible sheet \(w=w_0+Mj\), \(b=b_s+My\), \(\ell=\ell_s+Mx\), set \(D(j)=(k-w\ell_s+tb_s)/M\). Then \(y\equiv-D(j)\bar t\bmod w\). After reciprocity the normalized endpoint phase is
\[
 G_\pm(w;m)-\frac{D(j)\bar w}{t},
 \qquad
 G_\pm(w;m)=
 \frac{k\langle u,r\rangle}{MtQ}-\frac{\ell_s}{Mt}
 \ \pm\frac1M\sqrt{\frac{4m+48}{Q}-d^2-\frac{k^2}{Q^2}}.
\]
The exact square root follows by completing the square in the original top-row norm. At a shared prime \(p^e\Vert t\), completion lifts \(w\) to modulus \(p^{e+v_p(M)}\) and imposes its fixed residue class there. The resulting bound is \(\ll_M\tau(t)\sqrt{t(t,hk)}\), including nonunit CRT sheets. [Composite-modulus Weil bound](https://link.springer.com/article/10.1007/s40687-025-00544-4)

### Remainder budget and its coverage limit

For \(T_h=hY/B\), \(Y=\sqrt X\), the exact quadratic form gives derivative scales \(T_h/P\) and \(T_h/P^2\) in the completed coordinate. The second-derivative test applies to the \(O(1+tT_h/P)\) nearby dual frequencies. The first-derivative test applies to the rest. The resulting bounds hold on partial \(w\)-intervals, including those imposed by the exact norm and physical-coordinate cuts. [Graham–Kolesnik derivative tests](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=7)

Summing the signed nonzero Fejér harmonics at **each endpoint separately** gives the last two terms below. The second term is the guard zero mode. The physical interval contributes the first term.
\[
 X^\xi\left(
 \frac{WL}{R}+\frac{PL}{K}
 +P\sqrt{\frac{L}{T_K}}+L^{3/2}\sqrt{T_K}
 \right),\qquad W=H/Y.
\]
The guard equals \(1\) at an integer and includes the literal endpoint atoms. The paired principal modes have the separate gain \(KW/B\). These estimates hold at the two real levels on each ray of the original smoothing average. The original coefficient envelope is applied after the support count. [Vaaler’s sawtooth approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2)

Balancing the guard zero mode and the last term gives
\[
 K\asymp\frac{B}{R^{2/3}(LY)^{1/3}},\qquad
 \mathcal E_R\ll_\xi X^\xi\left(
 \frac{WL}{R}+R^{-1/3}L^{4/3}Y^{1/3}
 +BR^{-2/3}L^{2/3}Y^{-1/3}\right).
\]
For the announced family, there are \(\asymp X^{2/100}\) directions. Their separation is \(\gg X^{-2/100}\) by the integer determinant, while each aperture is \(\asymp X^{-1/10}\). Summing the optimized costs gives leading exponent \(199/300=2/3-1/300\).

There is a quantitative limit to this **separate per-direction budget**. The two balanced costs obey
\[
 (PL/K)\bigl(L^{3/2}\sqrt{T_K}\bigr)^2=L^4Y/R .
\]
Writing \(\theta_i=L_i/(R_iB)\), a budget of \(O(H)\) therefore requires
\[
 B^{4/3}Y^{1/3}\sum_i R_i\theta_i^{4/3}\ll H.
\]
For distinct primitive directions with \(R_i\ge R_0\), Hölder and \(\sum_{R_i\ge R_0}R_i^{-3}\ll R_0^{-1}\) imply
\[
 \left|\bigcup_i\text{wedge}_i\right|
 \ll \frac{X^{3/8}}{B}\,R_0^{-1/4}.
\]
The inequality allows overlapping wedges. It limits what these separately paid costs can cover; it leaves open cancellation across directions.

### Exact controls

I checked eight native endpoint cases on two growing-denominator charts. To reproduce them, take \(n=M\), \(X=27n^{300}\), \(H=9n^{200}\), and \(s=n^3\). Use
\[
 (v,u)=((1,2),(s,2s+1)),\qquad
 (v,u)=((2,3),(2s+1,3s+2)).
\]
Start from the original primitive bottom residue \((5,3)\) and top seeds \((2403,1437)\) and \((63,33)\) for phases \(73\) and \(181\). Transform these residues by the chart. Choose \(t\) at or above \(n^{108}\) and \(w\) at or above \(n^{132}\) in their residue classes, advancing \(w\) by \(M\) until \((t,w)=1\). Use the exact \(b\)-progression above, taking the first point at or above each of \(\pm4n^{147}\) in the first chart and \(\pm2n^{147}\) in the second.

The checks give determinant \(24\), \(m\equiv\alpha\bmod216\), \(v_{13}(4m)=1\), and
\[
 (bQ+24\langle v,r\rangle)^2
 =w^2\bigl[Q(4m+48-Q)-24^2\bigr].
\]
The sign selects the literal branch, and \(X/3\le m-H\le m\le X\), so \(Z=m-H\) and \(Z=m\) realize the literal upper and lower atoms.

The uncovered directions remain open. The result is geometric, with no spectral or full-shell conclusion. Run `set -o pipefail; python3 -I -B replay.py | cmp - replay.out` for independent exact endpoint, phase and budget controls. These do not replace the analytic argument.

