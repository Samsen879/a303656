# Norm-resolved incidence below the signed transition

Fix \(C>0\), \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\), \(0<\beta<1/87\), \(P=X^{\beta/2}\), and \(N_0=X/(256B)\). Use the original bulk rows \(a_0\le Z-H\) at every real \(X/3\le Z\le X\), the phases \(73,181\bmod216\) separately, and the original window \((Z,Z+H]\). Frequencies are \(\xi=k/(108D)\), \((k,D)=1\), from the complete balanced block \(D=pq\) of distinct primes \(P\le p<q\le2P\), both \(1\bmod4\). [Exact signed transition baseline #3049](https://github.com/Samsen879/a303656/commit/f6ca59fdd2cc36381da34b1f614e66531ed0366a)

**Theorem.** For any integer \(1\le J\le\sqrt L/(1+\log L)\), the signed contribution from this block in any clipped magnitude interval contained in \([N_0\,2^{-J},\infty)\) is
\[
 O_{C,\beta}\!\left(\frac{H(1+\log L)(1+J)^2}{L^2}\right).
\]
Either frequency sign is allowed. In particular \(J=\lfloor\sqrt L/(1+\log L)\rfloor\) gives \(O_{C,\beta}(H/(L\log\log X))=o(H/\log v)\). The cutoff \(N_0\,2^{-J}\) is below \(N_0/(2L)\) by the growing factor \(2^J/(2L)\).

## Two norm intervals at a fixed projection scale

Use the original \(A=s^2+t^2\), \(g=1,3\), \(n=6/g\), determinant \(sb-tc=n\), \(x=(sc+tb)/A\) and \(a_0=g^2A+n^2/A-12\). At \(Y_i=Z+iH\) put \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\) and \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). Set
\[
 S=\sqrt{A R_0},\quad \Gamma=Z+12,\qquad
 S^2=A(\Gamma-g^2 A)-n^2 .
\]
Take a band, possibly clipped, with lower scale \(N\in[N_0\,2^{-J},N_0]\) and upper scale at most \(2N\). On an active endpoint \(20\lambda_i>N\), one has \(S\gg_C BN\), since \(R_0\le R_i\le2R_0\) and \(\sqrt{AB}=o(BN_0\,2^{-J})\). Thus \(S\gg_C X\,2^{-J}\). Also \(\sqrt A\gg_C X^{1/2}2^{-J}\). The \(O_C(1+J)\) dyadic \(S\)-groups have \(U\le S<2U\).

In each group use two branches.

- If \(A\le\Gamma/(2g^2)\), then \(R_i\asymp_C X\). Thus \(A\asymp_C U^2/X\), the norm interval has length \(O_C(U^2/X)\), and \(F_i\ll_C X/U\).
- If \(A>\Gamma/(2g^2)\), then \(A\asymp_C X\). Here \(R_i\ll_C U^2/X\), \(F_i\ll_C U/X\), and \(0<\Gamma-g^2 A=R_0+n^2/A\ll_C U^2/X\). This gives a norm interval of the same length near \(\Gamma/g^2\).

In particular, only the small-norm branch pays the large radius \(X/U\). The large-norm branch admits a determinant box of small radius even when \(w\) is below a fixed constant.

## Completion with an annular top bound

Retain the signed coefficients from #3049: a removed divisor \(\ell\mid D\) gives projected period \(108r\) with \(r=D/\ell\), coefficients \(\mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell}R_\pi(A)/\pi\), and the genuine phase and \(r\mid m(j)(m(j)+24)\) at its marks. Here \(m(j)=a_0+A(x+j)^2\), \(P_D\) is the signed optional Brun polynomial and \(R_\pi(A)\le4\) is the local root count. Use \(|y(D)P_D(A)|\ll_\beta W_g(A)/L\), where \(W_g(A)\ll_C1+\log L\). For completion use \(W_g\ll_C V_g\), its split-prime envelope restricted to \(\pi\le\sqrt L\). An omitted-prime sum costs \(O_\beta(1/L)\) after this signed extraction. [Signed polynomial and local projection](https://github.com/Samsen879/a303656/commit/f6ca59fdd2cc36381da34b1f614e66531ed0366a)

