The primitive-order factors give an exact finite-height exclusion on a protected H91 chart. At the known prime \(r=20278919\), both reciprocal trace branches have cyclotomic defect of valuation one. The first even lift among **all four hitting phases** occurs at
\[
t=132210101314534244969549063350065907.
\]
Below that index, every candidate on the protected chart that hits \(r\) has \(v_r(W)=1\), ruling out the \(+25\) representation.

### Order factorization and the lift test

Write \(n=E+St\), \(y=\gamma^{2n}\), and \(W=100Z_n^4+36Z_n^2+5\). The \(+25\) candidate is \(5W\). The identity
\[
F(y)=10000y^2W,\qquad F(T)=T^4+356T^3+49286T^2+356T+1
\]
gives reciprocal root pairs with sums \(s_\pm=-178\pm40\sqrt{-11}\).

For \(h>2\), let \(\Psi_h\) be the monic integer polynomial of the primitive \(h\)-th root sums \(\zeta+\zeta^{-1}\). Then
\[
\Phi_h(T)=T^{\varphi(h)/2}\Psi_h(T+T^{-1}),\qquad
\operatorname{Res}(F,\Phi_h)
=N_{\mathbb Q(\sqrt{-11})/\mathbb Q}\!\bigl(\Psi_h(s_+)\bigr)^2.
\]
If a root \(\alpha\) reduces to exact order \(h\) at a good prime \(r\nmid h\), the other cyclotomic factors of \(\alpha^h-1\) are units. Hence the valuation of its **individual trace factor** is exactly \(v_r(\alpha^h-1)\). Taking the rational norm can hide two odd branch valuations.

At a hit \(y\equiv\alpha\bmod r\), put \(N=r-\chi\), the ambient torus order. Distinct reduced roots give \(v_r(W)=v_r(y-\alpha)\), with valuation normalized by \(v_r(r)=1\). Raising \(y,\alpha\) to \(N\) preserves that difference valuation since \(r\nmid N\). Therefore
\[
v_r(W)=1
\quad\Longleftrightarrow\quad
2n\,\frac{\gamma^N-1}{r}
\ne
\frac Nh\,\frac{\alpha^h-1}{r}\pmod r.
\]
The two defects on the right and left are fixed native-order reads. This gives a necessary index congruence for an even lift, without evaluating the full remainder. It also gives a permanent branch veto if the base defect is zero and the root defect is nonzero.

### Protected cutoff

Use the exact progression
\[
t\equiv1239686522353104400602152
\pmod{1736341487280386939320759}.
\]
It keeps \(W\equiv1224\cdot1621\bmod1621^2\), \(W\equiv2240\bmod10079\), and \(W\equiv73016\cdot161263^2\bmod161263^3\).

At \(r=20278919\), all four roots hit with order \(h=457\cdot2017=921769\), and \(N=22h\). The two values of \(\Psi_h(s_\pm)/r\bmod r\) are \(2398560,2715625\), so each trace factor has exact valuation one. If \(t_f\) is the least protected representative of phase \(f\bmod h\), the first possible even lift on \(t=t_f+(B_0h)k\) is:

| Phase \(f\) | First \(k\) | \(W/r^2\bmod r\) there |
|---:|---:|---:|
| 680425 | 18461416 | 8693711 |
| 911477 | 10815610 | 11801821 |
| 428206 | 7728411 | 11241814 |
| 659258 | 82605 | 5601000 |

The last column checks the next digit directly. The smallest \(t\) comes from phase \(659258\), and its valuation is exactly two. The cutoff is sharp for this one-prime obstruction. It leaves \(r\)-unit phases and other inert valuations at the repair point open.


### Independent replay and scope

`python3 -B verify.py` verifies the four exact roots, prime/order factors, each individual trace defect and every first even lift, preserving the historical original e=73 modular fixture. The cutoff is for nonnegative t and actual r-hits on one protected progression. It does not exclude unit phases or imply a tenth integer.
