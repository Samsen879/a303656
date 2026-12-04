# Gap-24 one-to-six top-dyad words

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. All four fixed inputs were verified as unmerged drafts based on that commit.

- [#3567 at acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58](https://github.com/Samsen879/a303656/blob/acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58/analysis/gap24-positive-dyad-low-pool/README.md)
- [#3555 at 3aed8070832c5965667485c36eb87c009539628b](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md)
- [#3539 at 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)
- [#3546 at 9b8df23f62a2b172e35c97fa64afad0a18fb6490](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md)

Keep \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), \(B_{\log}=(1+\operatorname{bitlength}(v))^7\). Let \(\mathcal V=\{v/2<p\le v:p\equiv1\bmod4\}\). The named family \(\mathcal J_X\) has \(b=5\) and \(a\) a product of one to six distinct primes in \(\mathcal V\), with all other directions constant at split primes. A second family \(\mathcal K_X\) has \(b\le B_{\log}\) and exactly five or six positive-support primes in \(\mathcal V\), with arbitrary other permitted positive support. For both families keep the original \(ab\le D\), the full negative directions, and identity at 216.

For fixed \(C>0\), \(0<\epsilon\le 1/100\), every sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and each phase \(\alpha=73,181\bmod216\) separately, the grouped real-discrete net of either family satisfies
\[
 |\mathcal D_{\alpha}(X,Z)|\ll_{C,\epsilon}Ha_v/(1+\log X).
 \tag{1}
\]
For \(\mathcal J_X\), the original signed polynomial is grouped exactly below. In every such window it also has both positive and negative individual geometric contributions of order \(a_v\), even after that grouping. Thus a per-matrix comparison \(F(M)\ge-o(1)\) for the normalized grouped source cannot give (1). The proof of (1) uses a uniform interval correlation bound.

## 1. Two affine forms of fixed discriminant

This replaces the two separate second moments in the earlier marked-prime argument. For \(j=2,3\) define \(f_j(p^\nu)=\binom{\nu+j-1}{j-1}\) at split primes, \(f_j(p^\nu)=\mathbf1_{2\mid\nu}\) at inert primes, and \(f_j(2^\nu)=1\), extended multiplicatively. Thus \(r_2(m)=4f_2(m)\). Let \(U,V\) be coprime split-supported forced divisors. For \(UV\le D^2\) and any real interval \(I\) of length \(O(H)\) in \(m\asymp X\),
\[
 \sum_{\substack{m\in I,\ m\equiv\alpha\bmod216\\ U\mid m,\ V\mid m+24}}
 f_j(m)f_j(m+24)
 \ll \frac{H}{UV}\tau_j(U)\tau_j(V)(1+\log X)^{j-2}.
 \tag{2}
\]
Constants are independent of \(U,V,I\). Multiplication by the forced split factors costs at most \(\tau_j(U)\tau_j(V)\), allowing extra powers on either side. For the quotients, let \(m_0\in[0,216UV)\) be the unique CRT representative and put \(m=m_0+216UV\,n\). Then the two integral affine forms are
\[
 L_1(n)=216V n+m_0/U,\qquad L_2(n)=216U n+(m_0+24)/V .
\]
They are primitive and distinct. The determinant of their coefficient rows is exactly \(216\cdot24\), so the discriminant of the degree-two product is \((216\cdot24)^2\), independent of the forced modulus. The forms have no roots at \(2,3\), a single simple root in the product at a prime dividing \(UV\), and two distinct simple roots elsewhere. The same individual count of zero or one holds at every prime power.

The quantitative input is Nair–Tenenbaum, *Short sums of certain arithmetic functions*, Acta Math. 180 (1998), Corollary 3. For pairwise coprime forms \(L_i\), product \(Q\) of degree \(g\) with no fixed prime divisor, and each weight in \(\mathcal M(A,B,\eta\Delta/3)\), it gives a bound by
\[
 y\prod_{\ell\le x}(1-\rho_Q(\ell)/\ell)
    \prod_i \sum_{d\le x} f_j(d)\rho_{L_i}(d)/d
\]
in \(x>c_0\|Q\|^\Delta,\ x^{4g^2\eta}\le y\le x\). The constant is allowed to depend on the discriminant and the fixed theorem parameters. Use \(g=2,\Delta=1,\eta=1/64\). Both multiplicative weights have \(f_j(p^\nu)\le j^\nu\) and \(f_j(n)\ll_\gamma n^\gamma\) for every \(\gamma>0\). The forms have product coefficient norm \(O(UV)\), while \(x\asymp X/(UV)\) and \(y\asymp H/(UV)\), by enlarging the interval only for the nonnegative bound. Since \(UV\le X^{29/64}\), \(x/\|Q\|\gg X^{3/32}\) and \(y/x^{1/4}\gg_C X^{59/768}\). No variable discriminant or variable-modulus version of the theorem is needed. [Nair–Tenenbaum, statement and uniformity](https://www.researchgate.net/publication/226736759_Short_sums_of_certain_arithmetic_functions)

Indeed \(y/x^{1/4}\) has exponent \(2/3-1/4-(3/4)(29/64)=59/768\). Bound the two sums in Corollary 3 by their positive local Euler products. At unforced split primes the combined factor is \((1-2/p)(1-1/p)^{-2j}\), and at inert primes it is \((1-2/p)(1-1/p^2)^{-2}\), with \(2,3\) fixed exceptions. At a forced split prime the factor changes to \((1-1/p)^{1-j}\), which is at most the unforced factor since \((1-1/p)^{j+1}\le1-2/p\) for \(p\ge5\). The half-density reciprocal-prime estimate used in #3546 bounds the product by \(O((1+\log x)^{j-2})\). This proves (2) with zero extra endpoint term. The quotient variable runs through one interval, so no average of physical starts occurs.

## 2. Fix the negative support and group the original polynomial

Write \(W_v\) for the literal box polynomial, \(x_p=2/p\), \(z_p=y_pk_p^+(M)\) and \(w_5=y_5k_5^-(M)\). For a set \(A\) write \(\partial_{5A}\) for differentiation in \(5\) and all primes of \(A\), and \(z(A)=\prod_{p\in A}z_p\). At each original determinant-24 matrix the signed source of \(\mathcal J_X\), divided by \(a_v\), is exactly
\[
 F(M)=\frac{w_5}{a_v}\sum_{\substack{A\subset\mathcal V\\1\le |A|\le6}}
             \partial_{5A}W_v(x)\,z(A).
 \tag{3}
\]
This follows from the original Taylor coefficient \(B_{5a}=y(5a)\partial_{5A}W_v(x)\). No sign or magnitude has been replaced before forming (3).

For large \(v\), the box containing 5 is exact, since it lies below 25 and has capacity at least 12. Also it differs from box zero. Hence \(1-x_5\) is an exact factor of \(W_v\). Write \(W_v=P[\vartheta U_0-V_0]\) with \(P=\prod_{j>0}U_j\) and \(\vartheta=1-\sum_{j>0}V_j/U_j\). At the background point, \(1/2\le\vartheta\le1\) and \(a_v\ge e^{-5}P/2\), since all box masses are below 3 and the sum of overflow ratios is below \(1/2\) as in #3539. Every active top derivative has \(|\partial_A W_v(x)|\le e^3P\), by the positive elementary symmetric sum in that box. For a singleton \(p\in\mathcal V\),
\[
 \partial_{5p}W_v(x)\ge
 \frac{P}{2(1-2/5)}(e^{-5}-3^{12}/12!)\gg a_v .
\]
Here the \(11\)th alternating truncation after differentiation is at least the full product minus the twelfth elementary symmetric term. The derivative of the overflow has the same sign in this comparison. These conclusions give upper and lower constants independent of \(v\) and \(p\).

The normalized grouped absolute weight in (3) is at most a constant times \(\sum_{1\le|A|\le6}\prod_{p\in A}|z_p|\), since \(w_5\) is bounded. In the literal geometry each factor obeys \(|z_p|\le2/p+\mathbf1_{p\mid m(m+24)}\). Expand these choices for a fixed \(A\) and retain both competing roots per marked event. The exact two-square multiplicity is bounded by \(16 f_2(m)f_2(m+24)\). Applying (2) with \(j=2\) costs \(2/p\) in the constant choice and \(2\cdot\tau_2(p)/p=4/p\) in the event choice. There is no logarithmic loss in the shifted correlation. Summing the elementary symmetric upper bounds and using \(\sum_{\mathcal V}1/p\ll1/\log v\) gives a geometric bound \(O_{C,\epsilon}(Ha_v/(1+\log X))\). The subset with \(|A|\ge2\) alone costs \(O(Ha_v/(1+\log X)^2)\). The smoothed kernel is bounded by one on a single real support interval in \(m\asymp X\) of length \(O_{C,\epsilon}(H)\). Only this support bound is used. Neither radius in the transform is altered.

For \(\mathcal K_X\) mark five top-dyad positives and sum the remaining original positive choices by the exact-coefficient upper comparison of #3567. Its geometric overhead is \(P_v\ll(1+\log X)^2\) from the positive local product and the two-norm \(f_3\) multiplicity. The joint forced modulus, including squares on \(b\) and the marked event primes, is at most \(b^2d_A\le D^2\), since \(bd_A\le D\) for every original marked word. Apply (2) with \(j=3\). It costs one logarithm in place of \(7/2\) from two separate second moments. The per-mark factor is still \(8/p\) and the per-negative-prime factor \(27/p^2\). Their negative-support Euler sum converges, so the resulting bound is \(H(1+\log X)^{2+1-5}=H(1+\log X)^{-2}\), at most \(O(Ha_v/(1+\log X))\) by #3546. This pays five and six with arbitrary remaining positive support. It uses the two-form correlation gain, with no payment from seven or more assigned to these words.

For either group, use the identical selected-word spectral subtraction of #3539. It has fixed power savings for the remaining parts after division by \(H\), even when summed over all original words. The source words are orthogonal projections and the original measures at common eigenvalues are added linearly. The lower frequency atom belongs to the paid middle and the upper atom to the paid far tail. The remaining original discrete sum therefore satisfies (1). This is a net spectral bound and a geometric absolute bound. It does not bound the total variation of the discrete spectrum.

## 3. Obstruction to the uniform per-matrix comparison for the grouped family

Force a single \(q\in\mathcal V\) to have \(S_q=1\), and force all other primes of \(\mathcal V\) to have \(S=0\). Then \(z_q=(q-2)(q-3)/((2q-1)(q-1))\ge1/6\) and \(\sum_{p\in\mathcal V\setminus q}|z_p|\ll1/\log v\). In (3) all summands other than \(A=\{q\}\), including all mixed higher terms, have total absolute value \(O(a_v/\log v)\) before multiplication by \(w_5/a_v\). The singleton derivative bound makes the grouped top sum positive and \(\gg a_v\). At 5 the state \(0\) gives \(w_5=-1/15\) and state \(1\) gives \(w_5=1/10\). Hence there is a fixed \(c>0\) with \(F\le-c\) or \(F\ge c\) respectively. In particular, the obstruction survives grouping all degrees one to six.

Both local patterns occur in every original real window for either phase. The interval \((v/2,v]\) contains a split prime for all large \(v\) by the classical prime number theorem in progressions modulo 4. Use \(H_0=\operatorname{diag}(4,6)\) and the phase seeds \(g=(-3,-2;-1,-1)\) and \((-3,-4;1,1)\) from the #3555 argument. At 5 and \(q\), prescribe the required \(S=0,1\) using the action on the two Gaussian lines. For state 1 a triangular matrix with precisely one zero in those coordinates suffices, and for state 0 choose all four entries nonzero with determinant 24. The fixed \(H_0\) is invertible at both primes, so the prescriptions are for \(\mathrm{SL}_2\) residues. Lift their CRT and the base modulo 216 to a determinant-24 integer matrix \(M_0\) with entries \(O(N^3)\), \(N=216\cdot5q\). The lift follows by making the first column primitive using changes modulo \(N\), then constructing a Bézout second column and adjusting it by a multiple of the first.

Shear the first row by \(Nt\) times the second row. The norm \(m(t)=\|u+td\|^2\) with \(\|u\|=O(N^3),\|d\|=O(N^4)\) sweeps the middle third of the original window through an interval of \(t\) of length \(\gg_C X^{13/96}\). The lower bound follows from derivative \(O(N^4\sqrt X)\) there, and \(N\ll X^{1/128}\). For an unforced \(p\in\mathcal V\), \(m(t)\) is nonconstant modulo \(p\). Otherwise the second row \((C,E)\) would satisfy \(C^2+E^2=AC+BE=0\bmod p\). The orthogonal complement of this nonzero isotropic row is its own line, contradicting determinant 24. Consequently at most four \(t\) classes per \(p\) hit \(m(t)=0,-24\bmod p\). The union excludes only \(O(|I_t|/\log v+v)=o(|I_t|)\) integer shears. This leaves both desired patterns on native integers in each window, independent of the start. Their distance from both literal radial ends exceeds the total smoothing radius, so the original kernel equals one. The exact grouped source cannot have a pointwise lower bound \(-o(a_v)\) against its own unweighted window kernel across all physical matrices. This obstruction is compatible with the window bound in (1).

The singleton coefficients \(B_{5p}\) are nonzero (indeed positive) by the derivative inequality above. Their number grows with \(v\), so \(\mathcal J_X\) is a genuinely unbounded original word family. Both families are disjoint from the seven-or-more words of #3567 and lie outside the #3555 principal prefix. Their spectral net bounds leave unpaid all other low-pool words except the previously proved payments. In particular words with one to four top-dyad positives and unrestricted outside positives are not settled here. No whole-pool, whole-\(b=5\) band, or Boolean estimate follows.

Run python3 -I -B replay.py. The checks use exact rational Brun derivatives and separately rebuild the original coefficient from its finite support, verify the fixed-discriminant CRT forms, and construct two signs in each original phase at genuine scales, with all other top-dyad incidences removed. The external analytic theorem is used as stated, with no numerical onset claimed.
