# Native correlation mass for consecutive Gap-24 quotient bands

Use the original unselected phases \(73,181\bmod216\), the macroscopic least primitive half-determinant origins \(c_*\sqrt X\le\|s\|\le\sqrt X\), and the literal \(H=CX^{2/3}\) windows with real starts in \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\ge C_B X^{5/6+b}L^{46/3}\). Here \(L=1+\log X,\ \mu=H/L^2,\ \beta/2<b<\beta<1/87\). Let
\[
 h=H/X,\qquad \theta=\rho\cdot s/\|s\|^2,\qquad \tau=u/Q,\qquad
 {\cal D}=\{0,1,\ldots,M-1\},\quad M\asymp X^{1/6}.
\]
The original offset bands are \(|\theta_2-\theta_1-d(Z)-rh|\le h\) for \(r\in{\cal D}\), with \(d\) a measurable common shift. The weights, genuine split anchors and adverse residue coefficients are unchanged.

The new estimate counts all consecutive bands at once when the original direction ratios also satisfy \(|\tau_2-\tau_1-e(Z)|\le P\) for a common measurable direction shift. In particular \(P=X^{-1/8}\) gives the absolute mixed mean \(O_\varepsilon(\mu^2 X^{-1/72+\varepsilon}L)\) in this sector. For the actual autocorrelation in the triangular difference identity, the part with \(|\tau_2-\tau_1|\le X^{-1/5}\) is still negligible **after** weighting by the full triangular multiplicity and applying the Cauchy bound. This leaves an explicit transverse-direction correlation on the unselected pool. It does not settle the full consecutive family.

## 1. Joint norm and direction count

The physical row is \(\rho=(Q,u)\), bottom \((z,w)=2s+j\rho\), \(A=Q^2+u^2\asymp X\) with the original high-top constants, and \(Qw-uz=6\). The integer \(j\) ranges over a bounded set. Put \(a=\|s\|^2\). For the true first norm,
\[
 m+12=a\big(\theta^2+(2+j\theta)^2\big)+9(1+j^2)/a,\qquad
 A=a\theta^2+9/a,\qquad
 z=Q(j+2/\theta)+O(X^{-1/2}).
\]
These are the native identities used in #3390. Macroscopic origins and high tops bound \(|\theta|\) above and away from zero. For fixed \(j\), a live interval \(Z<m\le Z+H\) and any \(\theta\)-interval of width \(O(Mh)\), they confine \(A\) to one interval of length \(O(S)\) and \(z\), at fixed \(Q\), to length \(O(X^{1/3})\), where
\[
 S=H+XMh\asymp X^{5/6}.
\]
The \(A\) bound follows by subtracting the first identity and using the positive lower bound \(4/(1+j^2)\) for the coefficient of \(a\). The shape is then cut by one actual direction window \(\tau\in I\) of length \(O(P)\), with \(X^{-1/5}\le P\le X^{-1/8}\).

For \(u\) in a dyad \(T<u\le2T\), \(Q\asymp\sqrt X\) implies \(\tau=O(T/\sqrt X)\). The inverse relation \(Q=\sqrt{A/(1+\tau^2)}\) has derivative \(O(1/\sqrt X)\) in \(A\) and \(O(T)\) in \(\tau\) on the relevant interval. Thus the number of pivots is
\[
 O(1+S/\sqrt X+TP)\ll X^{1/3}+TP.
 \tag{1}
\]
At fixed pivot the \(A\) strip and \(\tau\) cap bound the \(u\)-length by \(O(\min(S/T,P\sqrt X))\). For the box estimate pad \(z\)-length to \(N\asymp X^{1/3}\) and the \(u\)-length to
\[
 G\asymp X^{1/6}+\min(S/T,P\sqrt X).
\]
The added \(X^{1/6}\) ensures \(N^2\ll QG\). Also \(G^2\ll QN\), since \(P\le X^{-1/8}\). Uniformly in this dyad one still has \(G\ll S/T\) and \(G\ll P\sqrt X\), because \(T\ll\sqrt X\) and \(P\ge X^{-1/5}\).

