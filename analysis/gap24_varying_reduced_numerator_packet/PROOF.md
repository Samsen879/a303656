# A varying-numerator packet in the signed gap-24 sieve

Fix \(C>0\), \(0<\beta<1/87\), \(0<\eta<2/3\), \(H=CX^{2/3}\), \(v=X^\beta\), and \(L=1+\log X\). Use the original window \((Z,Z+H]\) with every real \(X/3\le Z\le X\), and each phase \(\alpha=73,181\bmod216\) separately. Use the signed Brun coefficients \(\rho_v(d)y(d)\) and the #2353 range \(X^\eta\le B\le H\) for smoothed endpoints. [Original Brun weights](https://github.com/Samsen879/a303656/pull/2276) · [Original endpoints and smoothing](https://github.com/Samsen879/a303656/pull/2353) · [Squarefree-packet antecedent at the exact #2995 head](https://github.com/Samsen879/a303656/commit/662d5ef29cc97e7508f94fc05f5f4d2734faf74a)

For eligible squarefree split \(D>1\) and \((k,D)=1\), \(k\ne0\), write \(T_{\alpha,k,D}\) for the sum over the original rows and all harmonics at reduced frequency \(k/D\). There is no contribution for \(D>v^{29}\). Each bound below sums the magnitudes of individual complex modes. It holds for both sharp disk Fourier transforms and the smoothed transforms, uniformly in \(Z,\alpha,B\).

**Numerator cutoff.** For \(1\le K\le X^{1/12}\), \(Y\ge2\), the sum over \(|k|\le K\) and \(1<D\le Y\) is
\[
\ll_C X^{7/12}\bigl(K\sqrt Y\,L^{29}+K^2 L^{14}\bigr)
       + X^{1/6}K L^8+X^{1/3}K^2L^4 .
\tag{A}
\]
For example \(K=\lfloor X^{1/30}\rfloor,\ Y=\lfloor X^{1/12}\rfloor\) give \(o(H/\log v)\), with at least an \(X^{-1/120}\) saving before logarithms.

**Frequency cutoff.** For \(0<\Lambda\le X^{1/12}\), \(Y\ge2\), the sum over \(0<|k|/D\le\Lambda\), \(1<D\le Y\), is
\[
\ll_C X^{7/12}\Lambda(1+\Lambda)Y^{3/2}L^{29}
 + \bigl(X^{1/6}\Lambda+X^{1/3}\Lambda^2\bigr)Y L^7 .
\tag{B}
\]
In particular \(\Lambda=1,\ Y=\lfloor X^{1/20}\rfloor\) cover every reduced numerator up to \(D\) at these denominators and give \(o(H/\log v)\). In either bound \(Y\) can be replaced by \(\min(Y,v^{29})\). The exact common expression before these two simplifications is given below.

## 1. Original marked lifts with a varying numerator

Use the determinant-six coordinates of #2995. Thus \(g\in\{1,3\}\), \(n=6/g\), the primitive top is \((s,t)\) with \(s\) odd, \(t\) even, and the bottom \((c,b)\) is even and satisfies \(sb-tc=n\). Put
\[
A=s^2+t^2,\quad x=(sc+tb)/A,\quad a_0=g^2A+n^2/A-12 .
\]
The bottom shift \(j(s,t)\) gives \(m(j)=a_0+A(x+j)^2\) and the paired norm \(m(j)+24\). With shifted bottom \((c',b')\) the two representations are \((gs-b')^2+(gt+c')^2\) and \((gs+b')^2+(gt-c')^2\). The exact base gate \(\Lambda_\alpha\) is the density of \(m(j)=\alpha\bmod216\) in the 108-period. Equivalently it is the fraction of the determinant solution line modulo 216 with this phase. It depends only on the top coordinates modulo 216.

