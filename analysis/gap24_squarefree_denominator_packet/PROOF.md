# The squarefree marked denominator packet for gap 24

Fix \(C>0\), \(0<\beta<1/87\), \(0<\eta<2/3\), and \(H=CX^{2/3}\), \(v=X^\beta\). Keep the original window \((Z,Z+H]\) with real \(X/3\le Z\le X\) and each phase \(\alpha=73,181\bmod216\) separately. The original coefficients are \(\rho_v(d)y(d)\), with \(|\rho_v|\le1\), \(0<y(p)\le1\), and support on squarefree split \(d\le v^{29}\) whose primes are at most \(v\). Use the #2353 smoothing range \(X^\eta\le B\le H\) when smoothing. [Original coefficients](https://github.com/Samsen879/a303656/pull/2276) · [Endpoint construction](https://github.com/Samsen879/a303656/pull/2353) · [Prime-denominator antecedent, #2992](https://github.com/Samsen879/a303656/commit/c85e7801a414ab6fa9806d8c30060dc4a070da31)

**Theorem.** Let \(T_{\alpha,\epsilon,D}\) be the signed sum on the original rows at reduced frequency \(\xi=\epsilon/D\), separately for \(\epsilon=1,-1\), where \(D>1\) is squarefree and all its prime factors are eligible split primes. It is zero if \(D>v^{29}\). Set \(L=1+\log X\). For every real \(Y\ge2\), uniformly over the original real starts and for either phase,
\[
\sum_{\substack{1<D\le Y\\D\ {\rm eligible}}}
\bigl(\lvert T_{\alpha,+1,D}\rvert+\lvert T_{\alpha,-1,D}\rvert\bigr)
\ll_C X^{1/3}Y L^7+X^{7/12}\sqrt Y\,L^{29}.
\tag{A}
\]
In (A) one can restrict \(Y\) to \(v^{29}\), since larger denominators contribute zero. The bound holds for sharp disk transforms and for the smoothed transforms. For example \(Y=X^{1/6}/L^{64}\) gives \(o(H/\log v)\), as does \(Y=X^{1/6-\delta}\) for any fixed \(0<\delta<1/6\). It pays this packet of original frequencies, with both signs controlled individually. Other numerators and the remaining retained modes are outside the analytic estimate.

## 1. The exact marked character and admissible harmonics

In the original determinant-six chart use \(g\in\{1,3\}\), \(n=6/g\), \((s,t)=1\), \(s\) odd and \(t,c,b\) even, with \(sb-tc=n\). Write \(A=s^2+t^2\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\). Shifting the bottom row by \(k(s,t)\) gives row coordinate \(x+k\) and \(m=a_0+A(x+k)^2\). The true norms at the shifted bottom \((c',b')\) are \((gs-b')^2+(gt+c')^2=m\) and \((gs+b')^2+(gt-c')^2=m+24\).

Let \(\Lambda_\alpha(s,t;g)\) be the original phase density in \(k\bmod108\). It is also the fraction on the solution line \(sb'-tc'=n\bmod216\) with norm minus 12 equal to \(\alpha\bmod216\). This line has 216 points by unimodularity, and the phase forces \(c'\) even since \(b'\) is even on the line. Thus \(\Lambda_\alpha\) is periodic modulo 216 in both coordinates and bounded by one. It can be extended by zero to nonunimodular or wrong-parity residues.

For a squarefree split \(M\), let \(\mathcal L_M(s,t;g)\) be the set of bottom pairs modulo \(M\) with the determinant and with \(m(m+24)=0\bmod M\). They form a subset of the residues of shifts \(k\bmod M\), including the singleton convention for \(M=1\). By CRT the sets at relatively prime moduli combine as products. For each split prime \(p\) their count is
\[
R_p(A)=4-2{\bf1}_{A=0\ (p)}
-{\bf1}_{gA=n\ (p)}-{\bf1}_{gA=-n\ (p)}.
\tag{1}
\]
The quadratics for the two targets have discriminants divided by four equal to \(-(gA-n)^2,-(gA+n)^2\), and their roots are disjoint since \(p\nmid24\). At \(A=0\bmod p\) the identity \((sc+tb)^2+n^2=A(c^2+b^2)\) gives two distinct linear roots in total. In particular \(|\mathcal L_M|\le4^{\omega(M)}\).

