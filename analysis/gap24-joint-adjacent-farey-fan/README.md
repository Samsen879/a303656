# Gap-24: one completion across an adjacent Farey fan

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This keeps the original fixed-13 residual geometric quantity and compares with the [separate-direction budget #3643](https://github.com/Samsen879/a303656/blob/85c188cf7efc2966404a71f7e1c7ae8405864dc0/analysis/gap24-growing-rational-direction-wedges/README.md). The argument is a single-coordinate completion, not a sum of the separately charged directional comparisons.

A single completion pays a **fan of adjacent Farey cells** that the separate-direction bounds can cover only in vanishing proportion.

Take primitive norm \(B=X^{9/20}\), the fixed edge \(e=(1,2)\), and
\[
 u=(n,2n+1),\qquad n\asymp X^{1/20},\qquad J\asymp X^{1/120}.
\]
The fan runs from \(u\) to \(u+Je\), through the \(J\) determinant-one cells with endpoints \(u+je,u+(j+1)e\). Its angular measure is \(\asymp X^{-11/120}\). On the original fixed-\(13\) residual selection, its geometric contribution is
\[
 \boxed{O_{C,\epsilon,\xi}\!\left(Ha_vX^{-1/120+\xi}\right).}
\]
The bound is uniform at every admissible real start, separately for both original phases. It includes literal endpoint atoms, the original four-disk smoothing, and the hard physical-coordinate prefix.

### One completion for the fan

Use the same unimodular basis throughout. Write the primitive bottom row as \(r=wu+te\), with \(0<t<Jw\), and the top row as \(A=\ell e+bu\). For a bottom gcd fibre \(d\mid24\), the determinant equation is \(w\ell-tb=k=24/d\). With \(R=\|u\|\) and \(S=\|e\|\), one has \(w\asymp P=B/R\), and the exact norm is
\[
 Q=\|r\|^2=w^2R^2+2wt\langle u,e\rangle+t^2S^2.
\]
At fixed \(w\), both the literal norm shell and the physical-coordinate prefix cut an interval in \(t\). The internal cell boundaries \(t=jw\) contain no primitive rows at this scale.

For a phase-compatible CRT sheet modulo \(M=216\cdot13^2\), put \(t=t_0+Mj\), \(b=b_s+My\), and \(\ell=\ell_s+Mx\). Then \(ty\equiv-D(j)\pmod w\), where \(D(j)=(k-w\ell_s+tb_s)/M\). The exact endpoint phase is
\[
 \frac{F_\pm(t,w;m)-b_s}{Mw}+\frac{D(j)\bar t}{w},
 \qquad
 F_\pm=-\frac{k\langle e,r\rangle}{Q}
       \pm\frac{w}{\sqrt Q}\sqrt{4m+48-d^2Q-k^2/Q}.
\]
Complete \(t\) at fixed \(w\). At \(p^a\Vert w\), with \(p^r\Vert M\), the shared CRT gate lifts \(t\) to modulus \(p^{a+r}\). The inverse coefficient is proportional to \(h(k-w\ell_s)\), which is \(hk\) modulo \(p^a\). The full completion is therefore bounded by \(O_M(\tau(w)\sqrt{w(hk,w)})\), including nonunit sheets. [Composite-modulus Weil bound](https://link.springer.com/article/10.1007/s40687-025-00544-4)

The improvement comes from differentiating the exact norm **in the \(e\) direction**. The smooth part of the phase has second derivative \(O(YS^2/B^3)\), where \(Y=\sqrt X\). For \(T_h=hY/B\), linearization over the entire \(t\)-interval costs \(O(J(1+(S/R)\sqrt{T_h}))\) tangent blocks. Applying the completion on those blocks and summing over \(w\) bounds each endpoint’s harmonic sum by
\[
 \ll_\xi X^\xi J P^{3/2}\left(1+\frac SR\sqrt{T_h}\right).
\]
This is a bound on the actual harmonics across the fan in one chart.

The nonzero Fejér guard coefficients are \(O(1/K)\). Their signed sum at each endpoint is paid by the last term below. The guard zero mode is the second term, and its value \(1\) at integer arguments covers literal endpoint atoms. The paired principal term is also bounded by the last term, using its \(O(1/h)\) coefficients and absorbing the logarithm. With \(W=H/Y\), the resulting support budget is
\[
 X^\xi J\left(
 \frac{WP^2}{B}+\frac{P^2}{K}
 +P^{3/2}\left(1+\frac SR\sqrt{\frac{KY}{B}}\right)
 \right).
\]
At \(K\asymp X^{3/20}\), the largest term inside the parentheses is \(X^{13/20}\). The estimates apply at the two real levels on each ray of the original smoothing average. Applying the original Brun coefficient envelope after the support count gives the stated signed geometric bound. [Vaaler’s sawtooth approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2)

### Why the previous budget cannot pay this fan

Under the previous separate-direction budget \(O(H)\), an aperture \(\theta_i\) at denominator scale \(R_i\) spends at least a constant times \(B^{4/3}Y^{1/3}R_i\theta_i^{4/3}\). In particular, \(\theta_i\ll A_0R_i^{-3/4}\), where \(A_0=X^{3/8}/B\).

Any such wedge reaching this fan must have \(R_i\gg R\). The short direction \(e\) is at angular distance \(\asymp R^{-1}\) from the fan. Any other rational direction of length \(R_i\ll R\) has distance \(\gg R_i^{-1}\) from the fan by its nonzero integer determinant with \(e\). Both distances exceed the separately affordable apertures. For dyadic \(D\gg R\), at most \(O(1+JD^2/R^2)\) directions of length \(\asymp D\) can reach the fan, by determinant separation. Hence \(\sum_i R_i^{-3}\ll J/R^3\) over the relevant directions. Hölder now bounds their total coverage inside the fan by
\[
 O\!\left(A_0(J/R^3)^{1/4}\right)=O(X^{-53/480}),
\]
even if their apertures overlap. The fan itself has measure \(\asymp X^{-44/480}\). The improvement is local to this angular region.

### Exact native checks

I verified sixteen matrices covering the first and last cells, both phases, both radial branches, and both literal endpoint atoms. To reproduce them, set \(N=M^2\), \(n=N^{15}\), \(J=M^5\), \(X=27N^{300}\), and \(H=9N^{200}\). Use these original row seeds:

| Primitive bottom seed | Phase \(73\) top seed | Phase \(181\) top seed |
|---|---|---|
| \((5,3)\) | \((2403,1437)\) | \((63,33)\) |
| \((1,245)\) | \((13,3161)\) | \((233,57061)\) |

Transform the seeds into the \((e,u)\) basis. Take \(w=3N^{120}+\det(e,r_{\rm seed})\). In cell \(j=0\) or \(J-1\), choose \(t\) at or above \(jw+w/3\) in its seed residue class, advancing by \(M\) until \((t,w)=1\). Solve the displayed \(b\)-progression and take the first representative at or above each of \(\pm4N^{135}\). The resulting matrices have \(m\equiv\alpha\bmod216\), \(v_{13}(4m)=1\), and \(X/3\le m-H\le m\le X\), so \(Z=m-H\) and \(Z=m\) realize the upper and lower atoms. In the \((1,245)\) family I also checked the full \(3^5\)-to-\(3^8\) lift: \(j=0,9\) in the local completion give the same reduced \(t\bmod3^5\) and different inverse phases.

This pays the stated fan. The rest of the shell remains open. The result is geometric, and Run `set -o pipefail; python3 -I -B replay.py | cmp - replay.out` for the independent finite endpoint and lift checks.

