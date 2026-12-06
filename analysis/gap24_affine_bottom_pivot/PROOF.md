# Affine bottom-pivot completion at the \(X^{1/6}\) bulk cutoff

Fix \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), and \(P=X^{\beta/2}\). Use only the original bulk \(a_0\le Z-H\), every real \(X/3\le Z\le X\), the two phases \(73,181\bmod216\) separately, and the balanced block \(D=pq\) of distinct primes \(P\le p<q\le2P\), both \(1\bmod4\). The original frequencies are \(\xi=k/(108D)\), \((k,D)=1\).

**Theorem.** For any clipped magnitude interval \([a,b)\) with \(a\ge X^{1/6}\), the signed contribution of this block for either frequency sign is
\[
 O_{C,\beta}\bigl(H(1+\log L)/L^2\bigr)=o(H/\log v).
\]
This is a bound on one bulk block, with the original physical window \((Z,Z+H]\). [Pooled-displacement baseline, exact #3058 head](https://github.com/Samsen879/a303656/commit/e0357cd5461c5734fddc17a440846d15025556fb)

## Kernels and the near count at the new lower edge

Use \(A=s^2+t^2\), \(n=6/g\), \(g\in\{1,3\}\), \(sb-tc=n\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\), and \(m(j)=a_0+A(x+j)^2\). At \(Y_i=Z+iH\) let \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\), \(S=\sqrt{AR_0}\), and \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). Since \(R_i\ge R_0\ge H\), one has \(\lambda_0=(S/B)(1+\sqrt{B/R_0})\asymp S/B\), and \(\lambda_1/\lambda_0\le\sqrt2\). A nonzero endpoint contribution with \(a\ge X^{1/6}\) therefore has \(S\gg_C X^{5/6}/G\); also \(\Delta=F_1-F_0\le H/(2S)=o(1)\). This uses the ratio of the actual terms in \(\lambda_0\).

Use the #3058 whole-interval formula on the common plateau \( |\xi|<4\lambda_0\). The difference upper minus lower integrates the normalized geometric sum along the segment of length \(\Delta\) from the lower center. On the rest of the interval the exact profile estimate at each active endpoint is \(O(\min(1,B/(S\delta_i)))\), where \(\delta_i\) is the distance to the nearest actual projected mark for that disk sign in the chosen endpoint chart. The projection term indexed by \(\ell\mid D\), with \(r=D/\ell\), uses period \(108r\), the original phase and \(r\mid m(j)(m(j)+24)\), and weight \(\mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell}R_\pi(A)/\pi\). All signed extraction precedes absolute values.

For the common plateau, assign any mark with \(\delta_0\le2\Delta\) to the central physical count, even if it is outside a geometric near range. Such a mark has
\[
 |m(j_0)-Z|\le 4S\Delta+4A\Delta^2\ll H
\]
since \(A\Delta^2\le H^2/(4R_0)\); its full kernel costs \(O(\log(2+G))\) by the integrated geometric sum. All other common-plateau marks satisfy the \(O(H/(S\delta_0))\) bound away from the crossed lattice point. The separate profile remainders already satisfy \(O(\min(1,B/(S\delta_i)))\). This maintains the central argument even where \(\Delta\) and the geometric switching width have the same order.

Let \(U\le S<2U\) be a dyadic group and \(\Gamma=Z+12\). As in #3054, split at \(A=\Gamma/(2g^2)\). On the small-norm branch \(A\asymp_C U^2/X\) and \(F_i\ll_C X/U\). On the large-norm branch \(A\asymp_C X\), \(U\gg_C X^{5/6}\) by \(R_0\ge H\), and \(F_i\ll_C U/X\). Its top norm interval has length \(O_C(U^2/X)\) near \(\Gamma/g^2\), with lower endpoint \(\gg_C X\).

For all remaining geometric near marks, use \(\delta_i\le c\) on the small-norm side and \(\delta_i\le\min(c,U/X)\) on the large-norm side. Then \(d_i=|m(j_i)-Y_i|\ll_C S\delta_i\). The #3058 envelope is \(O_C(\log(2+G))\) in \(d_i\ll H\) and \(O_C(H/d_i)\) outside that slab. Pool the groups before counting actual ordered signed representation pairs on each physical interval. The fixed-resultant estimate with true surviving assignments gives \(O(Y/r)\) in a physical interval of length \(Y\gg H\). The central slab and all outer physical shells together cost \(O_{C,\beta}(H(1+\log L)/L^2)\), using the same signed polynomial cap and reciprocal sums. This includes the extra plateau crossing marks above. For all distances left to complete, the kernel costs \(O_C(H/(Uw))\) on a doubling distance bin with upper width \(w\). [Original signed kernels and near pooling](https://github.com/Samsen879/a303656/commit/e0357cd5461c5734fddc17a440846d15025556fb) · [Fixed-resultant progression bound](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749)

## Affine completion of the marked determinant

