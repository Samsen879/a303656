# Primitive displacement and the transverse consecutive-band term

Use the original \(73,181\bmod216\) Gap-24 pool, the literal real \(H=CX^{2/3}\) windows and start intervals \(J\subset[X/3,X]\) of length \(\Delta\ge C_BX^{5/6+b}L^{46/3}\), where \(L=1+\log X,\ \beta/2<b<\beta<1/87\). Keep the macroscopic canonical half-determinant origins \(c_*\sqrt X\le\|s_i\|\le\sqrt X\), the actual anchors, and original Brun weights. Write \(\rho_i=(Q_i,u_i)\), \(\tau_i=u_i/Q_i\), and \(\theta_i=\rho_i\cdot s_i/\|s_i\|^2\). Use \(h=H/X,\ M\asymp X^{1/6}\) and all consecutive bands \(|\theta_2-\theta_1-d(Z)-r h|\le h,\ 0\le r<M\). The argument below concerns only genuinely transverse pairs \(|\tau_2-\tau_1|>X^{-1/5}\).

For each pair write the actual integer top displacement as \(k=\rho_2-\rho_1=g p\) with \(g=\gcd(k_1,k_2)>0\) and \(p\) primitive. The new degree for the sector \(\|p\|\le R\) is
\[
 B(R)\ll_\varepsilon X^\varepsilon\big(R^2+X^{1/3}R+X^{5/12}\big).
 \tag{1}
\]
It holds for the entire consecutive band, uniform in its common shift and the true real start. This is a radial Jacobian count over primitive displacement directions, including their tangent configurations. No phase, weight or anchor relabeling, and no signed spectral estimate, enters it.

At \(R=X^{11/36}\), the absolute mixed mean of this transverse sector is \(O_\varepsilon(\mu^2 X^{-1/36+\varepsilon}L)\), where \(\mu=H/L^2\). At \(R=X^{1/4}\), its part of the **same-phase** transverse triangle is also negligible after multiplying by the original triangle and applying Cauchy, with bound \(O_\varepsilon(\mu^2 X^{-1/72+\varepsilon}L)\) at the mixed-term scale. The residual genuinely transverse pairs have large primitive displacement; the native controls below place actual original rows in that residual.

## 1. Radial displacement Jacobian, with tangent loss included

Fix a live first row and one possible translate \(j\) of the partner bottom \(2s+j\rho\). By the macroscopic quotient identities of #3390, the consecutive bands place the partner quotient in an interval of width \(O(Mh)\). The actual live condition \(Z<m_2\le Z+H\) then places \(A_2=\|\rho_2\|^2\) in a single interval \([A_*,A_*+O(S)]\), where \(S=H+XMh\asymp X^{5/6}\). This holds uniformly over the quotient center and start, since \(\theta\) remains bounded and bounded away from zero and the coefficient of \(\|s\|^2\) in the norm is \(\theta^2+(2+j\theta)^2\ge4/(1+j^2)\). There are only boundedly many actual \(j\)'s.

At the actual displacement \(\rho_2=\rho_1+gp\), the radial identity is exact:
\[
 A_2=\|p\|^2\left(g+\frac{\rho_1\cdot p}{\|p\|^2}\right)^2+A_\perp(p),
 \qquad
 A_\perp(p)=\frac{\det(\rho_1,p)^2}{\|p\|^2}.
 \tag{2}
\]
Put \(D_p=\max(S,|A_*-A_\perp(p)|)\). If the interval meets the quadratic line, it restricts \(g\) to at most two real intervals of total length \(O(S/(\|p\|\sqrt{D_p}))\). When the vertex is inside or within \(O(S)\) of the radial band this is the square-root bound. Otherwise it follows by subtraction of the two square roots. Thus there are \(O(1+S/(\|p\|\sqrt{D_p}))\) integer \(g\)'s. The exact original congruence and determinant tests only reduce the count.

For a dyadic primitive shell \(\|p\|\asymp T\), the directions of its rays in an angular interval of length \(\lambda\) number \(O(1+T^2\lambda)\). Indeed two distinct primitive rays in a half-plane have nonzero integer determinant, so their angular spacing is \(\gg T^{-2}\); opposite signs can be separated into two half-planes. For \(Y\ge S\), the condition \(|A_*-A_\perp(p)|\le O(Y)\) is a bounded union of angular intervals of total length \(O(\min(1,\sqrt{Y/X}))\), uniformly in \(A_*\). This is the uniform sublevel bound for \(A_\perp=A_1\sin^2(\arg p-\arg\rho_1)\), with the square root covering its stationary endpoints. Summing over dyadic \(Y\) beginning at \(S\), the length part of the \(g\)-count on this shell is
\[
 \ll \sum_Y \frac{S}{T\sqrt Y}\big(1+T^2\sqrt{Y/X}\big)
 \ll \sqrt S/T+TS(1+\log X)/\sqrt X .
\]
The integer \(+1\) term costs \(O(T^2)\). Summing shells proves \(O(R^2+RS(1+\log X)/\sqrt X+\sqrt S)\). For a fixed top, the bounded set of original translate integers already used in the argument supplies only O(1) candidate bottoms; each has O_b(1) true anchor labels. No nonzero radial derivative for the bottom coordinate is needed. This proves (1), with no change to either physical endpoint. All counts used for degree are upper containing sets; the actual integrals still use \(J\cap[m-H,m)\cap[a_0+H,\infty)\).

