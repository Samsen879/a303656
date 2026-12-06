# The mod-3 canonical correlation for odd \(H\) with \(v_3(H)\ge2\)

Let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\), setting \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Take integer shifts \(0\le s<t=s+2H\) with \(H\) odd and \(H=3^e u\), \(e\ge2\), \(3\nmid u\). Put \(Y=X-t\ge0\) and \(\sigma_{-1}(d)=\sum_{g\mid d}1/g\). Then
\[
 \sum_{\substack{t\le n\le X\\n\equiv j\bmod3}}r(n-s)r(n-t)
 =
 Y\begin{cases}
   \sigma_{-1}(H/9)/144 &j\equiv s\equiv t\bmod3,\\
   \sigma_{-1}(u)/24 &j\not\equiv s\bmod3
 \end{cases}
 +O_\epsilon((1+Y+H)^{15/16+\epsilon}).
\]
The constant in the error has no additional dependence on \(e\). As in the nonsingular and valuation-one cases, this yields a power saving for \(H\le(1+Y)^{16/15-\delta}\) for every fixed \(0<\delta<1/15\), by choosing \(\epsilon\) sufficiently small. No even-\(H\) case is used.

Writing \(S_e=\sum_{i=0}^e3^{-i}\), the normalized local shares are \(S_{e-2}/(9S_e)\) on the common residue and \(2/(3S_e)\) on each of the other two. In particular the shares are \(1/13,6/13,6/13\) for \(H=9\), and \(1/10,9/20,9/20\) for \(H=27\), with the common residue listed first.

## Exact inert reduction and an independent local check

