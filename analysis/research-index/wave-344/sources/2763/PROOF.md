# An elementary mod-3 twist for canonical two-square correlations

Let \(r(k)=\#\{(x,y)\in\mathbb Z^2:0\le x\le y,\ x^2+y^2=k\}\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Take integer shifts \(s<t=s+2H\) with \(0\le s\), \(H\) odd and \(3\nmid H\). Write \(Y=X-t\ge0\), and let \(j_*\) be the residue modulo \(3\) distinct from \(s,t\). Then
\[
 \sum_{\substack{t\le n\le X\\n\equiv j\bmod3}}r(n-s)r(n-t)
 =\sigma_{-1}(H)Y
 \begin{cases}
 1/24 & j=j_*,\\
 1/96 & j\ne j_*
 \end{cases}
 +O_\epsilon\big((1+Y)^{31/32+\epsilon}\big)
\]
uniformly for \(H\le(1+Y)^{1/8}\), where \(\sigma_{-1}(H)=\sum_{g\mid H}1/g\). For fixed \(H\le H_0\) the error is \(O_{\epsilon,H_0}((1+Y)^{15/16+\epsilon})\). With \(\omega=e^{2\pi i/3}\), the first nonconstant additive twist is consequently
\[
 \sum_{t\le n\le X}\omega^n r(n-s)r(n-t)
 =\frac{\sigma_{-1}(H)}{32}\omega^{j_*}Y
   +O_\epsilon\big((1+Y)^{31/32+\epsilon}\big)
\]
in the growing range. The residue \(j_*\) and phase use the original shifts. The sum over all three classes recovers the familiar unrestricted coefficient \(\sigma_{-1}(H)/16\). The proof below derives the twisted statement directly. [Unrestricted coefficient, Chamizo equation (1.2)](https://doi.org/10.1007/s00009-021-01959-3)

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

Matrices whose largest absolute entry is at most \(H\) contribute \(O(H^4)\). Otherwise a largest entry is unique. Move one largest absolute entry to a positive top-left position \(a>H\) by signed row and column rotations and overall sign. A tie with \(b\) or \(c\) would imply \(a\mid H\); a tie with \(d\) and smaller \(|b|,|c|\) would require \(|bc|\ge a^2-H>(a-1)^2\). The rotations preserve determinant, squared norm, and the two parity classes. Thus for any norm residue the large-entry count is eight times the count with positive pivot \(a>H\), \(|b|,|c|<a\). For integral \(d=(H+bc)/a\) these inequalities give \(|d|<a\).

Write \(a=gA,\ b=gB\), \(g=\gcd(a,b)\mid H\), and \(h=H/g\). When \(A\) is even the determinant and parity constraints are
\[
 (B,A)=1,\qquad Bc\equiv-h\bmod 2A.
\]
Indeed this forces \(B,c\) odd and \(d\) even. Set \(q=2A\), \(r=B,\ w=c\). When \(A\) is odd use \(B=2r,\ c=2w,\ q=A\); then \(rw\equiv-h4^{-1}\bmod A\) with \(r\) a unit, and \(d\) is automatically odd. In both cases \(x=b/a=2r/q,\ y=c/a=2w/(gq)\) lie in \((-1,1)\). Let \(k\) denote the product multiplier in the resulting graph \(w\equiv k r^{-1}\bmod q\). It satisfies \((k,q)\le h\).

## A rectangle estimate with a fixed odd-prime residue

The estimates here work for any fixed odd prime \(p\nmid H\). We apply them with \(p=3\). Prescribe \(M_0=(a_0,b_0;c_0,d_0)\bmod p\) with \(\det M_0\equiv H\). In addition to fixing \(A\equiv a_0 g^{-1}\bmod p\), prescribe the resulting residues \(r_0,w_0\bmod p\) of \(r,w\). All conversions in these prescriptions are invertible because \(p\nmid 2g\).

If \(p\nmid A\), the residue \(d_0\) is determined by \(a_0,b_0,c_0\) and the determinant. The congruence \(rw\equiv k\bmod q\) retains modulus \(q\), while \(r\equiv r_0,\ w\equiv w_0\bmod p\) are enforced by writing \(r=r_0+pR,\ w=w_0+pW\). The affine substitutions are invertible modulo \(q\). For a rectangle in \((x,y)\) of area \(A_{\rm rect}\), the intervals in \(R,W\) have lengths \(q|I_x|/(2p),\ gq|I_y|/(2p)\), up to bounded rounding. The rectangle count has main term
\[
 \frac{g\varphi(q)}{4p^2} A_{\rm rect}.
\]

If \(p\mid A\), the determinant modulo \(p\) fixes the product \(b_0c_0=-H\), with \(b_0,c_0\) units. To enforce \(d_0\), lift \(q\) to \(Q=pq\) as follows.

- For even \(A\), choose the even residue \(\delta\bmod2p\) congruent to \(d_0\bmod p\). The new product congruence is \(rw\equiv A\delta-h\bmod 2pA\).
- For odd \(A\), the congruence is \(rw\equiv(A d_0-h)4^{-1}\bmod pA\), with \(d\) already odd.

Both lifted multipliers \(k'\) are units at \(p\) and have \((k',Q)\le h\). Restrict the unit \(r\bmod Q\) to \(r\equiv r_0\bmod p\). Then the graph condition automatically gives \(w\equiv w_0\bmod p\). There are exactly \(\varphi(Q)/(p-1)\) complete unit residues of this type. The intervals in \(r,w\) now have lengths \(q|I_x|/2,\ gq|I_y|/2\), up to bounded rounding. Since \(\varphi(Q)=p\varphi(q)\), the rectangle count has main term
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
 (L+jQ/p,M k',Q)\le p\,h\,(L,M,Q).
\]
Indeed the shift is zero modulo \(Q/p\), and increasing the modulus from \(Q/p\) to \(Q\) loses at most a factor \(p\); the multiplier loses at most \((k',Q)\). The zero pair of interval frequencies is taken exactly using \(\varphi(Q)/(p-1)\). For the remaining pairs the weighted sum of the gcd factors is \(O_\epsilon(Q^\epsilon)\). To check this, majorize \((L,M,Q)^{1/4}\) by \(\sum_{d\mid(L,M,Q)}d^{1/4}\). With both frequencies nonzero the reciprocal-frequency sums give \(O((\log(2Q))^2\sum_d d^{-7/4})\). With one zero they give \(O(\log(2Q)\tau(Q))\). Each of the two original intervals splits into complete periods and end intervals, with \(O(g)\) pieces in total pairs since the \(r\)-length is at most \(q\) and the \(w\)-length at most \(gq\). Thus in both cases the rectangle error, including interval rounding in the main terms, is
\[
 O_{\epsilon,p}\big(g h^{1/4} A^{3/4+\epsilon}\big).
\]

## Summing the pivots and the local mass

Write \(w(A)=\varphi(A)\) for odd \(A\), \(\varphi(2A)\) for even \(A\). The exact totient asymptotics needed here have error \(O_p(Z\log(2Z))\):
\[
 \sum_{\substack{A\le Z\\ A\equiv a\bmod p}}w(A)
 =\frac{2 Z^2}{3\zeta(2)}
 \begin{cases}1/(p+1)&a=0,\\ p/(p^2-1)&a\ne0\end{cases}
 +O_p(Z\log(2Z)).
\]
Use \(\varphi(A)=\sum_{d\mid A}\mu(d)A/d\). Summing all \(A\) gives \(Z^2/(2\zeta(2))\), and odd \(A\) gives \(Z^2/(3\zeta(2))\), up to the stated error, by summing \(A/d\) over all integers or odd integers. Since \(\varphi(2A)=2\varphi(A)\) for even \(A\), this gives \(2Z^2/(3\zeta(2))\) for \(w(A)\). Excluding \(p\mid A\) multiplies each main term by \((1-1/p)/(1-1/p^2)=p/(p+1)\): the first factor excludes multiples from the sum over \(A/d\), and the denominator excludes the \(p\)-factor of the divisor sum. Each nonzero class gets an equal share of that leading mass by summing \(A/d\) in its progression modulo \(p\) for each \(d\) prime to \(p\), and modulo \(2p\) when retaining odd integers. Summing the progression errors \(O_p(Z/d+1)\) and the reciprocal-square tail gives the error displayed.

Multiplying this progression weight by the appropriate rectangle coefficient relative to \(g\varphi(q)/4\) gives \(1/[p(p^2-1)]\) in both cases. This explains the uniform matrix density even though the pivot itself is distributed nonuniformly modulo \(p\).

In normalized coordinates the exact squared norm is \(a^2(1+x^2)(1+y^2)+2Hxy+H^2/a^2\). For \(a>H\) the perturbation is at most \(2H+1\) in absolute value. Sandwich the region by cutoffs of the product term at \(T^2\pm(2H+1)\). For a radius \(L\) from this sandwich, write \(f(v)\) for the area in \([-1,1]^2\) cut out by \(v^2(1+x^2)(1+y^2)\le1\), where \(v=a/L\). Each quadrant has monotone clipped vertical height and can be sandwiched by \(O(K)\) rectangles with area gap \(O(1/K)\); rectangle endpoints cover possible atoms. Partial summation with the totient formula gives the main pivot count at each \(g\) and for each fixed determinant-\(H\) class \(M_0\bmod p\) as
\[
 \frac1{p(p^2-1)}\frac{L^2}{3g\zeta(2)}
       \int_0^1 v f(v)\,dv
 = \frac{L^2}{4g p(p^2-1)} .
\]
The integral is \(\tfrac12(\int_{-1}^1(1+x^2)^{-1}dx)^2=\pi^2/8\). Its weight \(f(v)\) is bounded and monotone, so the partial-summation remainder is \(O_p(L\log(2L))\) per \(g\). Dropping \(a\le H\) from the weighted main sum costs \(O(H^2\sigma_{-1}(H))\).

In the stated growing range \(T\asymp(1+Y)^{1/2}\), with bounded small \(Y\) handled by increasing constants. The summed rectangle errors are bounded by
\[
 O_{\epsilon,p}\!\left(
     T^2\sigma_{-1}(H)/K
       +K H^{1/4}T^{7/4+\epsilon}\right).
\]
For the second term use \(\sum_{A\le T/g}g(H/g)^{1/4}A^{3/4+\epsilon}\ll H^{1/4}T^{7/4+\epsilon}/g^{1+\epsilon}\), then sum over \(g\mid H\). With \(K=\lceil T^{1/8}\rceil\) the error is \(O_{\epsilon,p}(H^{1/4}T^{15/8+\epsilon})\), absorbing \(\sigma_{-1}(H)\) in a small power. The change from the two radii to \(T^2\) costs \(O_p(H\sigma_{-1}(H))\), while the totient errors sum to \(O_p(T\tau(H)\log(2T))\). Adding the small matrices with maximum entry at most \(H\) costs \(O(H^4)\). For \(H\le(1+Y)^{1/8}\) these terms give \(O_{\epsilon,p}((1+Y)^{31/32+\epsilon})\). At bounded \(H\) they give \(O_{\epsilon,p,H_0}((1+Y)^{15/16+\epsilon})\).

The matrix residue set selected by the squared norm modulo \(p\) is invariant under signed rotations. Multiply its pivot count by eight and sum \(g\mid H\); its signed leading term is \(2T^2\sigma_{-1}(H)\) times its fraction of determinant-\(H\) matrices modulo \(p\). Reduce to the canonical vectors by dividing by \(64\). Cases with a vector on an axis or diagonal, including the zero vector, cost \(O_\epsilon((1+Y)^{1/2+\epsilon})\) in the growing range and at fixed \(H\) with a dependent constant. There are \(O(\sqrt{1+Y+H})\) such vectors, and \(O_\epsilon((1+Y+H)^\epsilon)\) representations of the prescribed squared norm of the other vector. The latter follows by counting Gaussian divisors in the Euclidean ring \(\mathbb Z[i]\). Finally \(T^2=2(Y+H)\) can use \(2Y\) in its main term, at cost \(O(H\sigma_{-1}(H))\).

At \(p=3\) the invertible linear change from \(M\) to \((U,V)\) over \(\mathbb F_3\) identifies the class \(j\) with norm values \(j-s,j-t\). There is one vector of norm zero and four vectors of each nonzero norm over \(\mathbb F_3\). Since \(s\not\equiv t\bmod3\), the local class counts are \(16,4,4\), with \(16\) at \(j_*\). This proves the normalized shares \(2/3,1/6,1/6\), and the stated canonical coefficients and Fourier twist.

## Native controls and scope

For original labels \((0,0),(1,0)\) the shifts are \(2,4\), so the distinguished residue is \(0\bmod3\). For \((1,0),(0,1)\) the shifts are \(4,6\), so it is \(2\bmod3\). The finite replay checks the resulting exact translation, the \(n=t\) atom, and the lifted pivot congruences in both cases \(3\mid A\) and \(3\nmid A\), including the \(g=5\) branch at shifts \(4,14\). The singular local control at shifts \(2,8\) (determinant \(3\)) gives local counts \(1,16,16\), which exhibit the need for a separate singular calculation. At native gap \(4\) between shifts \(2,6\), the odd-coordinate matrix reduction cannot include the valid even difference \(D=(0,2)\) from \(U=(0,2),V=(0,0)\).

On a physical window \((X,2X]\), subtract the two initial counts with their exact integer endpoints. Their main lengths become \((2X-t)_+-(X-t)_+\). In particular the original shift \(26\) from \((0,2)\) forms two distinct labelled pairs with the shift \(28\) from \((1,2)\) and \((3,0)\). The replay treats both independently and checks the noninteger physical window \((123/4,123/2]\). The theorem gives a genuine congruence correlation in the stated gap range. A sum over all A303656 gaps would require further uniform estimates. [Public label semantics](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The controls are exact integer checks of the determinant and lifted congruence reductions, with independent enumeration of signed, canonical and local counts.
