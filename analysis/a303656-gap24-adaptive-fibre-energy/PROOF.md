# Exceptional roots and an all-basis obstruction in the native Legendre second moment

Use the original phases 73 and 181 modulo 216 separately, with \(m=3\bmod5\). The native high top is \(a=(Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=|a|^2\in[X/10^6,X/1000]\), and \(R=(z,w)\) satisfies \(\det(a,R)=Qw-uz=6\). Put \(B=(-w,z)\). The actual marked leg \(v_i\) is one of \(a+B,a-B\), of norms \(m,m+24\). Keep the nonzero own split marks and distinct private anchors \(q,p\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\). Privacy means each prime misses both norms of the other address. The exact fixed sign is
\[
 s_{ij}=\chi_q(\det(v_i,v_j))\chi_p(\det(v_i,v_j)),
\]
with the prescribed Legendre characters. Retain the original weights \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\) and supports
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty),\quad
 H=CX^{2/3},\quad J=[U,V]\subset[X/3,X].
\]
Use the previous real start range \((\log\log X)X^{17/20}\le\Delta=V-U\le X^{7/8}\). Define \(L=1+\log X,\ W=1+\log L,\ f_i=w_i1_{I_i}\), \(F=\sum_i f_i\), \(F_q=\sum_{q_i=q}f_i\) and \(\mu=\mathbb E_J F\asymp H/L^2\). The pinned divided-form short count gives
\[
 \sup_{Z\in J} F_q(Z)\ll HW/(qL),\qquad
 \sup_{Z\in J}F(Z)\ll\mu W.
 \tag{1}
\]
We may use the same positive majorants after any of the individual or pair prunings.

For any retained ordered mask \(M\), set \(g_i(Z')=\sum_jM(i,j)s_{ij}f_j(Z')\), \(\bar g_i=\mathbb E_Jg_i\), and define the exact energy
\[
 \mathcal E(M)=\frac1\Delta\int_J\sum_i f_i(Z)
                         |g_i(Z)-\bar g_i|^2\,dZ.
 \tag{2}
\]
All integrations use the literal real starts. The squared norm in (2) bounds the centered fixed-character sum by \((\mu\mathcal E(M))^{1/2}\). The following reductions hold for arbitrary submasks of the stated exceptions.

## 1. Reverse the exceptional-root sum before charging the square

In the canonical fixed-\((u_j,w_j)\) completion the source-anchor slope of the partner split coordinate can be bad only if \(q\mid P_j\), where
\[
 P_j=u_j(u_j^2+w_j^2).
\]
Indeed \(u_j\) is the denominator of \(\kappa=w_j/u_j\) and the slope \(1\pm\varepsilon_i\omega_q\kappa\) vanishes only if \(u_j^2+w_j^2=0\bmod q\). If \(q\mid u_j\), the first factor records the missing denominator. This charge works on the entire native angular range. It applies to any nonzero integer invariant \(P_j=X^{O(1)}\) of the actual target entry, independent of \(q\). The analogous reversed assertion holds when the partner anchor \(p\) divides a nonzero source invariant \(P_i=X^{O(1)}\) independent of \(p\).