If \(3\mid x^2+y^2\), then \(3\mid x,y\), since the norm mod \(3\) vanishes only at the zero vector. Scaling both nonnegative coordinates by \(3\) gives \(r(9k)=r(k)\), including \(k=0\). In the common represented residue \(n\equiv s\equiv t\bmod3\), a nonzero pair contribution requires \(n\equiv t\bmod9\). Conversely, at \(n=t+9k\), the pair contribution is exactly \(r(k+2H/9)r(k)\). In particular on the real physical window \((X,2X]\) the exact common-class sum is
\[
 \sum_{\lfloor (X-t)/9\rfloor<k\le\lfloor(2X-t)/9\rfloor}
 r(k+2H/9)r(k).
\]
The convention at negative arguments makes this identity valid even when the lower floor is negative. On the initial cut the rescaled available length is \(Y/9\). The ordinary unconditional coefficient for the reduced odd half-gap \(H/9\) is \(\sigma_{-1}(H/9)/16\), agreeing with the common-residue coefficient above. The unconditional calculation below also derives that coefficient by summing the reduced pivot classes. [Independent unrestricted coefficient, Chamizo equation (1.2)](https://doi.org/10.1007/s00009-021-01959-3)

The local determinant density makes the need for the intermediate gcd strata explicit. For \(k\ge e+1\) let \(N_k(H)\) count matrices mod \(3^k\) with determinant \(H\) mod \(3^k\), and normalize by \(3^{3(k-1)}\). For \(e=0\), the normalized count is \(24\): choose a nonzero first row mod \(3\), then one of three second rows with the prescribed determinant. Each class lifts in \(27\) ways at every next level because the derivative of the determinant has a unit entry. For \(e\ge1\) there are \(32\) rank-one classes mod \(3\), all with the same \(27\)-lift property. At \(e=1\) the zero matrix has no lift to determinant \(H\bmod9\). At \(e\ge2\) the zero fiber is \(M=3M'\), with \(M'\bmod3^{k-1}\) and \(\det M'\equiv H/9\bmod3^{k-2}\). Each solution mod \(3^{k-2}\) gives \(3^4\) lifts of \(M'\). Thus the normalized count is \(D_0=24,\ D_1=32,\ D_e=32+D_{e-2}/9\), so \(D_e=24S_e\).

The zero class is the common represented residue. Indeed, in the invertible change between determinant matrices and norm vectors, the two norms coincide mod \(3\), and if both vanish both vectors vanish. The other two residues have 16 rank-one classes each, since there are four vectors for a specified nonzero norm mod \(3\). The shares are therefore \((D_e-32)/D_e=S_{e-2}/(9S_e)\) in the common residue and \(16/D_e=2/(3S_e)\) for each other residue. Counting only mod \(9\) establishes the common-class support constraint, but it leaves the lift density at exact valuation unresolved. The replay counts prescribed determinant mod \(27\) and \(81\) for \(H=9,27\), respectively, by independent linear congruence counts.

## Exact lattice and determinant reduction

Count signed ordered vectors \(U,V\in\mathbb Z^2\) of squared lengths \(n-s,n-t\). Their difference \(D=U-V\) and sum \(S=U+V\) satisfy \(D\cdot S=2H,\ D\equiv S\bmod2\). The components of \(D\) have the same parity because the dot product is even. They cannot both be even since \(2H\not\equiv0\bmod4\). Thus both components of both vectors are odd, and writing
\[
 D=(a+b,a-b),\qquad S=(d-c,d+c)
\]
gives an exact bijection with
\[
 M=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
 \det M=H,\qquad M\bmod2\in\left\{I,\begin{pmatrix}0&1\\1&0\end{pmatrix}\right\}.
\]
The inverse is \(U=(S+D)/2,\ V=(S-D)/2\). The squared Frobenius norm is \(2(n-s-H)\). Hence \(n\le X\) is exactly \(\|M\|_F^2\le T^2=2(Y+H)\), with \(n\equiv j\bmod3\) corresponding to \(\|M\|_F^2\equiv2(j-s-H)\bmod3\). The bijection includes \(n=t\), where \(V=0\).

## Ties and the full set of pivots

Signed row and column rotations and overall sign send any chosen maximal entry to a positive top-left entry \(a\). They preserve determinant, the allowed parity classes, and squared norm. If the maximum is unique, each of the eight positions and signs has the same count in a given norm residue. Thus the untied count is eight times the count with \(a>0\) and all three other entries strictly smaller in magnitude.

Ties have total contribution \(O_\epsilon(T^{1+\epsilon})\), from all matrix residue classes combined. After the rotation, \(b\) and \(c\) have parity opposite to \(a\), so \(|b|=a\) or \(|c|=a\) is impossible. A tie with \(d\) means \(bc=\pm a^2-H\). For nonzero right-hand side there are \(O_\epsilon((1+T^2)^\epsilon)\) ordered signed divisor pairs, because \(a\le T\) and \(H\le T^2/2\). Sum over \(a\). If the right-hand side is zero then \(a^2=H,\ d=a\), and \(bc=0\) gives \(O(a)\) pairs. Rename \(\epsilon\) to obtain the stated bound. In particular no cutoff \(a>H\) or \(a>\sqrt H\) is needed.

Write \(a=gA,\ b=gB\), \(g=\gcd(a,b)\mid H\), and \(h=H/g\). When \(A\) is even the determinant and parity constraints are
\[
 (B,A)=1,\qquad Bc\equiv-h\bmod 2A.
\]
Indeed this forces \(B,c\) odd and \(d\) even. Set \(q=2A\), \(r=B,\ w=c\). When \(A\) is odd use \(B=2r,\ c=2w,\ q=A\); then \(rw\equiv-h4^{-1}\bmod A\) with \(r\) a unit, and \(d\) is automatically odd. In both cases \(x=b/a=2r/q,\ y=c/a=2w/(gq)\) lie in \((-1,1)\). Let \(k\) denote the product multiplier in the resulting graph \(w\equiv k r^{-1}\bmod q\). For \(A\ge2\) it satisfies \((k,q)=(A,h)\), since \(h\) is odd.

If \(A=1\), then \(b=0,\ d=h,\ a=g\). There are at most \(O(g)\) matrices, so this case and its main-term weight can be charged together by \(O(T\tau(H))\) over the divisors. The arithmetic counting below uses \(A\ge2\).

## A rectangle estimate with a fixed odd-prime residue

Fix \(p=3\). The correct modulus-\(p\) datum at a pivot is the **reduced** matrix
\[
 \widetilde M=\begin{pmatrix}A&B\\c&d\end{pmatrix},\qquad \det\widetilde M=h,
\]
where \(a=gA,b=gB\), with \(g\mid H\) and \((A,B)=1\). Prescribe \(\widetilde M_0=(A_0,B_0;c_0,d_0)\bmod p\) with determinant \(h\bmod p\) and \((A_0,B_0)\ne(0,0)\). Fix \(A\equiv A_0\bmod p\), and use the resulting residues \(r_0,w_0\bmod p\) of \(r,w\). These come directly from \(B_0,c_0\) and division by \(2\) in the odd-\(A\) case. No inversion of \(g\bmod p\) is involved. This formulation permits both \(p\mid g\) and \(p\mid h\).

If \(p\nmid A\), the residue \(d_0\) is determined by \(A_0,B_0,c_0\) and the reduced determinant. The congruence \(rw\equiv k\bmod q\) retains modulus \(q\), while \(r\equiv r_0,\ w\equiv w_0\bmod p\) are enforced by writing \(r=r_0+pR,\ w=w_0+pW\). The affine substitutions are invertible modulo \(q\). For a rectangle in \((x,y)\) of area \(A_{\rm rect}\), the intervals in \(R,W\) have lengths \(q|I_x|/(2p),\ gq|I_y|/(2p)\), up to bounded rounding. The rectangle count has main term
\[
 \frac{g\varphi(q)}{4p^2} A_{\rm rect}.
\]

If \(p\mid A\), the reduced determinant fixes \(B_0c_0=-h\bmod p\), with \(B_0\) a unit. Thus \(c_0=0\) when \(p\mid h\) and \(c_0\) is a unit when \(p\nmid h\). To enforce \(d_0\), lift \(q\) to \(Q=pq\) as follows.

- For even \(A\), choose the even residue \(\delta\bmod2p\) congruent to \(d_0\bmod p\). The new product congruence is \(rw\equiv A\delta-h\bmod 2pA\).
- For odd \(A\), the congruence is \(rw\equiv(A d_0-h)4^{-1}\bmod pA\), with \(d\) already odd.

Reducing the lifted multiplier modulo \(q\) recovers the original multiplier, so \((k',Q)\le p(A,h)\). When \(p\mid h\), \(k'\) need not be a unit at \(p\); the graph only inverts \(r\), which is a unit. The modulus \(pq\) is essential to fix \(d_0\), and the graph can have \(w\equiv0\bmod p\). Restrict the unit \(r\bmod Q\) to \(r\equiv r_0\bmod p\). Then the graph condition automatically gives \(w\equiv w_0\bmod p\). There are exactly \(\varphi(Q)/(p-1)\) complete unit residues of this type. The intervals in \(r,w\) now have lengths \(q|I_x|/2,\ gq|I_y|/2\), up to bounded rounding. Since \(\varphi(Q)=p\varphi(q)\), the rectangle count has main term
\[
 \frac{g\varphi(q)}{4p(p-1)} A_{\rm rect}.
\]

To prove both error terms, use the complete bound
\[
 \left|K(L,M;Q)\right|
 =\left|\sum_{z\bmod Q}^{*}e^{2\pi i(Lz+Mz^{-1})/Q}\right|
 \ll_\epsilon Q^{3/4+\epsilon}(L,M,Q)^{1/4}.
\]
Here the star restricts to units. For a prime \(\ell\), the fourth moment over both frequencies is at most \(3\ell^2(\ell-1)^2\) by orthogonality. For equal sums and equal sums of inverses, a nonzero common sum specifies the pair product, up to the two orders. For common sum zero there are at most \((\ell-1)^2\) quadruples. When both frequencies are nonzero, scaling the summation variable gives \(\ell-1\) frequency pairs with equal absolute value, yielding the \(\ell^{3/4}\) bound. If just one frequency is zero the sum is \(-1\).

At \(\ell^e,\ e\ge2\), first take at least one frequency a unit. Write \(z=z_0+\ell^{\lceil e/2\rceil}v\), and expand the inverse to first order. The sum over \(v\) vanishes unless \(Lz_0^2\equiv M\bmod\ell^{\lfloor e/2\rfloor}\). With one frequency a nonunit there are no unit roots. With both units there are at most two roots for odd \(\ell\) and four for \(\ell=2\), by factoring the difference of two squares. For odd roots at \(2\) one of the sum and difference has valuation exactly one, giving at most four lifts from the two signs modulo \(2^{\lfloor e/2\rfloor-1}\) when that exponent is positive. The bound after counting lifts to the \(z_0\) modulus is \(4\ell^{\lceil e/2\rceil}\le4\ell^{3e/4}\). A common factor \(\ell^v\) of both frequencies reduces the modulus and multiplies the sum by \(\ell^v\); the case \(v=e\) is trivial. CRT and \(4^{\omega(Q)}\ll_\epsilon Q^\epsilon\) prove the complete estimate.

Discrete Fourier expansion of a residue interval has normalized coefficients \(O((1+|L|)^{-1})\) at centered frequencies. For \(p\nmid A\), the substitutions above merely multiply those frequencies by \(p^{-1}\) in the complete sum. For \(p\mid A\), expand the restriction \(r\equiv r_0\bmod p\), shifting the first frequency \(L\) by \(jQ/p\) for \(j\bmod p\). For each shifted term
\[
 (L+jQ/p,M k',Q)\le p^2(A,h)(L,M,Q).
\]
Indeed the shift is zero modulo \(Q/p\), and increasing the modulus from \(Q/p\) to \(Q\) loses at most a factor \(p\); the multiplier loses at most \((k',Q)\). The zero pair of interval frequencies is taken exactly using \(\varphi(Q)/(p-1)\). For the remaining pairs the weighted sum of the gcd factors is \(O_\epsilon(Q^\epsilon)\). To check this, majorize \((L,M,Q)^{1/4}\) by \(\sum_{d\mid(L,M,Q)}d^{1/4}\). With both frequencies nonzero the reciprocal-frequency sums give \(O((\log(2Q))^2\sum_d d^{-7/4})\). With one zero they give \(O(\log(2Q)\tau(Q))\). Each of the two original intervals splits into complete periods and end intervals, with \(O(g)\) pieces in total pairs since the \(r\)-length is at most \(q\) and the \(w\)-length at most \(gq\). Thus in both cases the rectangle error, including interval rounding in the main terms, is
\[
 O_{\epsilon,p}\big(g (A,h)^{1/4} A^{3/4+\epsilon}\big).
\]

## Progression weights for the pivot

Write \(w(A)=\varphi(A)\) for odd \(A\), \(\varphi(2A)\) for even \(A\). The exact totient asymptotics needed here have error \(O_p(Z\log(2Z))\):
\[
 \sum_{\substack{A\le Z\\ A\equiv a\bmod p}}w(A)
 =\frac{2 Z^2}{3\zeta(2)}
 \begin{cases}1/(p+1)&a=0,\\ p/(p^2-1)&a\ne0\end{cases}
 +O_p(Z\log(2Z)).
\]
Use \(\varphi(A)=\sum_{d\mid A}\mu(d)A/d\). Summing all \(A\) gives \(Z^2/(2\zeta(2))\), and odd \(A\) gives \(Z^2/(3\zeta(2))\), up to the stated error, by summing \(A/d\) over all integers or odd integers. Since \(\varphi(2A)=2\varphi(A)\) for even \(A\), this gives \(2Z^2/(3\zeta(2))\) for \(w(A)\). Excluding \(p\mid A\) multiplies each main term by \((1-1/p)/(1-1/p^2)=p/(p+1)\): the first factor excludes multiples from the sum over \(A/d\), and the denominator excludes the \(p\)-factor of the divisor sum. Each nonzero class gets an equal share of that leading mass by summing \(A/d\) in its progression modulo \(p\) for each \(d\) prime to \(p\), and modulo \(2p\) when retaining odd integers. Summing the progression errors \(O_p(Z/d+1)\) and the reciprocal-square tail gives the error displayed.

Multiplying this progression weight by the appropriate rectangle coefficient relative to \(g\varphi(q)/4\) gives \(1/[p(p^2-1)]\) in both cases. This explains uniformity among the allowed reduced matrix classes, even with a singular reduced determinant. The pivot itself is distributed nonuniformly modulo \(p\).


## Exact norm boundary with uniformly bounded variation

For a positive pivot \(a\), the true region to count in \((x,y)\) is
\[
 |x|<1,\quad |y|<1,\quad |xy+z|<1,\quad
 1+x^2+y^2+(xy+z)^2\le L,\qquad
 z=H/a^2,\quad L=T^2/a^2 .
\]
Here \(d/a=xy+z\). Retaining this constraint matters even when \(a>\sqrt H\). The region is empty for \(z\ge2\); otherwise \(0<z<2\) and the lower inequality \(xy+z>-1\) is automatic. Let \(f(a)\) be its area, extended by zero outside \(0<a\le T\).

For each fixed \(a\), this region admits inner and outer unions of \(O(K)\) rectangles with area gap \(O(K^{-1})\), uniformly in \(T,H,a\). To see this, fix \(x\). The norm gives an interval in \(y\) with center
\[
 c(x)=-\frac{xz}{1+x^2}
\]
and radius
\[
 u(x)=\sqrt{\frac{L}{1+x^2}-1-\frac{z^2}{(1+x^2)^2}} .
\]
On each half of \([-1,1]\), the real-radius condition holds on an interval because its numerator is a quadratic in \(1+x^2\) with negative leading coefficient. On that interval \(c\) is monotone and \(|c|\le1\). The radius can be clipped at \(2\) when restricting \(y\) to \([-1,1]\). Before taking the square root, its derivative in \(w=1+x^2\) is \((-Lw+2z^2)/w^3\), with at most one sign change. Thus the clipped radius has uniformly bounded variation. The additional inequality \(xy<1-z\) cuts the interval from above when \(x>0\) and from below when \(x<0\), using the monotone endpoint \((1-z)/x\) clipped to \([-1,1]\). Minima and maxima of the resulting endpoint functions have variation bounded by the sum of the individual variations. The half-intervals can be treated separately. Degenerate endpoints may be included in the outer cover, and \(x=0\) occurs only when \(A=1\) for a unit pivot, already bounded separately.

Partition the \(x\)-domain on each half into strips of width at most \(1/K\). In each strip, the interval between the supremum of the lower endpoint and infimum of the upper endpoint gives an inner rectangle, using open boundaries where needed. Take the infimum and supremum in reverse for the outer rectangle. Use positive parts if a rectangle is empty. Their length gap is at most the sum of the endpoint oscillations. The bounded variation gives the area gap \(O(1/K)\), including possible counted boundary atoms via the outer rectangles. This proves the asserted uniform rectangle approximation without a small-gap assumption.

The area function \(f(a)\) itself has total variation at most \(8\). Indeed, for fixed \(|x|,|y|<1\) the max-entry inequality requires \(a^2>H/(1-xy)\). The norm inequality in \(u=a^2>0\) is
\[
 (1+x^2)(1+y^2)u+H^2/u+2Hxy\le T^2 .
\]
The left side is convex in \(u\), so the admissible set of \(a\) is an interval. Integrating its indicator over the square gives a variation at most twice the square's area, by summing differences over any partition in \(a\).

## Exact determinant volume and the longer range

The pivot volume integral has the exact value
\[
 \int_0^T a f(a)\,da=\frac{\pi^2}{8}(T^2-2H).
\]
For a derivation, use the limit of the four-dimensional volume of the slab \(\|M\|_F^2\le T^2,\ |\det M-H|\le\eta\) divided by \(2\eta\) as \(\eta\downarrow0\). Signed rotations show that one eighth of this volume has positive top-left strict maximum. In that chart, integrate in the fourth entry and divide its interval length by \(2\eta\). The limit is \(1/a\) whenever the exact fourth entry is admitted, with measure-zero boundaries. Indeed the boundary equalities for that entry reduce to nonzero polynomial equations in \(a,b,c\), and for \(\eta<H/2\) the pivot must satisfy \(a^2\ge H/4\). Dominated convergence therefore applies. The change \(b=ax,\ c=ay\) then yields \(\int a f(a)\,da\).

For the whole volume instead use the first row of length \(r\). Resolving the second row parallel and perpendicular to it gives perpendicular coordinate \(H/r\) in the limit, and length \(2\sqrt{T^2-r^2-H^2/r^2}\) along the line whenever real. Division by \(r\) and polar area for the first row give
\[
 4\pi\int_0^T\sqrt{(T^2-r^2-H^2/r^2)_+}\,dr
   =\pi^2(T^2-2H).
\]
The same dominated-convergence argument applies because a row has length at least \(H/(2T)\) in the slab. To evaluate the integral, let \(u_\pm\) be the roots of \(u^2-T^2u+H^2=0\), and substitute \(u=r^2\). The integral without \(4\pi\) becomes \(\frac12\int_{u_-}^{u_+}\sqrt{(u_+-u)(u-u_-)}/u\,du\). For \(\xi=(u_++u_-)/2,\ \eta_0=(u_+-u_-)/2\), set \(u=\xi+\eta_0\cos\theta\). Use
\[
 \frac{\eta_0^2\sin^2\theta}{\xi+\eta_0\cos\theta}
 =\xi-\eta_0\cos\theta-\frac{\xi^2-\eta_0^2}{\xi+\eta_0\cos\theta},
 \qquad
 \int_0^\pi\frac{d\theta}{\xi+\eta_0\cos\theta}
   =\frac{\pi}{\sqrt{\xi^2-\eta_0^2}} .
\]
The last identity follows from the tangent half-angle substitution. Since \(\sqrt{\xi^2-\eta_0^2}=H\), this gives the stated volume, also when the roots coincide by a zero-length integral.

Now count complete pivots for a fixed \(g\) and allowed reduced matrix \(\widetilde M_0\bmod p\). The rectangle main term is \(g w(A)f(gA)/4\) times the local factor from the two pivot cases. Apply partial summation to the progression totient main term, using the bounded variation of \(f(a)\). Combining the two local factors gives the leading term
\[
 \frac{1}{3g\zeta(2)p(p^2-1)}\int_0^T a f(a)\,da
 =\frac{T^2-2H}{4g p(p^2-1)}
\]
for that fixed \(M_0\) and \(g\). The totient remainder is \(O_p(T\log(2T))\) per \(g\). The contribution from \(A=1\), if present, and its weighted main term each cost \(O(g)\) for \(g\le T\), totaling \(O(T\tau(H))\).

The main-term error from the rectangle area gap sums to \(O_p(T^2\sigma_{-1}(H)/K)\). The completed-sum error can be averaged in the pivot while retaining its gcd:
\[
 \sum_{A\le Z} A^{3/4+\epsilon}(A,h)^{1/4}
 \ll_\epsilon Z^{7/4+\epsilon}\sum_{d\mid h}d^{-3/4}
 \ll_\epsilon Z^{7/4+\epsilon}h^\epsilon .
\]
Use \((A,h)^{1/4}\le\sum_{d\mid (A,h)}d^{1/4}\) and at most \(Z/d\) multiples of \(d\). Substituting \(Z=T/g\) and multiplying the per-pivot error by \(g\), the sum over \(g\mid H\) is \(O_{\epsilon,p}(T^{7/4+\epsilon})\), after adjusting \(\epsilon\) and using \(H\le T^2/2\). Thus \(O(K)\) rectangles at each pivot contribute \(O_{\epsilon,p}(K T^{7/4+\epsilon})\). With \(K=\lceil T^{1/8}\rceil\), both errors are \(O_{\epsilon,p}(T^{15/8+\epsilon})\). The totient, \(A=1\) and tie errors are smaller. This is the uniform completed count with the exact geometric main term.



## All pivot-gcd strata

The preceding pivot estimate for a fixed \(g\) and each allowed reduced class \(\widetilde M_0\bmod3\) is \((T^2-2H)/(4g\cdot24)\) in the positive unique-max sector. The reduced matrix \(\widetilde M=(A,B;c,d)\) has primitive top row and determinant \(h=H/g\). Each nonzero reduced top row admits three second rows mod \(3\) with determinant \(h\), so there are 24 reduced classes for every \(h\bmod3\), including zero. The error summed over all \(g\) and any chosen local classes is \(O_\epsilon(T^{15/8+\epsilon})\): there are at most 24 local classes per \(g\), and the multiplier losses in the completed sum are already bounded by a fixed power of \(3\) times \((A,h)\). This keeps the divisor-averaged estimate uniform as \(e\) grows.

Write \(g=3^i d\) with \(d\mid u\) and \(0\le i\le e\). To transfer from reduced to original residues, the original first row is \(g(A,B)\) and the bottom row stays \((c,d_{\rm mat})\), where \(d_{\rm mat}\) denotes the fourth matrix entry. There are three strata.

| \(i\) | Reduced determinant mod \(3\) | Original first row mod \(3\) | Multiplicity for each possible fixed original class |
| --- | --- | --- | --- |
| \(0\) | 0 | Nonzero | One reduced class for each rank-one class with nonzero top row |
| \(1\le i<e\) | 0 | Zero | Eight reduced top rows for zero bottom row, two for each specified nonzero bottom row |
| \(e\) | Unit | Zero | Three reduced top rows for each specified nonzero bottom row, zero if the bottom row vanishes |

In the middle stratum, specifying nonzero bottom row and reduced determinant zero forces the reduced top row to be one of the two nonzero multiples of it. When the bottom row is zero, every nonzero top row works. These cases produce the original zero matrix even though the first row of the reduced matrix is primitive. In the terminal stratum the bottom row must be nonzero, and with it fixed the determinant equation has three solutions for the top row. In the unit-\(g\) stratum scaling the nonzero reduced top row by \(g\) is invertible.

Let \(B=\sum_{i=1}^{e-1}3^{-i}\) and \(W=\sigma_{-1}(u)\). In units of \((T^2-2H)/(4\cdot24)\), each original rank-one class with nonzero top row has total weight \(W\) from \(i=0\). Each rank-one class with zero top row has weight \(W(2B+3\cdot3^{-e})=W\), because \(2B=1-3^{1-e}\). The original zero matrix has weight \(8WB\), all of it from the intermediate strata. Thus the rank-one classes equilibrate, and the zero class contributes weight \(WB/3=\sigma_{-1}(H/9)/9\) after division by 24. This agrees exactly with the inert reduction of the common residue. The total after division by 24 is
\[
 \frac{32W+8WB}{24}
 =\frac43\sigma_{-1}(u)+\frac{\sigma_{-1}(H/9)}9
 =\sigma_{-1}(H),
\]
also obtained by summing the 24 reduced classes separately at each \(g\).

For a represented residue \(j\) the squared-norm condition is \(\|M\|_F^2\equiv2(j-s-H)\bmod3\). The selected set is invariant under signed rotations. Multiply the matching unique-max pivot count by eight, add ties, and divide by \(64\) for canonical pairs. An off-boundary vector has eight signed ordered images. The boundary costs \(O_\epsilon((1+Y+H)^{1/2+\epsilon})\) by bounding the number of axis or diagonal vectors by \(O(\sqrt{1+Y+H})\) and using the Gaussian divisor bound for the other vector of prescribed squared norm. With \(T^2-2H=2Y\), the common-class coefficient is \(\sigma_{-1}(H/9)/(9\cdot16)\), and each other coefficient is \(16W/(24\cdot16)=W/24\). Summing yields the unconditional coefficient \(\sigma_{-1}(H)/16\). The completed estimate \(O_\epsilon(T^{15/8+\epsilon})\) yields the stated uniform error.

## Exact finite replay

The replay counts local fibers at \(H=9\) mod \(27\) and \(H=27\) mod \(81\) independently of the pivot weights. Fix \(a,b\bmod q\) and bottom residues \(c_0,d_0\bmod3\). With \(c=c_0+3C,d=d_0+3D\), the determinant equation reduces to
\[
 aD-bC\equiv (H-ad_0+bc_0)/3\bmod q/3
\]
when the numerator is divisible by \(3\). For \(G=\gcd(a,b,q/3)\) this linear map has image the multiples of \(G\) and fibers of size \((q/3)G\). The exact represented-residue counts in order \(0,1,2\) are \((11664,1944,11664)\) for shifts \(10,28\) with \(H=9\), and \((314928,69984,314928)\) for shifts \(28,82\) with \(H=27\). Both have common residue \(1\).

The two original labels \((1,2),(3,0)\) of \(28\) remain separate, on the upper side of the first pair and the lower side of the second. At \(H=9\) the replay includes the nonzero endpoint at \(n=t=28\), from \(r(18)r(0)=1\). At \(H=27\) it includes the zero endpoint at \(n=t=82\), and checks the subsequent nonzero common-residue sum. The fractional windows \((107/4,107/2]\) and \((341/4,341/2]\) exercise both physical endpoints. The script also compares independent signed, canonical and determinant enumeration, and checks zero matrices in the intermediate gcd strata and their exclusion from the terminal one. The finite checks verify the exact identities. The estimates above supply the uniform asymptotic. [Public A303656 label semantics](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`.
