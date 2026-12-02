# A refinement of the moving-cutoff window length

This is a deterministic consequence of the same moving-cutoff construction in
`research/N4_report_draft.md`, Section 3. It changes no residue condition, no
probability space, and no norm/non-norm certificate. It uses the already cited
Bennett–Martin–O'Bryant–Rechnitzer prime bound through partial summation.

Let the inert prime set be \(\mathcal I=\{p:p\equiv3\pmod4\}\), and put
\[
 S(w)=\sum_{p\le w,p\in\mathcal I}\frac1p,
 \quad P_w=\prod_{p\le w,p\in\mathcal I}\frac p{p+1},
 \quad A_w=\prod_{7\le p\le w,p\in\mathcal I}\frac{p-5}{p-3}.
\]
The public estimate
\(\theta(t;4,3)=t/2+E(t)\),
\(|E(t)|\le t/(160\log t)\) for \(t\ge8\cdot10^9\), implies existence of a
real constant \(B_3\) such that, for \(w\ge10^{10}\),
\[
 \left|S(w)-\tfrac12\log\log w-B_3\right|
 \le \frac1{160\log w}+\frac3{320(\log w)^2}.
\]
Indeed partial summation with \(f(t)=1/(t\log t)\) gives a boundary error
\(E(w)/(w\log w)\), and the tail of the error integral has absolute value at
most
\[
 \frac1{160}\int_w^\infty
       \left(\frac1{t(\log t)^2}+\frac1{t(\log t)^3}\right)\,dt.
\]
These are exactly the two terms displayed above. All contributions below the
explicit prime threshold are incorporated into the fixed constant \(B_3\).

The following constants are positive and finite:
\[
 C_P=\exp\left(-B_3+
     \sum_{p\in\mathcal I}\left[\frac1p-\log(1+1/p)\right]\right),
\]
\[
 C_A=\exp\left(-2B_3+\frac23+
     \sum_{p\in\mathcal I,\ p\ge7}
     \left[\log\frac{p-5}{p-3}+\frac2p\right]\right).
\]
Both displayed prime series converge absolutely: each summand is
\(O(p^{-2})\). Therefore
\[
 P_w\sim\frac{C_P}{\sqrt{\log w}},\qquad
 A_w\sim\frac{C_A}{\log w},\qquad
 \frac{P_w}{A_w}\sim\frac{C_P}{C_A}\sqrt{\log w}.
\]
No probabilistic prime model occurs in these estimates.

Use the exact rational construction parameters
\[
 L_w=w^{10}+1,\quad
 K_w^2=\frac12\prod_{p\le w,p\in\mathcal I}(1-p^{-2})^{-1},\quad
 k_w=\left\lfloor\frac{P_w\sqrt{L_w}}{2K_w}\right\rfloor,
 \quad H_{\max}=\left\lceil\frac{24(k_w+1)}{A_w}\right\rceil.
\]
Then \(K_w\to K\), \(k_w\to\infty\), and
\[
 k_w\sim\frac{C_P}{2K}\frac{\sqrt{L_w}}{\sqrt{\log w}},
 \qquad
 H_{\max}\sim\frac{12C_P}{KC_A}\sqrt{L_w\log w}.
\]
The constructed integer height satisfies \(\log X=L_w+o(1)\); hence
\[
 H\le H_{\max}=O\!\left(\sqrt{\log X\,\log\log X}\right),
\]
more precisely
\[
 H_{\max}\sim\frac{12C_P}{KC_A\sqrt{10}}
              \sqrt{\log X\,\log\log X}.
\]
Every selected position lies in one residue class modulo 4. Consequently the
chosen minimal endpoint also satisfies
\[
 H\ge4k_w-O(1)\gg\sqrt{\frac{\log X}{\log\log X}}.
\]
The counterexample therefore has \(H\to\infty\) and \(|\Omega|=k_w\to\infty\),
with a stronger upper bound than \(O((\log X)^{11/20})\).

The exact covariance conclusions are unchanged:
\[
 \mathbb E_\Omega b_1=\mathbb E_\Omega b_2=1/k_w,
 \quad b_1b_2\equiv0,\quad
 \operatorname{Cov}_\Omega(b_1,b_2)=-1/k_w^2,
 \quad \theta_X k_w\to1.
\]
This remains an existence result for a selected endpoint \(H\); it does not
assert the conclusion for every window of the displayed size, and does not
contradict a statement about \(H=X^\varepsilon\), almost every window, or the
whole dyadic interval.

The coordinate CRT budget is also strengthened:
\(\log Q=O(H_{\max}\log(w+H_{\max})+w\log w)
=O(w^5(\log w)^{3/2})=o(w^{10})\).
