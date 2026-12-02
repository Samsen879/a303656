# A growing bulk frequency range at logarithmic smoothing

Keep \(H=CX^{2/3}\) with \(C>0\) fixed, \(B=H/\log\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), \(P=X^{\beta/2}\), and \(L=1+\log X\). Use the complete balanced block \(D=pq\) of distinct primes \(P\le p<q\le2P\), both split modulo 4, with original bulk rows \(a_0\le Z-H\). The endpoints are always \(Y_i=Z+iH\) at any real \(Z\in[X/3,X]\). Use each phase \(73,181\bmod216\) separately. Write \(N_0=X/(256B)\). [Pinned two-prime theorem and companions](https://github.com/Samsen879/a303656/pull/3039)

**Theorem.** For every \(T\ge N_0/L\) and every \(U>T\) (including \(U=\infty\)), the original signed contribution from this block in \(T\le|\xi|<U\) is
\[
 O_{C,\beta}\!\left(\frac{X(1+\log L)}{T L^2}\right)
   =O_{C,\beta}\!\left(\frac{H}{L^2}\frac{N_0}{T}\right).
\tag{1}
\]
It holds for each frequency sign, each endpoint, and their literal signed difference. Taking \(T=N_0\sqrt{\log L}/L\) pays \(o(H/\log v)\) for the whole high-frequency range down to this cutoff. It adds \(\log_2 L-\tfrac12\log_2\log L+O(1)\) dyadic bands below the old start, including the possibly clipped last band. More generally \(T=N_0/K\) with \(1\le K=o(L)\) suffices. Estimate (1) at \(T=N_0/L\) gives \(O(H/L)\).

## Original signs, lifts and active rows

Use the native primitive top \((s,t)\), \(g\in\{1,3\}\), \(n=6/g\), \(sb-tc=n\), and \(A=s^2+t^2\). The bottom shifts by \((js,jt)\). Put
\[
 x=(sc+tb)/A,\quad a_0=g^2A+n^2/A-12,\quad
 m(j)=a_0+A(x+j)^2,\quad R_i=Y_i-a_0,\quad F_i=\sqrt{R_i/A}.
\]
The original paired norms are \(m(j)\), \(m(j)+24\). The original frequency is \(k/(108D)\) with \((k,D)=1\), lifting to \(d=Df,\ h=kf\). Its Möbius term \(\ell\mid D\) uses \(r_0=D/\ell\), \(k=\ell u\), the genuine mark \(j\bmod108r_0\) with the original phase and \(r_0\mid m(j)(m(j)+24)\), and coefficient
\[
 \mu(\ell)y(D)P_D(A)\prod_{p\mid\ell}R_p(A)/p.
\]
Here \(R_p(A)\) is the native local root count and \(P_D(A)\) is the original signed optional Brun polynomial. The normalization of the projected numerator kernel is \(1/(108r_0)\). These are the literal reductions, including the signs \(+,-,+\) for \(\ell=1\), one prime, and \(D\). [Projection normalization](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

Write \(E_g(A)=A(gA-n)(gA+n)\). The signed Brun bound gives \(|y(D)P_D(A)|\ll_\beta W_g(A)/L\), where \(W_g(A)=\prod_{p\mid E_g(A),\ p\equiv1\ (4)}(1-2/p)^{-1}\) over primes. On native rows \(E_g(A)\ne0\), \(|E_g(A)|\ll_C X^3\), and \(W_g(A)\ll_C1+\log L\). Also \(W_g\ll_C V_g\) for the same product restricted to split primes up to \(\sqrt L\), and \(\sum_{\text{top box}}V_g\ll_C X\). The last bound follows by squarefree expansion and the at most six second-coordinate roots at each split prime with fixed first coordinate. The removed-prime weights obey \(R_p(A)\le4\), so each omitted prime, when summed over the block, costs \(O_\beta(L^{-1})\) since \(\sum_{P\le p\le2P}1/p\ll_\beta L^{-1}\). For one survivor fix its prime and sum over the other prime, counting both choices for the survivor once; for full removal sum over unordered \(D\). [Signed polynomial](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d) · [Weight average and one-prime lifts](https://github.com/Samsen879/a303656/commit/c700edb53518c0878a865a13f8664a6e3f2a58a5)

For a possibly clipped dyadic band \(N\le|\xi|<2N\) with \(N\ge N_0/L\), activity at \(Y_i\) requires \(20\lambda_i>N\), where \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). Keep the literal profile \(\widehat J_1(\xi/\lambda_i)\) and let
\[
 K_N=1+X/(BN).
\]
Since \(A,R_i\ll_C X\) and \(\sqrt{AB}\ll_C X/L\) with ratio tending to zero, \(20\lambda_i>N\) implies \(\sqrt{AR_i}\ge BN/40\) for large \(X\). Consequently
\[
 F_i=R_i/\sqrt{AR_i}\ll_C K_N,\qquad
 \sqrt A\gg_C\sqrt X/K_N,\qquad K_N\ll L.
\tag{2}
\]
This argument applies separately to each endpoint, including rows active at only one of them. Every active band has \(N\ll_C X/B\) by the upper bound on \(\lambda_i\). Inactive bands contribute zero. [Literal support and endpoint profile](https://github.com/Samsen879/a303656/pull/2353)

For each sign of the disk exponential, choose the nearest integer \(j\) in the actual projected progression to \(-x\mp F_i\), and put \(\delta=|x+j\pm F_i|\le54r_0\). Keep the phase and the surviving gates at this \(j\). Define \(M_{r_0}(w)\) as weighted incidence up to \(\delta\le w\), summed over the balanced block and the corresponding projection type (for \(r_0=p\), sum over the two choices of survivor). Take absolute values only after extracting the signed Brun polynomial and preserving the signed numerator sum for each mark. The geometric sum and partial summation give the bound \(\min(1,1/(N\delta))\) times an absolute constant for that kernel. The sup norm plus total variation of the literal multiplier divided by \(\xi\) is \(O(1/N)\) because the profile is fixed Lipschitz and \(N<20\lambda_i\) on active rows. Clipping the frequency interval adds at most two jumps of the same sup norm. The argument works for either frequency sign. [Geometric kernel and literal multiplier](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

## Near and far with the same incidence bounds for all three projections

For \(1/N\le w\le c\), with \(c>0\) sufficiently small and fixed, the original \(m(j)\) is within \(2\sqrt{AR_i}w+Aw^2\ll_C Xw\) of \(Y_i\). This stays in a fixed positive range comparable with \(X\) regardless of \(K_N\). The counting interval can be enlarged by one to include equality atoms. For fixed surviving modulus \(r_0\), the ordered signed representations of the two norms recover the row and shift. The required short-interval estimate is \(O_C(Xw/r_0)\). For \(r_0=1\), apply Nair–Tenenbaum to \(m,m+24\). For either nontrivial \(r_0\), assign each surviving prime to the norm it divides, write \(ab=r_0\) and \(m=m_0+r_0 z\), and apply the same estimate to the divided forms \(bz+m_0/a,\ az+(m_0+24)/b\). Their fixed resultant is 24, their discriminant \(24^2\), and their height \(O(r_0)\). They are primitive and have no fixed prime divisor. The progressions have starting scale \(\asymp X/r_0\gg r_0\) and length \(\gg X/(Nr_0)\gg_C B/r_0\gg (X/r_0)^{1/4}\). Thus the uniformity of the pinned fixed-resultant estimate is unchanged. Each reciprocal surviving modulus and each reciprocal removed prime now give the same bound for all three projection types:
\[
 M_{r_0}(w)\ll_{C,\beta}\frac{Xw(1+\log L)}{L^3}.
\tag{3}
\]
[Near progression bounds](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) · [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

For \(w\ge c\), \(|x+j|\le w+O_C(K_N)\). For a nontrivial surviving modulus \(r_0\), apply the pinned #3039 determinant completion to a box of this width and to the **surviving** gates. The count with weight \(V_g(A)\), before summing any removed primes, is
\[
 \ll_{C,\varepsilon} \frac{X(w+K_N)}{r_0}
                      +X^{3/4+\varepsilon}r_0^{3/2}.
\tag{4}
\]
Here is the dependence of the completion on the new lower frequency. The signed largest pivot \(\sigma Q\) lies between \(c_C\sqrt X/K_N\) and \(C_C\sqrt X\), so \(r_0=o(Q)\) uniformly. With \(u\) the other top coordinate and \(z\) the pivot bottom coordinate, enlarge to the fixed box \(|z|\ll_C Q(w+K_N)\). This uses \(x+j=z/(\sigma Q)+n'u/(\sigma Q A)\) with \(n'=\pm n\). For a fixed \(u\bmod r_0\) there are at most \(4^{\omega(r_0)}\) local bottom marks. Set \(G=(r_0,Q)\), \(J=r_0/G\), and write \(z=z_*+Jv'\) using the pivot mark modulo \(J\) and the companion mark \(t_0\bmod G\). The exact class is
\[
 v'\equiv\bar J\big((\sigma Q t_0-n')\bar u-z_*\big)\pmod{GQ}.
\]
The interval zero term is \(O((w+K_N)/r_0+1/Q)\) per actual branch. The \(1/Q\) term is absorbed since \(w\ge c\) and \(r_0=o(Q)\). At most \(4^{\omega(r_0)}r_0\) branches per pivot, the same \(V_g\) Fourier norm \(L^{O(1)}\), the bound \(GQ\le r_0Q\), and the original Weil–Estermann completion give the error in (4). Neither the frequency nor the enlarged interval length worsens the nonzero error, since complete interval periods vanish in nonzero Fourier modes. In this upper bound only, the phase restriction may be removed from the fixed box after selecting actual projected marks. [Joint completion, exact #3039 head](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749)

For two survivors the main term of (4), summed over \(D\) and multiplied by the coefficient allowance \(L^{-1}\), is \(O(X(w+K_N)/L^3)\). For one survivor, first sum the omitted-prime weights with the signed-polynomial bound to get \(O(V_g/L^2)\) for a fixed surviving prime. Apply (4) with \(r_0=p\), then sum \(p^{-1}\) over its balanced prime interval. This provides the additional reciprocal logarithm in the far count. The two summed completion errors before these coefficient allowances are \(O_\varepsilon(X^{3/4+\varepsilon}P^5)\) and \(O_\varepsilon(X^{3/4+\varepsilon}P^{5/2})\), respectively, so both are absorbed for \(\varepsilon=1/32\) and the stated \(\beta\). For full removal, use \(O(1+w)\) integer shifts at distance at most \(w\) from the **actual** center, and the \(V_g\) top average with the two omitted-prime weights. The resulting common bound is
\[
 M_{r_0}(w)\ll_{C,\beta} X(w+K_N)/L^3\qquad (w\ge c).
\tag{5}
\]

## Summing distances and frequencies

Take the first distance bin at \(1/N\), double up to the maximum \(54r_0\) using a clipped last bin as needed, and weight each by \(O(1/(Nw))\). From (3) the near cost is \(O(X(1+\log L)/(NL^2))\) since \(\log N\ll_C L\). For (5), there are \(O_\beta(L)\) far bins, but \(\sum_{w\ge c}1/w=O_c(1)\) on these doubling bins. The far cost is therefore
\[
 O_{C,\beta}\!\left(\frac{X}{NL^3}(L+K_N)\right)=O_{C,\beta}(X/(NL^2)).
\]
Counting the radius cost \(K_N\) on each bin at full price would lose the saving. The same argument covers a boundary bin by splitting the near and far portions at \(c\). Now let \(N=2^jT\), \(j\ge0\). The frequency sum has \(\sum_j 1/N\le2/T\), including any final clipped band, giving (1). Both sign decompositions and the half-open physical convention remain the original closed upper disk minus closed lower disk. The inherited \(O_\varepsilon(X^\varepsilon)\) atom bound is charged once in the full physical sum, with no allocation to a frequency band.

## An active radius that grows

The growth in (2) is present on native marked rows. Let \(K\to\infty\) with \(K\le L\) and take \(N=N_0/K\). Choose a positive integer \(j=K+O(108)\) in either phase class \(46\) or \(-8\bmod108\) of the affine row \((s,t;c,b)=(11+216z,8+216z;2,2)\). Write \(S=s+t=19+432z\), so
\[
 m(j)=\tfrac12(1+j^2)(S^2+9)+4jS-4.
\]
The discriminants of the quadratics in \(S\) for \(m(j)=0\) and \(m(j)+24=0\) are \(-(3j^2-1)^2\) and \(-(3j^2+7)^2\). Since \(j^2=o(P)\), the leading coefficient and these squares are units at both split primes of \(D\), and any assignment of the two true prime gates is attainable by CRT in \(z\). Place \(s\) near \(\sqrt X/(2j)\) in its class, with step \(216D=o(\sqrt X/K)\). Then \(A\sim X/(2j^2)\) and \(m(j)\sim X/2\). At the literal nonintegral start \(Z=m(j)-1/3\), the row is bulk, \(F_i\sim j\) and \(|F_i-(x+j)|=O(Hj/X)=o(1)\) at both endpoints. Both endpoint plateaus contain the dyadic band, since \(\lambda_i\sim X/(2Bj)\) and \(N\sim X/(256Bj)\). The mark lies at distance \(o(1)\) from the center while \(|x+j|\sim K\). Thus a bounded-radius pivot box centered at zero cannot replace (2). The replay checks both phases, all prime assignments, both atom conventions and exact rational harmonic controls at two fixed lower bands.

The theorem is an upper bound for this balanced bulk block. Frequencies below the proved cutoff, other denominator blocks, and turning rows still require separate estimates. This proof leaves the full pointwise Boolean bound open.
