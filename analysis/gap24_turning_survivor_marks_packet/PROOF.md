# A turning packet below \(X^{1/6}\) from retained split marks

Fix \(H=CX^{2/3}\), \(C>0\), \(v=X^\beta\), \(0<\beta<1/87\), \(L=1+\log X\), and \(X^\eta\le B\le H\) as in #2353. Use every real \(X/3\le Z\le X\), the original half-open interval \((Z,Z+H]\), and phases \(73\) and \(181\bmod216\) separately. Only the original #3015 turning rows \(Z-H<a_0\le Z+H\) are used. The same row set is used at the two endpoints. [Pinned #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8) · [Literal #2353 endpoints](https://github.com/Samsen879/a303656/pull/2353)

**The packet.** Put \(\theta=\beta/2\), choose one prime \(p_0\equiv1\bmod4\) in \([X^\theta,2X^\theta]\), and set
\[
Y=X^{3\theta/2},\qquad N=X^{1/6-\theta/8}.
\]
At eligible squarefree split denominators \(D\le Y\) with \(p_0\mid D\), sum the modes \(N\le|\xi|<2N\), taking each sign separately. The original signed sum over numerators is taken before absolute values at each \(D\). The sum of these magnitudes is \(o(H/\log v)\) uniformly in both phases and all the original starts and smoothing widths. In particular the band is within the literal cutoff at \(B=H/\log\log X\). This is a restricted denominator family in the middle-frequency gap. No conclusion for the full retained series or Boolean count follows.

## Exact surviving fibers

In the original chart write \(n=6/g\), \(sb-tc=n\), \(A=s^2+t^2\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\). The primitive top has \(s\) odd, \(t\) even, and the bottom is even. A shift \(j(s,t)\) gives the physical integer \(m(j)=a_0+A(x+j)^2\) and its paired norm \(m(j)+24\).