For the first direction put \(B_i(Z')=\sum_{j:q_i\mid P_j}f_j(Z')\). Each \(P_j\) has \(O_b(1)\) divisors in the anchor dyad. Reverse the order without loosening either time cut:
\[
 \sum_i f_i(Z) B_i(Z')
 \le \sum_jf_j(Z')\sum_{q\mid P_j} F_q(Z)
 \ll \mu L W X^{-b} F(Z').
 \tag{3}
\]
This holds for every two real starts, and permits arbitrary restrictions on the charged pairs since the quantities are positive. The opposite direction interchanges \(Z,Z'\) in the resulting upper bound. The energy under the exception mask obeys
\[
 \mathcal E(M_{\rm exc})\ll \mu^3 L W^2 X^{-b}. \tag{4}
\]
To see this, \(|g_i(Z)-\bar g_i|\le B_i(Z)+\mathbb E_{Z'}B_i(Z')\le 2\sup F\). Bound the square by this last supremum times the first positive bound, apply (3) on the real diagonal and independently, and use \(\mathbb E F=\mu\). The proof places no sign assumption on any exceptional fibre. In particular a private nonzero phase can be constant on that entire fibre.

## 2. Only distinct partner anchors can contribute at critical scale

Write \(g_i=\sum_p g_{i,p}\) using the actual partner anchor. For \(h_{i,p}=g_{i,p}-\mathbb E_J g_{i,p}\), regardless of all other pair tests,
\[
 |h_{i,p}(Z)|\le F_p(Z)+\mathbb E_J F_p,\qquad
 \sum_p |h_{i,p}(Z)|\le F(Z)+\mu .
\]
The repeated-partner-anchor contribution of the *centered* square is consequently
\[
 \frac1\Delta\int_J\sum_i f_i(Z)\sum_p |h_{i,p}(Z)|^2\,dZ
 \ll \mu^3 L W^2X^{-b}. \tag{5}
\]
Use (1) with \(|h_{i,p}|^2\le 2\max_p\sup F_p\,|h_{i,p}|\), then \(\mathbb E F^2\le\mu\sup F\). Thus the surviving energy expression is a signed cross term over three distinct anchors \(q,p,p'\), with both independent-start subtractions performed inside the product. This reduction includes repeated numerical shifts or rows at any anchor as originally labelled. It uses no assumed independence of the two partners. The cross term itself remains to be bounded.

## 3. An arbitrary rational basis still gives short progressions on almost all mass

Let \(v\in\mathbb Z^2\) be any primitive nonzero axis, including axes chosen separately for each partner and source. Choose \(v'\) with \(\det(v,v')=1\) and write \(a=r v+d v'\), \(R=t v+e v'\). The affine fibre holds \((d,e)\) fixed and varies \(r,t\) subject to \(r e-d t=6\). This includes the previous fixed-\((u,w)\) fibres for \(v=(1,0)\). Additional native congruences and prime gates can only thin the fibre.

Suppose \(d\ne0\) and a real sharp \(H\)-window contains \(K\ge2\) admissible pivots in **one monotone interval** of the exact quadratic in that fibre. Then
\[
        |v||d|\ll \frac{H}{(K-1)\sqrt X}. \tag{6}
\]
Here and below constants are uniform in the axis. To prove this, \(\gcd(d,e)\mid6\) so the integer \(r\)-spacings are at least \(|d|/6\), and the longitudinal distance in \(s=v\cdot a/|v|\) is at least \(|v d|/6\). Write \(\kappa=e/d\); then \(R=\kappa a-(6/d)v\). With \(J_0(x,y)=(-y,x)\) the polynomial \(|a+J_0 R|^2=m\) equals
\[
 (1+\kappa^2)\left(s^2+(d/|v|)^2\right)
 -12\kappa |v|s/d+36|v|^2/d^2-12 ,
 \quad s_0=\frac{6\kappa |v|}{d(1+\kappa^2)}
 \tag{7}
\]
where \(s_0\) is its vertex. A piece of a sharp window on either side of a quadratic vertex has \(s\)-length at most \(\sqrt H\), since the leading coefficient is at least one. Two points give \(|v d|\le6\sqrt H\), hence \(|d|/|v|\le6\sqrt H\) and \(|v|/|d|\le6\sqrt H\). This and the top bound \(A\ge10^{-6}X\) give \(|s|\gg\sqrt X\) at both points, while \(|s_0|\le3|v/d|=O(\sqrt H)=o(\sqrt X)\). On the intervening segment of that monotone interval, the derivative \(2(1+\kappa^2)(s-s_0)\) therefore has magnitude \(\gg\sqrt X\). The distance between the two extreme admissible pivots is \(O(H/\sqrt X)\); between \(K\) points it is at least \((K-1)|v d|/6\). This proves (6) with both endpoint inclusions left as given. In particular it holds on each of the at most two index intervals to which a one-dimensional completion applies. If \(d=0\), primitivity gives \(a=\pm v\) and fixes \(r=\pm1\); the only varying \(R\)'s differ by multiples of \(a\). There is one such bottom on the retained one-bottom pool. Even before that pruning, the step in the quadratic variable is \(|a|\gg\sqrt H\), so each monotone interval contains at most one sharp hit for large \(X\).

For \(D\ge1\) let \(\mathcal U(D)\) be the set of native tops admitting **some** primitive axis with \(1\le|\det(v,a)|\le D/|v|\). A direct lattice upper bound is
\[
 \#\mathcal U(D)\ll\sqrt X\,D\log(2D)
 \qquad (D\ll\sqrt X).
 \tag{8}
\]
For fixed \(v\) with \(|v|\le D\), count at most \(2D/|v|\) nonzero integers \(d\). For each, the integer solutions \(a\) are spaced by \(v\), so at most \(O(1+\sqrt X/|v|)=O(\sqrt X/|v|)\) lie in the chart. Summing \(|v|^{-2}\) over integer vectors of norm at most \(D\) gives \(O(\log(2D))\) by dyadic counting. Thus (8) counts a simultaneous union over arbitrary axes without charging a separate angle bound for each.

Let \(D_K=C_0H/((K-1)\sqrt X)\) with the fixed constant from (6); when \(D_K<1\) the union is empty. Given a top, actual \(R\)'s are spaced by \(a\) and have \(|R|\ll\sqrt X\) on the physical interval, so only \(O(1)\) distinct bottoms appear in \(J+[0,H]\). Each bottom has \(O_b(1)\) actual anchor labels since \(m(m+24)=X^{O(1)}\). With the original weights and \(|I_j|\le H\), the total first mass \(F_{\mathcal U(D_K)}\) satisfies
\[
 \mathbb E_J F_{\mathcal U(D_K)}
 \ll \frac{HW}{\Delta L}\sqrt X D_K\log(2D_K).
\]
For every ordered mask of partner entries in this union, the same \(L^\infty\)-times-\(L^1\) argument as above gives
\[
 \mathcal E(M_{\mathcal U(D_K)})\ll
 \mu^3 L W^3\,\frac{\sqrt X D_K\log(2D_K)}{\Delta}
 \ll \frac{\mu^3 L^2W^3}{K-1}\,\frac{X^{2/3}}{\Delta}.
 \tag{9}
\]
At the original \(\Delta\) the \(K=2\) estimate already saves a power. These are full-pool charges for the entire adaptive family, without a cap on the number of distinct chosen axes. The same first mass estimate times \(\sup F\) controls the positive sharp pair mass.

Consequently, outside a set of \(o(\mu^2)\) positive same-start mass, **every** primitive-axis completion has singleton monotone pieces, even before anchor filtering. On the true private sharp pool after the inherited positive prunings, \(\mathbb E F^2\ge\mu^2\) gives at least \((1-o(1))\mu^2\) mass of this kind. The conclusion concerns the completion that takes absolute values over the exact monotone pieces before summing different fibres. It is unchanged if the basis is allowed to vary after seeing the source or partner. Joining the two monotone branches before absolute values can at most couple two singleton terms per fibre outside the union; (6) gives no sign rule for them. Signed identities coupling different fibres, or an estimate after averaging real starts first, remain possible.

## 4. The same obstruction after independent-start centering

Take \(D_*=X^{5/24}\) and delete \(\mathcal U(D_*)\). The proof of (9) for a general \(D\) shows that this deletion has centered energy
\(O(\mu^3 L^2W^3 X^{17/24}/\Delta)=o(\mu^3)\) and positive sharp mass \(o(\mu^2)\). Keep the full private pool otherwise with its inherited positive prunings. For each source, partition the remaining partners into any fixed cells, each contained in a monotone affine fibre of any primitive basis and in one actual partner anchor. Cells can depend on the source or on the rows, and are fixed as the start is integrated. Write \(g_{i,C}\) for the exact signed cell mass. For each real \(Z\) an active cell contains one row, by (6) and the choice of \(D_*\). 

The cell's independent mean is uniformly \(o(1/L)\). For \(d\ne0\), apply the proof of (6) to the norm range \(J+[0,H]\), of length \(\Delta+H\ll X^{7/8}\). The surrogate \(\sqrt{\Delta+H}\) is still \(o(\sqrt X)\), so the same derivative argument works if the monotone interval contains at least two rows. Its count is \(O(1+(\Delta+H)/(|v d|\sqrt X))\), and \(|v d|>D_*\) for any row left in that cell. Each row contributes at most \(O(W H/(L\Delta))\) to the mean. Hence
\[
 |\mathbb E_J g_{i,C}|\ll \frac{W}{L}
     \left(\frac{H}{\Delta}+\frac{H}{D_*\sqrt X}\right)=o(1/L).
\]
For \(d=0\) the one-bottom pruning gives the same result directly. The originally retained Brun lower weight \(w_j\gg1/L\) now bounds the relative loss in every active singleton uniformly. Therefore, pointwise,
\[
 \sum_C |g_{i,C}(Z)-\mathbb E_J g_{i,C}|
 \ \ge\ (1-o(1))\sum_{j\ {\rm retained\ with}\ i} f_j(Z).
\]
The positive sharp pair mass on this pool is at least \((1-o(1))\mu^2\). Cauchy–Schwarz for the real positive source measure, of mass at most \(\mu\), shows that the absolute cell majorant for the **centered criterion itself** satisfies
\[
 \frac1\Delta\int_J\sum_i f_i(Z)
       \left(\sum_C |g_{i,C}(Z)-\mathbb E_J g_{i,C}|\right)^2\,dZ
       \ \ge\ (1-o(1))\mu^3 . \tag{10}
\]
Thus even absolute values *after* separate cell centering fail at the target scale. The quantifier in (10) covers the described fixed partitions and their original weights. It leaves open signed cross-cell aggregation, including coupling two monotone branches before taking an absolute value.

## 5. Exact remaining energy and controls

By the triangle inequality in the positive source \(L^2\) measure, deleting the union of the exceptional-root mask and the multi-pivot union changes \(\sqrt{\mathcal E}\) by at most the sum of the square roots of (4) and (9). After these deletions the unpriced expression, up to (5), is
\[
 \frac1\Delta\int_J\sum_i f_i(Z)
       \sum_{p\ne p'} h_{i,p}(Z)\overline{h_{i,p'}(Z)}\,dZ ,
 \qquad p,p'\ne q_i.
\]
Thus any \(o(\mu^3)\) upper bound for this expression proves the fixed Legendre–Legendre centered \(o(\mu^2)\) target. The estimate here accounts for the exceptional roots and repeated anchors and proves a full-scale obstruction to obtaining the remaining bound by absolute completion along even adaptively chosen rational axes. The signed distinct-anchor term and the separate unsigned Boolean threshold are open.

Run the adjacent Python replay with `python3 -I -B verify.py`. It tests real sharp atoms and actual Brun weights in both phases, an exceptional \(q\)-slope with constant private sign across an entire complete \(q\) packet, a multi-row native rational fibre, and a native large-irrational-direction obstruction uniform across candidate short rational axes, using an exact Pell invariant. The controls verify finite arithmetic. All uniform estimates are proved above.

Local source pins

- [Exact centered criterion and cross-ray completion](https://github.com/Samsen879/a303656/pull/3312) · 1a86e005884d85d09b85d5e396b36019e6c3ee8618afb487f0eb9f015bde20e9
- [True single-anchor short count and positive envelope](../a303656-gap24-private-anchor-phases/PROOF.md) · 4302914a8411f5255017fcf2bd1dad8e3b82ab8c233c87a054aa84d29a3a6c00
- [Positive sharp-pool prunings](../a303656-gap24-partial-crt-cells/PROOF.md) · 764960563db104c0bcadc4507854d5276b6c59235fffa605f62d69faef50e336
