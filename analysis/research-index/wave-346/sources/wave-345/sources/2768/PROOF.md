# The ordinary singular mod-3 correlation at \(v_3(H)=1\)

Let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Take integer shifts \(0\le s<t=s+2H\) with \(H\) odd and \(v_3(H)=1\). Write \(Y=X-t\ge0\). Then, uniformly in these parameters,
\[
 \sum_{\substack{t\le n\le X\\n\equiv j\bmod3}}r(n-s)r(n-t)
 =
 \begin{cases}
 0 & j\equiv s\equiv t\bmod3,\\[2pt]
 \dfrac{\sigma_{-1}(H)}{32}Y+
 O_\epsilon((1+Y+H)^{15/16+\epsilon}) & j\not\equiv s\bmod3 .
 \end{cases}
\]
Here \(\sigma_{-1}(H)=\sum_{g\mid H}1/g\). The true local shares are \(0,1/2,1/2\) in the forbidden and two surviving classes. The same elementary wide-gap exponent works as in the nonsingular case. For each fixed \(0<\delta<1/15\) it gives a power saving when \(H\le(1+Y)^{16/15-\delta}\), by choosing \(\epsilon\) small in terms of \(\delta\). With \(\omega=e^{2\pi i/3}\), the leading term of the additive twist is \(-\omega^s \sigma_{-1}(H)Y/32\). As a check, summing the two allowed classes gives the unrestricted coefficient \(\sigma_{-1}(H)/16\). [Unrestricted coefficient in Chamizo, equation (1.2)](https://doi.org/10.1007/s00009-021-01959-3)

## Local volume and the native obstruction

Over \(\mathbb F_3\), the norm \(x^2+y^2\) vanishes only at \((0,0)\) and has four representations of each nonzero residue. If \(3\mid k\) and \(r(k)>0\), both coordinates are divisible by \(3\), so \(9\mid k\). For \(n\equiv s\equiv t\bmod3\), both norms \(n-s,n-t\) would have to be divisible by \(9\); their difference \(2H\) has valuation one. The correlation in that class is identically zero, including the endpoint \(n=t\).

For the determinant matrix introduced below, the mod-\(3\) singular locus consists of zero and 32 rank-one matrices. The zero matrix cannot lift to determinant \(H\bmod9\), because a matrix entrywise divisible by \(3\) has determinant divisible by \(9\). For a rank-one matrix \(M_0\) choose any integral lift, and write the next lift as \(M_0+3E\). The determinant mod \(9\) is \(\det M_0+3\operatorname{tr}(\operatorname{adj}(M_0)E)\); the linear form in \(E\bmod3\) has a unit coefficient. Therefore each rank-one residue has exactly \(3^3=27\) lifts to the fixed determinant \(H\bmod9\), and each lift in turn has 27 lifts at the next level for the prescribed determinant. The rank-one classes carry equal local determinant volume.

More explicitly, the change from the matrix to its vectors is invertible mod \(9\), since \(2\) is a unit. Over \(\mathbb Z/9\), the two-square norm has nine representations of \(0\), none of \(3,6\), and twelve of each unit. For a unit norm, each of the four representations mod \(3\) lifts in three ways to a specified residue mod \(9\), since the norm derivative at a nonzero vector is nonzero. Thus each of the six represented classes \(j\not\equiv s\bmod3\) mod \(9\) has \(12^2=144\) local matrix lifts, and the three others have zero. This accounts for all \(864=32\cdot27\) determinant lifts. For the mod-\(3\) twist, the two surviving represented residues each have 16 rank-one classes. The mod-\(9\) counts here are local counts.

A shortcut giving uniform mass to every singular determinant class mod \(3\) would assign \(1/33\) to the forbidden class, via the zero matrix. For native shifts \(2,8\), the forbidden class is \(n\equiv2\bmod3\) and vanishes exactly. The other two classes have actual witnesses, for example at \(n=10\) with norms \(8,2\), and \(n=12\) with norms \(10,4\). The finite controls check both determinant residues \(3,6\bmod9\).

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


## Combining the two pivot-gcd sectors

The preceding estimate counts each fixed **reduced** class \(\widetilde M_0\) with nonzero top row and determinant \(h\bmod p\) with the same leading term
\[
 \frac{T^2-2H}{4g p(p^2-1)}
\]
in the positive unique-max pivot sector. The error after summing over the divisors is \(O_\epsilon(T^{15/8+\epsilon})\). There are \(p(p^2-1)\) allowed classes for any \(h\bmod p\): each nonzero first row admits \(p\) solutions for the second. To transfer this to the original matrix, put \(H'=H/p\), which is prime to \(p\), and split the divisors \(g\) by whether \(p\mid g\).

- If \(p\nmid g\), then \(p\mid h\). The original top row is nonzero modulo \(p\). Multiplying the reduced top row by \(g\) gives a bijection onto original rank-one classes with nonzero top row. The main term for each such fixed original class, summed over this sector, is \((T^2-2H)\sigma_{-1}(H')/[4p(p^2-1)]\).
- If \(p\mid g\), then \(h\) is a unit modulo \(p\). The original top row vanishes modulo \(p\); the bottom row is nonzero because the reduced determinant is a unit. Fixing that bottom row, there are \(p\) possible reduced top rows satisfying determinant \(h\). Each original rank-one class of this kind has main term \((T^2-2H)\sum_{p\mid g,\,g\mid H}1/g\,/\,[4(p^2-1)]\). The reciprocal sum is exactly \(\sigma_{-1}(H')/p\).

The two displayed main terms are equal. Uniformity among original rank-one classes emerges from the \(1/g\) weights after combining the sectors. In particular it need not hold for the original matrix at a fixed \(g\). The zero class is absent in both sectors. The estimates are uniform because the number of reduced classes is bounded in terms of \(p=3\), and each is counted with the same rectangle and totient error bounds. The rank-one total is \((p+1)(p^2-1)=32\), so summing their leading terms gives \((T^2-2H)\sigma_{-1}(H)/4\) for the positive unique-max pivots.

For a represented residue \(j\) the condition is \(\|M\|_F^2\equiv2(j-s-H)\bmod3\). It is invariant under the signed rotations. Multiply the matching pivot count by eight, add the bounded tie contribution, and divide by \(64\) to pass to canonical pairs. A vector outside its axes and diagonal has eight signed ordered images. Boundary pairs contribute \(O_\epsilon((1+Y+H)^{1/2+\epsilon})\), since there are \(O(\sqrt{1+Y+H})\) possible boundary vectors and the other prescribed squared norm has \(O_\epsilon((1+Y+H)^\epsilon)\) representations by the Gaussian divisor bound. The three shares are \(0,1/2,1/2\) by the rank-one count. As \(T^2-2H=2Y\), this proves the stated coefficients and error. The exactly zero value in the forbidden class follows directly from the norm obstruction.

## Physical windows, labels and replay

On a physical \((X,2X]\) interval, subtract the two initial counts using their actual integer endpoints. The main length is \((2X-t)_+-(X-t)_+\). For the two surviving classes the two error terms from the initial cuts are bounded by \(O_\epsilon((1+(2X-t)_++H)^{15/16+\epsilon})\). The forbidden residue remains identically zero.

The original labels \((1,2),(3,0)\) both give shift \(28\), and each pairs with \((2,2)\) giving shift \(34\), with \(H=3\). The exact replay checks both pairs on the fractional physical window \((135/4,135/2]\), whose integer endpoints are \((33,67]\). It also checks \(H=15\) at shifts \(4,34\) and \(H=51\) at shifts \(4,106\), including a case with \(H>Y\). The replay compares signed, canonical and determinant enumeration, includes diagonal ties and \(A=1\), and exercises both lifted pivot cases in both gcd sectors. These controls check the exact identities. The uniform asymptotic above is for mod \(3\), with mod \(9\) used for the local lift calculation. [Public A303656 label semantics](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. All replay checks are exact finite arithmetic.
