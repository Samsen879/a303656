# Two independent endpoints near the native Gap-24 matching cut

The native two-row cancellation is stable **along one curve of real cuts** and breaks at a linear rate off that curve. This holds for the original reflected lags \(B_0\pm r\), assigned anchors, and identical adverse Brun products in each phase separately. In particular, both a common translation of the cuts and a midpoint-preserving shift break the cancellation.

### Two independent cut displacements

Let \(g_1,g_2\) be the native norm gaps, with
\[
H/8<g_1<g_2<H/2,\qquad g_2-g_1>H/8.
\]
Write \(N(s,g)\) for the literal small-\(t\) pair kernel of two intervals sharing an endpoint and having lengths \(s,s+g\). Its integral kernel is
\[
k_H(x)=\frac{\sin(\pi x/(2H))}{\pi x},\qquad k_H(0)=\frac1{2H}.
\]
At the matching cut \(J_*=[U_*,V_*]\), the first pair is lower-clipped with \(s_1=H/2\) and the second is upper-clipped with \(s_2=s_*\). Here \(N(H/2,g_1)=N(s_*,g_2)\).

Put \(\rho=1/8192\). For independent displacements \(|u|,|v|\le\rho H\), the original clipping branches persist, and the exact difference of the two selected signed lag coefficients is
\[
\mathcal D(u,v)=\frac{c}{\Delta_*+v-u}
 \big[N(s_*+v,g_2)-N(H/2-u,g_1)\big],
\qquad c=-3w_{41}w_{73},\quad \Delta_*=V_*-U_* .
\]
Indeed \(H/4<s_*<H/2-H/40\). The upper margin follows from the kernel difference at \(H/2\), which exceeds \(H/(16\pi)\), and \(N_s\le3/4\). These margins keep both physical clips active throughout the rectangle, with the opposite cuts still beyond the pair supports.

### Quantitative stability and instability

Let \(F(s)=\int_0^s k_H(x)\,dx\) and \(S=N_s\). Direct differentiation gives
\[
S(s,g)=F(s)+F(s+g),\qquad N_g=F(s+g)-F(g).
\]
Throughout the displacement rectangle, both values of \(S\) are between \(1/8\) and \(1\). The sharper fact needed for midpoint-preserving shifts is
\[
S(s_*+v,g_2)-S(H/2-u,g_1)>\frac1{4096}.
\]

To see this, follow the constant-\(N\) curve \(s=s(g)\) from \(g_1\) to \(g_2\). Its derivative satisfies
\[
\frac{dS}{dg}
=\frac{k_H(s+g)[F(s)+F(g)]-k_H(s)[F(s+g)-F(g)]}{S}.
\]
On that curve \(s,g\le H/2\). Monotonicity gives \(F(s+g)-F(g)\le F(s)\). Using \(|k_H'(x)|\le\pi^2 x/(24H^3)\), the numerator is bounded below by
\[
\frac{g}{H^2}\left(\frac{\sqrt2}{\pi^2}-\frac{\pi^2}{96}\right)
>\frac{g}{30H^2}.
\]
Since \(S\le1\), integration gives \(S(s_*,g_2)-S(H/2,g_1)>1/1920\). The two displacements change this difference by at most \(2\rho\), because \(N_{ss}=k_H(s)+k_H(s+g)\le1/H\).

Consequently, the zero set in the rectangle is one graph \(v=v_*(u)\), with
\[
-1+\frac1{4096}\le v_*'(u)\le-\frac18.
\]
For each \(u\), its root lies between \(0\) and \(-u\). The signed residual is comparable to the distance from that graph:
\[
\frac{|c|\,|v-v_*(u)|}{8(\Delta_*+v-u)}
\le |\mathcal D(u,v)|
\le \frac{|c|\,|v-v_*(u)|}{\Delta_*+v-u}.
\]
In particular, for \(0<|\tau|\le\rho H\),
\[
|\mathcal D(\tau,\tau)|\ge\frac{|c|\,|\tau|}{4\Delta_*},
\qquad
|\mathcal D(\tau,-\tau)|\ge
\frac{|c|\,|\tau|}{4096(\Delta_*+2\rho H)}.
\]
These are bounds on the signed common-start mean. The selected pairs retain disjoint live-start supports.

## Offline replay

Stage the files in `INPUTS.txt` preserving their local listed paths. Keep the #3492 verifier at `two_row.py` in the input directory. From that directory run `python3 -I -B /path/to/replay.py`. Expected output ends with PASS phase 73 and PASS phase 181. The checker uses exact rational bounds on alternating sinc moments, not floating-point integration.