The frequency \(k/D\) appears at the original period \(108d\) exactly when \(d=Df\), with original harmonic \(h=108kf\). This uses both \((k,D)=1\) and \((D,108)=1\). Let \(\mathcal L_D\) be the bottom residue pairs modulo \(D\) satisfying the determinant and \(m(m+24)=0\bmod D\). The shift residues and such pairs are in bijection, since the top is primitive. For split primes \(p\) the local count is
\[
R_p(A)=4-2{\bf1}_{A=0\ (p)}-{\bf1}_{gA=n\ (p)}
 -{\bf1}_{gA=-n\ (p)}\le4.
\]
Indeed the two discriminants divided by four are \(-(gA-n)^2\) and \(-(gA+n)^2\). For \(A=0\bmod p\) both targets give distinct linear roots, since \((sc+tb)^2+n^2=A(c^2+b^2)\). At the same reduced frequency the exact signed coefficient before the disk transform is
\[
\Lambda_\alpha\, y(D) P_D(A)\,
 \frac1D\sum_{\ell\in\mathcal L_D} e(kx_\ell/D),
\quad
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)
                 \prod_{p\mid f}\frac{y(p)R_p(A)}p .
\tag{1}
\]
Here \(x_\ell\) uses any integral lift of the marked bottom pair. Different lifts change \(x_\ell\) by a multiple of \(D\), and the lift can be made even. CRT factors the base and optional gates from the marked character at each original harmonic. In particular the optional signs in (1) are unchanged.

Pivot on the larger coordinate \(\sigma q\), \(\sigma=\pm1\), and write \(u\) for the other coordinate. Let \(a=(D,q)\), \(m_0=D/a\) and \(Q=aq\), so \((m_0,Q)=1\). In the \(s\) chart put \(z=c\), \(K_a=s b_{*,a}-n\). In the \(t\) chart put \(z=b\), \(K_a=n+t c_{*,a}\). The companion bottom mark is taken modulo \(a\). The determinant gives \(z=K_a\bar u\bmod Q\) and \((K_a,Q)=(n,q)\). CRT at \(Dq=m_0Q\) gives the marked phase
\[
e(k\sigma\bar m_0 K_a\bar u/Q)\,
e(k\sigma\bar Q z_{*,m_0}/m_0)\,e(\gamma(u)).
\tag{2}
\]
The second factor is one for \(m_0=1\), and \(\gamma(u)=knu/(DsA)\) or \(-knu/(DtA)\) in the two charts. This follows from \(x=c/s+nt/(sA)\) or \(x=b/t-ns/(tA)\). The notation \(\bar m_0\) denotes its inverse modulo \(Q\) and \(\bar Q\) its inverse modulo \(m_0\). Formula (2) retains all shared digits modulo \(aq\).

The coprime factor summed over the \(m_0\) marks, including \(1/m_0\), has sup norm \(4^{\omega(m_0)}/m_0\) and normalized Fourier coefficient \(\ell^1\) norm at most \(4^{\omega(m_0)}/\sqrt{m_0}\) by Parseval. The remaining \(a\)-branches number at most \(a4^{\omega(a)}\), normalized by \(1/a\). The product \(\Lambda_\alpha P_D(A)\) has periodic Fourier norm \(O(L^{12})\) at fixed pivot. In fact the base gate has bounded norm, and each of the three exceptional tests defining \(R_p(q^2+u^2)\) has at most two \(u\)-residues. The local norm is at most \(4+4+2+2=12\). The remaining harmonic cost is bounded by \(\sum_{f\le v^{29}}\tau_{12}(f)/f\). This reuses the exact marked construction of #2995 for each numerator.

## 2. Averaging the extra Weil gcd

