# Pointwise cancellation of the first two integer modes in the gap-24 sieve

Fix \(C>0\), \(0<\beta<1/87\), \(0<\eta<2/3\), and put \(H=CX^{2/3}\), \(v=X^\beta\). Use the original window \((Z,Z+H]\), \(X/3\le Z\le X\), and either original phase \(\alpha=73,181\bmod216\). Use the original signed Brun coefficients \(\rho_v(d)y(d)\) of #2276. Use the endpoint transforms of #2353 with \(X^\eta\le B\le H\).

**Theorem.** For each of the four individual complex frequencies \(\xi\in\{1,-1,2,-2\}\), sum over every original divisor \(d\) at its harmonic \(h=108d\,\xi\), and over all the canonical determinant-six rows. The endpoint-subtracted sum is
\[
O_C\!\left(X^{7/12}(1+\log X)^{14}\right)=o(H/\log v),
\]
uniformly in \(Z,\alpha,B\). The estimate holds for both the sharp disk Fourier coefficients and the endpoint-smoothed coefficients. It includes the \(d=1,5\) atoms at \(h=108d,216d\) and their conjugates. No real-part or phase-difference cancellation is needed. This is a bound for those four Fourier coefficients of the row sums. The other retained frequencies and the critical-window Boolean conclusion remain outside the theorem. [Original signed sieve](https://github.com/Samsen879/a303656/pull/2276) · [Endpoint cutoffs](https://github.com/Samsen879/a303656/pull/2353)

## 1. The exact signed weight at an integer frequency

In an original row write \(g\in\{1,3\}\), \(n=6/g\), \(\gcd(s,t)=1\), with \(s\) odd and \(t\) even. The even row \((c,b)\) has \(sb-tc=n\). Set
\[
A=s^2+t^2,\quad x_0=(sc+tb)/A,\quad a=g^2A+n^2/A-12,\quad
m(k)=a+A(x_0+k)^2 .
\]
These are unchanged physical endpoints because \(m(k)\) and \(m(k)+24\) are respectively
\((gs-b-kt)^2+(gt+c+ks)^2\) and
\((gs+b+kt)^2+(gt-c-ks)^2\). An odd \(k\) gives \(m(k)\equiv2\bmod4\) and is therefore absent from either phase. Shifting the origin by an integer does not change \(e(\xi x_0)\) at integer \(\xi\), where \(e(u)=\exp(2\pi i u)\).

For any integer frequency, the phase of \(k\bmod108d\) in the progression Poisson formula is one. Write \(\Lambda_\alpha(s,t;g)=|R_{1,\alpha}|/108\) for the base gate density. It depends only on \((s,t)\bmod216\). Indeed all \(216\) solutions of \(sb-tc=n\bmod216\) form a translate of the cyclic span of \((s,t)\) because \((s,t)\) is unimodular modulo \(216\). The proportion whose matrix norm minus 12 is \(\alpha\) equals the gate density in the progression. Using 216 instead of 108 here gives the same proportion. Define the base density to be zero on residue pairs with the wrong parity or nonunimodular modulo 216. This gives a bounded periodic extension to all residue pairs.

For a split prime \(p\), let \(r_p(A)\) be the number of residues of \(k\bmod p\) having \(p\mid m(k)(m(k)+24)\). The two discriminants divided by four are \(-(gA-n)^2\) and \(-(gA+n)^2\). The two root sets are disjoint since \(p\nmid24\). If \(A=0\bmod p\), the identity \((sc+tb)^2+n^2=A(c^2+b^2)\) gives two distinct linear roots in total. Since \(p\nmid gn\), the two exceptional nonzero values of \(A\) are distinct. Thus the exact root count is
\[
r_p(A)=4-2{\bf1}_{A\equiv0\ (p)}
-{\bf1}_{gA\equiv n\ (p)}
-{\bf1}_{gA\equiv -n\ (p)} .
\]
By CRT the joint gate divided by \(108d\) is
\(\Lambda_\alpha(s,t;g)\prod_{p\mid d}r_p(A)/p\). The signed coefficient after summing the divisors is therefore
\[
M_\alpha(s,t;g)=\Lambda_\alpha(s,t;g)
       \sum_{d\le D}\rho_v(d)\prod_{p\mid d}\frac{y(p)r_p(A)}p,\qquad D=v^{29}.
\tag{1}
\]
This is the original signed polynomial with its exact row variables. In particular the active character here is the marked density \(\Lambda_\alpha\) for conductor 1.

## 2. Completion over one primitive coordinate

Choose a pivot of largest absolute value and split the two pivot signs and charts. Rule ties by using the \(s\) pivot when \(|s|\ge |t|\). Put \(q\) equal to the absolute value of this pivot and \(u\) equal to the other coordinate. Then \(A=q^2+u^2\), \(|u|\le q\), and \((u,q)=1\). For \(q>1\) the two exact pivot formulas are
\[
x_0=c/s+nt/(sA),\quad c\equiv-n\bar t\bmod |s|;
\qquad
x_0=b/t-ns/(tA),\quad b\equiv n\bar s\bmod |t|.
\]
Thus \(e(\xi x_0)=e(N\bar u/q)e(\gamma(u))\), where \(N=-\xi n\,\operatorname{sgn}(s)\) or \(+\xi n\,\operatorname{sgn}(t)\), and \(\gamma(u)=\pm \xi n u/(qA)\). In particular \(N\ne0\) and \(|N|\le12\). The smooth correction has sup norm one and its total variation after exponentiation is \(O(q^{-2})\) on \([-q,q]\).

For fixed \(q,g\), (1) as a function of \(u\) has a finite Fourier expansion in rational additive twists. The sum of absolute expansion coefficients is at most
\[
216\sum_{d\le D}\frac{12^{\omega(d)}}d\ \ll\ (1+\log X)^{12}.
\tag{2}
\]
To prove it, the normalized Fourier coefficient norm of the fixed base gate at period 216 is at most 216. For each \(p\), the equations \(q^2+u^2=0,\ g(q^2+u^2)=n,\ g(q^2+u^2)=-n\bmod p\) each select at most two residues, with no need for \(q\) to be a unit. An indicator of one residue has normalized coefficient norm one. The root-count formula then costs \(4+4+2+2=12\). Multiplying expansions and using \(|\rho_v|\le1,\ y(p)\le1\) proves the first bound. For squarefree \(d\), \(12^{\omega(d)}=\tau_{12}(d)\), and the harmonic sum of \(\tau_{12}\) up to \(D\) is at most \((1+\log D)^{12}\). This works for shared prime factors of the twist denominator and \(q\).

For any real \(\theta\) and any integer interval \(I\) with at most \(q\) points,
\[
\left|\sum_{\substack{u\in I\\(u,q)=1}} e(N\bar u/q+\theta u)\right|
\ll \sqrt q\,\tau(q)\log(2q).
\tag{3}
\]
Complete modulo \(q\) against \(e(\theta u)\). The normalized Fourier coefficient norm of this interval modulation is \(O(\log(2q))\) by the geometric progression bound, summing the distances of \(\theta-j/q\) to the nearest integer in order. The complete sums are \(K(j,N;q)\), of size at most \(\sqrt q\,\tau(q)\gcd(j,N,q)^{1/2}\) by the Weil–Estermann estimate for arbitrary \(q\). The gcd is bounded by \(|N|\le12\). Intervals of at most \(q+1\) points split into at most two, and the same bound applies to all prefixes needed for partial summation. [Kloosterman bound, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291)

## 3. Both exact endpoints and the pivot sum

For the exact real endpoints \(Y_i=Z+iH\), define
\[
F_i(A)=\sqrt{(Y_i-a)_+/A},\qquad
\Delta_\xi(A)=2\int_{F_0}^{F_1}\cos(2\pi\xi x)\,dx .
\]
This is the difference of the two sharp disk Fourier transforms, with an empty disk contributing zero. If \(a=Y_i\), the closed singleton has zero Lebesgue transform.

For \(A\ge X^{1/2}\), every nonempty endpoint has its exact flat multiplier one at \(|\xi|\le2\) for all sufficiently large \(X\), uniformly in \(B\). If \(A\ge B\), the width parameter \(\lambda_{Y_i}\ge1\). If \(A<B\), then \(a\le 9B+36=o(X)\), so \(\lambda_{Y_i}\ge\sqrt{A(Y_i-a)}/B\gg_C X^{1/12}\). Thus (for the four individual frequencies) the smoothed difference equals \(\Delta_\xi\) on this whole sector, including its turning edges. On \(A<X^{1/2}\) there are \(O(X^{1/2})\) rows. Either sharp or smoothed transforms at a nonzero integer frequency are uniformly bounded. Equation (1) bounds their sum by \(O(X^{1/2}(1+\log X)^4)\), using \(r_p\le4\).

For \(A\ge X^{1/2}\) write \(W=F_1-F_0=A^{-1/2}J(a(A))\) where
\[
J(a)=\sqrt{(Z+H-a)_+}-\sqrt{(Z-a)_+}.
\]
As \(a\) increases, \(J\) increases up to \(Z\), decreases to zero at \(Z+H\), and remains zero. Also \(a(A)\) increases, and both \(F_i(A)\) are decreasing, since the derivative of \((Y_i+12)/A-g^2-n^2/A^2\) has negative sign. On the pivot interval \(q^2\le A\le2q^2\), the sup norm plus total variation of \(W\) is \(O(\sqrt{H}/q)\). This follows by taking the variation of the monotone factor \(A^{-1/2}\) and the two monotone pieces of \(J\), each of supremum at most \(\sqrt H\). If \(q\le\sqrt{X/216}\), then \(a\le18q^2+36\le X/12+36\), so \(Z-a\gg X\) and the same argument improves this estimate to \(O(H/(q\sqrt X))\).

Use the identity
\[
\Delta_\xi=2W\int_0^1
\cos(2\pi\xi((1-z)F_0+zF_1))\,dz .
\]
The integral has sup norm at most one and variation \(O(\sqrt X/q)\) because cosine is Lipschitz for the fixed \(\xi\) and each \(F_i\) is monotone of size \(O(\sqrt X/q)\). Product variation and the smooth correction \(e(\gamma(u))\) give the following sup-plus-variation bounds on each monotone half of \(u\), with the literal cuts \(A\ge X^{1/2}\) and \(A\) in the pivot chart:
\[
\|\Delta_\xi e(\gamma)\|_{\infty}+
\operatorname{Var}(\Delta_\xi e(\gamma))
\ll_C
\begin{cases}
\displaystyle\frac{H}{q\sqrt X}\left(1+\frac{\sqrt X}{q}\right)
& q\le\sqrt{X/216},\\[6pt]
\displaystyle\frac{\sqrt H}{q}
& q>\sqrt{X/216}.
\end{cases}
\tag{4}
\]
These estimates take the endpoint difference first. Both positive-part roots are continuous at their turning points, and no derivative bound there is needed. The summation restriction begins at \(q\ge X^{1/4}/\sqrt2\). It ends at \(q\ll_C\sqrt X\) because if \(g^2 A> Z+H+12\) both disks are empty.

Combine (2)–(4) by partial summation on each pivot interval. The elementary bound \(\sum_{q\le U}\tau(q)\le U(1+\log U)\), followed by dyadic summation, shows that before the \((1+\log X)^{12}\) factor the two pivot sectors contribute at most
\[
O_C\!\bigl((1+\log X)^2[H X^{-1/4}+H X^{-1/8}+\sqrt H\,X^{1/4}]\bigr).
\]
Here the first term uses \(\sum_{q\ll\sqrt X}\tau(q)/\sqrt q\), the second uses the tail \(\sum_{q\gg X^{1/4}}\tau(q)/q^{3/2}\), and the third comes from \(q\asymp\sqrt X\). With \(H=CX^{2/3}\), their largest power is \(X^{7/12}\). The small-row contribution is smaller. This proves the theorem for each of the four frequencies individually.

## 4. Physical integer atoms and remaining scope

The original discrete window subtracts the closed lower disk from the closed upper disk. The sharp Fourier transform of a disk is a Lebesgue integral, so these four transforms do not assign a lattice jump to any one mode. The full signed change from switching equality at one real endpoint is zero unless that endpoint is integral. At an integral \(Y\asymp X\) its magnitude is bounded by
\[
r_2(Y)r_2(Y+24)\,|w_v(Y(Y+24))|
\le 16\tau(Y)\tau(Y+24)\tau(Y(Y+24))=O_\epsilon(X^\epsilon).
\]
The standard two-square formula gives \(r_2(u)\le4\tau(u)\), and \(|\rho_v(d)y(d)|\le1\) proves the weight bound. This prices the possible exact atom separately and retains the actual half-open convention. The inherited combined smoothing error is \(O(B/\log v)\) for those literal endpoints and is \(o(H/\log v)\) at \(B=H/\log\log X\). Neither the four-mode bound nor the endpoint atom estimate assigns this smoothing error to any other specific mode. [Original endpoint replacement](https://github.com/Samsen879/a303656/pull/2353)
