# The one-prime survivor at logarithmic smoothing

Fix \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(P=X^{\beta/2}\), \(L=1+\log X\), and \(B=H/\log\log X\). Consider the original bulk rows \(a_0\le Z-H\) at every real \(X/3\le Z\le X\), with phases \(73,181\bmod216\) separately and the literal physical interval \((Z,Z+H]\). Use the complete balanced block \(D=pq\) of distinct split primes in \([P,2P]\). This note treats only the projection \(\ell=q,\ r_0=p\), with \(p\) designated as the survivor. Both orientations of an unordered semiprime are included once. [Pinned #3032](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d) · [Pinned #3029 incidence target](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

**Result.** For \(N=X/(256B)\) and \(w\ge1/N\), the one-prime portion of #3029's weighted incidence satisfies, at either literal endpoint and for either disk exponential,
\[
M^{(p)}_{\rm wt}(w)\ll_{C,\beta}
\begin{cases}
Xw(1+\log L)/L^3,&1/N\le w\le c,\\
Xw/L^2,&w\ge c,
\end{cases}
\tag{1}
\]
where \(c>0\) is a sufficiently small fixed constant. Its signed dyadic packet \(N\le|\xi|<2N\) is \(O_{C,\beta}(H/(L\log\log X))=o(H/\log v)\) for either sign. The endpoint multipliers are the literal #2353 ones. This is one additive projection term of the reduced-frequency identity. [Original endpoints and multiplier](https://github.com/Samsen879/a303656/pull/2353)

## Signed weight and its exceptional factor

In the original chart use \(n=6/g\), \(sb-tc=n\), \(A=s^2+t^2\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\). Thus \(m(j)=a_0+A(x+j)^2\) and \(m(j)+24\) are the actual paired norms. Write
\[
E_g(A)=A(gA-n)(gA+n),\qquad
W_g(A)=\prod_{\substack{r\mid E_g(A)\\r\equiv1\ (4)}} (1-2/r)^{-1}.
\]
The product is over primes. The integer \(E_g(A)\) is nonzero: \(A\equiv1\bmod4\) rules out \(A=6\) for \(g=1\), and \(gA=2\) is impossible for \(g=3\). It is \(O_C(X^3)\) in magnitude.

Use the stronger product statement in equation (2) of #3032 for the **actual signed** two-variable extraction:
\[
|P_D(A)|\ll
 \prod_{\substack{r\le v,\ r\equiv1\ (4)\\r\nmid D}}(1-y(r)R_r(A)/r),
\qquad
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{r\mid f}y(r)R_r(A)/r .
\]
For split primes outside \(E_g(A)\) one has \(R_r(A)=4\) and \(y(r)R_r(A)/r\ge2/r\). The two marked primes of \(D\) contribute at most a fixed factor when excluded from the split-prime Mertens product. Thus we retain the row-dependent factor in the bound
\[
|y(D)P_D(A)|\ll_\beta W_g(A)/L .
\tag{2}
\]
Pointwise \(W_g(A)\ll_C1+\log L\): use the Mertens product up to \(L\) and \(\sum_{r>L,\ r\mid E_g(A)}1/r=O_C(1/\log L)\). [Signed Brun extraction](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d) · [Split-prime Mertens product](https://github.com/Samsen879/a303656/pull/2276)

For \(\xi=k/(108D)\), \((k,D)=1\), the original harmonics are \(d=Df,\ h=kf\). In the Möbius term \(q\mid k\), the projected period is \(108p\). Each genuine projected mark retains the phase modulo 216 and \(p\mid m(j)(m(j)+24)\), and has exactly \(R_q(A)\) original lifts. Its normalized envelope gains \(R_q(A)/q\). The sign \(\mu(q)=-1\) and the signs in \(P_D(A)\) remain those of the original identity. For fixed retained \(p\), summing the absolute coefficients over omitted \(q\ne p\) gives
\[
\sum_q |y(pq)P_{pq}(A)|\,R_q(A)/q \ll_\beta W_g(A)/L^2
\tag{3}
\]
by the reciprocal-prime sum on \([P,2P]\). This estimate retains \(W_g(A)\) for the far count. [Original projection normalization](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

## Near endpoint: a uniform progression bound at the true survivor

For endpoint \(Y_i=Z+iH\), write \(F_i=\sqrt{(Y_i-a_0)/A}\). The nearest projected shift \(j\bmod108p\) satisfies \(\delta=|x+j\pm F_i|\le54p\). At \(\delta\le w\le c\), its actual paired norm satisfies \(|m(j)-Y_i|\le2\sqrt{A(Y_i-a_0)}w+Aw^2\ll_C Xw\). For fixed \(p\) a row and its selected shift inject into the original ordered signed representations of the two norms. The projected residue class is determined by \(j\), so there is no extra multiplicity at this step.

Uniformly for \(p\in[P,2P]\) and the resulting interval \(I\) of length \(Y\asymp Xw\) near \(X\),
\[
\sum_{\substack{m\in I\\p\mid m(m+24)}} r_2(m)r_2(m+24)
\ll_C Y/p,\qquad 1/N\le w\le c .
\tag{4}
\]
To verify this uniformity, use the two disjoint cases \(m=pu\) or \(m+24=pu\). Since \(p\) is split, \(r_2(pu)\le2r_2(u)\) from its prime-power Euler factor. Apply Nair–Tenenbaum Corollary 3 to \(u,pu\pm24\), with weights \(r_2/4\). The product is squarefree of degree two, has fixed discriminant \(24^2\), and has no fixed prime divisor. Its height is \(O(p)\), the new starting scale is \(\asymp X/p\gg p\), and the length is \(Y/p\gg (X/p)^{1/4}\), since \(Y\gg H/\log\log X\). These satisfy the corollary, for example with its \(\delta=1,\epsilon=1/64\). In the sieve product only \(2,3,p\) differ from the two-root factor; their correction is uniformly bounded. Each harmonic weight factor is \(O(\log(X/p))\): the monic form has one root at each prime power, while \(pu\pm24\) has one away from \(p\) and none at \(p\). At split primes the weight at the first power is two, and at inert primes it is zero. This proves (4) with no \(p\)-dependent constant. The linear forms are applied after dividing by the **actual surviving** prime. [Nair–Tenenbaum, Corollary 3 and Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

Using the pointwise bound on \(W_g(A)\) in (3), then (4) and \(\sum_p1/p\ll_\beta1/L\), gives the near part of (1). For \(c\) sufficiently small, all counting intervals stay in a fixed positive range comparable with \(X\), and their endpoints may be enlarged by one to include any equality atom.

## Far endpoint: average the exceptional factor before counting shifts

The needed row average is
\[
\sum_{\rm original\ bulk\ rows} W_g(A)\ll_C X .
\tag{5}
\]
Here a row means its primitive top and its \(g\), with a single bottom origin for the shift progression. To prove (5), put \(U=\sqrt L\). Prime factors of \(E_g(A)\) between \(U\) and \(L\) cost at most a constant by the Mertens ratio, and those beyond \(L\) cost at most a constant by the same height bound as in (2). Expand the positive product for split primes at most \(U\):
\[
W_{g,\le U}(A)=
\sum_{\substack{d\mid E_g(A)\\d\mid\prod_{r\le U,\ r\equiv1(4)}r}}
  \prod_{r\mid d}\frac{2}{r-2}.
\]
Every \(d\) here is \(\le U^U\le\sqrt X\) for large \(X\). For split \(r\) the equation \(E_g(s^2+t^2)=0\bmod r\) imposes at most three possible residues of \(s^2+t^2\); for a fixed \(s\bmod r\) there are at most six \(t\bmod r\). Thus for squarefree \(d\) the number of residue pairs is at most \(6^{\omega(d)}d\) by CRT. Overcounting by the whole \((s,t)\)-box of side \(O_C(\sqrt X)\) gives \(O_C(X\,6^{\omega(d)}/d)\) rows. Sum the expansion with the convergent product \(\prod_r(1+12/[r(r-2)])\). This proves (5), without averaging the start or assuming that the projected shift is independent of the row.

For fixed row and integer \(j\) reachable by some surviving mark, the phase implies \(m(j)>0\). Also \(\delta\le54p\le108P\) and the exact quadratic displacement give \(m(j)\ll_C X(1+P^2)\). Only \(O_{C,\beta}(1)\) primes in \([P,2P]\) can divide the positive product \(m(j)(m(j)+24)\), by its logarithmic height. For each such \(p\) the shift specifies at most one residue modulo \(108p\), and (3) pays the removed \(q\)'s. The number of integers \(j\) with \(\delta\le w\) on a row is \(O(1+w)=O_c(w)\) for \(w\ge c\). Now (5) gives the far part of (1). This retains the \(p\)-gate even when the quadratic displacement sends the paired norm beyond the physical near interval.

## The paid packet and exact scope

After partial summation with the literal dyadic multiplier, the geometric numerator sum in each projected progression is bounded by its lift weight times \(\min(1,1/(N\delta))\), with the optional coefficient as in (3). Sum (1) at \(1/N,2/N,\ldots\) to the full distance bound \(108P\). Near costs \(O(X(1+\log L)/(N L^2))=O(H/L^2)\); far costs \(O(X/(NL))=O(H/(L\log\log X))\). These bounds apply at each exact endpoint and either sign, hence also to their difference. The band is nonempty at this smoothing: original native bulk rows with \(A\in[X/16,X/8]\) have \(R_i\asymp X\), both phase marks, and endpoint scales \(\gg X/B\). The replay checks actual survivor harmonics at both literal endpoints. [Native annulus and geometric kernel](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8) · [Exact smoothing multiplier](https://github.com/Samsen879/a303656/pull/2353)

The physical convention remains closed upper disk minus closed lower disk. An integral endpoint atom in the full physical sum costs \(O_\epsilon(X^\epsilon)\) once by the original representation and signed divisor bounds. This note treats the exactly one-prime survivor projection, and gives no estimate for the two-prime survivor or the critical Boolean bound.
