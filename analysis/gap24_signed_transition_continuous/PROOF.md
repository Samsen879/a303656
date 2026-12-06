# Closing the balanced bulk frequency transition

Keep \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), \(P=X^{\beta/2}\), and \(N_0=X/(256B)\). Use the original phases \(73,181\bmod216\) separately and every real start \(X/3\le Z\le X\) with the physical window \((Z,Z+H]\). Use only original bulk rows \(a_0\le Z-H\) and the complete balanced block \(D=pq\) of distinct split primes \(P\le p<q\le2P\). The original harmonics are \(\xi=k/(108D)\), \(k\in\mathbb Z\), \((k,D)=1\).

**Theorem.** The signed contribution of this block in every frequency interval
\[
 a\le|\xi|<b,\qquad N_0/(2L)\le a<b\le\infty,
\]
is \(O_{C,\beta}(H/(L\log\log X))=o(H/\log v)\), for either sign of \(k\). In particular this closes the intervening band \(N_0/L\le|\xi|<N_0\sqrt{\log L}/L\) between #3047 and the little-o range previously certified in #3042. [Signed first lower band, exact #3047 head](https://github.com/Samsen879/a303656/commit/801ef197eb21b2bdd0f68b0dd72a46dbe55dfe4e) · [Frequency-width bound, exact #3042 head](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595)

## A uniform band estimate up to \(N_0\)

Put \(T_-=N_0/(2L)\). Consider a signed band whose magnitudes form \([N,U)\) with \(T_-\le N\le N_0\) and \(N<U\le2N\). Here and below the physical endpoints are \(Y_i=Z+iH\). In the native determinant row use the notation of #3047: \(A\) is the squared primitive top norm, \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\), and \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). Put \(S=\sqrt{AR_0}\). Since \(R_0\ge H\), one has \(R_0\le R_1\le2R_0\). If either endpoint is active, \(20\lambda_i>N\), then \(S\gg_C BN\). Indeed \(\sqrt{AB}=O_C(\sqrt{XB})=o(BT_-)\), while \(B\lambda_i=\sqrt{AB}+\sqrt{AR_i}\). Also \(S\ll_C X\). Thus there are \(O_C(1+\log L)\) active dyadic groups \(s\le S<2s\) for every band in this range.

Retain the actual signed Brun polynomial and the Möbius projection with residue period \(108r\) for \(r=D/\ell\), including its factor \(\mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell}R_\pi(A)/\pi\). The mark retains its mod-216 phase and all gates of \(r\). For a disk exponential sign \(\epsilon\) and \(S\ge NH\), both literal endpoint multipliers are on their common plateau, even on the entire parent dyadic band, since \(4\lambda_i\ge4NH/B>2N\) for large \(X\). The difference of the two exponentials factors out the lower one and leaves \((e(\epsilon\xi\Delta)-1)/\xi\), where \(e(t)=e^{2\pi i t}\) and \(\Delta=F_1-F_0\le H/(2S)\). Its sup norm plus variation is \(O(\Delta)\), by integrating \(2\pi i\epsilon e(\epsilon\xi t)\) from \(0\) to \(\Delta\) and differentiating in \(\xi\). On \(S<NH\) use the two exact profiles separately, with the original \(O(1/N)\) variation bound at each active endpoint. This gives exactly the #3047 attenuation \(f_N(s)=\min(1,NH/s)\) up to a constant on each \(S\) group. If the group crosses \(NH\), split it. On paired rows the geometric kernel uses only the lower center, and on other rows it uses each literal center at which that endpoint is active. All clipping takes place within \([N,2N)\), preserving the variation bounds and the original signs. [Paired plateau lemma](https://github.com/Samsen879/a303656/commit/801ef197eb21b2bdd0f68b0dd72a46dbe55dfe4e)