The needed extension of rectangle completion is an interval in the pivot-coordinate variable whose upper and lower endpoints are affine functions of the other coordinate. Suppose the signed pivot is \(\sigma Q\), the other primitive coordinate is \(u\), and the determinant condition is
\[
 \sigma Q\,t_*-uz=n',\qquad 0<|n'|\le6.
\]
Take \(|u|\le Q\), \((u,Q)=1\), and a fixed \(u\)-interval. Fix \(u\bmod r\) and an allowed local bottom or top mark, according to the chart. If \(d=(Q,r)\) and \(e=r/d\), let \(z_*\) be the corresponding coordinate mark modulo \(e\), and \(t_0\) the companion mark modulo \(d\). Then \(z=z_*+e z'\) with
\[
 z'\equiv \bar e\,\big((\sigma Q t_0-n')\bar u-z_*\big)\pmod M,
 \qquad M=dQ .
 \tag{1}
\]
The complementary two local coordinates follow by the determinant where the relevant pivot is a unit. This is the complete inverse class, including the extra shared-prime digits. All primes of \(r\) are coprime to \(n'\).

If the endpoints for \(z\) are affine functions \(\ell(u)\le h(u)\), the number in the inverse class of \(z'\), summed over \(u\) in that marked branch, equals
\[
 \sum_u\frac{h(u)-\ell(u)}{rQ}
 +O_\varepsilon(X^\varepsilon\sqrt M).
 \tag{2}
\]
Here \(Q,M\) have polynomial size in \(X\). To prove (2), scale the affine endpoints by \(e\), subtract the inverse residue, and divide by \(M\). The integer count between the resulting two real endpoints is their length plus a difference of fractional parts, with equality atoms added as needed. For each endpoint separately apply Erdős–Turán to its values modulo one with truncation \(M\). The fractional-part sum follows by integrating interval discrepancy, and the number of exact integer values follows by shrinking an interval to the point zero. Thus either endpoint convention has error
\[
 \ll \frac{\#\{u\}}{M}
     +\sum_{1\le h'\le M}\frac1{h'}\left|\sum_u
                         e\big((\theta_{h'}u+h'\gamma\bar u)/M\big)\right|,
\]
where each \(\theta_{h'}\) is real and \((\gamma,M)\le |n'|\). Complete the \(u\)-interval: the class \(u\bmod r\) has normalized Fourier sum one in absolute value, and an interval with any real linear twist has normalized Fourier coefficient sum \(O(\log(2M))\) by the geometric sum. Weil–Estermann gives \(O(\tau(M)\sqrt{M|n'|(h',M)})\) for the complete sums. Finally \(\sum_{h'\le M}\sqrt{(h',M)}/h'\ll\tau(M)(1+\log M)\). This proves (2), including closed endpoints, without introducing a loss for the slope. [Erdős–Turán discrepancy, equation (1)](https://personal.math.ubc.ca/~gerg/papers/downloads/ETMTERRQDQ.pdf#page=2) · [Weil–Estermann and marked CRT completion](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749)

For either pivot choice the local determinant line has at most four mark residues at each prime of \(r\), including the case where the primitive pivot vector has isotropic norm. In the isotropic case its dot product with a point on the determinant line has nonzero square \(-{n'}^2\), and the linear coefficient of the norm is a unit. The norm coefficient \(g^2\) or the square of any removed bottom gcd is a unit as well. There are at most \(4^{\omega(r)}r\) branches per \(Q\), and at most \(4^{\omega(r)}\) branches at each actual \(u\). For either chart the summed nonzero error over pivots \(Q\le Y\), without an angular subdivision factor, is
\[
 O_\varepsilon(X^\varepsilon rY^{3/2}),\qquad
 \sum_{\substack{Q\le Y\\(Q,r)=d}}\sqrt{dQ}
 \le \sqrt{dY}\lfloor Y/d\rfloor\le Y^{3/2}/\sqrt d .
 \tag{3}
\]
There are at most four possible \(d\). The sparsity of the shared pivot classes pays their larger conductor while retaining their digits. The same estimate applies to the pinned top-pivot Fourier expansion of \(V_g(A)\), whose normalized Fourier sum is polylogarithmic.

## Short bottom pivots in the large-norm branch

In the large-norm branch take completed widths \(w<X^{-1/18}\). Necessarily \(w\ge\min(c,U/X)\) and hence \(U/X\ll_C w\) for large \(X\), so \(|x+j|\ll_C w\). The actual shifted bottom \((c',b')\) has squared norm \(A(x+j)^2+n^2/A\ll_C Xw^2\). Split its gcd \(h\mid n\), which is nonzero since the determinant is nonzero. After dividing the bottom by \(h\), use it as the primitive pivot vector, with largest coordinate \(\sigma Q\), \(|u|\le Q\), \(Q\ll_C \sqrt X w\), and determinant \(n'=\pm n/h\). The counting variables \(z,t_*\) are the original top. Retain the true gate
\[
 r\mid m(m+24),\qquad m=g^2(z^2+t_*^2)+h^2(Q^2+u^2)-12.
\]
Every counted native mark determines one such determinant pair; multiple projected marks of that pair at fixed \(r\) are impossible since the shift is fixed by the bottom. The positive enlargement may drop the phase only after this selection.

The top norm lies in \([A_-,A_+]\asymp_C X\), of width \(O_C(U^2/X)\). In terms of \(y=u/Q\), \(\eta=n'/Q\), the two boundaries of \(z^2+(y z+\eta)^2=A_\pm\) are
\[
 z_\pm(y;A)=\frac{-y\eta\pm\sqrt{(1+y^2)A-\eta^2}}{1+y^2}.
\]
For \(|y|\le1\), their second derivatives are \(O_C(\sqrt X)\) and the width on either signed branch is \(O_C(U^2/X^{3/2})\). Both statements follow by differentiation of this formula since \(|\eta|\le6\) and \(A_\pm\asymp_C X\). Divide \([-1,1]\) into \(K=\lceil L\sqrt{X/U}\rceil\) intervals. Enclose each curved strip between affine bounds by taking its boundary tangents at the midpoint and expanding by \(O_C(\sqrt X/K^2)\). The affine length over each allowed \(u\) is at most \(O_C(U^2/X^{3/2}+\sqrt X/K^2)\).

Apply (2) and (3). For the zero term the total number of \(u\)'s for a pivot is \(O(Q)\) across the angular intervals, with \(O(1)\) local marks for each actual \(u\). The zero and nonzero contributions give the following count at fixed surviving \(r\):
\[
 O_C\!\left(\frac{(U^2/X+X/K^2)w}{r}\right)
 +O_{C,\varepsilon}\!\left(X^{3/4+\varepsilon}w^{3/2} K r\right).
 \tag{4}
\]
Here the weight is bounded by \(W_g(A)\ll_C1+\log L\) after signed polynomial extraction. In particular the inflated width is paid separately, before applying inverse-sum cancellation. This is the reason a subdivision fine enough to recover the unexpanded annulus is unnecessary.

## Summing the two pivot estimates

For all completed widths on the small-norm side, and for \(w\ge X^{-1/18}\) on the large-norm side, use top-pivot #3054 completion with (3). Its main term after signed polynomial and reciprocal-prime summation is \(O(U^2(w+F_*)/(XL^3))\), with \(F_*=X/U\) on the small-norm side and \(F_*=U/X\) on the large-norm side. Its summed error is \(O_\varepsilon(X^{3/4+\varepsilon}P^4)\): for \(r=D\) there are \(O(P^2)\) choices of \(r\), each at most \(4P^2\) in (3). The one-prime and empty surviving cases cost less. The zero-term \(1/Q\) correction is still absorbed: \(Q\gg_C X^{1/3}/G\) and \(F_*\gg_C X^{-1/6}\), so \(QF_*/r\) tends to infinity. The annular boundary error \(X^{1/2+o(1)}\) is smaller than \(U^2/X\gg_C X^{2/3}/G^2\).

On the large-norm side, charging the top error by \(H/(Uw)\) for \(w\ge X^{-1/18}\) costs \(O_{C,\varepsilon}(X^{23/36+\varepsilon}P^4)\) per group and bin. For the bottom completion (4), \(K\ll_C L X^{1/12}\), and \(w<X^{-1/18}\) gives the same bound after multiplication by \(H/(Uw)\). On the small-norm side \(w\gg_C1\) and \(U\gg_C X^{5/6}/G\), so the top error is smaller. The count of groups and bins is polylogarithmic, which can be absorbed into \(\varepsilon\). The exponent margin follows from
\[
 \frac{23}{36}+2\beta<\frac{23}{36}+\frac2{87}
     =\frac23-\frac5{1044}.
\]
Thus all nonzero errors are \(o(H/L^2)\).

For the top main terms the same sums as in #3058 apply. The small-norm \(X/U\) part is charged once per group since \(\sum_{w\ge c}1/w=O_c(1)\), and on the large-norm side \(w+U/X\ll_C w\). The total top main term is \(O(H/L^2)\). The bottom main term after signed polynomial extraction and the two reciprocal-prime weights, when multiplied by \(H/(Uw)\), is
\[
 O_{C,\beta}\!\left(\frac{H(1+\log L)}{L^3}
                \left(\frac U X+\frac{X}{UK^2}\right)\right).
\]
Here \(\sum_U U/X\ll_C1\) and \(X/(UK^2)\le L^{-2}\). There are \(O(L)\) widths per group and \(O(L)\) groups, so the bottom main total is \(O(H(1+\log L)/L^2)\). Together with the near count this proves the theorem.

The whole-interval split retains exact clipping and the closed upper disk minus closed lower disk convention; a separate equality atom in the full physical formula is charged once. The finite replay checks natural-scale harmonic marks in the short-bottom regime, genuine shared-bottom-pivot digits, and closed affine bounds. The result applies only to the stated balanced bulk block, and leaves the full pointwise Boolean estimate open.
