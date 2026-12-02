# Pooling physical displacement across row norms

Fix \(C>0\), \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), \(P=X^{\beta/2}\), and \(N_0=X/(256B)\). Use the original bulk \(a_0\le Z-H\) at every real \(Z\in[X/3,X]\), the window \((Z,Z+H]\), and the phases \(73,181\bmod216\) separately. Use the complete balanced block \(D=pq\) of distinct split primes \(P\le p<q\le2P\), and original frequencies \(\xi=k/(108D)\), \((k,D)=1\). [Norm-resolved baseline, exact #3054 head](https://github.com/Samsen879/a303656/commit/8afff655f5a3aa97f33b0d493dc263dbdce3ddbe)

**Theorem.** For every clipped magnitude interval \([a,b)\) with \(a\ge N_0 X^{-1/12}\) and for either numerator sign, the signed contribution of this block is
\[
 O_{C,\beta}\!\left(\frac{H(1+\log L)}{L^2}\right)=o(H/\log v).
\]
The bound is uniform in the original real start. In terms of the #3054 cutoff \(N_0\,2^{-J}\), it includes every \(J\le(\log_2 X)/12\). The proof pools near marks by their physical displacement and bounds the whole numerator interval on each row before taking absolute values.

## A whole-interval endpoint lemma

Use the native \(A=s^2+t^2\), \(g=1,3\), \(n=6/g\), determinant \(sb-tc=n\), \(x=(sc+tb)/A\), and \(a_0=g^2A+n^2/A-12\). At \(Y_i=Z+iH\), let \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\), \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). Define
\[
 S=\sqrt{AR_0},\qquad \Delta=F_1-F_0=\frac{H}{S(1+\sqrt{R_1/R_0})}.
\]
The bulk gives \(H\le R_0\le R_1\le2R_0\), \(\lambda_i\asymp_C S/B\) and \(\lambda_1\le\sqrt2\lambda_0\). Thus \(\Delta\ll H/S\) and \(\lambda_0\Delta\ll G\). Write \(\alpha=1/12\). If either literal endpoint is active, \(20\lambda_i>a\), then
\[
 S\gg_C X^{1-\alpha},\qquad
 \sqrt A\gg_C X^{1/2-\alpha},\qquad \Delta\ll_C X^{-1/3+\alpha}.
 \tag{1}
\]