**Near.** For a nearest projected shift at distance at most \(w\) from its chosen center, \(1/N\le w\le c\), the physical norm is in an interval of length \(O_C(sw+Xw^2)\) at the corresponding endpoint. Take an overcounting interval of length comparable with \(sw+Xw^2\), with an equality atom included if necessary. Its length is \(\gg_C B\), since \(s\gg_C BN\). The fixed-resultant progression estimate of #3039 therefore applies to all surviving moduli \(r\), with progression length \(\gg_C B/r\) and starting scale \(\asymp X/r\). With the signed coefficient allowance and the reciprocal weights of the removed primes, the incidence for each projection type is \(O_{C,\beta}((sw+Xw^2)(1+\log L)/L^3)\). On doubling the distances and weighting by \(1/(Nw)\) as in #3047, one must sum the linear and quadratic displacements separately. The first counts \(O(L)\) distances, while the second costs a bounded sum of their widths. The near bill on this \(S\) group is
\[
 O_{C,\beta}\!\left(\frac{(sL+X)(1+\log L)}{N L^3} f_N(s)\right).
\]
Sum over the actual contributing groups for this \(N\). The linear part uses \(s f_N(s)\le NH\) and \(O(1+\log L)\) groups. The quadratic part uses \(\sum_s f_N(s)\ll 1+\log G\), since the saturated groups run only from \(s\gg BN\) to \(NH\), and above \(NH\) the factors decay geometrically. The resulting near bound per band is
\[
 O_{C,\beta}\!\left(
 \frac{H(1+\log L)^2}{L^2}
 +\frac{X(1+\log L)(1+\log G)}{N L^3}\right).
 \tag{1}
\]
[Near incidence and fixed resultant](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749)

**Far.** Drop the attenuation only after fixing the correct one or two physical centers from the signed decomposition. The active row gives \(F_i\ll_C X/(BN)\). Set \(K_N=1+X/(BN)\); the pivot lower bound \(\gg_C\sqrt X/K_N\) still dominates every surviving modulus. The marked determinant completion in #3042 holds with exactly this parameter and its unchanged nonzero-mode error. Indeed the box is \(|x+j|\ll_C w+K_N\) at either selected center, while its width affects only the zero term. With the signed projection allowances the weighted incidence across all active groups is \(O_{C,\beta}(X(w+K_N)/L^3)\). There is no \(S\)-group count here. As \(\sum_{w\ge c}1/w=O_c(1)\) on the doubling distance scales, the far bill per band is
\[
 O_{C,\beta}\!\left(\frac{X}{N L^2}+\frac{X^2}{B N^2 L^3}\right).
 \tag{2}
\]
The first bin counts \(\delta=0\); split at \(c\) and clip at the largest possible nearest distance \(54r\). [Marked far incidence and pivot dependence](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595)

## Exact frequency joins

Let \(T_-\le a<b\le N_0\). Use \([N_j,\min(2N_j,b))\) with \(N_j=2^j a<b\). All boundaries use magnitudes, so either numerator sign gives consecutive intervals on the positive magnitude lattice. For example at a projected period \(108r\) the integer magnitudes in \([N_j,U_j)\) are from \(\lceil108rN_j\rceil\) through \(\lceil108rU_j\rceil-1\). A harmonic lying exactly on a join goes into the interval starting there. The projection signs and reference endpoints are unchanged, and the clipped final interval uses its left scale \(N_j\).

Write \(J\) for the number of bands. Sum the first term of (1) over the \(J\) bands, the second term using \(\sum_j N_j^{-1}\le 2/a\), and (2) using that same sum and \(\sum_jN_j^{-2}\le 4/(3a^2)\). The total is
\[
 O_{C,\beta}\!\left(
 J\frac{H(1+\log L)^2}{L^2}
 +\frac{X(1+\log L)(1+\log G)}{aL^3}
 +\frac{X}{aL^2}
 +\frac{X^2}{Ba^2L^3}\right).
 \tag{3}
\]
For the specified transition \(a=N_0/L,\ b=N_0\sqrt{\log L}/L\), so \(J=O(1+\log\log L)\). For all of \([T_-,N_0)\), \(J=O(1+\log L)\). In both instances the first two terms in (3) are \(o(H/(LG))\), while the two far terms are \(O(H/(LG))\) even at \(a=T_-\). For the remaining frequencies \(|\xi|\ge N_0\) use #3042 with its lower cutoff at least \(N_0\), costing \(O(H/L^2)\) on any such interval. Splitting once at \(N_0\) supplies the stronger continuous bound in the theorem, with no use of the weaker cutoff \(N_0\sqrt{\log L}/L\) for that high-frequency estimate.

Both endpoint transforms use the original \(Z\) and \(Z+H\). The physical convention remains closed upper disk minus closed lower disk, and the inherited equality-atom allowance in the full physical formula is counted once. No additional atom is charged at a frequency join.

The replay checks the exact join on lattices with each of the four projected periods. It also constructs the same native marked row on both sides of the internal dyadic join \(2N_0/L\) in the true transition. Both multipliers remain on the plateau but the row changes its status in the sufficient threshold \(S\ge NH\). The phase, the full prime marks, the projected signs, and the literal atom convention are retained. Smaller frequencies, turning rows, other denominator blocks, and the full pointwise Boolean estimate remain outside this theorem.
