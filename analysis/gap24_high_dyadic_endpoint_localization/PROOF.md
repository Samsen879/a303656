# High dyadic packets by localization at the actual endpoints

Use \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(L=1+\log X\), each original phase \(\alpha=73,181\bmod216\), and every real \(X/3\le Z\le X\). Use the literal physical interval \((Z,Z+H]\) and the exact #2353 multipliers at any permitted \(B\). Write a row in the original determinant-six chart with \(g\in\{1,3\}\), \(n=6/g\), \(sb-tc=n\), \((s,t)=1\), and \(s\) odd, \(t,c,b\) even. Write \(A=s^2+t^2,\ x=(sc+tb)/A,\ a_0=g^2A+n^2/A-12\), so \(m(j)=a_0+A(x+j)^2\). Use the following disjoint row sets, exactly at both endpoints:
\[
\mathcal T:\ Z-H<a_0\le Z+H,\qquad
\mathcal B:\ a_0\le Z-H.
\]
Rows with larger \(a_0\) contribute zero. Call \(\mathcal T\) the turning strip and \(\mathcal B\) the bulk. [Literal endpoint cutoffs, #2353](https://github.com/Samsen879/a303656/pull/2353) · [Pinned fixed-base antecedent, #3006](https://github.com/Samsen879/a303656/commit/931c412fc923108e1ea9810c5c46a1b39ee40d56)

**Packet bound.** Group the original frequencies by their reduced split part \(D\), which is squarefree and eligible, allowing \(D=1\). At each \(D\le Y\) take all modes of a single sign and \(N\le|\xi|<2N\), with each literal endpoint support \(|\xi|<20\lambda_{Y_i}\) and its original multiplier. Take absolute values *after* summing the signed numerators, separately for each \(D\), and sum over \(D\). The two resulting bounds, uniformly in \(Z,\alpha,B\), are
\[
\ll_{C,\epsilon} X^\epsilon Y L^{12}
\begin{cases}
1+\sqrt{XH}/N,& \mathcal T,\\
1+X/N,& \mathcal B.
\end{cases}
\tag{A}
\]
Here \(N\ge1,\ Y\ge1\), and one may use \(\min(Y,v^{29})\). Both signs obey the same bound individually. At \(B=X^{5/8}\) the nonempty choices
\[
N_{\mathcal T}=X^{3/16},\qquad N_{\mathcal B}=X^{17/48},\qquad
Y=X^{1/96}
\tag{B}
\]
give \(o(H/\log v)\), as do the full finite retained tails starting at these lower bounds, by dyadic summation. For instance \(\epsilon=1/384\) leaves a power gap of \(1/128\) before logarithms. These are high-frequency estimates on the signed packet, with no average over starts.

## Exact marked grouping and cancellation in the numerators

Write \(\xi=k/(108D)\) with \(k\) of the chosen sign and \((k,D)=1\). This represents uniquely every frequency whose reduced denominator has split part \(D\), with arbitrary base divisor of 108. In particular \(k\) need not be prime to 108. The original harmonics are \(d=Df,\ h=kf\). CRT on the original period \(108d\) leaves the exact phase and split marks
\[
\mathcal R_{D,\alpha}=\{r\bmod108D:\ m(r)\equiv\alpha\bmod216,\ D\mid m(r)(m(r)+24)\}.
\]
The normalized row coefficient is
\[
\frac{y(D)P_D(A)}{108D}\sum_{r\in\mathcal R_{D,\alpha}}e(\xi(x+r)),\qquad
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f}\frac{y(p)R_p(A)}p .
\tag{1}
\]
Here \(e(z)=\exp(2\pi iz)\), \(R_p(A)\le4\) is the exact local root count of #3006, and all original Brun signs stay in \(P_D\). The bounds \(\#\mathcal R_{D,\alpha}\le108\cdot4^{\omega(D)}\), \(|P_D(A)|\ll L^4\) follow from the local counts and the harmonic sum of \(\tau_4\). This step uses the exact marked gate at the base. [Original Brun weights](https://github.com/Samsen879/a303656/pull/2276) · [Pinned marked grouping](https://github.com/Samsen879/a303656/commit/931c412fc923108e1ea9810c5c46a1b39ee40d56)