Keep the true projected period \(M=108r\), \(r=D/\ell\), after a Möbius term \(\ell\mid D\). Its marks still pass the original phase and the surviving gates at \(r\), and use coefficient
\(\mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell}R_\pi(A)/\pi\) and normalization \(1/M\). There is a single numerator progression \(k=\ell u\), hence \(\xi=u/M\). The signs and the optional polynomial are unchanged. Fix a disk exponential sign \(\epsilon\in\{-1,1\}\) and a separate sign of the frequency. At a projected mark choose the nearest representative \(j_i\) in its progression to \(-x-\epsilon F_i\). Put \(\theta_i=x+j_i+\epsilon F_i\) and \(\delta_i=|\theta_i|\le M/2\). [Original projection and normalization](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

Split the literal frequency interval on this row at \(4\lambda_0\). On its lower part both profiles \(\widehat J_1(\xi/\lambda_i)\) are exactly one. With a fixed sign and a clipped interval, the selected numerators form a consecutive integer interval. Writing \(e(t)=e^{2\pi i t}\), the upper-minus-lower difference on the common plateau is exactly
\[
 \frac{1}{M}\sum_{\xi}
     e(\xi\theta_0)\frac{e(\epsilon\xi\Delta)-1}{2\pi i\,\xi}
 =\epsilon\int_0^\Delta \frac1M\sum_\xi e\big(\xi(\theta_0+\epsilon t)\big)\,dt .
 \tag{2}
\]
Here changing representatives adds a multiple of \(M\) and leaves the exponentials unchanged. The normalized geometric sum is
\[
 O\!\left(\min\left(\lambda_0,\ 
  \operatorname{dist}(\theta_0+\epsilon t,M\mathbb Z)^{-1}\right)\right);
\]
the number of terms is \(O(M\lambda_0)\) on active rows. The bound holds for either sign, without replacing one by a conjugate. By (1) the interval of integration has length \(o(1)\), and an integral of the truncated reciprocal through a nearest lattice point gives \(O(\log(2+\lambda_0\Delta))=O(\log(2+G))\). If \(\delta_0\ge2\Delta\), its distance to the lattice stays at least \(\delta_0/2\), giving the stronger \(O(H/(S\delta_0))\). This estimate is for the full plateau intersection, including any clipped frequency endpoints.

For the remainder \(|\xi|\ge4\lambda_0\), keep the original profiles separately, which vanish for \(|\xi|\ge20\lambda_i\). The interval lies within \(4\lambda_0\le|\xi|\le20\sqrt2\lambda_0\). The actual profile divided by \(\xi\) has sup norm plus variation \(O(1/\lambda_0)\), also after clipping. Partial summation gives at endpoint \(i\) the bound
\[
 O\!\left(\min\left(1,\frac1{\lambda_0\delta_i}\right)\right)
  =O\!\left(\min\left(1,\frac{B}{S\delta_i}\right)\right).
 \tag{3}
\]
The minus sign of the lower transform and the fixed disk sign are kept in this decomposition. [Literal profiles and cuts](https://github.com/Samsen879/a303656/pull/2353) · [Paired plateau predecessor](https://github.com/Samsen879/a303656/commit/801ef197eb21b2bdd0f68b0dd72a46dbe55dfe4e)

## Pooling near marks from every norm group

Take a dyadic scale \(U\le S<2U\). The two #3054 norm branches are \(A\le\Gamma/(2g^2)\) and \(A>\Gamma/(2g^2)\), where \(\Gamma=Z+12\) and \(S^2=A(\Gamma-g^2A)-n^2\). Their respective bounds are
\[
 A\asymp_C U^2/X,\ F_i\ll_C X/U;\qquad
 A\asymp_C X,\ F_i\ll_C U/X .
\]
Select the near range \(\delta_i\le c\) on the first branch and \(\delta_i\le\min(c,U/X)\) on the second, where \(c>0\) is sufficiently small and fixed. The relevant endpoint \(i\) is 0 for (2), and is each literal endpoint in (3). At a selected mark let \(d_i=|m(j_i)-Y_i|\), where \(m(j)=a_0+A(x+j)^2\). Then
\[
 d_i\le 2\sqrt{AR_i}\,\delta_i+A\delta_i^2\ll_C S\delta_i .
\]
This is the same linear displacement range as #3054, but now the payment can depend on \(d_i\) alone. If \(d_0>C_1H\) for a sufficiently large fixed constant, then \(\delta_0\ge2\Delta\). Equations (2) and (3) yield the common near envelope
\[
 O_C\!\left(
   \log(2+G)\,{\bf1}_{d_i\le C_1H}
    +\frac{H}{d_i}\,{\bf1}_{d_i>C_1H}\right).
 \tag{4}
\]
A mark at or across an endpoint is included in the first term. The second term is never applied to an interval that can reach the lower-center lattice point during (2).

For fixed surviving \(r\), a row and selected shift inject into the ordered signed representations of the actual \(m(j_i),m(j_i)+24\). The selected projection mark is determined by that shift. Thus one may pool all near norm groups into the same physical interval before counting. Near values lie within a fixed positive range comparable with \(X\) since \(c\) is small. The central slab of radius \(C_1H\) and the outer doubling shells of size \(d>C_1H\) are contained in intervals of length \(O_C(H)\) and \(O_C(d)\), respectively. Either can be enlarged by one unit to retain literal equality. The gated representation count in each interval of length \(Y\) is \(O_C(Y/r)\): split each true prime according to the norm it divides, use the pinned divided forms of fixed resultant 24, and apply Nair–Tenenbaum since the progression length is \(\gg_C H/r\gg(X/r)^{1/4}\). For \(r=1\) use the original pair of forms.

The signed polynomial allowance is \(O_\beta(W_g(A)/L)\) with \(W_g(A)\ll_C1+\log L\) in this near count. The reciprocal sums of surviving moduli and omitted primes together cost \(O_\beta(L^{-2})\). Thus (4) costs \(O_{C,\beta}(H(1+\log L)\log(2+G)/L^3)\) in the central slab and \(O_{C,\beta}(H(1+\log L)/L^3)\) per outer shell. There are \(O(L)\) physical shells. This proves the near bound \(O_{C,\beta}(H(1+\log L)/L^2)\) without repeating a physical slab for each \(S\)-group or each frequency band. [Fixed-resultant progression estimate](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) · [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

## Completed distances at the power cutoff

All remaining marks have \(\delta_i\gg_C X^{-\alpha}\) by the branch switch and (1), hence \(\delta_0\ge2\Delta\) for (2). The common far bound in (2) and (3) is \(O_C(H/(U\delta_i))\). A dyadic bin of width \(w\) in a group uses the #3054 completed count with \(F_*=X/U\) on the small-norm branch and \(F_*=U/X\) on the large-norm branch:
\[
 O_{C,\beta}\!\left(\frac{U^2(w+F_*)}{X L^3}\right)+O_{C,\beta}(X^{13/16}).
 \tag{5}
\]
Here are the checks when extending the range of \(U\) in that estimate. The two top intervals have length \(O_C(U^2/X)\). The annular \(V_g\) count has boundary error \(X^{1/2+o(1)}\), absorbed by \(U^2/X\gg_C X^{1-2\alpha}\). The pivot error \(1/Q\) in the zero Fourier term is absorbed in \((w+F_*)/r\) since \(Q\gg_C X^{1/2-\alpha}\), \(w+F_*\gg_C X^{-\alpha}\), \(r\le4P^2\), and \(\beta+2\alpha<1/2\). The latter estimate uses the actual CRT marks and both extra shared-pivot digits in the joint completion, including the trivial \(r=1\) gate as in #3054. The nonzero completion bound \(X^{3/4+1/32}P^5\) summed over the full block is \(O_\beta(X^{13/16})\) because \(3/4+1/32+5\beta/2<13/16\). The one-prime and empty surviving cases have smaller summed errors. Thus (5) retains the same signed coefficient extraction and exactly two reciprocal-prime factors in its main term. [Annular completion and gate](https://github.com/Samsen879/a303656/commit/8afff655f5a3aa97f33b0d493dc263dbdce3ddbe)

For the small-norm branch sum \(H/(Uw)\) times (5) over the widths \(w\ge c\). The main bill per group is \(O_C(H U/(X L^2)+H/L^3)\), since the \(w\)-term counts \(O(L)\) widths and \(\sum 1/w=O_c(1)\) charges the \(X/U\) radius once. On the large-norm branch \(w\ge\min(c,U/X)\) implies \(w+U/X\ll_C w\), giving \(O_C(H U/(X L^2))\). The dyadic groups satisfy \(\sum U\ll_C X\) and have \(O(L)\) members, so the far main terms cost \(O(H/L^2)\). The errors across all groups and bins are
\[
 O\!\left(L^2 X^{13/16-1/3+2\alpha}\right)
   =O\!\left(L^2 X^{31/48}\right)
   =o(H/L^2).
\]
This calculation uses a single full frequency interval rather than multiplying by the number of numerator bands. The distances are clipped at the switching width and nearest-representative maximum \(54r\). The frequency split at \(4\lambda_0\) uses disjoint intersections of the half-open magnitude interval. The original two physical cuts remain closed upper disk minus closed lower disk, and any separate inherited equality-atom allowance is charged once.

The controls use two native marks from separated \(S\)-groups in one literal physical displacement shell, for each phase. They also check a true plateau crossing in the central slab and an exact signed finite Fourier control. The theorem is restricted to the stated balanced bulk block. It does not supply the full pointwise Boolean estimate.
