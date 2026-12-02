# The even-half-gap mod-3 theorem for ordinary canonical two squares

Let \(r(k)\) count integer \(0\le x\le y\) with \(x^2+y^2=k\); \(r(0)=1\), and \(r(k)=0\) for \(k<0\). Let \(0\le s<t=s+2H\) be integer shifts with \(H\) positive and even, and \(Y=X-t\ge0\). Write \(H_{\rm odd}=H/2^{v_2(H)}\) and \(\sigma_{-1}(m)=\sum_{g\mid m}1/g\). Within the canonical pair correlation at represented residue \(j\bmod3\), let \(C_{E,j}\) and \(C_{O,j}\) count pairs with even and odd components, respectively, of both \(D=U-V\) and \(S=U+V\). Then
\[
\begin{aligned}
 C_{E,j}(X)&=Y\lambda_j\frac{3}{32}\sigma_{-1}(H/2)
      +O_\epsilon((1+Y+H)^{15/16+\epsilon}),\\
 C_{O,j}(X)&=Y\lambda_j\frac1{16}\sigma_{-1}(H_{\rm odd})
      +O_\epsilon((1+Y+H)^{15/16+\epsilon}).
\end{aligned}
\]
These are separate **canonical** asymptotics, uniform in \(H,Y,s\). In the corresponding signed counts the main coefficients are \(6\,\sigma_{-1}(H/2)\lambda_j\) and \(4\,\sigma_{-1}(H_{\rm odd})\lambda_j\). With \(e=v_3(H)\), the shares \(\lambda_j\) are common to both charts.

- If \(e=0\), the residue distinct from \(s,t\bmod3\) has share \(2/3\), and each other residue has share \(1/6\).
- If \(e=1\), the common residue \(s\equiv t\bmod3\) has count exactly zero, and the other shares are \(1/2,1/2\).
- If \(e\ge2\), put \(S_e=\sum_{i=0}^e3^{-i}\). The common residue has share \(S_{e-2}/(9S_e)\), and each other residue has share \(2/(3S_e)\).

The power saving holds in particular for \(H\le(1+Y)^{16/15-\delta}\) for any fixed \(0<\delta<1/15\), with \(\epsilon\) sufficiently small. The integer-window version follows by endpoint subtraction.

## The two exact determinant charts

Take vectors \(U,V\) with squared lengths \(n-s,n-t\). Then \(D\cdot S=2H\) and \(D\equiv S\bmod2\). Because \(2H\) is even, both components of \(D\) have the same parity, as do both components of \(S\).

In the **even** chart, write \(D=2(a,b)\), \(S=2(d,-c)\). Then \(J=\det M=H/2\) for \(M=(a,b;c,d)\), with no additional mod-\(2\) constraint. The inverse is \(U=(d+a,b-c)\), \(V=(d-a,-c-b)\), and
\[
 \|M\|_F^2=n-s-H,\qquad T_E^2=Y+H.
\]
In the **odd** chart, write \(D=(a+b,a-b)\), \(S=(d-c,d+c)\), so \(J=\det M=H\), and
\[
 \|M\|_F^2=2(n-s-H),\qquad T_O^2=2(Y+H).
\]
Both rows of \(M\bmod2\) have exactly one nonzero entry. As \(J=H\) is even, the row supports agree. The allowed parity classes are precisely
\[
 \begin{pmatrix}1&0\\1&0\end{pmatrix},
 \qquad
 \begin{pmatrix}0&1\\0&1\end{pmatrix}.
\]
The inverse \(U=(S+D)/2,\ V=(S-D)/2\) gives the exact integer vectors. Both transformations preserve the zero-norm endpoint. The represented residue requires \(\|M\|_F^2\equiv j-s-H\bmod3\) in the even chart, and \(2(j-s-H)\bmod3\) in the odd chart.

Signed row and column quarter rotations and overall sign preserve both charts' parity conditions, squared norm, and determinant. They move any selected largest absolute entry to a positive top-left pivot \(a\). All ties combined contribute \(O_\epsilon(T^{1+\epsilon})\) in either chart. A tie with \(b\) or \(c\) forces \(a\mid J\) and, after choosing the tied sign, leaves \(O(a)\) choices because the other two entries differ by the fixed quotient up to sign. Sum over \(a\mid J,\ a\le T\). A tie with \(d\) imposes \(bc=\pm a^2-J\); for a nonzero right side the divisor bound gives \(O_\epsilon((1+T^2)^\epsilon)\) pairs at each \(a\le T\). If it is zero then \(a^2=J\), with \(O(a)\) choices. Each of the eight unique-max sectors is handled by one fixed rotation to the positive pivot, retaining any canonical wedge constraints after that rotation.