Use \(uz\equiv-6\bmod Q\), where \(\gcd(6,Q)=1\) by the original top class. The composite-modulus rectangle bound proved in #3390 is \(O_\varepsilon(Q^\varepsilon[1+(GN)^{2/3}Q^{-1/3}])\). Once \(Q,u,z\) are fixed so is the original integer \(w\). The candidate count at this pivot is therefore \(O_\varepsilon(X^\varepsilon[1+G^{2/3}X^{1/18}])\). Summing the \(X^{1/3}\) term of (1) with \(G\ll P\sqrt X\) costs \(O_\varepsilon(X^\varepsilon[X^{1/3}+P^{2/3}X^{13/18}])\). For the \(TP\) term use \(G\ll S/T\), which gives \(O_\varepsilon(X^\varepsilon[TP+PT^{1/3}X^{11/18}])\). Sum the dyads up to \(T\ll\sqrt X\), absorbing the logarithm, and the bounded translate choices. There are \(O_b(1)\) true labels per resulting row since \(q\ge X^b\) divides \(m(m+24)\). Thus the complete labelled degree is
\[
 {\cal B}(P)\ll_\varepsilon X^\varepsilon
                   \big(P^{2/3}X^{13/18}+P X^{7/9}\big).
 \tag{2}
\]
This counts original labels, rather than assuming a reciprocal-log distribution of anchors in the new geometry. The saving in (2) comes from the joint pivot census (1) and reciprocal rectangle; enlarging a one-dimensional quotient band alone does not give it.

## 2. The consecutive sum and its triangular term

For a fixed first live row all partner quotient bands together lie in one interval of width \(O(Mh)\); with the direction condition they satisfy (2). The reverse degree has the same bound by reversing the two common shifts and the consecutive offsets. A pair belongs to at most three of the original quotient bands (including equality); count it once or keep this bounded multiplicity. For the original positive weights, \(2w_iw_j\le w_i^2+w_j^2\). Coefficients \(1,1,-3\) contribute a bounded factor for an absolute estimate, and further pair masks only remove terms. The pinned mean \(\mathbb E_J\sum_{i\ {\rm live}}w_i^2\ll H/L^3\) gives the cross mean \(O({\cal B}(P)H/L^3)\). No start or anchor averaging outside the literal original supports \(J\cap[m-H,m)\cap[a_0+H,\infty)\) occurs. At \(P=X^{-1/8}\) the larger exponent in (2) is \(47/72\), so the normalized bound is \(O_\varepsilon(X^{-1/72+\varepsilon}L)\).

There is a useful separate bound for the high difference multiplicity in the convolution identity. Use the same phase-\(181\) absolute Brun masses \(B_n(Z)\) as in the preceding Sidon argument, and write \(\gamma_{\le P}(\ell)\) for the normalized mean of the actual ordered same-phase pairs in cells \(n,n+\ell\) with \(|\tau_i-\tau_j|\le P\). Define \(\gamma_{>P}\) by the complementary inequality. Both use the same squared-mass normalization \(\mu^2\). Since \(|\ell|<M\) implies \(|\theta_i-\theta_j|\le(M+1)h\), the same proof, with both rows in phase \(181\), gives
\[
 \sum_{|\ell|<M}\gamma_{\le P}(\ell)
       \ll_\varepsilon (L/H){\cal B}(P).
\]
For \(P=X^{-1/5}\), the larger exponent in (2) is \(53/90\). Even the triangular factor \(\rho_{\cal D}(\ell)=M-|\ell|\) therefore costs only
\[
 \sum_{0<|\ell|<M}(M-|\ell|)\gamma_{\le P}(\ell)
       \ll_\varepsilon M X^{-7/90+\varepsilon}L .
 \tag{3}
\]
In the exact convolution Cauchy bound, the phase-\(73\) cell energy is \(O(\eta\mu^2)\) with \(\eta=X^{-1/9+\varepsilon}L\). The contribution of (3) after Cauchy is at most \(O_\varepsilon(\mu^2 X^{-1/90+\varepsilon}L)\). The diagonal \(M\eta\) in the squared norm is already paid at \(O_\varepsilon(\mu^2 X^{-1/36+\varepsilon}L)\) after Cauchy. Thus a precise remaining obstruction for this consecutive family is
\[
 {\cal T}_{\rm trans}=\sum_{0<|\ell|<M}(M-|\ell|)\gamma_{>X^{-1/5}}(\ell).
\]
A bound \(\eta{\cal T}_{\rm trans}=o(1)\) would close the absolute cross estimate at \(M\asymp X^{1/6}\). The inherited one-cell energy and full phase mass alone yield only \(O(M)\) for this expression before the factor \(\eta\). The estimate here removes the near-direction part of that loss; it does not bound the transverse remainder. This is a finite same-start mass calculation, independent of the R8 signed spectral gate.

