# A short-anchor-gap mesoscopic sector of the original Gap-24 triangle

The Gap‑24 macroscopic triangle has a new summable mesoscopic sector. Keep distinct true anchors satisfying \(1\le |q-q'|\le 16X^{b/6}\). For dyadic quotient lags \(B\le|\ell|<2B\) with
\[
X^{1/18}\le B\le X^{1/18+b/12},
\]
the original triangular Cauchy–Schwarz step charges at most
\[
O_\varepsilon\!\left(\mu^2 L X^{-1/36-b/12+\varepsilon}\sqrt B\right).
\]
Summing these dyadic charges costs \(O_\varepsilon(\mu^2 L X^{-b/24+\varepsilon})=o(\mu^2)\) for fixed \(\varepsilon<b/24\). This includes transverse, large-primitive-displacement pairs. The saving comes from retaining the anchor congruence in the lattice count. The proof bounds the original signed term by its absolute Brun masses.

### Fixed-anchor count

Use the original high-top macroscopic chart, either phase \(73\) or \(181\bmod216\), \(H=CX^{2/3}\), \(L=1+\log X\), and \(\mu=H/L^2\). Let \(N_{n,q}(Z)\) count live labels at the **fixed** true anchor \(q\) in quotient cell \(n\) of width \(H/X\). The new input is
\[
N_{n,q}(Z)\ll_\varepsilon X^{5/9+\varepsilon}q^{-1/3}.
\tag{1}
\]

At pivot \(Q\), the bottom coordinates obey \(Qw-uz=6\). If \(q\nmid Q\), take \(\iota^2=-1\bmod q\). For each \(u\bmod q\) the two true anchor tests \(q\mid m\) and \(q\mid m+24\) give at most four \(z\bmod q\) classes. Their equations, with \(\sigma=\pm1\), are
\[
\begin{aligned}
(u+\sigma\iota Q)z&=Q^2-6-\sigma\iota Qu,\\
(u+\sigma\iota Q)z&=-Q^2-6+\sigma\iota Qu
\end{aligned}
\qquad\bmod q.
\]
At either pole the right side is \(-6\bmod q\), so no exceptional unrestricted \(z\)-class occurs.

For \(u\asymp T\ge\sqrt H\), the pinned cell geometry uses box lengths \(G\asymp H/T\), \(N\asymp H/\sqrt X\) and \(O(T^2/\sqrt X)\) pivots. On one of the at most \(4q\) residue pairs, rescale both coordinates by \(q\). The inverse congruence remains a modular hyperbola with unit right side modulo \(Q\), and the box lengths become \(G/q,N/q\). The pinned rectangle bound therefore costs
\[
O_\varepsilon\!\left(X^\varepsilon
 \left[q+q^{-1/3}(GN)^{2/3}Q^{-1/3}\right]\right)
\]
per pivot. For \(q\mid Q\), the actual pivot interval contains \(O(T^2/(q\sqrt X))\) such pivots, so the original rectangle estimate with the anchor gate dropped suffices there. Summing the dyads and including the original \(u\le\sqrt H\) count yields
\[
O_\varepsilon\!\left(X^\varepsilon
 \left[X^{1/3}+qX^{1/2}+q^{-1/3}X^{5/9}\right]\right).
\]
The first two terms are absorbed for \(q\asymp X^b\), \(\beta/2<b<\beta<1/87\). This proves (1), uniformly at the real start \(Z\). [Pinned rectangle and cell geometry](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md)

### Transfer to the original triangle

Let \(U_{n,q}(Z)\) be the absolute Brun mass in cell \(n\) at anchor \(q\). Each row keeps its exact support \(J\cap[m-H,m)\cap[a_0+H,\infty)\). On the original intervals \(J\subset[X/3,X]\) of length at least \(C_BX^{5/6+b}L^{46/3}\), (1) and the pinned squared-weight start mean give
\[
\mathbb E_J\sum_{n,q}U_{n,q}^2
 \ll_\varepsilon X^{-b/3}\eta\mu^2,\qquad
 \eta=X^{-1/9+\varepsilon}L .
\]
The anchor-pair incidence matrix has both row and column degree \(O(X^{b/6})\). For a fixed lag, apply \(2uv\le u^2+v^2\) on that matrix and reindex the shifted cells. The resulting mean is \(O_\varepsilon(X^{-b/6}\eta\mu^2)\). This also bounds the signed lag sum with any further transverse or displacement mask.

The \(O(B)\) lags carry the literal factors \(M-|\ell|\), \(M\asymp X^{1/6}\). Their absolute allowance in the partner square is \(O_\varepsilon(MB X^{-b/6}\eta\mu^2)\). The other-phase cell energy is \(O_\varepsilon(\eta\mu^2)\), which gives the stated charge. Exchanging phases gives the same bound. Anchor pairs outside the stated prime gap remain open, and the conclusion is a same-start mean estimate. [Squared-weight input](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md) · [Triangular Cauchy–Schwarz](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md)

### Exact native replay

The read-only replay passed at \(X=337^{600}\). It constructs a phase‑73 source and two transverse phase‑181 partners at true anchors \(53,61\). The partners have opposite Brun residue signs, a quotient lag strictly beyond \(X^{1/18}\) with \(\lfloor1000\ell/B\rfloor=1500\), and physical overlap strictly between \(H/2\) and \(3H/4\). The endpoint tests include rational starts on both sides of each overlap boundary.

In the rescaling step, when u=a+q x and z=c+q y, translate x,y by the integer representatives of a/q and c/q modulo Q. This yields a true unit modular hyperbola with right side −6 q⁻² modulo Q. Both rectangle balance bounds remain valid after division by q, and both box lengths exceed one because q≍X^b, b<1/87. The native replay is a finite control, not a test of the asymptotic estimate.

## Replay

Stage the two pinned verifiers listed in INPUTS.txt under those subfolders, then run `python3 -I -B /path/to/replay.py` from the common parent. The other inputs pin the analytic premises.