At the original period \(108d\) the frequency \(\epsilon/D\) appears exactly at \(d=Df,\ h=108\epsilon f\), since \((D,108)=1\). Necessarily \((D,f)=1\) on the original squarefree support. Let \(x_\ell\) be the row coordinate of an integral determinant lift of \(\ell\in\mathcal L_D\). Such a lift is a shift of the origin, and can be made even by taking an appropriate representative of \(k\bmod D\), since \(D\) is odd. The factor \(e(\epsilon x_\ell/D)\), \(e(z)=\exp(2\pi i z)\), is independent of the lift. CRT in the original progression gives the exact row factor multiplying the endpoint transform difference:
\[
\Lambda_\alpha\,y(D)\,
P_D(A)\ \frac1D\sum_{\ell\in\mathcal L_D}e(\epsilon x_\ell/D),
\qquad
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)
                 \prod_{p\mid f}\frac{y(p)R_p(A)}p .
\tag{2}
\]
Indeed the character on the progression depends only on the residue of \(k\bmod D\). CRT averages the base phase and every optional prime with its original signed coefficient. This retains the active residue character and all the original harmonics.

## 2. Split the marks at the primes shared with the pivot

Choose the larger magnitude coordinate as pivot, with signed value \(\sigma q\), \(q>0\), \(\sigma=\pm1\), and other coordinate \(u\). Use the \(s\) chart when \(|s|\ge|t|\). Work with \(|u|\le q\), \((u,q)=1\) and \(A=q^2+u^2\). Define
\[
a=(D,q),\qquad m_0=D/a,\qquad Q=aq.
\]
Then \((m_0,Q)=1\). The pivot coordinate in the bottom row is \(z=c\) in the \(s\) chart and \(z=b\) in the \(t\) chart. Its main phase is \(e(\epsilon\sigma z/(Dq))\), with the smooth factor
\(e(\gamma(u))\) where \(\gamma(u)=+\epsilon n u/(D s A)\) for the \(s\) chart and \(-\epsilon n u/(D t A)\) for the \(t\) chart. These identities follow from \(x=c/s+nt/(sA)=b/t-ns/(tA)\) in the respective charts. The smooth factor has variation \(O(q^{-2})\) on \([-q,q]\).

Split the active bottom pair as \((\ell_a,\ell_{m_0})\) by CRT. In the \(s\) chart set \(K_a=s b_{*,a}-n\), where \(b_{*,a}\) is the bottom \(b\)-mark of \(\ell_a\). In the \(t\) chart set \(K_a=n+t c_{*,a}\). The determinant gives
\[
z\equiv K_a\bar u\bmod Q .
\]
Indeed changing the complementary bottom coordinate by a multiple of \(a\) changes its product with the signed pivot by a multiple of \(aq\). The inverse exists modulo \(Q\) since every prime of \(a\) divides \(q\). Also \((K_a,Q)=(n,q)\), because \(K_a\equiv\pm n\bmod q\) and all primes of \(a\) are coprime to \(n\). With \(\bar m_0\) the inverse modulo \(Q\), and \(\bar Q\) the inverse modulo \(m_0\), the full marked phase is
\[
e\!\left(\epsilon\sigma\,\bar m_0 K_a\bar u/Q\right)
\ e\!\left(\epsilon\sigma\,\bar Q z_{*,m_0}/m_0\right)
\ e(\gamma(u)).
\tag{3}
\]
When \(m_0=1\) the second factor is one. When \(a=1\) the complementary shared mark can be set to zero. Formula (3) follows from CRT at \(Dq=m_0Q\). It keeps all the extra prime digits at the shared pivot and the coprime marks in a separate factor. The algebraic formula holds with any integral numerator in place of \(\epsilon\); the bounds below use the numerator \(\pm1\).

For fixed \(q,\sigma,g\), sum the \(m_0\)-marks exactly in the periodic function
\[
U_{m_0}(u)=\frac1{m_0}\sum_{\ell_{m_0}\in\mathcal L_{m_0}}
             e(\epsilon\sigma\,\bar Q z_{*,m_0}/m_0).
\tag{4}
\]
It depends only on \(u\bmod m_0\) and has sup norm at most \(4^{\omega(m_0)}/m_0\). The normalized discrete Fourier expansion has coefficient \(\ell^1\) norm at most \(4^{\omega(m_0)}/\sqrt{m_0}\) by Parseval and Cauchy–Schwarz. This keeps the exact periodic character for all residue values at once. Listing the \(m_0\) residue classes separately would lose the square-root improvement.

