# Dense semiprime packets in the gap-24 bulk

Fix \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(L=1+\log X\), and the original smoothing range \(X^\eta\le B\le H\). Use every real start \(X/3\le Z\le X\), the physical interval \((Z,Z+H]\), and the phases \(73,181\bmod216\) separately. Use only the original bulk rows \(a_0\le Z-H\) at both endpoints. Put \(\theta=\beta/2\), \(P=X^\theta\), and take the **complete** block \(D=pq\) of distinct split primes \(P\le p<q\le2P\). [Pinned turning incidence, #3026](https://github.com/Samsen879/a303656/commit/1d3afeb12eea7127d5f45b18b6630e65e6e201e2) · [Literal endpoint multiplier](https://github.com/Samsen879/a303656/pull/2353)

**Theorem.** For either sign, at each \(D\) sum the original signed numerators of the dyadic packet \(N\le |\xi|<2N\), then sum the magnitudes of these packets over \(D\). Uniformly over the specified starts, phases, and allowed smoothing widths, the result is
\[
\ll_{C,\epsilon,\theta} X^\epsilon L^5\left(P^2+\frac XN\right),\qquad N\ge1.
\tag{A}
\]
In particular choose \(\gamma=\beta/8\), \(N=X^{1/3+\gamma}\) and \(B=X^{2/3-2\gamma}\), with \(\eta<2/3-2\gamma\). The complete block contributes \(o(H/\log v)\). These bands are nonempty on native bulk rows, below #3015's \(X^{17/48}\) bulk threshold. At \(B=H/\log\log X\), these specific power-scale bands eventually lie above the retained cutoff. The final section gives a sufficient estimate for a different band at that smoothing scale.

## Exact projection and its two counting ranges

Use the original determinant-six chart with primitive \((s,t)\), \(sb-tc=n\), \(n=6/g\), \(A=s^2+t^2\), \(x=(sc+tb)/A\), and \(a_0=g^2A+n^2/A-12\). The integer \(m(j)=a_0+A(x+j)^2\) and its translate by 24 are the literal paired norms. A frequency of split part \(D\) is \(\xi=k/(108D)\), \((k,D)=1\), so its original harmonics are \(d=Df,\ h=kf\). Retain the exact phase and split marks modulo \(108D\). Their normalized row coefficient uses the unchanged optional factor
\[
y(D)P_D(A),\qquad
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f}y(p)R_p(A)/p .
\]
The root count \(R_p(A)\le4\) is exact, and \(|P_D(A)|\ll L^4\) by its harmonic divisor majorant. This contracts only the optional primes and preserves the original Brun signs. [Original coefficients](https://github.com/Samsen879/a303656/pull/2276) · [Exact projected split marks](https://github.com/Samsen879/a303656/commit/6f489fb)

For a Möbius term \(\ell\mid(k,D)\) put \(r_0=D/\ell\). The projected period is \(108r_0\), and its fibers have exactly \(\prod_{p\mid\ell}R_p(A)\) lifts by CRT. Each projected point retains the actual phase and \(r_0\mid m(j)(m(j)+24)\). At the exact endpoint \(Y_i=Z+iH\) and either disk exponential, choose the nearest \(j\) in its projected progression to \(-x\mp F_i\), where \(F_i=\sqrt{(Y_i-a_0)/A}\). Write \(\delta=|x+j\pm F_i|\le54r_0\). The signed geometric numerator sum, after partial summation with the literal dyadic multiplier, is bounded by
\[
O\!\left(\ell^{-1}\min(1,(N\delta)^{-1})\right).
\tag{1}
\]
The normalization is \(1/(108D)\), and the multiplier divided by \(\xi\) has sup-plus-variation \(O(1/N)\) on its exact support. Indeed the fixed Lipschitz profile has support \([-20,20]\), and a nonempty band has \(N/\lambda_{Y_i}\le20\). The row packet subtracts its two exact endpoint terms; (1) bounds each, without changing either cutoff. [Geometric localization, #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

For fixed \(i\) and either exponential let \(M(w)\) count the projected marks with \(\delta\le w\), summed over all \(D,\ell\) and bulk rows, weighted by their exact fiber size divided by \(\ell\). Temporarily omit the optional polynomial. The new estimate uses different projections on the two distance ranges.

**Distances \(w\le1\).** Since \(A,R_i=Y_i-a_0\ll_C X\), the actual paired norm lies within \(O_C(Xw)\) of \(Y_i\), from \(2\sqrt{AR_i}\,w+Aw^2\). For fixed \(D,\ell\) a row and its selected \(j\) inject into the ordered signed pairs of representations of \(m(j),m(j)+24\) via the original matrix. There are \(2^{\omega(r_0)}\) possible residues of \(m(j)\bmod r_0\), since each prime is coprime to 24. The representation multiplicity is \(O_{C,\epsilon}(X^\epsilon)\) for integers of size \(O_C(X)\), by the two-square divisor bound. Thus the normalized close-mark count for \(D,\ell\) is
\[
\ll_{C,\epsilon} X^\epsilon\,
 \frac{4^{\omega(\ell)}2^{\omega(r_0)}}{\ell}
 \left(1+\frac{Xw}{r_0}\right).
\]
The linear term has exactly the denominator \(D=\ell r_0\), regardless of which primes the projection removed. Summing the semiprimes and their four divisors gives
\[
M(w)\ll_{C,\epsilon} X^\epsilon(P^2+Xw),\qquad 0<w\le1.
\tag{2}
\]
In fact the two terms each admit a factor \(O((1+\log P)^{-2})\), by the prime count and reciprocal-prime sum on \([P,2P]\). This does not remove the representation loss \(X^\epsilon\).

**Distances \(w\ge1\).** Pool at the actual projected integer shift \(j\) on each row as in #3026. The phase excludes \(m(j)=0\), and \(m(j)\ll_C X(1+P^4)\) over the whole projected range \(\delta\le216P^2\), using the full quadratic displacement. Hence only \(O_{C,\theta}(1)\) primes in \([P,2P]\) can divide the positive product \(m(j)(m(j)+24)\). The surviving modulus \(r_0\) can be a pair of these primes, one of them, or 1. For a surviving prime the complementary mass is bounded by \(4\sum_{P\le p\le2P}1/p\ll1\); for \(r_0=1\) it is bounded by \(8(\sum_{P\le p\le2P}1/p)^2\ll1\). The total incidence at a fixed \(j\) is therefore \(O_{C,\theta}(1)\). On each row the condition \(|x+j\pm F_i|\le w\) contains \(O(1+w)\) integers, and the number of bulk rows is \(O_C(X)\). It follows that
\[
M(w)\ll_{C,\theta} Xw,\qquad 1\le w\le216P^2 .
\tag{3}
\]
This step needs no short-interval representation bound and allows norms well outside \([X/3,X]\). [Exact pooled incidence, #3026](https://github.com/Samsen879/a303656/commit/1d3afeb12eea7127d5f45b18b6630e65e6e201e2)

Sum (1) starting at \(1/N\) and then over dyadic distances up to \(216P^2\). By (2) the small-distance constant costs \(O(X^\epsilon P^2)\) as a geometric sum, and its linear term costs \(O(X^{1+\epsilon}L/N)\). By (3) the large-distance costs total \(O(XL/N)\). Any nonempty band has \(N\ll_C X/B\), so the number of dyadic levels is \(O(L)\). Restoring the optional \(O(L^4)\) proves (A), including both literal endpoints and either sign.

## Paid scale and the missing estimate at logarithmic smoothing

At the chosen \(N,B\) in the theorem, \(X/N=X^{2/3-\gamma}\); take \(\epsilon=\gamma/4\). Since \(P^2=X^\beta\), (A) is \(o(H/\log v)\). On native \(g=1\) bulk rows with \(X/16<A<X/8\) and \((s,t)\equiv(11,8)\bmod216\), the literal endpoint scales are \(\asymp_C X/B\), so this band lies in their plateau. These rows exist at every start by the primitive annulus count; the seed has both phases. At \(d=D\) the degree-two Brun coefficient is \(+1\), and a mode \(k/(108D)=u+1/D\) has a nonzero marked character at each split prime and trivial base shift character. Each local prime root set is nonempty and proper. The exact replay also supplies a row where the endpoint transform difference is nonzero. The new collective bound removes the factor \(P\) in the principal cost of summing #3020's \(X/(N\sqrt D)\) allowances over this complete block, up to logarithms. [Native annulus count](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8) · [Termwise bulk bound, #3020](https://github.com/Samsen879/a303656/commit/6f489fb)

There is an exact obstruction to extending the near physical window to all distances. For any such \(D=pq\), choose \(S^2\equiv-1\bmod D\) and the affine native row \((s,t;c,b)=(11+216u,8+216u;2,2)\) with \(s+t\equiv S\bmod D\), scaled so \(A/X\) is close to \(1/2\). The congruence step \(216D\ll\sqrt X\) permits this. Then \(A\equiv4\bmod D\) and \(m(j)\equiv4j(S+j)\bmod D\). The full survivor progression \(j\equiv0\bmod108,\ j\equiv-S\bmod D\) has phase 181. At the genuine bulk start \(Z=a_0+A/4\), the nearest shift in this progression still satisfies \(j^2+1\equiv0\bmod D\) and hence \(|j|\ge\sqrt{D-1}\). Its physical displacement is \(\gg XD\), since the lower radius is \(1/2\) and \(x=O(X^{-1/2})\). Thus even a full surviving modulus can send a far projected mark outside every fixed \(O(X)\) interval. This rules out restricting such marks to the near physical range, without implying that their signed sum is large.

For \(B=H/\log\log X\) instead take \(N\asymp (X/H)\log\log X\), with a fixed constant small enough to be inside the endpoint plateau on the native sector just specified. Define \(M_{\mathrm{wt},i,\pm}(w)\) by the same exact projection counts as \(M\), now with the additional \(|y(D)P_D(A)|\) on each mark, at the given physical endpoint and exponential. A sufficient pointwise input for this band is
\[
M_{\mathrm{wt},i,\pm}(w)\ll Xw/L^2
\quad\text{for } w=1/N,\,2/N,\,4/N,\ldots,\ O(P^2),
\tag{4}
\]
uniformly in both phases and the original real starts. More generally it suffices to bound \(N M_{\mathrm{wt},i,\pm}(1/N)+\sum_{j\ge1}M_{\mathrm{wt},i,\pm}(2^j/N)/(2^j/N)\) by \(o(NH/\log v)\), stopping at the first scale reaching the full distance range. Indeed (1) gives the packet cost as at most a fixed multiple of this expression divided by \(N\). Condition (4) gives \(O(X/(NL))=o(H/\log v)\). The near range in (2) currently uses a pointwise representation loss and the far range (3) has only a count of available integer shifts, without the weighted two-log saving. Thus neither (4) nor the logarithmically smoothed dense bulk band is proved here.

The physical interval still subtracts the closed lower disk from the closed upper disk. At a possible integral equality endpoint the full signed atom is \(O_\epsilon(X^\epsilon)\) by the original representation and divisor bounds, counted once. The packet bound is separate from the inherited whole-sum smoothing comparison. Other bulk frequencies and the critical Boolean bound remain unresolved.
