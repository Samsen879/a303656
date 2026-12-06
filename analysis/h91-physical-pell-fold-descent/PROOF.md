**The signed Pell factors admit an exact modular descent that preserves full prime-power depths.** On a supplied modulus it recovers all nonempty physical order labels without factoring the modulus. For the two literal full-top blocks, I also proved
\[
\log_2\Delta_5<188\varphi(d),\qquad
\log_2(\Delta_5\Delta_{25})<468\varphi(d).
\]
These are bounds on the actual capped integers. Neither block has been evaluated globally, and \(H_B\) remains unknown.

### Exact descent and its limit

Keep the frozen \(E,S\), with \(g=\gcd(E,S)\), \(d=S/(657\cdot275g)\), \(H=5215595d\), and \(Q=10368\). Write
\[
V=D_{1728H}(38)-1,\qquad
P_t=\Psi_{Qt}(38),\qquad
U_j=D_{1728j}(38)-1=\prod_{t\mid j}P_t.
\]
Here \(\Psi_s\) is the real primitive cyclotomic polynomial. The verified guard \(\gcd(V,6H)=1\) makes the factors \(P_t\) pairwise coprime. A prime in \(P_t\) sees the exact order \(Qt\) of \(\lambda=19+6\sqrt{10}\) and has its full original valuation \(v_p(V)\) there.

Fix a target label \(t_0\mid H\) and any positive fold \(b\). Set
\[
s=\frac{Qt_0}{\gcd(Qt_0,b)},\qquad
a=\gcd(H,b),\qquad r=\frac{t_0}{\gcd(t_0,a)},\qquad u=ra.
\]
Use \(C_s=\Psi_s\) for \(s>2\), \(C_1(X)=X-2\), and \(C_2(X)=X+2\). Then
\[
\boxed{\gcd\!\bigl(V,C_s(D_b(38))\bigr)=\prod_{\substack{t\mid u\\r\mid t}}P_t.}
\]
Indeed, the folded order at \(P_t\) is \(Qt/\gcd(Qt,b)\). Since \(H\) is squarefree and coprime to \(Q\), it equals \(s\) exactly when \(r\mid t\mid u\). At a matching prime, LTE gives raw depth \(v_p(V)+v_p(b)\) for \(s>2\). At \(s=1,2\) the trace defect is a unit times a square, so the raw depth doubles. Clipping at \(V\) restores exactly the original cap in all cases, including \(p\mid b\).

On a supplied modulus \(M\), compute \(G=\gcd(M,U_u)\) and return
\[
G\big/\gcd\!\left(G,\prod_{q\mid r}U_{u/q}\right).
\]
All \(U\)-reads use modular Dickson powering. To recover every physical label present in \(\gcd(M,V)\), split the current subproducts by \(\gcd(\cdot,U_{H/q})\) for each \(q\mid H\). With \(K\) nonempty labels this takes \(O(K\,\omega(H))\) integer gcds after the modular reads. The exact assigned spectral orders \(m(9d)\) and \(11(9d)\) can then be intersected with these physical caps using the original spectral deletion test.

**Folding does not supply a smaller expanded covering integer.** For any \(b\), every integral polynomial \(C\) vanishing on the folded primitive \(Qd\)-trace satisfies \(\Psi_{Qd}(X)\mid C(D_b(X))\). Hence every nonzero expanded value \(C(D_b(38))\) is divisible by \(P_d\), whose bit length exceeds \(2^{766}\). Even \(b=d/13\), which lowers the cyclotomic polynomial to degree 20,736, meets this floor. The obstruction applies to materialized folded annihilators. Modular evaluation on an independently supplied modulus remains inexpensive.

For the mass bounds, \(\Delta_5\) and \(\Delta_{25}\) are coprime by their exact assigned 5-orders. Their product divides \(\operatorname{Res}(F,\Psi_{99d})\), and \(\Delta_5\) also divides \(\operatorname{Res}(F,\Psi_{45d})\), where \(F(T)=T^2+356T+49284\). The outer reciprocal root satisfies \(221<|\alpha|<49063/221<2^{7.795}\). The cyclotomic Möbius product bounds the error in \(\log_2|\operatorname{Res}(F,\Psi_n)|-\varphi(n)\log_2|\alpha|\) by less than one bit. Using \(\varphi(45d)=24\varphi(d)\) and \(\varphi(99d)=60\varphi(d)\) gives the stated bounds. 



Portable root replay: python3 -B physical.py (uses rank8.py from the same directory). The checks recover both actual labels at depth one from the squared composite operand, recover the two distinct common-target folded intersections, and replay the assigned native rank-eight selector. The two literal global blocks remain unevaluated.
