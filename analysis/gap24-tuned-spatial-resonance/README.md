# Spatial resonance sector for the original Gap-24 midpoint complement

The literal small-\(t\) band has a summable quotient-frequency sector. Take the original lags \(B\le|\ell|<2B\) with \(B=\lfloor M/3\rfloor\), \(M\asymp X^{1/6}\), and keep
\[
|Ht|\le\tfrac14,\qquad
X^{-1/12}\le|\xi|<2X^{-1/12},\qquad
\|B\xi\|\le X^{-1/72}.
\]
Pairing the two lag orientations cancels the linear term at each spatial resonance. The resulting charge to the original averaged signed Cauchy–Schwarz bound is
\[
O_\varepsilon(\mu^2 X^{-1/144+\varepsilon}L),
\qquad \mu=H/L^2,\quad L=1+\log X.
\]
The sector contains \(\asymp X^{1/12}\) resonance intervals. The saving uses the lag multiplier and applies throughout the stated small-\(t\) band, including zero.

### Exact signed estimate

Use either phase \(73\) or \(181\) separately, the original high-top macroscopic canonical rows, \(H=CX^{2/3}\), and \(J\subset[X/3,X]\) of length \(\Delta\gg X^{5/6+b}L^{46/3}\), with \(\beta/2<b<\beta<1/87\). Keep the spectral channel expression
\[
P=|F|^2-\sum_p|F_p|^2-2\Re\sum_pG_p\overline{F_p}
 +\sum_{p,r}C_{p,r}\overline{C_{r,p}}.
\]
Every channel uses the exact signed Brun labels and \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\). Here \(F_p\) selects the true anchor, \(G_p\) selects the midpoint mark, and \(C_{p,r}\) selects both respective marks. This keeps exactly the distinct-anchor pairs missing both midpoint conditions.

Put \(z=e(\xi)\), \(x=z^B\), and \(s=M-3B\in\{0,1,2\}\). For the positive lag orientation, the geometric sum gives
\[
\sum_{\ell=B}^{2B-1}(M-\ell)z^\ell
=\frac{(M-B)x-(M-2B)x^2}{1-z}
-\frac{zx(1-x)}{(1-z)^2}.
\]
The negative lag orientation supplies the conjugate. In twice the real part, the numerator of the cotangent term has the exact factorization
\[
(M-B)(x^3-x)-(M-2B)(x^4-1)
=-B(x-1)^3(x+1)-s(x-1)(x^3+1).
\]
Thus, with \(\delta=\|B\xi\|\), the two-sided multiplier is
\[
B+O\!\left(M\delta^2+
 \frac{M\delta^3+|s|\delta}{|\xi|}
 +\frac{\delta^2}{\xi^2}\right).
\]
It equals \(B\) at every nonzero resonance \(B\xi\in\mathbb Z\). On the stated sector it is \(O(X^{5/24})\). An imbalance \(|M-3B|\asymp M\) would leave a linear term of order \(M\delta/|\xi|\) in this estimate. [Pinned triangular normalization](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md)

The normalized integrated absolute energy of \(P\) is \(O_\varepsilon(\eta\mu^2)\), where \(\eta=X^{-1/9+\varepsilon}L\). This uses the actual cell census, the squared-weight norm count, and the \(O_b(1)\) eligible midpoint marks per label. The marked part \(P-|F|^2\) separately gains \(X^{-b/3}\) in this energy bound. For a specified dyad prime \(p\), fixing \(u\bmod p\) leaves at most four \(z\)-classes for the true-hit test and two for the midpoint test when \(p\nmid Q\). The rescaled rectangle saves \(p^{-4/3}\) before summing those classes, and the shared-pivot stratum \(p\mid Q\) is thinner by \(p^{-1}\). Thus the gain uses true anchor counts. Multiplying the full energy by \(O(X^{5/24})\) and applying the other-phase cell energy gives the stated charge. The remaining small-\(t\) frequencies and the every-start Boolean question remain open. [Pinned cell census](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md) · [Pinned squared-weight count](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md)

### Exact native replay

The read-only replay passed for both phases. The native pairs have anchors \(41,73\), miss both midpoint incidences, and lie in the actual central dyadic lag band. Their signed spectral pair amplitude at \(t=1/(8H)\) is nonzero with either physical endpoint clipped. This exercises the spatial cancellation on genuine signed data. [Immutable native fixture](https://github.com/Samsen879/a303656/blob/0ad55c625b86d2717f4df3c0ca5659fda6a43a08/analysis/gap24-cross-midpoint-incidence/replay.py)

The improved multiplier uses the exact symmetric band and the tuning B=floor(M/3), not a uniform estimate for every dyadic B. It applies to the common-start signed mean and does not pay the other small-t sectors.

## Replay

Stage the three pinned verifier prerequisites as in INPUTS.txt, then run `python3 -I -B /path/to/replay.py` from their common parent. The arithmetic controls verify the spatial root/cubic identity and both native endpoint clips.

