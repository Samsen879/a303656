# Two-frequency reduction of the complement of crossed-midpoint incidence

The full Gap‑24 partner sector that misses both midpoint conditions admits an exact two-frequency reduction. For any consecutive nonzero lag band through \(M\asymp X^{1/6}\), the part outside
\[
|\xi|\le X^{-1/24},\qquad |t|\le X^{1/8}/H
\]
costs \(O_\varepsilon(\mu^2 X^{-1/144+\varepsilon}L)\) in the original averaged signed Cauchy–Schwarz budget. Here \(\xi\) is quotient-cell frequency, \(t\) is real-start frequency, \(L=1+\log X\), and \(\mu=H/L^2\). The reduction keeps both physical endpoints and all original Brun signs. The remaining estimate is the signed integral inside this rectangle.

### Exact mask and endpoint transform

In either original phase, let \(a_i=c_iw_i\) be the signed label weight, \(n_i\) its actual quotient cell, \(q_i\) its true anchor, and \(\mathcal P_i\) the eligible primes dividing \(m_i+12\). Use
\[
g_i(\xi,t)=a_i e(-n_i\xi)\widehat{\mathbf1_{I_i}}(t),
\qquad
I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty).
\]
For \(I_i=[l_i,r_i)\) the endpoint transform is \((e(-tl_i)-e(-tr_i))/(2\pi it)\), with its continuous value at zero. Let \(F\) sum all \(g_i\), \(F_p\) sum labels with \(q_i=p\), \(G_p\) sum those with \(p\in\mathcal P_i\), and \(C_{p,r}\) impose \(q_i=p,\ r\in\mathcal P_i\). The exact spectral integrand for distinct anchors missing both midpoint conditions is
\[
P(\xi,t)=|F|^2-\sum_p|F_p|^2
-2\Re\sum_p G_p\overline{F_p}
+\sum_{p,r}C_{p,r}\overline{C_{r,p}}.
\]
Indeed, a true anchor divides \(m_i(m_i+24)\) and cannot divide \(m_i+12\). Expanding \(P\) assigns coefficient one precisely to the retained ordered pairs and zero to the others.

For a consecutive band \(B\le|\ell|<B'\le\min(2B,M)\), set \(W_\ell=(M-|\ell|)\mathbf1_{\{B\le|\ell|<B'\}}\). The original signed mean is exactly \(|J|^{-1}\iint\widehat W(\xi)P(\xi,t)\,d\xi\,dt\). Plancherel gives the actual \(|I_i\cap I_j|\) for each ordered pair. [Original triangular normalization](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md)

### Residual bound

The pinned cell count gives \(O_\varepsilon(X^{5/9+\varepsilon})\) live labels at each real start. The total squared weight of labels meeting \(J\) is \(O(|J|/L^3)\), by the physical norm count on \((\inf J,\sup J+H]\). Each label occurs in \(O_b(1)\) midpoint channels. For any of the channel families above, let \(f_{\nu,n}\) be its signed cell mass, extended by zero outside \(J\). With \(\eta=X^{-1/9+\varepsilon}L\),
\[
\frac1{|J|}\sum_{\nu,n}\int_{\mathbb R}
 |f_{\nu,n}(Z+s)-f_{\nu,n}(Z)|^2\,dZ
 \ll_\varepsilon \eta\mu^2\frac{|s|}{H}.
\]
At a fixed \(Z\), the changing labels lie in the union of the two actual live cells at \(Z\) and \(Z+s\). Cauchy–Schwarz uses that cell count, and each label contributes on a symmetric difference of length at most \(2|s|\). This includes jumps caused by clipping at either endpoint of \(J\). Averaging the shift inequality over \(0\le s\le1/T\) and using Plancherel bounds the normalized channel energy on \(|t|>T\) by \(O_\varepsilon(\eta\mu^2/(HT))\). [Pinned cell count](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md) · [Squared-weight norm count](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md)

Abel summation gives \(|\widehat W(\xi)|\ll M\min(B,\|\xi\|^{-1})\). Applying Cauchy–Schwarz to the exact channel products therefore bounds the discarded signed triangle by
\[
O_\varepsilon\!\left(M\eta\mu^2
  \left[\delta^{-1}+\frac{B}{HT}\right]\right).
\]
For \(\delta=X^{-1/24}\), \(T=X^{1/8}/H\), and \(B\le M\), both terms in brackets are \(O(X^{1/24})\). The other-phase cell energy gives the stated Cauchy–Schwarz charge. Summing dyadic bands adds at most a logarithmic factor. The result concerns the signed common-start mean. It leaves the low-frequency integral open and gives no every-start Boolean conclusion.

### Exact replay

The read-only replay passed on the original phase‑181 labels with anchors \(41,73\), including the genuine additional label at \(53\). It checks the retained mesoscopic lag, every clipped overlap coefficient, the formal two-endpoint Fourier numerator, and the translated-energy identity with a rational shift. [Pinned native replay](https://github.com/Samsen879/a303656/blob/0ad55c625b86d2717f4df3c0ca5659fda6a43a08/analysis/gap24-cross-midpoint-incidence/replay.py)

Scope: no extra geometric pair mask. The energy proof uses only the specified incidence channels. Dyadic summation is absorbed into a further arbitrarily small exponent loss. The signed integral inside the rectangle remains open.

## Replay

Stage the three pinned verifier files from INPUTS.txt under their listed subfolders and run `python3 -I -B /path/to/replay.py` from the common parent. The finite controls check mask and endpoint identities, not the asymptotic estimate.