It remains to split \(u\bmod a\) and the marks \(\ell_a\). There are at most \(a4^{\omega(a)}\) such branches with normalization \(1/a\). On each branch the inverse coefficient \(N=\epsilon\sigma\bar m_0 K_a\bmod Q\) is fixed, and \((N,Q)\le n\). The branch restriction \(u\equiv u_0\bmod a\) has normalized Fourier norm one. The periodic factor \(\Lambda_\alpha P_D(A)\) has Fourier norm \(O(L^{12})\). To check this, the 216-period gate has bounded norm, and at each optional prime the three exceptional tests in (1) select at most two residues in \(u\) for fixed \(q\). The Fourier norm of \(R_p(A)\) is at most \(4+4+2+2=12\). Products of expansions have norm at most the product of their norms, and \(\sum_{f\le v^{29}}12^{\omega(f)}/f\) over squarefree \(f\) is at most the harmonic sum of \(\tau_{12}\), bounded by \((1+\log(v^{29}))^{12}\).

Complete the sum of \(e(N\bar u/Q+\theta u)\) over any integer interval in \([-q,q]\) and \((u,q)=1\) (equivalently \((u,Q)=1\)). Split an interval into at most three intervals of length at most \(Q\). The normalized Fourier norm of an interval with a real twist is \(O(\log(2Q))\) by the geometric-series bound evaluated on the \(Q\) grid points. Weil–Estermann bounds the complete sums \(K(j,N;Q)\) by \(\sqrt Q\,\tau(Q)\gcd(j,N,Q)^{1/2}\); here the gcd is bounded by 6. Since \(Q\le Dq\le v^{29}q\), the logarithm is \(O(L)\) on the physical pivot range. Combining all prefixes, (4), and the \(a\)-branch normalization, the coefficient before endpoint partial summation is
\[
\ll 4^{\omega(D)}L^{13}\frac{a}{\sqrt D}\sqrt q\,\tau(aq).
\tag{5}
\]
This includes the factor \(\sqrt a\) in the shared-prime completion and the gain \(1/\sqrt{m_0}\) in (4). [Weil–Estermann estimate, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291)

## 3. Endpoint variation and shared-pivot sparsity

For \(Y_i=Z+iH\), the radii are \(F_i=\sqrt{(Y_i-a_0)_+/A}\). Set \(A_*=4(1+C)^2X^{1/3}\). On \(A<A_*\), the sharp or smoothed Fourier disk transforms are \(O(D)\) for \(|\xi|=1/D\), and the \(1/D\) normalization times the active root count in (2) gives \(O(4^{\omega(D)})\). The optional absolute polynomial is \(O(L^4)\) by (1). Summing the small rows costs \(O_C(4^{\omega(D)}X^{1/3}L^4)\) for each sign.

On \(A\ge A_*\) the smoothing multiplier is one at \(|\xi|\le1\) at every nonempty endpoint. If \(A\ge B\) then \(\lambda_{Y_i}\ge1\). Otherwise \(a_0\le9B+36=o(X)\) and \(Y_i-a_0\ge X/6\) for sufficiently large \(X\), so \(\lambda_{Y_i}\ge\sqrt{A(Y_i-a_0)}/B\ge2(1+C)/(C\sqrt6)\). In both cases \(|\xi|\le4\lambda_{Y_i}\). Hence the exact transform difference on these rows is
\(\Delta_\xi=2\int_{F_0}^{F_1}\cos(2\pi\xi z)\,dz\).

On \(q^2\le A\le2q^2\) with \(A\ge A_*\), \(a_0\) increases and both \(F_i\) decrease with \(A\). The root difference is \(A^{-1/2}(\sqrt{(Z+H-a_0)_+}-\sqrt{(Z-a_0)_+})\). The factor in parentheses increases up to \(a_0=Z\) and decreases to zero thereafter, with maximum \(\sqrt H\). If \(q\le\sqrt{X/216}\), then \(Z-a_0\gg X\) and the maximum on the interval is \(O(H/\sqrt X)\) by rationalization. Thus the sup-plus-variation norm of the difference is \(O(\sqrt H/q)\), or \(O(H/(q\sqrt X))\) in the latter case. Writing \(\Delta_\xi\) as twice the root difference times the average of cosine between the roots gives an extra factor at most \(O(1+\sqrt X/q)\) in the norm, by monotonicity of both roots and the Lipschitz bound for cosine. The phase \(e(\gamma(u))\) costs bounded variation on each monotone half of the \(u\) interval. This yields the norm \(O_C(H(1+\sqrt X/q)/(q\sqrt X))\) for \(q\le\sqrt{X/216}\), and \(O_C(\sqrt H/q)\) for larger pivots. The argument includes both turning points. The pivot range is \(\gg_C X^{1/6}\) to \(O_C(\sqrt X)\). The upper bound follows since both disks are empty for \(g^2A>Z+H+12\).