The same degree bound holds from the other side, since reversing the pair only reverses the common quotient shift and the consecutive offsets and changes \(p\) to \(-p\). Therefore \(2w_iw_j\le w_i^2+w_j^2\), the bounded adverse coefficients \(1,1,-3\), and the original squared-weight mean \(O(H/L^3)\) give absolute mixed mean \(O(B(R)H/L^3)\). Bands overlap with bounded multiplicity only. At \(R=X^{11/36}\) the exponent of (1) is \(23/36\).

For the same-phase correlation table \(\gamma(\ell)\) in the consecutive-band argument use the actual \(\theta\) cells of width \(h\), normalized by \(\mu^2\). Let \(\gamma_{R,\mathrm{trans}}(\ell)\) retain \(\|p\|\le R\) and the transverse predicate. Since \(|\ell|<M\) implies quotient width \((M+1)h\), the same degree proof gives
\[
 \sum_{0<|\ell|<M}(M-|\ell|)\gamma_{R,\mathrm{trans}}(\ell)
       \ll_\varepsilon M (L/H)B(R).
 \tag{3}
\]
For \(R=X^{1/4}\), \(B(R)\ll X^{7/12+\varepsilon}\). Use the original other-phase cell energy factor \(\eta=X^{-1/9+\varepsilon}L\); the normalized Cauchy cost of (3) is \(\big(\eta\,M (L/H)B(R)\big)^{1/2}\ll X^{-1/72+\varepsilon}L\). More generally the restricted triangle is negligible for \(R\le X^{5/18-\delta}\) with fixed \(\delta>0\). This addresses high repeated lags without assuming independence of original anchors.

## 2. Exact transverse arithmetic after the radius split

Write \(s_i\) for the primitive half-determinant origins. Set \(d=\det(\rho_1,p)\ne0,\ E=\det(p,s_1),\ \ell=\det(p,s_2-s_1)\). Choose an integral \(q_0\) with \(\det(p,q_0)=1\). For integers \(x,y\),
\[
 \rho_1=x p-dq_0,\qquad s_1=y p+E q_0,\qquad xE+dy=3 .
\]
Then \(\rho_2=(x+g)p-dq_0\) and the second origin has \(q_0\)-coefficient \(E+\ell\). Its determinant equation is exactly
\[
 (x+g)(E+\ell)\equiv3\pmod{|d|},\qquad \gcd(x+g,d)=1.
 \tag{4}
\]
The congruence is also sufficient to make the \(p\)-coefficient of \(s_2\) integral; it does not by itself give the physical or phase cuts. In the macroscopic chart let \(r_i=(\rho_i\cdot s_i)/A_i=1/\theta_i+O(X^{-2})\). Using \(s_i=r_i\rho_i+3J_0\rho_i/A_i\), where \(J_0(x,y)=(-y,x)\), gives the exact longitudinal conversion
\[
 g\ell=gd(r_1-r_2)+6-3(\rho_1\cdot\rho_2)(A_1^{-1}+A_2^{-1}).
\]
Hence \(\ell=d(1/\theta_1-1/\theta_2)+O(1/g)\). The literal consecutive quotient interval therefore restricts the hyperbola coordinate \(\ell\), for a fixed source and \(p\), to a real interval of length \(O(|d|Mh+1)\). The two true physical cuts and the genuine anchor gates still apply.

An exact rank-one displacement \(\det(\rho_2-\rho_1,s_2-s_1)=0\) means \(\ell=0\). Then (4) and \(xE+dy=3\) give \(d\mid gE\) and hence \(d\mid3g\). Consequently
\[
 |\det(\rho_1,\rho_2)|=g|d|\le3g^2.
\]
Transversality in the actual direction ratios gives \(|\det(\rho_1,\rho_2)|=Q_1Q_2|\tau_2-\tau_1|\gg X^{4/5}\); also \(\|gp\|\ll\sqrt X\). Thus \(\|p\|\ll X^{1/10}\). All exact rank-one transverse terms are in the sector already paid by (3). The remaining large-primitive part has \(\ell\ne0\); treating it as a rank-one block would lose genuine original rows.

