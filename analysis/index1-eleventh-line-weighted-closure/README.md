# Joint weighted eleventh-layer closure of the surviving native line

**All eleven mod-\(1331\) parents on the \(a=5\) line first fail at \(11^{11}\).** I assembled and checked an original-coordinate root modulo \(11^{10}\) in every parent. A joint weighted coefficient certificate excludes all eleventh-layer roots, including both the simple and double transverse branches. It uses 106 evaluations of the original unit graph.

### Scope and proof

Set \(p=11\). In catalog index 1, twist \(1\), gauge \(x_2=1\), the eleven parents are the original graph at
\[
h=(3139,6292,1009,1001,2585)+p^2 bE+p^3u,\qquad
E=(7,4,0,1,0),\quad 0\le b<11,
\]
reduced modulo \(p^3\) to specify each parent. Here \(h=(x_{27},\ldots,x_{31})\), with zero-based indices. The \(x_{30}\) residues distinguish the eleven parents. The higher carries use the displayed integer chart.

Write
\[
u_0=(X,Y,0,0,0)+rK+sE+tW,\quad
K=(2,7,1,0,0),\quad W=(1,1,0,0,1).
\]
The leading head equations force \(Y=2X+9-b\) in the field. Put \(z=X+r+7t+8b\). On that line the original graph gives
\[
F_{15}\equiv p^7\bigl(4z^2-(Y+1)^2\bigr)\pmod{p^8},
\qquad
F_{29}\equiv p^9 z^3\pmod{p^{10}}.
\]
Thus a tenth-layer root must have \(z=0\) and \(Y=10\). Its first-digit class can be represented by
\[
u_*(b,r,s)=(6+6b,10,0,0,0)+rK+sE+(3r+7+9b)W.
\]
Both affine expressions in this representative are kept unreduced.

The joint certificate gives two identities on \(u=u_*+pv\). With \(\rho=r+2b\) and \(\lambda=x+5y-4R-27S-6T\) for \(v=(x,y,R,S,T)\), they are
\[
\begin{aligned}
F_{15}/p^8 &\equiv 8\lambda^2+\beta\lambda+\gamma \pmod p,
& \beta^2-32\gamma &\equiv \rho^2+7\pmod p,\\
(F_{28},F_{29},F_{30},F_{31})
&\equiv p^{10}(-\rho^3,0,0,0)\pmod{p^{11}}.
\end{aligned}
\]
So the earlier \(b=0\) carry transfers after the shift \(r\mapsto r+2b\). The row-28 carry forces \(\rho=0\), where the ninth-layer discriminant is the nonsquare \(7\). This excludes every eleventh-layer root across the line. In each \(b\)-parent, simple transverse roots have \(\rho\in\{3,4,7,8\}\) and double roots have \(\rho\in\{2,9\}\). Both sets have nonzero row-28 carry.

For the coefficient proof, the graph has integral Taylor coefficients because its 27-row pivot is a unit. At precision \(p^{11}\) the raw packet retains only monomials of weight at most ten, with weights \(2\) for \(b\) and \(3\) for each coordinate of \(u\). After the singular substitution the weights are \(2,3,3,4,4,4,4,4\) on \((b,r,s,v)\). The 112 nodes in that lower set certify the tail identity. The 57 nodes through weight eight certify the divided ninth gate. In that gate, \(\beta\) has weight at most four because its extraction uses terms with a \(v\)-factor, so the discriminant check also lies within weight eight. All Newton factorials used here are units. The extra checks evaluate the reconstructed packet, with no higher-digit grid.

### New native controls and replay

For \(b=1\), the verifier produces a simple tenth-layer root with \(u=(2552,7890,1123,0,19)\) and a double one with \(u=(2811,9266,1309,0,93)\). Their eleventh-layer row-28 carries are \(6\) and \(3\). It reconstructs all 32 coordinates and checks the full original next-digit system for both. The other ten \(b\)-values each get a simple tenth-layer control as well.

Run `python3 -B verify.py layer10.py FROZEN_DIR`, where `layer10.py` is the [pinned #584 predecessor replay](https://github.com/Samsen879/a303656/blob/edb508f1e11e4068ef462613ed868d26f4b3e0ab/analysis/index1-survivor-tenth-cubic-veto/verify.py). Its isolated namespace supplies the original graph and checks the frozen source digests. [Pinned evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
