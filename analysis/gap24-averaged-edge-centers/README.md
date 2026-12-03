# Signed averaged lag centers and a fixed-center reflection obstruction

An exact translation identity pays the two Gap‑24 edge differences after a **signed average over \(\asymp X^{1/8}\) neighboring lag centers**. At the prescribed center, a genuine pencil family supplies a counterexample to reflection within that family on a 59-digit menu of offsets. The prescribed-center sum over the full pool remains open.

### Translation bound

Use either original phase separately, the original macroscopic rows and anchor dyad, \(H=CX^{2/3}\), and the physical start interval \(J\subset[X/3,X]\) with \(|J|\gg X^{5/6+b}L^{46/3}\) and \(\beta/2<b<\beta<1/87\). Let \(A_\ell\) be the actual signed midpoint-miss lag coefficient after integrating over \(|Ht|\le1/4\). Every label retains its true anchor, Brun sign, and exact clipped interval \(I_i\).

Put \(\sigma=X^{-1/12}\), \(B_0=\lfloor M/3\rfloor\), and \(N=\lfloor X^{1/8}\rfloor\). For \(|d|<N\), set \(w_d=(N-|d|)/N^2\). For either edge \(c=1,2\), the exact translation is
\[
\sum_d w_d(A_{c(B_0+d)+r}-A_{c(B_0+d)-r})
=(T_cA)_{cB_0+r}-(T_cA)_{cB_0-r},
\qquad (T_cA)_j=\sum_d w_d A_{j+cd}.
\]
The same identity holds with affine weights \(w_d(M-c(B_0+d))\).

On the sharp strip \(\sigma\le|\xi|<2\sigma\), the multiplier of \(T_c\) is
\[
K_N(c\xi)=\frac{\sin^2(\pi Nc\xi)}{N^2\sin^2(\pi c\xi)}.
\]
The \(d\,w_d\) term from the affine weight uses \(K_N'(c\xi)/(2\pi i)\). There, \(K_N=O((N\sigma)^{-2})\) and \(K_N'=O(N^{-1}\sigma^{-2}+N^{-2}\sigma^{-3})\). After the cotangent factor, the averaged edge multiplier is \(O(M/(N^2\sigma^3))=O(X^{1/6})\). The pinned integrated channel energy \(O_\varepsilon(\eta\mu^2)\), with \(\eta=X^{-1/9+\varepsilon}L\) and \(\mu=H/L^2\), gives a charge \(O_\varepsilon(\mu^2X^{-1/36+\varepsilon}L)\) for each complete signed edge average.

The previous truncation to \(X^{1/16}<r\le X^{11/72}\) is uniform over these centers. The tuned-resonance deletion is also uniform: its additional imbalance term is \(O(NX^{-1/72}/\sigma)=O(X^{7/36})\). Thus the signed average on the literal sharp-strip complement is paid at \(O_\varepsilon(\mu^2X^{-1/144+\varepsilon}L)\). This controls the average over centers. At \(B_0\), subtracting that average leaves a multiplier with factor \(1-K_N(c\xi)=1+O((N\sigma)^{-2})\) on the strip, so the translation does not pay the prescribed center. [Pinned cell energy](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md) · [Pinned triangular normalization](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md)

### Fixed-center native obstruction

At the pinned \(X=V^{600}\), \(V=337\), put \(D=V^{50}\), \(d_0=1080D+1\), and \(P_0=41\cdot73\). Take each multiple \(j\) of \(P_0\) in \([V^{25}/16,V^{25}/8]\). Use the native pencils with denominators \(d_j=d_0-1080j\) on the right and \(d_j+1080\) on the left. The true anchors are \(41,73\), the phase is fixed within each pair, and the original residue coefficients are \(1,-3\).

The two anchor progressions and both midpoint misses persist across this menu. Modulo either anchor, the pencil sweeps the full affine line \(\det(\rho,v)=3a\), where \(a=7d+1080\) is a unit and \(v\) is the fixed primitive direction. Hence the available norm residues depend only on \(d\bmod P_0\). CRT supplies the required progression. Its consecutive norm step near \(X/2\) is \(O(\sqrt X\,D)\) with fixed constants from the directions and period, much smaller than \(H\) at the pinned scale. Rows can therefore be placed near \(Z+H/3\) and \(Z+2H/3\), with the original canonical and top cuts.

Fix \(B=\lfloor1080^2/(h d_0(d_0+1080))\rfloor\), where \(h=H/X\). The matched lag differs by \(O(1)\) from \(1080^2/(h d_j(d_j+1080))\). These lags are distinct and all lie at \(B+r\) with \(V^{75}/10<r<V^{75}/3\). For different indices \(i,j\), the quotient difference has numerator proportional to \(1+j-i\); since \(i,j\) are multiples of \(P_0\), the cross lag has absolute value greater than \(3B\). Thus no pair in these two pencil unions supplies the reflected \(B-r\). The actual small-\(t\) pair kernel is positive on both common rational endpoint clips, so the retained coefficients have the adverse sign. This obstruction is to reflection within this native sector. It gives no lower bound on the full-pool difference. [Immutable native pencil constructor](https://github.com/Samsen879/a303656/blob/0ad55c625b86d2717f4df3c0ca5659fda6a43a08/analysis/gap24-cross-midpoint-incidence/replay.py)

### Exact replay

The read-only replay passed at the first, middle, and last menu indices in each phase.

The center average changes the lag multiplier, not the physical start windows. It does not give a bound at the required individual center. The explicit unreflected pencil sector is a structural control rather than a counterexample to the full signed sum.

## Replay

Stage the three pinned verifier files from INPUTS.txt under their named sibling directories, then run `python3 -I -B /path/to/replay.py` from the common parent. The replay uses original signed rows and both actual endpoint clips.