## 3. Native large-primitive remainder at the same start

Use three equal-norm directions built from Gaussian integer factors
\[
 f=(296866,24705),\quad g_0=(11746,295569),\quad e=(297751,-482114),\qquad
 (h_1,h_2,h_3)=(f g_0 e,\overline f g_0 e,f\overline{g_0}e).
\]
They are primitive and have the original pencil classes
\[
 h_i\equiv6(1,1)+(6k_i-1)(659,656)\pmod{6480},
 \qquad (k_1,k_2,k_3)=(405,0,432).
\]
Their first two directions are in the positive wedge and the third points into its negative. For each choose \(\rho_{i,0}\equiv(659,656)\bmod6480\) with \(\det(\rho_{i,0},h_i)=18\) and put \(s_{i,0}=(h_i+\rho_{i,0})/6\). Use the original bottom \(2s_i+216\rho_i\) with
\[
 \rho_i=\rho_{i,0}+6 t_i h_i,\quad s_i=s_{i,0}+ t_i h_i,\qquad
 t_1=t_2=t,\quad t_3=-t,\quad t\equiv0\bmod1080.
\]
These are native \((73,0),(181,0),(181,3)\) pencils. They have the same leading squared norm in \(t\), and their differences are \(O(\sqrt X)\) at the original scale. On each there are generic true split-anchor roots in the actual \(t/1080\) parameter, by the equal-norm pencil discriminant formula of #3386; the sign change of \(t\) does not change its root count. Distinct anchors combine by CRT, and \(H/\sqrt X\gg X^{3b}\) supplies such rows in the same centered slice of every sufficiently large real \(H\)-window in the start band. The replay uses three concrete true anchors from the pinned dyad. The original \(1,1,-3\) coefficients distinguish the two positive rows and the adverse one.

For the two phase-\(181\) pencils, the quotients approach 6 from opposite sides at distance \(O(X^{-1/2})=o(h)\). The direction ratios have distinct limits and give genuinely transverse pairs. In the grid starting at 6 the quotients are in adjacent cells. The actual top difference is \(C+tB\), where \(C,B\in\mathbb Z^2\) are fixed and \(\det(C,B)\ne0\) in the replay bases. Hence \(\gcd(C+tB)\mid|\det(C,B)|\) and its primitive part has size \(\asymp\sqrt X\), outside every radius paid above. The same distinction holds for the cross-phase pairs. These are literal common-window contributions, not positive surrogates for the adverse terms.

For \(\ell_{\rm grid}=1\) the ordered transverse same-phase weighted pair contributes the exact triangular factor \(M-1\), times its two original weights and actual physical overlap length. In fact, on the two phase-\(181\) pencils alone, sum their positive absolute products over two distinct generic anchors in disjoint halves of the original dyad. The common real window provides \(\gg H/(\sqrt X\,q q')\) common parameter values for each anchor pair, and the original weight product is \(\gg L^{-2}\), so these very adjacent-cell, large-primitive contributions have total live weight \(\gg H/(\sqrt X L^4)\) uniformly in the original real start. This is an actual sub-sum of the unselected pool; the signed residue coefficient on this adverse product is \(-3\). This shows the remaining term contains genuinely transverse, non-rank-one pairs even at an adjacent grid difference. The sub-sum does not establish critical-scale mass for the whole residual. The unproved part is the triangular correlation over transverse large primitive displacement with \(\det(\rho_2-\rho_1,s_2-s_1)\ne0\); (4) gives its exact integer condition without changing the windows. None of these estimates is an every-\(H\) Boolean assertion, or an estimate for the independent R8-04 signed spectral gate.

## Replay and pins

Place the pinned #3386 verifier and its #3366 fixture in their named adjacent directories, then run `python3 -I -B verify.py`. The replay checks the radial identity, the transverse hyperbola, bounded gcd and macroscopic primitive displacements, adjacent quotient cells, original phases, the adverse weight, genuine anchors, and the exact two physical endpoint atoms at a common integer start.

- [Consecutive transverse remainder and triangular normalization](https://github.com/Samsen879/a303656/blob/433c415a36c6502988b79edd1679bf8c0937a029/analysis/a303656-gap24-consecutive-band-correlation/PROOF.md), SHA-256 0d45eee2f06a2ca1f440ef3d28420f5777c71aa12c2e00df866bdae395f9d28f.
- [Canonical macroscopic quotients and split-root pencil discriminant](https://github.com/Samsen879/a303656/blob/9767c504045bea1fd3005bf19717b467ed859db9/analysis/a303656-gap24-macroscopic-quotient-packing/PROOF.md), SHA-256 c7546d533dc454480a995eacf3fd5f8453b2ba9372dee0c454cff81543a0f93c.
