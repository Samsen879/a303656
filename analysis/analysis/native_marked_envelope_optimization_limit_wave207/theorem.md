**The best whole signed-correction bound implied by the current envelopes is \(3\pi/2\) times the projected pair benchmark.** The actual union and overlap give sharper bounds on restricted bands, with an explicit error for restoring the two endpoint tails. For the whole band, however, I found an exact feasible measure that saturates the bound while lying strictly below every available joint envelope. Refining the cofactor grid alone cannot improve that coefficient.

## Exact accounting and band bounds

Keep the native cross pairs on the retained \(v_7=2\), nonroot-\(43\) cell. Normalize pair counts by the projected benchmark
\[
 \mathcal P=\beta_\times^2H_\times T/\log X
\]
per native pair on average. Write \(B\) for the normalized true Boolean pair count and \(C=\pi/2\), its current leading upper bound.

Permit an extra Gaussian orientation only when the left mark lies in a cofactor log band \(I\), or the right mark lies in \(J\). Write \(N_S(I),N_T(J)\) for the inclusive true marked counts, \(D(I,J)\) for their overlap, and \(U(I,J)\) for their union, all normalized by \(\mathcal P\). The excess of the orbit count over the Boolean count is exactly
\[
 E(I,J)=N_S(I)+N_T(J)+D(I,J)=U(I,J)+2D(I,J).
\]
The weights on targets with zero, one, or two permitted extra orientations are \(0,1,3\), respectively. This identity keeps the actual overlap at the same target.

The cumulative singleton bound defines a measure with density
\[
 f(a)=\frac{\pi}{4\sqrt a(1-a)^{3/2}},
 \qquad 0<a<\tfrac12,\qquad \int f=C.
\]
Let \(m(I)=\int_I f\), and let \(d(I,J)\) be any certified upper bound on the overlap, capped by \(\min(m(I),m(J),C)\). The union gives the leading bound
\[
 \boxed{\quad
 E(I,J)\le \min\{m(I)+m(J)+d(I,J),\ C+2d(I,J)\}+o(1).
 \quad} \tag{1}
\]
Both constraints matter when the joint envelope substantially reduces the overlap. To use joint and marginal information together, choose finite unions of intervals \(P\subset I,\ Q\subset J\). Cover the overlap by the two strips over \(P,Q\) and the uncovered rectangle pieces. This gives the valid cap
\[
 d(I,J)\le m(P)+m(Q)+
 \iint_{(I\setminus P)\times(J\setminus Q)}J_*(a,b)\,da\,db,
\]
where \(J_*\) is the minimum of the two-prime and both applicable Bombieri–Vinogradov envelopes. This bound can be optimized on a finite grid without counting the intersection of the strips twice.

For example, with \(I=J=[2/5,1/2]\), the marginal cap alone gives \(E(I,I)<0.865+o(1)\). This covers the corner at which the joint envelope is singular. For the compact middle \(I=J=[\delta,1/2-\delta]\), restoring the endpoint bands costs at most
\[
 E_{\rm full}-E(I,I)
 \le 2\pi\left(
   \sqrt{\frac{\delta}{1-\delta}}
   +1-\sqrt{\frac{1/2-\delta}{1/2+\delta}}
 \right)+o(1).
\]
Indeed each restored mark adds at most two to the orbit excess, including when the other mark is present. The window limit is taken for fixed \(\delta\), followed by \(\delta\downarrow0\).

## Why these envelopes cannot lower the whole coefficient

Consider the following **relaxation of the proved bounds**, with all its pair mass double marked:
\[
 d\mu_*(a,b)=\frac{f(a)f(b)}{C}\,da\,db .
\]
Its total mass is \(C\) and both marginals are exactly \(f\). It satisfies **all three** joint envelopes pointwise. To verify this, put \(u=1-a,\ v=1-b\).

- Against the two-prime envelope \(2/((1-a-b)^2\sqrt{ab})\), the ratio is
  \[
  \frac{\pi}{16}\frac{(u+v-1)^2}{(uv)^{3/2}}
  \le\frac{\pi}{16}\sqrt{uv},
  \]
  using \(u+v-1\le uv\).
- Against the first-prime Bombieri–Vinogradov envelope \(1/(u(u-2b)\sqrt{ab})\), wherever it applies, the ratio is
  \[
  \frac{\pi}{8}\frac{u-2b}{\sqrt u\,v^{3/2}}
  \le\frac{\pi}{8}\sqrt{uv},
  \]
  since \(u-2b\le u(1-b)^2\). The exchanged bound is identical.

Thus even the exact overlap constraints allow \(B=D=C\) and \(E_{\rm full}=3C\). The measure is a witness for sharpness of the envelope optimization; it is not a model asserted for the arithmetic counts.

The obstruction identifies a concrete missing arithmetic input. If \(B_{00},B_{10},B_{01}\) are the actual counts with zero marks, only a left mark, or only a right mark, then
\[
 E_{\rm full}=3B-3B_{00}-2(B_{10}+B_{01}).
\]
A main-order lower bound for the count with **at least one unmarked norm**, on the same native pairs and endpoints, would strictly lower the correction cap even while keeping the \(\pi/2\) upper bound for \(B\). A strict upper bound on the whole double-mark mass would also suffice. Neither follows from the present envelopes. Even such a correction improvement would still need a comparison with the full orbit count to yield a centered sign.

## Exact native replay

The replay counts actual Gaussian unit orbits on literal \(3^c+5^d\) pairs after the small-direction veto. It checks all four mark categories on each physical slice and verifies the union formula against the signed four-term count. These finite witnesses have a different common \(343\)-phase from the asymptotic selected rectangles.

Run `python3 -I -B check.py`. Root exact checks passed; rational cap uses pi<355/113 and 81649/100000<sqrt(2/3). Independent review pending. Relaxation not arithmetic realizability; depends on #1966/#1962/#1960.
