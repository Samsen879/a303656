**The original three labels admit an exact depth-one integer construction with all six native marks.** It gives three integer two-square representations at one common target \(n>H\). The explicit direction lies outside \(H<n\le2H\). In fact, the ordinary window is impossible in this chart for every \(|s|<2^{100}\), regardless of depth or cofactor.

### Exact depth-one construction

Use the original \(H,h_1,h_2,G,\nu\) defined in the replay. Put \(g=5^\nu\), \(\delta=(H-h_1)/G\), \(T=(h_1-h_2)/G\), and fix
\[
\begin{aligned}
p&=2g,& s&=26669166643202,\\
L&=1788516364032,& k_0&=769306685184.
\end{aligned}
\]
Here \(A=1+s^2=5B\) with \(B\equiv1\pmod5\). In particular \(s+\sqrt{5B}\) is the fundamental negative-Pell unit with coefficient \(1\), so this direction uses a permitted coefficient at depth one.

Set \(F(k)=\delta+Tk+A k(k-1)\). Define \(k\) by the two exact congruences
\[
k\equiv k_0\pmod L,\qquad F(k)\equiv12\cdot5^{\nu-1}\pmod{5^\nu}.
\]
The second congruence specifies one residue. Indeed, \(F(k)\equiv4k\pmod5\) and \(F'(k)\equiv4\pmod5\) for every \(k\), so each successive digit is uniquely determined. The first congruence imposes the six original reads. It also gives \(4\mid F(k)\) and \(T-A\) even. Thus the congruences define actual integers without materializing \(5^\nu\).

For any such \(k\), put
\[
E=\frac{F(k)}{4\cdot5^{\nu-1}},\qquad q=\frac{2E}{5},\qquad
V=\frac{q-p}{2},\quad Y=p+V-ks,\quad X=\frac{T-A}{2}-sY .
\]
Then \(pq=F(k)\) exactly and \(E\equiv3\pmod5\), so \(q\) has denominator exactly \(5\). To check the pole cancellation, write \(c=(T-A)/2\) and \(Y=y_0+E/5\) with \(y_0\in\mathbb Z\). The only part of \(X^2+Y^2\) that can be nonintegral is
\[
\frac{E(BE-2cs)}5 .
\]
It is integral because \(B\equiv1,\ c\equiv2,\ s\equiv2,\ E\equiv3\pmod5\). In contrast, replacing \(k\) by \(k+2L5^{\nu-1}\) preserves the six finite reads and the exact pole depth, but changes \(E\) to \(2\bmod5\). The normalized squared norm then has denominator \(5\).

The three coordinate pairs are \((X+k,V),(X,Y),(X+1,Y+s)\). Their squared norms differ successively by \(\delta,T\), using \(pq=F(k)\) and \(X+sY=c\). For any of the pairs write it as \((u/5,v/5)\). We have \(u\equiv-2v\pmod5\) and \(25\mid u^2+v^2\). Writing \(u=-2v+5w\) gives \(v\equiv4w\pmod5\), hence
\[
\left(\frac{3u-4v}{25},\,\frac{4u+3v}{25}\right)\in\mathbb Z^2.
\]
This rotation preserves the norm. For each resulting pair \((x,y)\), the integer pair \(6P(x+y,x-y)\) has squared norm \(G(x^2+y^2)\). These are three integer coordinate certificates at the same target
\[
n=H+G\big((X+k)^2+V^2\big)>H.
\]
Strict positivity follows from \(V\notin\mathbb Z\). The normalized target \((n-H)/G\) has residues \((16,2,0,73,0,0)\) at \((64,27,103,127,131,151)\).

### What ordinary height still requires

Let \(R=\sqrt{H/G}\). If \(H<n\le2H\), Cauchy–Schwarz applied to \(X+sY=(T-A)/2\) yields
\[
T\le A+2\sqrt{2A}\,R.
\]
For the native constants, \(h_2<3^{K+U}/2\), \(K+U>4C/5\), and \(\sqrt H<2\cdot5^{C/2}\). Hence
\[
\frac{T}{R}>\frac{2^{C/10}}{4\sqrt G}>2^{263},
\]
using \(3^8/5^5>2\), \(G<2^{70}\), and \(C/10>300\). For \(|s|<2^{100}\), the right side of the necessary inequality divided by \(R\) is less than \(2^{203}\). This excludes the explicit direction and the entire stated slope range at ordinary height. The remaining large-slope part of depth one is unresolved.

### Standalone replay

The replay checks the native six reads and the arithmetic of both lift digits at small precisions. The unit derivative proves the lift at native precision.


Run `python -I -S check.py`. This supplements [#831](https://github.com/Samsen879/a303656/pull/831), which already proves unrestricted-height existence. The new data are a fixed explicit marked depth-one direction, the exact lift residue and a contrasting failed lift on the same finite address. It provides no ordinary-height witness.