For an endpoint \(Y_i=Z+iH\), ignore a row where \(R_i=Y_i-a_0<0\). Otherwise \(F_i=\sqrt{R_i/A}\), and the smoothed disk transform at nonzero \(\xi\) is
\[
\frac{e(\xi F_i)-e(-\xi F_i)}{2\pi i\xi}\,P(\xi/\lambda_{Y_i}),
\qquad
\lambda_{Y_i}=\sqrt{A/B}\bigl(1+\sqrt{R_i/B}\bigr),
\]
with the exact fixed profile \(P=\widehat J_1\) of #2353. Its support is \([-20,20]\), its plateau is \([-4,4]\), and it is Lipschitz as the convolution of a piecewise-linear tent combination with a probability density. On any nonempty dyadic interval the sup norm plus variation of \(P(\xi/\lambda_{Y_i})/\xi\) is \(O(1/N)\) because \(N/\lambda_{Y_i}\le20\). If \(N\ge20\lambda_{Y_i}\) the packet is zero. Thus partial summation can use the actual multiplier, without extending its literal support at either endpoint.

Use \({\bf1}_{(k,D)=1}=\sum_{\ell\mid D,\ \ell\mid k}\mu(\ell)\), and set \(P_\ell=108D/\ell\) for each term \(k=\ell u\). For one mark \(r\) and one exponential of the disk transform, let \(\delta=\operatorname{dist}(x+r\pm F_i,P_\ell\mathbb Z)\). The signed geometric progression over \(u\) has all prefixes of size \(O(P_\ell\min(N,1/\delta))\), with the \(N\) bound at \(\delta=0\). Partial summation and the \(1/(108D)\) in (1) give the single-mark bound
\[
O\!\left(\frac1\ell\min(1,1/(N\delta))\right).
\tag{2}
\]
This is the cancellation across numerators. Absolute values are taken only after this geometric sum. The same bound works with either sign of the frequency.

## Pointwise physical localization

Choose a nearest \(j\in r+P_\ell\mathbb Z\) realizing \(|x+j\pm F_i|=\delta\), breaking ties deterministically. Because \(108\mid P_\ell\), this \(j\) still passes the **original mod-216 phase**. It need not pass the full split gate, so the upper bound below counts all pairs in that phase. On \(\delta\le w\),
\[
|m(j)-Y_i|\le 2\sqrt{A R_i}\,w+Aw^2 .
\tag{3}
\]
More than one mark can give this same row and \(j\) only through the projection modulo \(P_\ell\), of multiplicity at most \(\ell\). The \(1/\ell\) in (2) exactly absorbs it. A row and its \(j\) inject into the actual ordered signed pairs of representations of \(m(j),m(j)+24\): the four coordinates are \(gs-b',gt+c',gs+b',gt-c'\) at the shifted bottom. They recover the two matrix rows, then \(g\) and \(j\). Therefore for \(w\le1\) the normalized count of close marks is
\[
\ll_{C,\epsilon} X^\epsilon(1+\sqrt{X R_*}\,w+Xw^2)
\tag{4}
\]
whenever \(R_i\le R_*\ll_C X\). Indeed \(m(j)\) is an actual nonnegative integer \(\ll_C X\) in (3), and each such integer has \(r_2(m)r_2(m+24)\ll_{C,\epsilon}X^\epsilon\), by the divisor bound, including \(m=0\) separately. No equidistribution or averaging of start values enters (4).