## Primitive top rows and the mod-3 rectangle estimate

Write \(a=gA,\ b=gB\) for \(g=\gcd(a,b)\), so \(g\mid J\), \((A,B)=1\), and \(h=J/g\) satisfies \(Ad-Bc=h\). The even chart allows every \(g\mid J\). The odd chart requires \(g\) odd. For a positive unique-max pivot set \(x=b/a=B/A,\ y=c/a\).

In the even chart use \(q=A,\ r_1=B,\ w_1=c\), so \(r_1w_1\equiv-h\bmod q\) with \(r_1\) a unit. In the odd chart the two pivot parities give the following exact graphs.

- For even \(A\), the matching support condition makes \(B,d\) odd and \(c\) even. Put \(q=2A,\ r_1=B,\ w_1=c\). The graph is \(r_1w_1\equiv A-h\bmod2A\). The unit \(r_1\) is odd, the multiplier is even, and the lifted congruence forces \(d\) odd.
- For odd \(A\), \(B,d\) are even and \(c\) is odd. Put \(q=A,\ r_1=B/2,\ w_1=(c-1)/2\). Then \(r_1(2w_1+1)\equiv-h/2\bmod A\), where division denotes inversion of \(2\). The determinant quotient \(d\) is automatically even.

For \(A=1\), handle \(B=0,d=h,|c|<g\) directly at cost \(O(g)\), and charge its main-term weight the same way. The sum is \(O(T\tau(J))\). In all other cases the unprescribed rectangle main weight per unit area is \(g\gamma\varphi(q)\), with \(\gamma=1\) in the even chart and \(\gamma=1/4\) in the odd chart. Indeed the \(r_1,w_1\) intervals for a rectangle with side lengths \(|I_x|,|I_y|\) have lengths \(A|I_x|,gA|I_y|\) in the even chart. In the odd chart they have lengths \(q|I_x|/2,gq|I_y|/2\). In the odd-\(A\) case the translation from \(c=2w_1+1\) does not change the length. Multiply the interval product by \(\varphi(q)/q^2\).

Fix \(p=3\). At each \(g\) prescribe a class \((A_0,B_0;c_0,d_0)\bmod p\) of the reduced determinant matrix, with nonzero first row and determinant \(h\bmod p\). This avoids inverting \(g\) at the singular prime. Restrict \(A\equiv A_0\bmod p\), and prescribe the induced residues of \(r_1,w_1\bmod p\). If \(p\nmid A\), then \(d_0\) is already determined by the determinant, and the two prescribed progressions give factor \(1/p^2\) in the rectangle weight because \(p\) is a unit mod \(q\).

If \(p\mid A\), specify \(d_0\) by lifting to \(Q=pq\). In the even chart the new multiplier becomes \(Ad_0-h\bmod Q\). In the odd chart with even \(A\) choose the odd lift \(\delta\bmod2p\) of \(d_0\) and use \(A\delta-h\bmod Q\). In the odd chart with odd \(A\) use \((Ad_0-h)/2\bmod Q\) for the product \(r_1(2w_1+1)\). The fourth entry now has the right residue in every case. The prescribed unit \(r_1\bmod p\) forces the other graph coordinate mod \(p\), even when the multiplier vanishes mod \(p\). There are \(\varphi(Q)/(p-1)=p\varphi(q)/(p-1)\) such unit residues. The effective rectangle weight has factor \(1/[p(p-1)]\) relative to \(g\gamma\varphi(q)\), by using the same interval lengths and the denominator \(Q^2\). In all cases the base multiplier has gcd at most \(2(A,h)\) with \(q\), and the lifted one \(k'\) satisfies \((k',Q)\le2p(A,h)\), since it reduces to the original multiplier mod \(q\).