The inverse coefficient in (2) satisfies
\[
\gcd(k\sigma\bar m_0 K_a,Q)=\gcd(kn,q)\le n\,\gcd(k,q).
\tag{3}
\]
Indeed \(K_a\equiv\pm n\bmod q\), and every prime of \(a\) is coprime to both \(k\) and \(n\). Completion with any real linear twist over an interval of at most \(Q\) integers costs \(O(\log(2Q))\) in normalized Fourier norm by the geometric-series bound. The longer pivot interval splits into at most three such intervals. Weil–Estermann and (3), combined with the exact mark weights, give the prefix bound
\[
\ll \frac{4^{\omega(D)}}{\sqrt D}\,L^{13}\,
        a\sqrt q\,\tau(aq)\sqrt{\gcd(k,q)}
\tag{4}
\]
prior to endpoint variation. All logarithms are \(O(L)\) since the original support has \(D\le v^{29}\). [Weil–Estermann estimate, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291)

For positive integers \(d\), put \(J(d)=\sqrt d\prod_{p\mid d}(1-p^{-1/2})\), including \(J(1)=1\). Then \(J\ge0\) and \(\sqrt m=\sum_{d\mid m}J(d)\) by the prime-power telescoping identity. Set
\[
G(k)=\sum_{d\mid |k|}\frac{\tau(d)J(d)}{d}.
\]
For \(a\mid D\), \((a,k)=1\), so at \(q=a t\) we have \(\gcd(k,q)=\gcd(k,t)\). Since \(a\) is squarefree, \(\tau(aq)=\tau(a^2t)\le3^{\omega(a)}\tau(t)\). Expand the positive square-root gcd and set \(t=d\ell\) for each divisor \(d\mid |k|\). The usual sums of \(\tau(\ell)/\sqrt\ell\) and \(\tau(\ell)/\ell^{3/2}\) give, for \(T,R\ge1\),
\[
\begin{aligned}
a\sum_{\substack{q\le T\\a\mid q}}
  \frac{\tau(aq)\sqrt{\gcd(k,q)}}{\sqrt q}
 &\ll 3^{\omega(a)}G(k)\sqrt T(1+\log(2T)),\\
a\sum_{\substack{q\ge R\\a\mid q}}
  \frac{\tau(aq)\sqrt{\gcd(k,q)}}{q^{3/2}}
 &\ll 3^{\omega(a)}G(k)R^{-1/2}(1+\log(2R)).
\end{aligned}
\tag{5}
\]
For the prefix the upper limit is \(T/(ad)\) and the factor outside the \(\ell\)-sum is \(\sqrt{a/d}\,\tau(d)J(d)\). For the tail its lower limit is \(\max(1,R/(ad))\) and the factor is \(a^{-1/2}d^{-3/2}\tau(d)J(d)\). Both leave the reciprocal factor \(1/d\) after the ordinary divisor estimate \(\sum_{\ell\le U}\tau(\ell)\le U(1+\log U)\). Enlarging an exact shared stratum to \(a\mid q\) is valid for these positive bounds. Finally
\[
\sum_{1\le k\le K}G(k)
 \le K\sum_{d\ge1}\frac{\tau(d)J(d)}{d^2}
 \le K\,\zeta(3/2)^2 .
\tag{6}
\]
Thus the Weil gcd costs a bounded mean over numerators, without taking \(\sqrt K\) as a pointwise substitute.

## 3. The actual reduced frequency in the endpoint bounds

Put \(\lambda=|k|/D\) and assume \(0<\lambda\le X^{1/12}\). Take
\[
A_*=4(1+C)^2\max(1,\lambda^2 X^{1/3}),\qquad
F_i=\sqrt{(Y_i-a_0)_+/A},\quad Y_i=Z+iH.
\]
On \(A\ge A_*\), every nonempty endpoint lies in the flat part of its #2353 multiplier at \(k/D\), for sufficiently large \(X\) uniformly in the stated range. Indeed for \(A<X/108\) one has \(a_0\le X/12+36\), so the endpoint scale \(\mu_i=\sqrt{A/B}(1+\sqrt{(Y_i-a_0)/B})\) is at least \(\sqrt{AX/6}/B\), which suffices for \(\lambda\le4\mu_i\) by the definition of \(A_*\). For \(A\ge X/108\) the lower bound \(\sqrt{A/B}\gg_C X^{1/6}\) suffices. The exact transform difference on these rows is
\(\Delta=2\int_{F_0}^{F_1}\cos(2\pi(k/D)y)\,dy\).