For a fixed shared \(a\mid D\), overestimate its pivot set by \(a\mid q\) and write \(q=ak\). Squarefreeness gives \(\tau(aq)=\tau(a^2k)\le3^{\omega(a)}\tau(k)\). Consequently
\[
\begin{aligned}
a\sum_{\substack{q\le T\\a\mid q}}\frac{\tau(aq)}{\sqrt q}
 &\ll 3^{\omega(a)}\sqrt T(1+\log(2T)),\\
a\sum_{\substack{q\ge R\\a\mid q}}\frac{\tau(aq)}{q^{3/2}}
 &\ll 3^{\omega(a)}R^{-1/2}(1+\log(2R)).
\end{aligned}
\tag{6}
\]
The first follows from the sum up to \(T/a\). The second uses the tail starting at \(\max(1,R/a)\) with factor \(a^{-1/2}\). The ordinary divisor sums follow from \(\sum_{k\le U}\tau(k)\le U(1+\log U)\). This pays the \(a\) in (5) using the sparsity of shared pivots.

Apply partial summation with these two endpoint variation bounds and (6). Before the \(4^{\omega(D)}L^{13}/\sqrt D\) factor, the costs for each \(a\) are bounded by
\[
O_C\bigl(3^{\omega(a)}L[
H X^{-1/4}+ H X^{-1/12}+\sqrt H\,X^{1/4}]\bigr).
\]
The middle term uses the pivot lower threshold of order \(X^{1/6}\). At the prescribed \(H\) the largest exponent is \(7/12\). Since \(\sum_{a\mid D}3^{\omega(a)}=4^{\omega(D)}\), the large-row bound for each denominator and sign is \(O_C(X^{7/12}L^{14}\,16^{\omega(D)}/\sqrt D)\). For squarefree \(D\), \(4^{\omega(D)}=\tau_4(D)\) and \(16^{\omega(D)}=\tau_{16}(D)\). The elementary tuple count \(\sum_{j\le Y}\tau_k(j)\le Y(1+\log Y)^{k-1}\) and partial summation bound the two denominator costs by \(Y(1+\log Y)^3\) and \(O(\sqrt Y(1+\log Y)^{15})\), respectively. We may take \(Y\le v^{29}\), so this proves (A).

## 4. Literal endpoints and controls

The discrete window subtracts the closed lower disk from the closed upper disk. A singular endpoint disk has zero Lebesgue transform, even if the discrete count has an equality atom. The total full signed atom when toggling a literal endpoint is zero at a noninteger \(Y_i\) and bounded at an integral \(Y_i\asymp X\) by \(16\tau(Y_i)\tau(Y_i+24)\tau(Y_i(Y_i+24))=O_\delta(X^\delta)\) for each \(\delta>0\). This follows from \(r_2(n)\le4\tau(n)\) and the absolute divisor estimate on the original signed weight. This endpoint atom is priced once for the physical weighted count. It is not assigned to each Fourier mode. The inherited \(O(B/\log v)\) smoothing estimate is for the full signed sum. The packet bound gives no conclusion about the critical Boolean count.

The replay uses \(D=65\) on both pivot charts and in each \(a=1,5,13,65\) stratum, both original phases and both signed arguments. It compares the complete native bottom lift against the mixed formula with exact rationals. In the mixed and fully shared strata it also verifies that reducing the shared lift modulo \(q\) discards distinct active digits. The finite controls supplement the analytic argument above.

For the optional-prime control take \(D=65\), \(f=17\), and the native row \((s,t)=(435,2)\), \(g=1\). Its \(R_{17}=4\). When \(v\ge17\), the original even-bin construction has \(\rho_v(65)=1\) and \(\rho_v(65\cdot17)=-1\) because monomials of degrees two and three are below all cutoffs. Therefore the subtotal over these two divisors contracts the marked histogram at \(d=65\) by \(1-y(17)R_{17}/17=163/187\) with all progression normalizations included. This is an exact partial signed control, with the full optional polynomial still accounted for in (2).
