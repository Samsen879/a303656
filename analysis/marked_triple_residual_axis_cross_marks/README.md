**A new cross-mark obstruction applies at every ordinary-height pole depth.** Write
\[
1+is=\pi^m(x+iy),\qquad \pi\in\{2+i,2-i\},
\]
using the Gaussian prime that divides \(1+is\). Then no marked solution on any of the six cofactors can have
\[
103\cdot131\cdot151\mid xy.
\]
For \(r=22\), the \(103\) and \(151\) reads give a genuine joint obstruction: each separately permits a zero coordinate of the residual Gaussian factor, but their allowable depth classes are incompatible.

I also obtained a restriction on **normalized inverse words** throughout the contiguous shallow band \(m_0-11\le m<m_0\). Of the \(2\,037\,443\) words modulo \(103\cdot131\cdot151\), **1,603,771 are excluded uniformly across all eleven depths and all six cofactors**, including the zero word. The actual normalized inverse remains unevaluated. These results exclude classes of configurations, and leave existence of an ordinary-height target open.

### Cross-mark obstruction on the residual factor

At an inert zero-read prime \(\ell\in\{103,131,151\}\), the actual pole coordinates are integral locally. The anchor norm therefore forces \(X+k\equiv V\equiv0\bmod\ell\). In particular \(q\equiv p\), and the exact quotient equation yields the native direction condition
\[
(T-1-s^2)^2-4\delta(1+s^2)+4p^2\equiv0\pmod\ell.
\tag{1}
\]
Write \((2+i)^m=a_m+ib_m\). For either choice of the dividing Gaussian prime, the residual-coordinate zero test \(\ell\mid xy\) is, up to replacing \(s\) by \(-s\),
\[
(a_m+b_ms)(a_ms-b_m)\equiv0\pmod\ell.
\tag{2}
\]
The sign replacement preserves (1). Both tests depend only on the projective residue of \((2+i)^m\). Its exact periods at \(103,131,151\) are \(104,33,76\).

Combining (1) and (2) gives:

- For \(r=2,14,46,104\), the \(131\) read forbids **both** residual-coordinate zeros at every depth.
- For \(r=12\), the \(151\) read does so.
- For \(r=22\), a zero at \(103\) requires \(m\bmod104\in\{16,36,68,88\}\), hence \(m\equiv0\bmod4\). A zero at \(151\) requires \(m\bmod76\in\{11,27,49,65\}\), hence \(m\) odd. The two cannot coexist.

In the last case, \((m,s)=(36,74)\) at \(103\) and \((27,48)\) at \(151\) are exact separate local controls. Each allows a zero residual real coordinate at its own prime. The contradiction comes from joining the two depth classes on the same \(m\).

### A shallow-band restriction on the actual normalized inverse

Let \(L=103\cdot131\cdot151\). At depth \(m\), put \(Q_m=5^m,\ B_m=|b_m|\), and normalize \(u=a_m^{-1}\bmod B_m\) by \(0<u<B_m\). The root
\[
t=\frac{Q_m u-a_m}{B_m}
\]
lies in \((0,Q_m)\), and any positive direction of depth \(m\) has \(s=\sigma t+jQ_m\) for \(\sigma=\pm1\). This keeps the normalized inverse and the direction lift separate.

For \(d=m_0-m\), the rational log calculation in the replay certifies
\[
\frac{2306983113450}{10^{16}}
<\frac{\lambda}{5^{m_0}}<
\frac{2306983113451}{10^{16}}.
\]
Write \(l_d,h_d\) for those endpoints multiplied by \(5^d\). The ordinary-height strip forces
\[
j\in
\begin{cases}
(0.35l_d-1,\ 0.51h_d),&\sigma=1,\\
(0.35l_d,\ 0.51h_d+1),&\sigma=-1 .
\end{cases}
\]
For each such integer \(j\) and each \(s_0\bmod L\) in the native cofactor table, the inverse word must be
\[
u\equiv Q_m^{-1}\bigl(a_m+B_m\sigma(s_0-jQ_m)\bigr)\pmod L.
\]
All entries on the right are computed with small moduli. The sign of \(b_m\) is certified by rational angle bounds. No residue is assigned to the actual \(u\) from an unnormalized Bézout solution.

The union of the outer allowed word sets for \(d=1,\ldots,11\) has size \(433\,672\). Its complement is the stated uniform rejection class. At \(d=12\) the same test permits zero for \(r=14,\sigma=-1,j=26278,s_0=905528\). This is a control for the limit of the projection test. It gives no marked quotient or target.

### Standalone replay

The replay uses only the actual labels, small modular powers, and rational intervals. It keeps the quotient and all six marks as requirements for any complete candidate. The exclusions use necessary consequences at the three inert rows.


Run `python -I -S check.py`. Neither the actual normalized inverse at any native depth nor a marked target is decided.
