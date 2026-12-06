# Elementary determinant proof for fixed gaps \(2\bmod4\)

With \(r\) as in [MOMENT.md](MOMENT.md), let \(H\) be odd and positive. For each fixed \(H_0\ge1\), uniformly for \(H\le H_0\) and \(s+2H\le X\), the elementary determinant count gives
\[
 C_{s,s+2H}(X)=
 \frac{\sigma_{-1}(H)}{16}(X-s-H)
 +O_{\epsilon,H_0}\bigl((1+X-s)^{15/16+\epsilon}\bigr).
\]
This gives gap \(2\) coefficient \(1/16\) for original labels \((0,0),(1,0)\), and gap \(6\) coefficient \(1/12\) for \((0,0),(1,1)\). The theorem in MOMENT.md uses the published uniform estimate for all gaps and obtains a stronger error.

## Exact matrix count and parity

Count signed vectors \(U,V\) of squared lengths \(n-s,n-s-2H\), with \(s+2H\le n\le X\). Write \(D=U-V\) and \(S=U+V\), so \(D\cdot S=2H\) and \(D\equiv S\bmod2\). The even dot product forces \(D\)'s component parities to agree. Both even would give \(4\mid2H\), so both are odd. Writing \(D=(a+b,a-b)\) and \(S=(d-c,d+c)\) now gives an exact bijection with
\[
 M=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
 \det M=H,\qquad M\bmod2\in
 \left\{I,\begin{pmatrix}0&1\\1&0\end{pmatrix}\right\},\qquad
 \|M\|_F^2\le T^2=2(X-s-H).
\]
The inverse is \(U=(S+D)/2,\ V=(S-D)/2\). The norm identity is \(\|M\|_F^2=2(n-s-H)\), so the lower endpoint is present. For \(H=1,\ X=s+2\), the four matrices of squared norm \(2\) account for the four signed pairs with \(V=0\) and the one canonical witness pair.

Matrices whose largest absolute entry is at most \(H\) cost \(O_{H_0}(1)\). For all others, signed row and column rotations can put a largest entry at the top left with positive sign. If \(a>H\), a tie with \(b\) or \(c\) forces \(a\mid H\); a tie with \(d\) and the other entries smaller would give \(|bc|\ge a^2-H>(a-1)^2\). Thus the largest entry is unique. The rotations and overall sign preserve both the determinant and the allowed parity classes. The large-entry signed count is exactly eight times the count with positive top-left pivot \(a>H\) and \(|b|,|c|<a\). For \(d=(H+bc)/a\) integral, these conditions imply \(|d|<a\).

Write \(a=gA,b=gB\) with \(g=(a,b)\mid H\) and \((A,B)=1\). Put \(h=H/g\). All these factors of \(H\) are odd. For \(A\) even, the residue condition is \(Bc\equiv-h\bmod 2A\), which includes the required oddness of \(B,c\) and evenness of \(d\). For \(A\) odd put \(B=2u,c=2w\), so \(uw\equiv-h4^{-1}\bmod A\) and \(d\) is automatically odd. In either case there is a unit first residue \(r\) modulo \(q\), with \(q=2A\) or \(A\), and second residue \(kr^{-1}\) for a multiplier \(k\) satisfying \((k,q)\le h\). In normalized coordinates \(x=b/a,\ y=c/a\), this covers one residue period in \(x\) and \(g\) periods in \(y\) across the square \([-1,1]^2\). For \(H=3\) both \(g=1,3\) occur in the finite replay.

## Quantitative rectangle count

For modulus \(q\), write \(K(U,V;q)=\sum_{r\bmod q}^{*}e^{2\pi i(Ur+Vr^{-1})/q}\). The star restricts to units. An elementary estimate sufficient here is
\[
 |K(U,V;q)|\ll_\epsilon q^{3/4+\epsilon}(U,V,q)^{1/4}.
\]
For prime \(p\), orthogonality over both frequencies bounds the sum of fourth powers by \(3p^2(p-1)^2\). It counts pairs of ordered unit pairs with the same sum and the same sum of inverses. A common sum zero allows \((p-1)^2\) choices. A nonzero common sum fixes the pair product, leaving at most two ordered pairs for each initial pair. For \(U,V\) both nonzero, scaling the variable supplies \(p-1\) frequency pairs with the same absolute value. This gives \(O(p^{3/4})\) for each. For exactly one nonzero frequency the sum equals \(-1\).

For \(p^e,\ e\ge2\), first suppose the frequencies are jointly primitive at \(p\). Put \(b_0=\lfloor e/2\rfloor,\ b_1=\lceil e/2\rceil\) and write \(r=y+p^{b_1}z\). Expanding the inverse modulo \(p^e\) reduces the \(z\)-sum to zero unless \(Uy^2\equiv V\bmod p^{b_0}\), in which case its magnitude is \(p^{b_0}\). There are no unit roots when just one frequency is divisible by \(p\). For unit frequencies the quadratic congruence has at most two roots for odd \(p\) and four for \(p=2\). This follows by comparing with a fixed root and factoring the difference of squares. At \(2\), for two odd roots one of the sum and difference has valuation exactly \(1\), so for \(b_0\ge3\) every root is congruent to the fixed root or its negative modulo \(2^{b_0-1}\); smaller exponents are immediate. Counting lifts of \(y\) to modulus \(p^{b_1}\) gives \(O(p^{b_1})=O(p^{3e/4})\). A common factor \(p^v,\ v<e\), reduces the modulus by \(p^v\) and multiplies the complete sum by \(p^v\). For \(v=e\) use the trivial bound \(p^e\). CRT now proves the estimate because a fixed constant to the power \(\omega(q)\) is \(O_\epsilon(q^\epsilon)\), by absorbing the finitely many small primes.