In \(\mathcal T\) take \(R_*=2H\). The annulus in \(A\) has squared-radius width \(O_C(H)\) and physical radius \(O_C(\sqrt X)\), so its row count is \(O_C(H)\) by unit-square boundary counting. In \(\mathcal B\) use \(R_*\ll_C X\) and row count \(O_C(X)\). For the turning strip split distances at \(w_*=\sqrt{H/X}\), and in the bulk at \(w_*=1\). For \(w\le w_*\) the quadratic in (4) is absorbed by the linear term. Apply (4) first at \(w=1/N\), then on dyadic distances up to \(w_*\), with the respective factor \(1/(N\delta)\). This costs \(O_{C,\epsilon}(X^\epsilon L(1+\sqrt{XH}/N))\) in the strip and \(O_{C,\epsilon}(X^\epsilon L(1+X/N))\) in the bulk. The logarithm is \(O(L)\) since any nonempty retained packet has \(N\ll_C X/B\). At larger distances use the row-count cap times \(108\,4^{\omega(D)}\) and \(1/(Nw_*)\), giving bounds of the same form with \(4^{\omega(D)}\). When \(1/N>w_*\), the same row-count cap alone suffices, since \(H\le\sqrt{XH}/N\) in the strip in this case. Thus in either sector the normalized sum of (2) has the asserted scale with a factor \(4^{\omega(D)}X^\epsilon L\).

Sum the \(\tau(D)=2^{\omega(D)}\) Möbius terms, multiply the \(O(L^4)\) optional weight bound, and subtract the two literal endpoint packets. The sum over \(D\le Y\) is bounded by \(\sum_{D\le Y}\tau_8(D)\le Y(1+\log Y)^7\) on squarefree support. This proves (A). The finite tails use \(O(L)\) dyadic intervals, and the \(1/N\) parts form a geometric sum. Their extra logarithm does not affect (B).

## Nonempty retained bands and the unpaid region

At \(B=X^{5/8}\), on turning rows with \(A\asymp X\) and \(Z-a_0\asymp H\) inside \(\mathcal T\), both endpoint scales are of order \(X^{5/24}\). In the bulk on \(A\asymp X,\ Z-a_0\asymp X\) they are of order \(X^{3/8}\). Thus the dyadic intervals in (B) lie strictly inside the exact plateau on these rows for large \(X\). These sectors have genuine native rows in both phases, for example use primitive \(s,t\equiv(11,8)\bmod216\) in the annulus \(Z-H/2\le A\le Z-H/4\) or a bulk region \(X/16\le A\le X/8\), with \(g=1\). The base gate is nonempty by the native seed \((s,t;c,b)=(11,8;2,2)\) and the half-period phase flip. Primitive rows in each such annulus have main term its area times \(216^{-2}\prod_{p\nmid216}(1-p^{-2})\), with \(O(\sqrt X\log X)\) error. This follows by Möbius summation and perimeter bounds on each residue lattice of spacing \(216r\); the seed is jointly primitive modulo 216. The area is \(\asymp_C H\) or \(\asymp X\), respectively. The \(d=1\) integer modes in the bands are actual retained modes on them. The replay gives fixed rational examples of both bands.

This does not claim nonempty bands (B) at \(B=H/\log\log X\); at that smoothing those lower bounds eventually exceed the corresponding sector's maximum cutoff. The new power-scale packets are above the numerical frequency ranges paid by #3006. Modes between those low packets and the new high thresholds, and high modes with \(D>X^{1/96}\), remain outside (B). The literal equality convention is still closed upper disk minus closed lower disk. A singleton has zero Fourier transform, and a possible signed equality atom at an integral endpoint is bounded once in the full physical sum by \(16\tau(Y_i)\tau(Y_i+24)\tau(Y_i(Y_i+24))=O_\epsilon(X^\epsilon)\). The inherited \(O(B/\log v)\) smoothing estimate remains for the full signed sum. The critical Boolean bound is unresolved. [Pinned #3006 low packets](https://github.com/Samsen879/a303656/commit/931c412fc923108e1ea9810c5c46a1b39ee40d56) · [Original endpoint comparison](https://github.com/Samsen879/a303656/pull/2353)