The difference of the two roots is \(A^{-1/2}(\sqrt{(Z+H-a_0)_+}-\sqrt{(Z-a_0)_+})\), whose parenthesized function increases to \(a_0=Z\) and decreases thereafter. On \(q^2\le A\le2q^2\), both roots decrease and are \(O(\sqrt X/q)\). The sup-plus-variation norm of their difference is \(O(\sqrt H/q)\), improved to \(O(H/(q\sqrt X))\) when \(q\le\sqrt{X/216}\) by rationalizing in that bulk range. The average of cosine on the segment between the two roots has sup norm at most one and variation \(O(\lambda\sqrt X/q)\). The smooth factor in (2) has variation \(O(\lambda/q^2)\) on each pivot interval, uniformly bounded here by the \(A_*\) cutoff. Thus the norm of \(\Delta e(\gamma)\) is
\[
O_C\!\left(\frac{H}{q\sqrt X}
                (1+\lambda\sqrt X/q)\right)
\quad(q\le\sqrt{X/216}),\qquad
O_C\!\left(\frac{\sqrt H}{q}(1+\lambda)\right)
\quad(q>\sqrt{X/216}).
\tag{7}
\]
This uses both endpoint radii together and includes each turning point.

For the small rows \(A<A_*\) both physical endpoints are in the bulk since \(A_*\ll_C X^{1/2}\). The unmultiplied transform of one disk is
\(f_\lambda(F)=\sin(2\pi\lambda F)/(\pi\lambda)\). Its sup bound is \(O(\min(F,1/\lambda))\), and \(|f_\lambda(F_1)-f_\lambda(F_0)|\le2(F_1-F_0)\ll H/\sqrt{AX}\). This bound for the difference also survives smoothing. In detail \(\widehat J_{\mu_i}(\xi)=P(\xi/\mu_i)\), where \(P\) is a fixed bounded Lipschitz profile supported on \([-20,20]\) and bounded by one. The Lipschitz property follows from the expression for \(P\) as the convolution of the continuous piecewise-linear tent combination with a probability density. In the bulk \(\mu_1/\mu_0=1+O(H/X)\) by the square-root ratio and remains uniform in \(A,B,Z\). If either multiplier is nonzero, the change of the normalized argument is \(O(H/X)\), since \(|\xi/\mu_1|\le20\). The multiplier-difference term is therefore \(O((H/X)\min(\sqrt{X/A},1/\lambda))\), at most \(O(H/\sqrt{AX})\). The trivial amplitude bound gives in total
\[
|\Delta_{\rm small}|\ll_C\min(1/\lambda,\ H/\sqrt{AX})
\tag{8}
\]
for the sharp and smoothed differences. Averaging only the size of the optional polynomial in (1) gives \(O(L^4)\), and the active normalization gives \(4^{\omega(D)}/D\). The count of rows up to \(A_*\) is \(O(A_*)\) and their sum of \(A^{-1/2}\) is \(O(\sqrt{A_*})\). Hence the small rows at a single mode cost
\[
\ll_C \frac{4^{\omega(D)}L^4}{D}
 \min\!\left(\frac{A_*}{\lambda},\
             \frac{H}{\sqrt X}\sqrt {A_*}\right)
\ll_C\frac{4^{\omega(D)}L^4}{D}
                 (X^{1/6}+\lambda X^{1/3}).
\tag{9}
\]

## 4. Aggregate and physical scope

