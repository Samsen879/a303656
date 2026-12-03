# Native parity decomposition for the original Gap-24 triangle

The opposite-parity correction in the Gap‑24 transverse term is \(o(\mu^2)\) after the original Cauchy–Schwarz step for every lag \(1\le |\ell|\le\lfloor X^{1/36}\rfloor\), summed with its triangular multiplicity. The bound uses the actual common-start overlap and is independent of equal-\(T\) lifting. An exact native control also shows why balancing the two parity cosets cannot, by itself, pay the wider strip.

### Exact correction and summable range

Write \(m_0=1080\), \(\rho_i=(659,656)+m_0a_i\), and \(s_i\equiv(1,1)+k_i(659,656)\pmod{m_0}\). For the actual bottom \(2s_i+j_i\rho_i\), put \(r_i=j_i/2\bmod2\) and \(v_i=(a_i)_2\bmod2\). The norm is \(5+4(k_i+r_i)\pmod 8\). Expanding the determinant for a phase‑73 source \(i\) and a phase‑181 partner \(j\) therefore gives
\[
\frac{T_{ij}}{1080}
=\frac{\det(\rho_j-\rho_i,s_j-s_i)}{1080}
\equiv (1+r_i+r_j)(v_i+v_j)\pmod2.
\]
In the common translate block \(r_j=r_i\), two partners lie in opposite trace cosets exactly when their \(v\)-tags differ. For other translate blocks the displayed formula supplies the source-dependent tag directly.

At real start \(Z\), let \(B_n^0,B_n^1\) be the signed Brun masses of those cosets in the literal quotient cell \(n\) of width \(H/X\). Each label uses its original live support \(J\cap[m-H,m)\cap[a_0+H,\infty)\). With \(B_n=B_n^0+B_n^1\) and \(D_n=B_n^0-B_n^1\), the ordered opposite-coset contribution at lag \(\ell\) is exactly
\[
\Gamma_{\rm opp}(\ell;Z)
=\frac12\sum_n\bigl(B_nB_{n+\ell}-D_nD_{n+\ell}\bigr).
\]
With transverse, distinct-anchor, or displacement masks, the same identity applies pair by pair through the multiplier \((1-(-1)^{v_j+v_k})/2\) in the common translate block. The factorization into cell totals applies before imposing those pair masks.

For the original macroscopic rows and start intervals \(J\subset[X/3,X]\) with \(|J|\ge C_B X^{5/6+b}L^{46/3}\) and \(\beta/2<b<\beta<1/87\), the pinned cell estimate supplies \(O_\varepsilon(\eta\mu^2)\) energy in each phase, where \(\eta=X^{-1/9+\varepsilon}L\), \(\mu=H/L^2\), and \(L=1+\log X\). Applying cell Cauchy–Schwarz to the absolute Brun masses bounds each lag by \(O_\varepsilon(\eta\mu^2)\), including with additional pair masks. With \(M\asymp X^{1/6}\), summing the true factors \(M-|\ell|\) up to \(B_0\) and applying the source-side Cauchy–Schwarz costs
\[
O_\varepsilon\!\left(\mu^2\eta\sqrt{MB_0}\right).
\]
This is \(O_\varepsilon(\mu^2X^{-1/36+\varepsilon}L)\) for literal adjacency and \(O_\varepsilon(\mu^2X^{-1/72+\varepsilon}L)\) for \(B_0=\lfloor X^{1/36}\rfloor\). The saving comes from the original cell energy. The parity identity specifies exactly which term it pays. [Pinned cell energy](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md) · [Original triangular Cauchy–Schwarz](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md)

### Native obstruction and replay

The replay constructs two adverse phase‑181 partners in each cell adjacent to the quotient boundary \(7\), with a common phase‑73 source. An odd primorial step switches the parity tag while preserving the exact Brun weight and true anchor. At the same live start the signed cosets balance exactly in each cell, yet the opposite-coset terms carry exactly half the instantaneous adjacent mass. Using both physical endpoints, their integrated share is strictly between **49% and 51%**. All four cross-cell pairs are transverse with large primitive displacement. Both opposite-coset trace differences exceed \(1080\) in absolute value, so an exact \(\pm1080\) shift would miss them. This is a finite obstruction to the balance-based contraction. The wider transverse strip and every-real-window Boolean bound remain open. [Pinned native fixture](https://github.com/Samsen879/a303656/blob/35ca7146a499ea6fc7e88a5ddac192d942e913dd/analysis/a303656-gap24-original-window-reciprocal-loss/verify.py)

For completeness, at fixed real start the absolute partner cross-cell sum at any lag is bounded by the positive cell squared norm. Multiplying by the actual M−|ℓ| and summing 1≤|ℓ|≤B₀ bounds the average nonnegative envelope of that part of the quadratic partner expression by O(M B₀ ημ²). Cauchy–Schwarz with the source squared-norm mean O(ημ²) gives the stated contribution. The same argument allows any fixed B₀≪X^(1/18−δ) for δ>0, choosing ε<δ/2. It does not pay the remaining strip. This is a common-start integral bound over the stated J, not a pointwise assertion.

## Replay

Stage the two pinned `verify.py` files in the sibling subfolders named in INPUTS.txt, and from their common parent run `python3 -I -B /path/to/replay.py`. The original energy and triangular identities are pinned as analytic premises; the finite replay verifies only the native parity and endpoint control.

