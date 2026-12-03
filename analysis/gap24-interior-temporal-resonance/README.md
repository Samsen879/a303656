# Interior temporal resonances in the signed Gap-24 spectrum

A growing dyadic set of **interior temporal resonances** in the Gap‑24 midpoint-miss spectrum is summable. In each original phase separately, take
\[
K=\lfloor X^{1/12}\rfloor,\qquad \gamma=X^{-1/36},\qquad
K\le |k|<2K,\quad |Ht-k|\le\gamma .
\]
This set lies inside the low-frequency rectangle and is controlled across its entire quotient-frequency side \(|\xi|\le X^{-1/24}\). For any original consecutive nonzero lag band through \(M\asymp X^{1/6}\), the charge to the averaged signed Cauchy–Schwarz bound is
\[
O_\varepsilon\!\left(\mu^2 X^{-1/72+\varepsilon}L\right),
\qquad \mu=H/L^2,\quad L=1+\log X.
\]

### Cancellation and boundary cost

Use the original macroscopic canonical rows and high tops, \(H=CX^{2/3}\), and the real start interval \(J=[U,V]\subset[X/3,X]\), with \(\Delta=V-U\gg X^{5/6+b}L^{46/3}\) and \(\beta/2<b<\beta<1/87\). Retain the signed channel polynomial for distinct true anchors that miss both midpoint conditions:
\[
P=|F|^2-\sum_p|F_p|^2-2\Re\sum_pG_p\overline{F_p}
+\sum_{p,r}C_{p,r}\overline{C_{r,p}}.
\]
Here \(F_p\) selects true anchor \(p\), \(G_p\) selects \(p\mid m_i+12\), and \(C_{p,r}\) selects both respective marks. All channels use the actual signed Brun coefficients and \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\).

The bulk gate is automatic on this chart for sufficiently large \(X\). For a label with its full length-\(H\) interval inside \(J\), the exact endpoint transform is
\[
\widehat{\mathbf1_{I_i}}(t)
=e(-tm_i)\frac{e(Ht)-1}{2\pi it}.
\]
The zero at \(Ht=k\ne0\) is common to every full interval, regardless of its cell, phase, or anchor marks. On \(|Ht-k|\le\gamma\) this factor has magnitude \(O(H\gamma/|k|)\).

To bound the remaining exponential sums, integrate their squared magnitudes over the quotient-frequency circle, which separates the cells. In each cell, majorize a temporal interval of width \(1/H\) around \(k/H\) by a constant times \(\operatorname{sinc}^2(H(t-k/H)/2)\). Its Fourier transform is supported on norm differences of size at most \(H/2\). Each full label has \(O_\varepsilon(X^{5/9+\varepsilon})\) partners there by the pinned live-cell count. Using \(2|a_i a_j|\le a_i^2+a_j^2\) and the squared-weight norm count gives normalized event energy
\[
O_\varepsilon\!\left(\frac{X^{5/9+\varepsilon}}{H L^3}\right)
\]
per temporal interval. The endpoint factor and the sum of \(k^{-2}\) over the dyad therefore give channel energy \(O_\varepsilon(\eta\mu^2\gamma^2/K)\), where \(\eta=X^{-1/9+\varepsilon}L\).

Keep the clipped intervals as separate contributions to the same channels. Their norms lie in the two physical boundary strips of length \(H\), containing \(O(H/L)\) true labels by the original start census. The Brun weight envelope and cell count give normalized clipped-channel energy \(O_\varepsilon(\eta\mu^2 L^{O(1)}H/\Delta)\). Each label appears in \(O_b(1)\) midpoint channels. Applying Cauchy–Schwarz to the channel products, with the literal lag multiplier bounded by \(O(MB)\) on a band of width \(O(B)\), gives the charge
\[
O_\varepsilon\!\left(
\mu^2\eta\sqrt{MB}
\left[\frac{\gamma}{\sqrt K}+L^{O(1)}\sqrt{\frac H\Delta}\right]\right).
\]
This proves the claimed saving for \(B\le M\), including both clipped ends. The full rectangle still requires control away from these resonance intervals. The result concerns signed common-start means. [Cell census, pinned #3390](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md) · [Physical norm and Brun bounds, pinned #3366](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md) · [Triangular normalization, pinned #3396](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md)

### Exact native replay

Two genuine transverse pairs, one in each phase, passed. Both use anchors \(41,73\), miss both midpoint conditions, and carry the adverse signed product. The full-window contribution at \(\xi=0,t=K/H\) vanishes. It is nonzero at the half-step and in each of the two separate rational endpoint clips at the original harmonic. The checks use rational arithmetic. [Immutable midpoint fixture](https://github.com/Samsen879/a303656/blob/0ad55c625b86d2717f4df3c0ca5659fda6a43a08/analysis/gap24-cross-midpoint-incidence/replay.py)

The supplied controls use exact rational time windows and do not prove the asymptotic estimate by extrapolation. No claim is made about frequencies outside the indicated growing dyadic collection inside the rectangle.

## Replay

Stage the three verifier prerequisites under the subfolders named in INPUTS.txt. From their common parent run `python3 -I -B /path/to/replay.py`. This checks both original phases, the shared full-length zero, the half-step contrast and separate physical endpoint clips.