## 3. Native control on the transverse remainder

The replay uses actual determinant pencils on opposite sides of the rational quotient \(6\). Choose \(j=216\) and \(\rho(t)=\rho_0+6t h_0,\ s(t)=s_0+t h_0\), \(h_0=6s_0-\rho_0\), with \(\det(\rho_0,s_0)=3\) and \(t\equiv0\bmod1080\). For one phase-\(181\) residue \(0\) row use the positive-direction pencil from the pinned macroscopic quotient fixture. For the adverse phase-\(181\) row use \(\rho_0=(659,656)\), \(s_0=(1,1)-108\rho_0\) and \(t<0\). Its direction vector is negative in both coordinates, so its top is again in the original positive wedge at large \(|t|\). It has residue \(3\bmod5\). The quotient is \(\Re(6-h_0/s(t))=6-1/t+O(t^{-2})\); the two origins are primitive and genuinely macroscopic, both are canonical, and the two direction ratios are separated by a fixed positive amount. Thus the two live rows straddle the genuine quotient-cell boundary at \(6\), in adjacent cells, with \(|\tau_1-\tau_2|>X^{-1/5}\). The positive phase-\(73\) row is also supplied by the pinned fixture.

The finite controls choose actual split-anchor roots at those pencils, share one integer real start, and test both endpoints. For the ordered transverse same-phase pair the contribution to the unnormalized triangular time integral is exactly
\[
 2(M-1)w_1w_2\,|I_1(J)\cap I_2(J)|
\]
in positive absolute weights. In the signed residue comparison the corresponding product uses the factor \(-3\) exactly. For the same uniform control over real starts, place a cell boundary at 6, using cells [6+nh,6+(n+1)h). The estimates and convolution identity are invariant under this common change of grid origin. In the integer-scale replay the original grid already has that boundary. For a fixed unshifted grid at general real X, no adjacent-cell lower bound is inferred merely from straddling 6. On either phase-\(181\) pencil put \(D=\|h_0\|^2\) and \(C_1=36+(6j+2)^2\). The two norm polynomials in the coordinate \(s\cdot h_0\), after multiplying by \(D\), have discriminants \(-4(2D\mp3C_1)^2\), as in the pinned pencil calculation. Both fixed \(2D\mp3C_1\) are nonzero for these two directions. Except for finitely many primes, each genuine split anchor therefore gives simple roots in the \(t/1080\) parameter. For each real \(Z\) the norm slice \((Z+H/3,Z+2H/3]\) has parameter length \(\asymp H/\sqrt X\), so each eligible \(q\) contributes \(\gg H/(q\sqrt X)\) lattice rows on its branch. A disjoint half of the original dyad for each pencil gives weight \(\gg H/(\sqrt X L^2)\) per pencil from the original Brun lower bound. The positive absolute transverse correlation at \(\ell=1\) consequently contains a normalized contribution \(\gg X^{-1}\) at the stated real-start quantifier, and its triangular term carries \(M-1\) exactly. This is an actual sub-sum in the unselected pool. It demonstrates why the triangular multiplicity may not simply be replaced by its Sidon value on the transverse part. The lower contribution does not reach the scale needed to rule out a stronger bound for the entire transverse part.

## Replay and pins

Place the pinned #3386 verifier and its #3366 fixture in their named adjacent directories, then run `python3 -I -B verify.py`. The exact checks retain actual Brun weights, independent true anchors, both phases, the adverse residue, the common integer start and both physical endpoint atoms. The asymptotic estimates are the geometry and finite correlation proof above.

- [Consecutive-difference identity and Cauchy normalization](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md), SHA-256 56a9d0ee4fa59dd4e247ccfbe8177bbf126790185882f268ecfeff664f47d7e0.
- [Integer-modulus hyperbola box and single-cell energy](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md), SHA-256 f0c9af97150b1e3f91747d9f4be6647de438a438a9f0c14d38a39d8d8db82a5e.
- [Native determinant pencils and original endpoint fixture](https://github.com/Samsen879/a303656/blob/9767c504045bea1fd3005bf19717b467ed859db9/analysis/a303656-gap24-macroscopic-quotient-packing/verify.py), SHA-256 dcddf5174d4e9352c2161367244ea30f95c847c80e4a9d786c1c6186566b25eb.
