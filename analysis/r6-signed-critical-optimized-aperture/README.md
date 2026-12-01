# Optimize the original critical switched count over depth and aperture

The bounds below hold separately in phases \(73,181\bmod216\), uniformly for real \(Z\in[X/3,X]\), with \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), and the previous cutoff scale \(B=H/\log\log X\).

## Optimized aperture and depth

Write the canonical determinant-six matrix as \(N=\bigl(\begin{smallmatrix}a&j\\c&b\end{smallmatrix}\bigr)\), let \(M=a^2+j^2\), and set \(R_Y=Y+12-M-36/M\). On an endpoint strip \(T\le R_Y\le2T\), restrict the top row to \(\min(|a|,|j|)\le\zeta\sqrt M\). Put
\[
S=\sqrt{\max(T,B)},\qquad P=1+\zeta S.
\]
For \(T\ge1\) and \(M\asymp X\), the combined nonzero-frequency contribution is
\[
\ll_\epsilon X^\epsilon
   \left(\frac{(T+1)P}{\sqrt X}+S\sqrt P+PS^{1/3}X^{1/6}\right).
\tag{1}
\]
For \(T\gg H\), the same bound applies to **both endpoints using the common selector** \(T\le R_Z\le2T\). It also applies around any fixed rational line, with a constant depending on that line. A fixed unimodular change of columns makes its normal projection the smaller coordinate. The physical norm becomes a fixed positive-definite binary form of determinant one. Completing its quadratic gives the same switched endpoint width and derivative estimates.

To obtain (1), the determinant bounds the small bottom coordinate by \(\zeta\|(c,b)\|+O(X^{-1/2})\). In the unequal-coordinate count, optimize \(SP/K+PX^{1/4}\sqrt K\) at \(K\asymp(S/X^{1/4})^{2/3}\). Recombine the true Brun sum on each actual matrix before taking absolute values. The previous endpoint decay permits dyadic upper shells in the bottom norm with summable weights. The restricted zero mode is bounded by the same right-hand side, using the row gate density \(4^{\omega(d)}/d\).

For \(T=X^\theta\), \(2/3\le\theta<1\), and \(\zeta=X^{-\delta}\), write \(\gamma=\max(0,\theta/2-\delta)\). The exponent certified by (1), up to \(\epsilon\), is
\[
E(\theta,\delta)=
\max\left(\theta+\gamma-\tfrac12,\ 
          \tfrac{\theta+\gamma}{2},\
          \gamma+\tfrac{\theta}{6}+\tfrac16\right).
\]
Thus the strict power-saving region of this bound is exactly
\[
\gamma<\min\left(\tfrac76-\theta,\ \tfrac12-\tfrac{\theta}{6}\right).
\]
In particular, the entire angular range is covered for \(\theta<3/4\). For \(3/4\le\theta<1\) the aperture must satisfy
\[
\delta>\max\left(\tfrac32\theta-\tfrac76,\ \tfrac23\theta-\tfrac12\right).
\]
The active constraint changes at \(\theta=4/5\), where the aperture threshold is \(1/30\). Equality gives no logarithmic saving from (1). This describes the bound’s range for axis-centered or fixed-rational-centered apertures. It supplies no uniform estimate as the rational direction’s denominator grows.


Wave 285 confirmed the statement with a lattice boundary term at arbitrarily narrow aperture. The corrected proof is below. Disjoint additional paired-frequency estimate on the common (X^{4/5}) strip is O(X^(97/150+epsilon)) for the audited low frequency/conductor ranges, even on the angular complement. No claim of the full signed remainder. Run `python3 -I -B verify.py` for both literal endpoint placements and arithmetic controls. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`; original endpoint smoothing #2353, full earlier turning #2359.