For any squared-norm interval \(I\subset[0,O_C(X)]\), the weighted top count satisfies
\[
 \sum_{s^2+t^2\in I}V_g(s^2+t^2)
 \ll_C |I|+X^{1/2+o(1)} .
 \tag{1}
\]
For a proof, expand \(V_g\) over squarefree \(d\le(\sqrt L)^{\sqrt L}=X^{o(1)}\) with coefficient \(a_d=\prod_{\pi\mid d}2/(\pi-2)\). The test is \(d\mid A(gA-n)(gA+n)\). At a fixed first coordinate there are at most six second-coordinate roots at each prime, yielding \(6^{\omega(d)}d\) residue pairs. In one shifted \(d\mathbb Z^2\) lattice the annulus count costs \(O_C(|I|/d^2+\sqrt X/d+1)\) by covering with lattice cells and charging the cells meeting the two circles. This includes either convention on equality circles. The main weighted sum over \(d\) uses the convergent product with factors \(1+12/(\pi(\pi-2))\); the boundary sum uses \(\sum_d a_d6^{\omega(d)}=L^{O(1)}\) and \(d\le X^{o(1)}\). This proves (1). On either branch the result is \(O_C(U^2/X)\), since \(U\gg_C X\,2^{-J}\).

**Completion lemma.** For one branch, one endpoint, and one exponential sign, take projected marks at distance at most \(w\) from the true radius center. Put \(F_*=X/U\) on the small-norm branch and \(F_*=U/X\) on the large-norm branch. The positive count of the marked rows and shifts, with \(V_g\) as weight, is bounded by
\[
 O_C\!\left(\frac{U^2}{X}\frac{w+F_*}{r}\right)
 +O_{C,\varepsilon}(X^{3/4+\varepsilon}r^{3/2}) .
 \tag{2}
\]
In (2), the actual marks are selected first. Use \(|x+j|\ll_C w+F_*\) and the fixed pivot-bottom box \(|z|\ll_C Q(w+F_*)\), where \(\sigma Q\) is the signed largest top pivot. The relation \(x+j=z/(\sigma Q)+n'u/(\sigma Q A)\) with the other coordinate \(u\) and \(n'=\pm n\) gives this box, since \(F_*\gg_C 2^{-J}\). Enlarge the top norm restriction to its branch interval from above. At fixed \(Q\) it cuts \(|u|\le Q\) into at most two intervals. Neither restricting that interval nor changing its length affects the completed-sum argument.

For clarity, with \(d=(r,Q)\) and \(e=r/d\), the marked class with pivot-bottom value \(z_*\bmod e\) and companion value \(t_0\bmod d\) uses \(z=z_*+e z'\) and
\[
 z'\equiv\bar e\big((\sigma Q t_0-n')\bar u-z_*\big)\pmod{dQ}.
\]
This retains the extra companion digit at every shared prime. For \(r=1\) the same inverse class holds with one branch and modulus \(Q\). The zero term per allowed mark is \(O((w+F_*)/r+1/Q)\); the second part is absorbed since \(Q\gg_C \sqrt X\,2^{-J}\), \(r\le4P^2\), and \(w+F_*\gg_C2^{-J}\). Use (1) for the zero term. For the nonzero term there are at most \(4^{\omega(r)}r\) branches per pivot, the completion modulus is at most \(rQ\), and the interval coefficients at nonzero frequencies have the original inverse-frequency bound independent of box length. Completing each \(u\)-interval and using the pinned Weil–Estermann estimate with the \(V_g\) Fourier expansion proves (2), with the same error as #3039. The positive enlargement may discard the mod-216 gate after selection, while the arithmetic gate at \(r\) stays in the inverse class. [Joint marked completion](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749)

Summing (2) over surviving moduli and omitted primes as in #3049 gives for each projection type
\[
 O_{C,\beta}\!\left(\frac{U^2(w+F_*)}{X L^3}\right)+O_{C,\beta}(X^{5/6}).
 \tag{3}
\]
For the main term there are two reciprocal-prime factors in total and the signed-polynomial factor \(1/L\). For the largest error, sum over \(r=D\) using the bound \(O(X^{3/4+1/32}P^5)=O(X^{5/6})\); the one-prime and full-removal cases cost less, even before using their reciprocal omitted-prime allowances. The estimate is uniform for real \(Z\) and exact window endpoints.