On two residue intervals \(I,J\bmod q\), discrete Fourier expansion therefore gives the count of \(r\in I,\ kr^{-1}\in J\) as
\[
 \varphi(q)|I||J|/q^2+O_{\epsilon,H_0}(q^{3/4+\epsilon}).
\]
In fact the normalized Fourier coefficients of each interval are \(O((1+|U|)^{-1})\) for centered frequencies \(U\), and \((U,Vk,q)\le h(U,V,q)\). To sum over two nonzero frequencies, bound \((U,V,q)^{1/4}\) by \(\sum_{d\mid(U,V,q)}d^{1/4}\) and sum the harmonic series over multiples of \(d\) in each interval of frequencies. The weight is then \(O((\log(2q))^2\sum_d d^{-7/4})\). When one frequency is zero the same argument gives \(O(\log(2q)\,\tau(q))\). These factors can be absorbed into \(q^\epsilon\).

For a real rectangle in \((x,y)\in[-1,1]^2\), split the \(y\)-interval into at most \(g+2\) pieces at residue-period boundaries in the lifted coordinate. Applying the interval count and bounding the rounding in interval lengths gives the main term \(g\varphi(q)/4\) times its area, with the same error \(O_{\epsilon,H_0}(q^{3/4+\epsilon})\). For example, the total lattice length in the \(y\)-interval before reducing modulo \(q\) is \(gq/2\) times its length, with an additive \(O(g)\) error after splitting.

## Curved cutoff and summation

The exact norm is
\[
 a^2(1+x^2)(1+y^2)+2Hxy+H^2/a^2.
\]
The last two terms are bounded by \(2H_0+1\) for \(a>H\). Sandwich the cutoff between the two leading-term cutoffs with squared radii \(T^2\pm(2H_0+1)\). For a radius \(L\), the leading cutoff in the square is the region \((1+x^2)(1+y^2)\le(L/a)^2\). On each quadrant its clipped vertical height is monotone in \(|x|\). Partitioning each quadrant into \(K\) vertical strips gives inner and outer unions of \(O(K)\) rectangles with area difference \(O(K^{-1})\), including possible boundary atoms in the outer union. Interval endpoints can be rounded with the same rectangle error. Thus the error summed over pivots and \(g\mid H\) is
\[
 O_{\epsilon,H_0}\bigl(T^2/K+K T^{7/4+\epsilon}\bigr).
\]
Take \(K=\lceil T^{1/8}\rceil\) to obtain \(O_{\epsilon,H_0}(T^{15/8+\epsilon})\) for large \(T\).

Let \(f(v)\) be the area of the cutoff region with \(v=a/L\). It is bounded, nonincreasing, and vanishes for \(v>1\). The totient weights \(w(A)=\varphi(A)\) for odd \(A\) and \(w(A)=\varphi(2A)\) for even \(A\) satisfy
\[
 \sum_{A\le Y}w(A)=\frac{2Y^2}{3\zeta(2)}+O(Y\log(2Y)),
\]
by Möbius inversion, separately on the odd and even indices. Partial summation of \(g w(A)f(gA/L)/4\) at fixed \(g\) now gives
\[
 \frac{L^2}{3g\zeta(2)}\int_0^1 vf(v)\,dv+O_{H_0}(L\log(2L))
 =\frac{L^2}{4g}+O_{H_0}(L\log(2L)).
\]
The integral is \(\tfrac12(\int_{-1}^1(1+x^2)^{-1}\,dx)^2=\pi^2/8\). This is valid for both squared radii in the sandwich, so the perturbation changes the leading term by \(O_{H_0}(1)\). Summing \(g\mid H\) and multiplying by eight gives signed main term \(2T^2\sigma_{-1}(H)\). The axes, diagonal and zero atoms contribute \(O_\epsilon((1+X-s)^{1/2+\epsilon})\) in conversion to canonical pairs, by the Gaussian divisor bound in MOMENT.md. Dividing by \(64\) yields the stated result.

For native gap \(4\) the same odd-coordinate reduction would omit a real branch. With shifts \(2,6\), at \(n=6\) the canonical vectors \(U=(0,2),V=(0,0)\) give an even \(D\), whereas at \(n=7\), \(U=(1,2),V=(0,1)\) give an odd \(D\). The determinant proof above treats the full parity range for gaps \(2\bmod4\). The all-gap result in MOMENT.md includes both branches through the signed theorem. In the replay the two distinct labels at shift \(28\) each contribute a full copy of the gap-\(2\) count against shift \(26\).
