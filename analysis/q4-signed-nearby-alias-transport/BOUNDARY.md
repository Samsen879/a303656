# Q4 d=65. Signed payment for the first-difference hard-h' boundary pair

## Result and scope

The two order-one Abel boundary terms, grouped with their actual left and right endpoints, cost a factor Oε(X^(-3/160+ε)) below the natural-width budget on the far region ||Dρ||≥X^(-1/40). The order-two pair costs Oε(X^(-31/160+ε)) by the same signed completion. These are new estimates for the actual boundary pairs, separate from the previously paid Abel interior. The order-zero pair and the full signed near region remain open.

The base is [Samsen879/a303656 at 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d), read without writes. The native completion and stationary inputs are the earlier [full-modulus notes](https://github.com/Samsen879/a303656/pull/2430) and [stationary range and full prime-power controls](https://github.com/Samsen879/a303656/pull/2461), as scoped by the bundled local notes. The frozen commit and its [README](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/README.md), blob d6c5a708256a01001c90b3585c3ce1e5deca63c6, were verified via read-only lookup. This increment does not use a later main revision.

Use the fixed-angle, fixed CRT h' slice of RESONANT-CELL.md, at a retained physical q_j under the literal hard prefix. Let h'=Lk and let \(k=k_0+Dj\), \(0\le j<B_h\), on the actual kept interval, with \(D=M/L\) fixed, \(B_h\asymp K\), and the specified cutoff. The same k interval and angular choices are used across the balanced aliases under consideration. A finite bounded number of such blocks can be added; no claim is made for arbitrary alias-dependent h' ends or reselected angles. Both phase classes, the unequal original 59-adic layers, the literal physical vertical endpoints \(Z,Z+H\), the fixed rounded-affine n-leg and tag masks, and the native 53/77 shift remain. Use the actual two sharp t neighborhoods (either separately or their union), no added cutoff.

Use \(T\asymp X^{4/5}\), \(N=\sqrt X\), \(U=X^{1/4}T\), \(W=U/N\), \(P=X^{3/16}\sqrt T\), \(A=P/N\), and \(K=X^{1/5}\). Work on the coprime or fixed unequal shared translated strata of SIGNED-DUAL.md, with private moduli \(q_+,q_-\asymp P\), relatively prime and prime to the fixed shared modulus and M, and unit private time slopes. Here q_i denotes a private translated modulus, not the physical row q_j. Use the full original completion lattice \(S=p^a q_+q_-\asymp P^2\), with \(p^a=1\) in the coprime case and otherwise a fixed retained power. The argument allows composite private moduli, including the exact even-power private factors used in the replay. No large or varying shared modulus is paid by this increment.

## The literal paired boundary and the moving far selector

In the normalization of RESONANT-CELL.md write
\[
 c(z)=\Sigma+L\gamma(z),\qquad \rho_z(v)=c(z)+Lv/S,\qquad
 w_j=|\chi_{L(k_0+Dj)}|^2\left[\frac{\sin(\pi(k_0+Dj)\omega)}
                                      {\pi(k_0+Dj)}\right]^2.
\]
The real radicals defining \(\Sigma=U_Z+U_{Z+H}\) and \(\omega=U_{Z+H}-U_Z\) are the two literal ones. The coefficient \(a(z)\) is the exact normalized time weight, with the rounded-affine masks, \(\theta\) integral, both signed hard difference-arc edges and 53/77 included. It is independent of h' on this slice. The far contribution of Abel order \(\nu\in\{0,1,2\}\) uses the single paired expression
\[
 \Phi_\nu(D\rho_z(v))
 \left(\Delta^\nu w_0\,e(k_{\ell,\nu}\rho_z(v))
    -\Delta^\nu w_{B_h-1-\nu}\,e(k_R\rho_z(v))\right),
\]
where \(\Phi_\nu(u)=1_{\|u\|\ge\delta}/(1-e(u))^{\nu+1}\), \(\delta=X^{-1/40}\) unless otherwise specified,
\[
 k_{\ell,\nu}=k_0+\nu D,\qquad k_R=k_0+D B_h.
\]
The actual last k is \(k_R-D\). Its sign is minus and its forward boundary phase is precisely \(k_R\), for every \(\nu\). The finite differences are taken at the actual retained h' endpoints. This paired expression is inserted in \(\sum_{z,v}a(z){\cal K}^{\rm joint}_{\cal B}(z,v)(\cdots)\) with the exact original zero and one-private subtractions. It is never interpreted as an extra h' term beyond the selected interval. The two coefficients satisfy \(O_\nu(\omega^2 K^{-\nu})\) by the original cutoff and \(K\omega\ll1\).

Let \(c_*\) be the actual \(c\) at a reference time in the block; \(|c(z)-c_*|\ll U^{-1}\) by the exact reciprocal formula and the fixed physical start. Freeze only the argument of \(\Phi_\nu\) there, keeping both literal \(e(k_\star\rho_z(v))\) phases for \(k_\star=k_{\ell,\nu},k_R\). The following estimates charge the discrepancy of this auxiliary completion; they do not change the selector.

The two hard far edges differ from their reference positions by \(O(U^{-1})\). Since \((M,S)=1\), at most \(O(S/U+1)\) actual v cells lie in their exceptional arcs. Both the original and the reference nonzero reciprocal factors are \(\ll\delta^{-(\nu+1)}\) there, and \(\|{\cal K}^{\rm joint}_{\cal B}(z,\cdot)\|_\infty\ll A/T\) by its exact definition and injectivity. On the other v cells the two masks agree, and the derivative of the remaining reciprocal factor is \(\ll\delta^{-(\nu+2)}\). The v-\(\ell^1\) norm of the exact joint kernel is \(O(\log(2S))\): the inverse graph is injective, a sharp interval has Dirichlet \(\ell^1\) of this size, and each conditional projection is a contraction before subtraction. Thus the total discrepancy, per signed alias pair before dividing by \(P^2T\), is
\[
 \ll_\epsilon \omega^2 K^{-\nu}\delta^{-(\nu+1)}X^\epsilon
       \big[A(S/U+1)+T/(U\delta)\big].
\]
For \(\delta\ge X^{-1/10}\) the bracket is \(o(P\sqrt A)\) on these scales. This charges even literal points on the hard far edge, irrespective of their chosen inclusion convention.

## Signed completion for the grouped boundary pair

Sample the true far reciprocal on the reference grid,
\[
 F_\nu(b)=\Phi_\nu(Dc_*+b/S),\qquad 0\le b<S.
\]
Use the normalized finite Fourier transform of this sequence, with centred integer frequency \(m\). The function is \(O(\delta^{-(\nu+1)})\) and has total variation \(O_\nu(\delta^{-(\nu+1)})\) on the circle, including both jumps. One cyclic finite difference and the geometric bound give
\[
 |\widehat F_\nu(m)|
 \ll_\nu \frac{\delta^{-(\nu+1)}}{1+|m|}.
\]
This estimate is uniform in the actual real \(c_*\), not just rational or grid-aligned centres. On \(b=Mv\bmod S\), the exact multiplication of this Fourier mode and either boundary phase gives
\[
 e(k_\star\rho_z(v))\,e_S(mMv)
       = e(k_\star c(z))\,e_S((Lk_\star+Mm)v).
\]
Thus the completed frequency is \(H_m=Lk_\star+Mm\), with the sign and the right endpoint shift both kept. The h' gate was not extended in the original sum; these frequencies arise from finite Fourier inversion of the boundary factor.

With the exact subtracted kernel, for each t and any integer H,
\[
 \sum_{v\bmod S}D_t^{\rm joint}(v)e_S(Hv)
   =1_{q_+\nmid H}\,1_{q_-\nmid H}\, C_H(t).
\]
Each deleted conditional expectation averages one private coordinate of a character and vanishes against it unless that character is trivial there. This proves the formula also for composite private moduli and the full shared power. In particular the \(H=0\) frequency makes no contribution. Use the complete signed inverse-sum bound
\[
 |C_H(t)|\ll_\epsilon P X^\epsilon
                  \sqrt{(H,q_+)(H,q_-)}
\]
on the surviving frequencies. On each private factor this is the Kloosterman estimate after the unit-slope affine change of variable; the full fixed shared factor is bounded without lowering its power. This step completes the signed boundary contraction at its true frequency. There is no bound for the total near sum by an arithmetic RMS.

For either boundary k let \(g_\star(z)=a(z)e(k_\star c(z))\), extended by zero off the true hard interval, and use its normalized S-point Fourier transform. On the exact rounded cuts \(|a|\ll1\): the hard-arc coefficient is \(O(1/T)\), the two hard n-leg coefficients are \(O(1/P)\), and the actual central tag amplitude \(O(W)\) is integrated on width \(O(1/W)\), with the normalization \(P^2T\) restored. Both original neighborhoods together have \(O(1+SA/T)\) points. Finite orthogonality for this deterministic weight gives
\[
 \sum_{t\in{\cal B}}|\widehat g_\star(t)|
 \le |{\cal B}|^{1/2}
       \left(S^{-1}\sum_z|g_\star(z)|^2\right)^{1/2}
 \ll \sqrt A .
\]
No arithmetic second moment enters this inequality. In particular it requires no approximate Fourier expansion of the rounded n or tag cuts and leaves the exact real phase \(e(k_\star c(z))\) at every time. The exact frozen paired sum uses \(\sum_m\widehat F_\nu(m)\sum_{t\in{\cal B}}\widehat g_\star(t)\,1_{q_+\nmid H_m}1_{q_-\nmid H_m}C_{H_m}(t)\) for each of its two amplitudes, with the sign already displayed.

It remains to average the divisor factors, not the h' signs. For each nonzero integer \(H_m\), \(0<|H_m|=O(P^2)\) uniformly in the extension \(|m|\ll P^2\). At fixed original x choices, balanced q_i determines k_i up to its sign and the fixed shared factor. Counting nonzero multiples of \(d_i\) in the private ranges gives
\[
 \sum_{q_+,q_-\asymp P}\sqrt{(H_m,q_+)(H_m,q_-)}
 \ll P^2\left(\sum_{d\mid H_m} d^{-1/2}\right)^2
 \ll_\epsilon P^2 X^\epsilon .
\]
One may drop coprimality and further native restrictions in this upper bound. At fixed boundary k the integer \(H_m\) is common across the alias sum; the shared factor, real centre, Fourier coefficients and S may vary. The same pointwise majorant in \(m\), the bound \(S\ll P^2\), and the exact zero for \(H_m=0\) justify this average even on these variable grids. Multiplication by the \(O(X)\) original x pairs and summation of \(1/(1+|m|)\) complete the estimate. Both boundary signs and weights were grouped as a pair in this signed expression; the estimates for its two components can now be added.

## Power accounting and exact remaining scope

After restoring \(P^{-2}T^{-1}\), and before the final original \(X^{-1}\) angular normalization, the paired bound per physical row is
\[
 O_\epsilon\!\left(\omega^2 X^\epsilon
       \frac{X}{T}\,K^{-\nu}\delta^{-(\nu+1)}P\sqrt A\right).
\]
The previous natural-width target in the same normalization is \(K\omega^2\sqrt X\). At \(T\asymp X^{4/5}\) and \(\delta=X^{-1/40}\) their ratio is
\[
 X^{53/160-(\nu+1)/5+(\nu+1)/40+\epsilon}.
\]
For order one this is \(X^{-3/160+\epsilon}\), and for order two \(X^{-31/160+\epsilon}\). There is no cost for an additional sum over the original h' here: the two literal h' endpoints of each order have already been extracted. The known far Abel interior from RESONANT-CELL.md is a different term. Restricting the signed sum to a hard q prefix changes none of these fixed-row bounds; the original physical weights may be summed over exactly the retained rows.

For \(\delta=X^{-\beta}\), the same proof on the first-difference pair saves a power for \(\beta<11/320\), and on the second-difference pair for \(\beta<43/480\). These are boundary-pair statements only. At the original far edge, order zero still has the upper budget factor \(X^{5/32+\epsilon}\) by this method. The original order-zero pair on the far region, the signed near aggregate, and any additional alias strata outside the assumptions retain their own accounting. There is no conclusion for the combined near-neighborhood sum or the Boolean remainder.

## Portable replay

Run `python3 -IB check_boundary.py` and `python3 -IB check_abel.py`. The native runner reuses the pinned physical seed and checks both phases, the shared shifted layers (2,1) and (3,2), both physical endpoints, both actual carrier edges with the 53/77 shift, and rounded-affine h', n and tag cuts. The new exact checks verify paired left and forward-right frequencies at both orders, shifted dual Fourier modes, the vanishing one-private and zero modes, and the moving far-cut exception count at the literal physical start on the native full shared lattice. The divisor and exponent checks use exact integers or rational numbers. The asymptotic inequality is analytic; the replay does not enumerate the full astronomical signed sum.