## Combining the kernels and incidence

The paired endpoint lemma of #3047 applies for every \(N\) here. If \(S\ge NH\), both multipliers are exactly one on the parent band since \(4\lambda_i\ge4NH/B>2N\). Combine upper minus lower on the same phase mark before taking an absolute value, using the lower center and the gain \(NH/S\). If \(S<NH\) use the two literal endpoint profiles separately at every active endpoint. On an \(S\)-group this yields the attenuation \(f_N(U)=\min(1,NH/U)\) up to a constant, splitting a threshold group if needed. For each center and sign the remaining geometric factor is \(\min(1,1/(N\delta_i))\) with its own nearest representative, with \(0\le\delta_i\le54r\). [Pinned signed endpoint lemma](https://github.com/Samsen879/a303656/commit/801ef197eb21b2bdd0f68b0dd72a46dbe55dfe4e)

The physical short-interval estimate is used only at \(w\le c\) on the small-norm branch and at \(w\le\min(c,U/X)\) on the large-norm branch, where \(c>0\) is a small fixed constant. In these ranges the true norm displacement \(2\sqrt{AR_i}\,w+Aw^2\) is \(O_C(Uw)\): on the first branch \(A\ll U^2/X\), and on the second \(Aw\ll U\). If \(w\ge1/N\), the counting interval can be chosen of length comparable with \(Uw\gg_C B\), and its location stays comparable with \(X\). The fixed-resultant Nair–Tenenbaum bound of #3039, after division by the true surviving prime assignments, gives incidence \(O_{C,\beta}(Uw(1+\log L)/L^3)\) across the block. All \(\delta_i=0\) marks belong to the first bin, and an integer endpoint in the norm count is allowed by enlarging its counting interval. These bins cost at most
\[
 O_{C,\beta}\!\left(\frac{(1+\log L)U f_N(U)}{N L^2}\right)
\]
per group, since there are \(O(L)\) doubling bins starting at \(1/N\). Sum with \(U f_N(U)\le NH\) and \(O(1+J)\) groups. [Fixed-resultant near estimate](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749)

Use (3) for all other distances, splitting a bin at the switching width if necessary. On the small-norm branch this begins at a fixed \(c\), so the weighted geometric sum of the \(F_*\) part is \(O(X/U)\). The cost on that branch is
\[
 O_{C,\beta}\!\left(\frac{f_N(U)}{NL^3}
                 \left(L\,U^2/X+U\right)\right)
\]
plus the completion error. On the large-norm branch \(w\ge\min(c,U/X)\) implies \(w+U/X\ll_C w\) throughout the remaining bins, giving \(O_{C,\beta}(f_N(U)U^2/(NX L^2))\) plus the error. The two dyadic sums needed are
\[
 \sum_U f_N(U)\,U^2/X\ll_C NH,\qquad
 \sum_U f_N(U)\,U\ll_C NH(1+J),
\]
the first by geometric summation of \(f_N(U)U^2/X\le NH\,U/X\), and the second by counting groups. The completed main terms therefore cost \(O_{C,\beta}(H/L^2+H(1+J)/L^3)\) per frequency band. The errors \(O(X^{5/6})\) are used only for \(w\gg_C 2^{-J}\) and \(N\ge X^{1/3-o(1)}\). With all groups, frequency bands, and bins included they cost \(X^{1/2+o(1)}\); in particular they are \(O(X^{7/12})\) for large \(X\). This division of the physical ranges removes the \(X^2/(BN^2L^3)\) charge and avoids extending a quadratic norm-displacement bound across the full near range.

There are \(O(1+J)\) frequency bands up to \(N_0\), each of which can be clipped at either end using the half-open magnitude interval. Sum the preceding bounds and splice at \(N_0\) into the pinned #3042 bound \(O(H/L^2)\) on \(|\xi|\ge N_0\). The physical counting convention stays closed upper disk minus closed lower disk. Any separate equality-atom allowance in the physical formula is charged once. [Pinned high-frequency part](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595)

The replay uses two actual top-norm branches in the same lower frequency band. A small-norm marked row has large radius and a large-norm marked row has small radius at the literal endpoints. Both phases, all prime assignments and the signed projections are checked. The theorem concerns only the stated denominator block and bulk rows, and leaves the full pointwise Boolean estimate open.