For both rectangle counts, use the complete bound
\[
 \left|K(L,M;Q)\right|
 =\left|\sum_{z\bmod Q}^{*}e^{2\pi i(Lz+Mz^{-1})/Q}\right|
 \ll_\epsilon Q^{3/4+\epsilon}(L,M,Q)^{1/4}.
\]
Here the star restricts to units. For a prime \(\ell\), the fourth moment over both frequencies is at most \(3\ell^2(\ell-1)^2\) by orthogonality. For equal sums and equal sums of inverses, a nonzero common sum specifies the pair product, up to the two orders. For common sum zero there are at most \((\ell-1)^2\) quadruples. When both frequencies are nonzero, scaling the summation variable gives \(\ell-1\) frequency pairs with equal absolute value, yielding the \(\ell^{3/4}\) bound. If just one frequency is zero the sum is \(-1\).

At \(\ell^e,\ e\ge2\), first take at least one frequency a unit. Write \(z=z_0+\ell^{\lceil e/2\rceil}v\), and expand the inverse to first order. The sum over \(v\) vanishes unless \(Lz_0^2\equiv M\bmod\ell^{\lfloor e/2\rfloor}\). With one frequency a nonunit there are no unit roots. With both units there are at most two roots for odd \(\ell\) and four for \(\ell=2\), by factoring the difference of two squares. For odd roots at \(2\) one of the sum and difference has valuation exactly one, giving at most four lifts from the two signs modulo \(2^{\lfloor e/2\rfloor-1}\) when that exponent is positive. The bound after counting lifts to the \(z_0\) modulus is \(4\ell^{\lceil e/2\rceil}\le4\ell^{3e/4}\). A common factor \(\ell^v\) of both frequencies reduces the modulus and multiplies the sum by \(\ell^v\); the case \(v=e\) is trivial. CRT and \(4^{\omega(Q)}\ll_\epsilon Q^\epsilon\) prove the complete estimate.