Use #3015's coordinate \(\xi=k/(108D)\), \((k,D)=1\). The original admissible harmonics are \(d=Df,\ h=kf\). At each row the signed coefficient is the original \(y(D)P_D(A)/(108D)\) times the character over marks \(r\bmod108D\) that satisfy \(\alpha\bmod216\) and \(D\mid m(r)(m(r)+24)\). Here
\[
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f}\frac{y(p)R_p(A)}p,\qquad
|P_D(A)|\ll L^4,
\]
and \(R_p(A)\le4\) is the exact local row root count. The signed coefficients and the marked phase are unchanged. [Original Brun weights](https://github.com/Samsen879/a303656/pull/2276) · [Marked localization setup](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

In the Möbius term \(\ell\mid D,\ \ell\mid k\), put \(r_0=D/\ell\), so the progression period is \(108r_0\). At an endpoint \(Y_i=Z+iH\) with \(R_i=Y_i-a_0\ge0\), write \(F_i=\sqrt{R_i/A}\). For each mark and either exponential of the disk transform, the geometric-sum bound of #3015 is
\[
\ll\frac1\ell \min(1,1/(N\delta)),\qquad
\delta=\operatorname{dist}(x+r\pm F_i,108r_0\mathbb Z).
\tag{1}
\]
It retains the exact Lipschitz multiplier within the literal \(q=108d\) band. In detail the weight \(P(\xi/\lambda_{Y_i})/\xi\) has sup norm and variation \(O(1/N)\) on this dyadic interval, and the geometric sum for \(k=\ell u\) is \(O(108r_0\min(N,1/\delta))\). The \(1/(108D)\) normalization gives (1). A negative-radius endpoint contributes zero.

A marked residue projected modulo \(108r_0\) still satisfies the phase and \(r_0\mid m(j)(m(j)+24)\) at every lift \(j\) in its progression. Moreover its fiber among original marks has exactly
\[
R_\ell(A)=\prod_{p\mid\ell}R_p(A)
\tag{2}
\]
points. The phase and the \(r_0\) gate live on \(108r_0\); their lifts at the relatively prime modulus \(\ell\) satisfy precisely the original local active gates. This replaces the upper bound \(\ell\) on projection multiplicity and keeps the larger survivor modulus.

Choose the nearest \(j\) in the projected progression, with a deterministic tie rule. If \(\delta\le w\) then
\[
|m(j)-Y_i|\le 2\sqrt{A R_i}\,w+Aw^2
 \ll_C \sqrt{XH}\,w+Xw^2.
\tag{3}
\]
On a turning row \(A\asymp_C X\), \(R_i\le2H\). For \(w\le1\) the corresponding \(m(j)\) are integers \(O_C(X)\). A row and its \(j\) inject into the ordered signed representations \((gs-b',gt+c',gs+b',gt-c')\) of the two norms at the shifted bottom. Thus the count at any given integer \(m(j)\) is \(O_{C,\epsilon}(X^\epsilon)\), by the divisor bound on the two representation numbers. Since all primes in \(r_0\) are coprime to 24, the surviving gate allows exactly \(2^{\omega(r_0)}\) residues of \(m(j)\) modulo \(r_0\), including the \(r_0=1\) convention. Combining (2), (3) and the \(1/\ell\) in (1), the normalized count of marks with \(\delta\le w\le1\) is at most
\[
O_{C,\epsilon}\!\left[
 X^\epsilon\frac{4^{\omega(\ell)}2^{\omega(r_0)}}{\ell}
 \left(1+\frac{\sqrt{XH}\,w+Xw^2}{r_0}\right)
\right].
\tag{4}
\]
This is pointwise at the supplied real endpoint. The bound counts only actual paired-norm integers in the projected survival classes.

## Balancing the distant marks

There are \(O_C(H)\) turning rows, since their \(A\)'s lie in an annulus of squared-radius width \(O_C(H)\) and boundary length \(O_C(\sqrt X)\). The normalized number of all marks for this Möbius term is \(O_C(4^{\omega(D)}H/\ell)\). Set
\[
w_\ell=\sqrt{r_0 H/X}.
\]
It is at most one for large \(X\), since \(r_0\le D\le v^{29}\) and \(29\beta<1/3\). At \(\delta>w_\ell\) the last row-count bound and (1) give \(O_C(4^{\omega(D)}\sqrt{XH}/(N\sqrt{D\ell}))\). If \(1/N>w_\ell\), the same upper bound pays the whole term by the row count alone.

Otherwise first use (4) at \(1/N\), then on dyadic distance rings up to \(w_\ell\) with weight \(O(1/(Nw))\). The constant term costs \(O(X^\epsilon 4^{\omega(D)}/\ell)\), the linear term costs \(O(X^\epsilon 4^{\omega(D)} L\sqrt{XH}/(ND))\), and the quadratic term is at most \(O(X^\epsilon 4^{\omega(D)}Xw_\ell/(ND))\). This last expression has the same scale as the distant-mark bound. The logarithm is \(O(L)\) for any nonempty retained packet, since \(N\ll_C X/B\) from the literal multiplier. Thus after the \(\tau(D)\) Möbius terms, the original optional weight, and both endpoints, the magnitude for fixed \(D\) is
\[
\ll_{C,\epsilon} X^\epsilon L^5\,8^{\omega(D)}
       \left(1+\frac{\sqrt{XH}}{N\sqrt D}\right).
\tag{5}
\]
The factor \(D^{-1/2}\) survives the distant marks. It was not obtained by assuming their projection uniformly distributed. The upper endpoint minus lower endpoint remains the exact signed packet, though the estimates above bound its endpoint summands separately.

## The disjoint native packet

For any fixed split prime \(p_0\) and \(Y\le v^{29}\), summing (5) on \(p_0\mid D\le Y\) gives the reusable bound
\[
\ll_{C,\epsilon} X^\epsilon L^{12}
  \left(\frac{Y}{p_0}+\frac{\sqrt{XH}\sqrt Y}{N p_0}\right).
\tag{6}
\]
Indeed writing squarefree \(D=p_0e\) costs \(8\cdot8^{\omega(e)}\); the unweighted and \(e^{-1/2}\)-weighted sums up to \(Y/p_0\) are bounded by the eight-fold divisor sum and its partial summation. For the stated \(\theta,N,Y\), the second power before \(X^\epsilon\) is \(2/3-\theta/8\), and the first is \(\theta/2\). Choosing \(\epsilon=\theta/32\) gives the asserted \(o(H/\log v)\). A split \(p_0\) exists for every sufficiently large \(X\) by the fixed-modulus prime number theorem; also \(Y<v\) and \(p_0\le Y\) eventually. The bound itself holds for every choice of the common prime in range. [Prime number theorem in arithmetic progressions](https://abel.math.harvard.edu/~elkies/M229.26/index.html)

On each nonempty turning endpoint \(A\asymp_C X\), so \(\lambda_{Y_i}\ge\sqrt{A/H}\gg_C X^{1/6}\) for all allowed \(B\). Hence the whole new dyadic band is in its exact flat part for large \(X\). There are actual marked rows at every such start: take \(g=1\) and primitive \((s,t)\equiv(11,8)\bmod216\) with \(Z-H/2<A<Z-H/4\). The annulus census and two nonempty base phases are as in pinned #3015. For \(d=p_0\) and \(\xi=n_0+1/p_0\) in the dyadic band, the base character is trivial on the shift modulo 108 and the active prime character is nonzero, since a nonempty proper set of \(p_0\)-th roots with unit character cannot sum to zero. The original singleton Brun coefficient is \(-1\). For these rows both disk radii are positive with \(|\xi|F_i=O_C(X^{-\theta/8})\), so their disk transform difference is nonzero by strict monotonicity between the two radii. Thus the packet includes genuine retained signed terms. It lies below #3015's \(X^{3/16}\) turning threshold and above the low #3006 packets, including at \(B=H/\log\log X\). This uses the common growing divisor: summing (5) over all \(D\le Y\) would replace \(\sqrt Y/p_0\) by \(\sqrt Y\) and does not give this below-\(X^{1/6}\) assertion.

The physical interval still subtracts the closed lower disk from the closed upper disk. A singleton has zero Fourier transform. An integral equality atom in the full physical signed count costs \(O_\epsilon(X^\epsilon)\) once, by the original two-square representation and signed divisor bounds, and a noninteger endpoint has no equality atom. The new estimate leaves the other middle modes, other denominator families, and the bulk untreated. The critical Boolean bound remains unresolved. [Original endpoint replacement](https://github.com/Samsen879/a303656/pull/2353)