For the large rows \(q\gg_C\max(1,\lambda X^{1/6})\) and \(q\ll_C\sqrt X\). Combining (4), (5), and (7) by partial summation gives the mode bound
\[
\ll_C \frac{16^{\omega(D)}G(k)}{\sqrt D}L^{14}
\left[
 H X^{-1/4}+
 \frac{H\lambda}{\sqrt{\max(1,\lambda X^{1/6})}}+
 \sqrt H\,X^{1/4}(1+\lambda)
\right]
\ll_C
\frac{16^{\omega(D)}G(k)}{\sqrt D}L^{14} X^{7/12}(1+\lambda).
\tag{10}
\]
The \(16^{\omega(D)}\) comes from \(4^{\omega(D)}\) for the marks and \(\sum_{a\mid D}3^{\omega(a)}=4^{\omega(D)}\) for the shared-pivot bound. The middle term is at most \(O_C(X^{7/12}\sqrt\lambda)\), and the last term uses the actual frequency in the endpoint variation.

For \(K_D=\min(K,\Lambda D)\), the argument proves the common unsimplified upper bound
\[
\ll_C X^{7/12}L^{14}
  \sum_{D\le Y}\frac{16^{\omega(D)}}{\sqrt D}
           (K_D+K_D^2/D)
 + L^4\sum_{D\le Y}\frac{4^{\omega(D)}}{D}
           (X^{1/6}K_D+X^{1/3}K_D^2/D)
\tag{11}
\]
over eligible \(D>1\), for \(0<\Lambda\le X^{1/12}\). If \(K_D<1\) the associated sum is empty. For (10), (6) gives \(\sum_{k\le K_D}G(k)(1+k/D)\ll K_D+K_D^2/D\). For (9) the same estimate follows by summing \(1+k/D\). The two signs cost a factor two and remain separately bounded. To obtain (A), use \(K_D\le K\) with \(\Lambda=X^{1/12}\). The \(K^2\) large-row term uses the convergent sum of \(\tau_{16}(D)D^{-3/2}\). The \(K\) term uses \(\sum_{D\le Y}\tau_{16}(D)/\sqrt D\ll \sqrt Y(1+\log Y)^{15}\). The small-row terms use the harmonic sum of \(\tau_4\) and its convergent square-reciprocal sum. To obtain (B), use \(K_D\le\Lambda D\), the tuple bound \(\sum_{D\le Y}\tau_j(D)\le Y(1+\log Y)^{j-1}\), and \(4^{\omega(D)}=\tau_4(D)\), \(16^{\omega(D)}=\tau_{16}(D)\) on the squarefree support. Only eligible \(D\le v^{29}\) occur.

The literal discrete window is the closed upper disk minus the closed lower disk. A singleton disk has zero Lebesgue transform. A signed equality atom at a literal endpoint vanishes unless the endpoint is integral. At an integral \(Y_i\asymp X\) its magnitude in the full signed count is at most \(16\tau(Y_i)\tau(Y_i+24)\tau(Y_i(Y_i+24))=O_\delta(X^\delta)\) for every \(\delta>0\). This is from the two-square representation bound and the original signed divisor coefficients. It is a physical endpoint charge counted once. The inherited \(O(B/\log v)\) comparison is for the full signed sum. The packet leaves other reduced denominators, including denominators with factors from 108, and the modes outside its chosen numerator and frequency cutoff unpriced. In particular it does not pay the high frequencies in the bulk cutoff of #2353 or the full critical Boolean bound. [Original endpoint replacement](https://github.com/Samsen879/a303656/pull/2353)

## Native mixed-overlap control

For \(D=65,\ g=1,\ (s,t)=(3675,2)\), the pivot \(q=3675\) shares only \(5\) with \(D\). The reduced numerator \(k=7\) has \(\gcd(k,q)=7\), and the exact inverse coefficient has gcd \(21\) with \(Q=5q\), compared with \(3\) at numerator \(1\). In the other chart \((s,t)=(3,4970)\) gives \(q=4970\), still shared part 5 and \(\gcd(k,q)=7\), with coefficient gcd \(14\) instead of \(2\). Both are genuine original phase rows. The replay checks both signed phase arguments, each native active lift, optional CRT arithmetic, and the literal endpoint atoms in both phases. A nonreduced negative control \(25/65\) at \(q=4970\) exhibits \(\gcd(25,Q)=25\ne5=\gcd(25,q)\), illustrating the use of reduced support in (3).