Discrete Fourier expansion of a residue interval has normalized coefficients \(O((1+|L|)^{-1})\) at centered frequencies. The affine changes modulo \(Q\) use unit slopes, so their constant terms contribute only phases and their unit slopes preserve the frequency gcd estimates. For \(p\nmid A\), this includes the substitutions in the two prescribed progressions. For \(p\mid A\), expand the restriction \(r_1\equiv r_0\bmod p\), shifting the first frequency \(L\) by \(jQ/p\) for \(j\bmod p\). For each shifted term
\[
 (L+jQ/p,M k',Q)\le 2p^2(A,h)(L,M,Q).
\]
Indeed the shift is zero modulo \(Q/p\), and increasing the modulus from \(Q/p\) to \(Q\) loses at most a factor \(p\); the multiplier loses at most \((k',Q)\). The zero pair of interval frequencies is taken exactly using \(\varphi(Q)/(p-1)\). For the remaining pairs the weighted sum of the gcd factors is \(O_\epsilon(Q^\epsilon)\). To check this, majorize \((L,M,Q)^{1/4}\) by \(\sum_{d\mid(L,M,Q)}d^{1/4}\). With both frequencies nonzero the reciprocal-frequency sums give \(O((\log(2Q))^2\sum_d d^{-7/4})\). With one zero they give \(O(\log(2Q)\tau(Q))\). Each of the two original intervals splits into complete periods and end intervals, with \(O(g)\) pieces in total pairs since the first interval has length \(O(q)\) and the second length \(O(gq)\). Thus in both cases the rectangle error, including interval rounding in the main terms, is
\[
 O_{\epsilon,p}\big(g (A,h)^{1/4} A^{3/4+\epsilon}\big).
\]


## Totient progression and the mod-3 class weights

The weights \(w(A)=\varphi(q)\) have a leading summatory coefficient \(\kappa Z^2\), with error \(O(Z\log(2Z))\). For the even chart \(\kappa=1/(2\zeta(2))\), since \(q=A\). For the odd chart \(w(A)=\varphi(A)\) at odd \(A\) and \(2\varphi(A)\) at even \(A\), so \(\kappa=2/(3\zeta(2))\). Indeed \(\varphi(A)=\sum_{d\mid A}\mu(d)A/d\) gives the usual \(Z^2/(2\zeta(2))\) aggregate and \(Z^2/(3\zeta(2))\) on odd \(A\), by summing the integer or odd-integer progression. For either weight, excluding \(p\mid A\) multiplies the main term by \((1-1/p)/(1-1/p^2)=p/(p+1)\); each nonzero class has equal main term. This follows by restricting \(d\) to be prime to \(p\) in the divisor sum and summing \(A/d\) in its progression modulo \(p\), or modulo \(2p\) for the odd sum. The progression errors \(O_p(Z/d+1)\) and the reciprocal-square tail give \(O_p(Z\log(2Z))\). Thus a specific \(A\bmod p\) has weight share \(1/(p+1)\) for zero and \(p/(p^2-1)\) otherwise. Multiplying by the two rectangle factors above gives \(1/[p(p^2-1)]=1/24\) in either case. All allowed reduced classes have the same coefficient at fixed \(g\).

Let the set of allowed \(g\)'s be all divisors of \(J\) in the even chart and the odd divisors of \(J\) in the odd chart. If \(e=0\), all \(g\) are units mod \(3\); scaling the first row transfers uniformity on the 24 reduced classes to uniformity on the original classes \(\det M\equiv J\). If \(e\ge1\), put \(W=\sum_{g\ {\rm allowed},\,3\nmid g}1/g\) and \(B=\sum_{i=1}^{e-1}3^{-i}\), with \(B=0\) for \(e=1\). Each admissible \(3\)-free divisor has all its multiples by \(3^i\), \(0\le i\le e\), in the allowed set; this is true also in the odd chart.

For \(i=v_3(g)=0\), the reduced determinant is zero and the original top row is nonzero, so there is one reduced class per original rank-one class with nonzero top row. For \(1\le i<e\), the reduced determinant is zero while the original top row vanishes. A fixed nonzero bottom row then permits two nonzero multiples for the reduced top row, and a zero bottom row permits all eight nonzero top rows. For \(i=e\), the reduced determinant is a unit, so a nonzero bottom row permits three top rows and a zero bottom row permits none. In units of the single reduced-class weight before \(1/g\), every original rank-one class has combined weight \(W\): for zero top row this uses \(2B+3\cdot3^{-e}=1\). The original zero class has weight \(8WB\). Their total is \(24WS_e\).

The real-linear matrix-to-vector maps have inverses mod \(3\). For \(e=0\) the two norm residues differ; the number of vector pairs in class \(j\) is \(16\) if both norms are nonzero, and \(4\) if one norm is zero. The norm mod \(3\) has one vector of norm zero and four for each nonzero value. For \(e\ge1\) the norm residues agree. If both vanish only the zero matrix occurs, because the form is anisotropic mod \(3\). Each of the other represented classes has 16 rank-one matrices. Thus the combined weights give exactly the \(\lambda_j\) in the theorem, in both charts.

## Keeping the canonical wedges in the lattice count

The constraints \(0\le U_1\le U_2\) and \(0\le V_1\le V_2\) are four homogeneous linear inequalities in the entries of \(M\), for either transform. After moving one of the eight unique-max sectors to the positive top-left pivot, they remain homogeneous linear inequalities. We apply the rectangle estimate on the rotated constrained region. This will give a canonical main term in each chart directly.

In the normalized variables with \(z=J/a^2\), the region satisfies
\[
 |x|,|y|<1,\qquad |xy+z|<1,\qquad
 1+x^2+y^2+(xy+z)^2\le T^2/a^2.
\]
For nonempty region \(0<z<2\), and the max-entry bound is \(xy<1-z\). At fixed \(a,x\), the norm condition gives a \(y\)-interval centered at \(-xz/(1+x^2)\), with squared radius \(T^2/[a^2(1+x^2)]-1-z^2/(1+x^2)^2\). On each half of the \(x\)-interval the real-radius domain is an interval, by the quadratic in \(1+x^2\). The center is monotone and bounded by one in magnitude; the radius can be clipped at two. Before clipping, its square as a function of \(w=1+x^2\) has derivative \((-T^2 w/a^2+2z^2)/w^3\), changing sign at most once. Thus the endpoints have uniformly bounded variation. The extra max-entry cut uses the monotone endpoint \((1-z)/x\), clipped to \([-1,1]\) on each half.

Each rotated wedge inequality becomes
\[
 L_0+L_1 x+L_2y+L_3(xy+z)\ge0.
\]
For fixed \(a\), on either side of a zero of \(L_2+L_3x\), its boundary for \(y\) is a fractional-linear function of \(x\), monotone after clipping to \([-1,1]\). An identically zero coefficient of \(y\) instead restricts \(x\) by an affine inequality. The finitely many exceptional vertical lines can be included as degenerate outer rectangles. Taking lower-endpoint maxima and upper-endpoint minima preserves a uniform variation bound, with the intersection taken as empty when the bounds cross. Divide each interval of continuity into strips of width at most \(1/K\). Inner and outer rectangles use the respective extrema of the lower and upper endpoints. Their area gap is \(O(1/K)\), by summing the endpoint oscillations. Open inner rectangles and closed outer rectangles cover the issue of boundary atoms. The number of rectangles is \(O(K)\), uniformly in \(a,T,J\) and in each of the eight prescribed sector constraints.

Write \(f(a)\) for the area in \((x,y)\) of this constrained region. At fixed \((x,y)\), the norm inequality is a convex sublevel interval in \(a^2>0\), since its left side is \((1+x^2)(1+y^2)a^2+J^2/a^2+2Jxy\). The max-entry cut is a lower half-line on \(a^2\). Each wedge condition is a linear inequality in \(a^2\) after multiplication by \(a^2\). Thus the admissible \(a\)'s form an interval and \(f(a)\) has total variation at most eight by integration over the square.

## Exact volume, summation and constants

For a positive-pivot region, the determinant slab derivative is \(\int a f(a)\,da\). To see this, take the volume of the region with \(|\det M-J|\le\eta\) and divide by \(2\eta\). In the pivot chart integrate \(d\) first. The limiting interval length divided by \(2\eta\) is \(1/a\) when the exact fourth entry is admitted; then \(db\,dc=a^2\,dx\,dy\). Dominated convergence applies because the pivot is bounded below by \(\sqrt{J/4}\) when \(\eta<J/2\). Boundary equalities in this chart lie in nonzero polynomial zero sets of area zero in the three free variables. This includes the wedge planes. The sum of the eight rotated-sector integrals is the full determinant slab derivative with the desired canonical constraints. The tied sectors have slab volume zero.

Without wedge constraints this derivative for \(\|M\|_F^2\le T^2,\ \det M=J\) is \(\pi^2(T^2-2J)\). In fact, if the first row has length \(r\), the second row's perpendicular coordinate is \(J/r\) on the determinant surface. Integrating the parallel coordinate and then using polar coordinates for the first row gives
\[
 4\pi\int_0^T \sqrt{(T^2-r^2-J^2/r^2)_+}\,dr.
\]
After \(u=r^2\), the radial integral is \(\tfrac12\int_{u_-}^{u_+}\sqrt{(u_+-u)(u-u_-)}/u\,du\), where \(u_\pm\) solve \(u^2-T^2u+J^2=0\). With \(\xi=(u_++u_-)/2,\ \eta_0=(u_+-u_-)/2\), substitute \(u=\xi+\eta_0\cos\theta\). Dividing \(\eta_0^2\sin^2\theta\) by this denominator and using \(\int_0^\pi(\xi+\eta_0\cos\theta)^{-1}\,d\theta=\pi/\sqrt{\xi^2-\eta_0^2}\) gives \(\pi(T^2-2J)/4\) for the radial integral. The cosine integral follows by the tangent half-angle substitution; the repeated root gives zero.

For each chart, both \(\|M\|_F^2\) and \(\det M\) depend only on the squared lengths of its two vector images. In the even chart their sum is \(2\|M\|_F^2\) and their difference is \(4\det M\); in the odd chart the sum is \(\|M\|_F^2\) and the difference is \(2\det M\). The change of variables to the two real vectors is linear with constant nonsingular Jacobian. Thus the two polar angles have uniform product measure in each slab. The canonical wedge has fraction \(1/8\) of each angle, so the wedge-restricted volume derivative, summed over sectors, is
\[
 \frac{\pi^2}{64}(T^2-2J).
\]
This is a statement about the geometric main term.

For each fixed \(g\) and allowed reduced class mod \(3\), the rectangle main terms and totient progression give, by partial summation in \(A\), weight
\[
 \frac{2\gamma\kappa}{24g}\int a f(a)\,da.
\]
Indeed \(a=gA\), and the factors from the residue progression and the rectangle count multiply to \(1/24\). The error in partial summation is \(O(T\log(2T))\) per \(g\) using bounded variation of \(f\). Summing the main-term area-gap errors over \(a,g\) gives \(O(T^2\sigma_{-1}(J)/K)\). The completion error is controlled by the averaged gcd:
\[
 \sum_{A\le Z} A^{3/4+\epsilon}(A,h)^{1/4}
 \ll_\epsilon Z^{7/4+\epsilon}\sum_{d\mid h}d^{-3/4}.
\]
Bound the gcd power by \(\sum_{d\mid(A,h)} d^{1/4}\) and count at most \(Z/d\) multiples. With \(Z=T/g\), multiplying by \(g\) and summing \(g\mid J\) yields \(O_\epsilon(T^{7/4+\epsilon})\), absorbing divisor factors because \(J\le T^2/2\). The \(O(K)\) rectangle errors and area-gap error then total \(O_\epsilon(T^{15/8+\epsilon})\) for \(K=\lceil T^{1/8}\rceil\). The tie, \(A=1\), and totient errors are smaller. The number of sectors and possible classes mod \(3\) is bounded, so the estimate has no additional valuation dependence.

Summing over reduced classes, allowed \(g\)'s, and rotated sectors with the selected represented residue multiplies the wedge volume by \(2\gamma\kappa\,\lambda_j\sum_{g\ {\rm allowed}}1/g\). In the even chart \(2\gamma\kappa=1/\zeta(2)\) and \(T^2-2J=Y\), giving \(3\lambda_j Y\sigma_{-1}(H/2)/32\). In the odd chart \(2\gamma\kappa=1/(3\zeta(2))\) and \(T^2-2J=2Y\), giving \(\lambda_j Y\sigma_{-1}(H_{\rm odd})/16\). Here \(\zeta(2)=\pi^2/6\). The signed main terms use the full volume and are 64 times as large. The common error is as claimed since \(T^2\) equals \(Y+H\) or \(2(Y+H)\).

For \(f=v_2(H)\ge1\), summing the canonical chart coefficients gives
\[
 \frac{3}{32}\sigma_{-1}(H/2)+\frac{1}{16}\sigma_{-1}(H_{\rm odd})
 =\frac{2-3/2^{f+1}}8\,\sigma_{-1}(H_{\rm odd}).
\]
This is the known unrestricted coefficient at gap \(2H\), whose valuation at \(2\) is \(f+1\). In the common mod-\(3\) residue for \(e\ge2\), nonzero contributions require both norms divisible by \(9\). The exact substitution \(n=t+9k\), \(r(9k)=r(k)\), preserves both \(D,S\) parities because division of their coordinates by \(3\) is by an odd factor. The common share in each chart is therefore also checked by the chart coefficient at \(H/9\) and available length \(Y/9\). [Unrestricted coefficient, Chamizo equation (1.2)](https://doi.org/10.1007/s00009-021-01959-3)

## Native controls and standalone replay

Native shifts \(2,6\) have both branches: at \(n=6\), \(U=(0,2),V=(0,0)\) is even-chart, while at \(n=7\), \(U=(1,2),V=(0,1)\) is odd-chart. A stronger finite check uses \(n=19\), \(U=(1,4),V=(2,3)\). This canonical pair is odd-chart, but its 64 signed ordered images split 32–32 across the two charts. The proof's wedge-volume argument handles that distinction.

The exact replay compares signed, canonical, and determinant enumeration separately in each chart. It checks both possible lifted pivot moduli and the rotated canonical wedges, and computes the mod-\(3\) local shares independently by counting determinant lifts, including \(v_3(H)=1,2\) at native shifts \(2,14\) and \(10,82\). It checks the unrestricted coefficient for representative even half-gaps. On \((X,2X]\), subtract the two initial counts with their exact integer endpoints, using \((2X-t)_+-(X-t)_+\) as the main length. At shifts \(8,28\) the replay includes both labels \((1,2),(3,0)\) at \(28\), and tests the physical window \((107/4,107/2]\). [Public original witness labels](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The controls use finite exact arithmetic. The analytic argument proves the uniform estimate.
