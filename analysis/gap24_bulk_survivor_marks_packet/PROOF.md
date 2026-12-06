# A bulk packet below \(X^{1/3}\) with surviving split marks

Use \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(L=1+\log X\), and the original smoothing range \(X^\eta\le B\le H\). The starts are every real \(X/3\le Z\le X\), with window \((Z,Z+H]\) and phases \(73,181\bmod216\) separately. Use only the original bulk rows \(a_0\le Z-H\) at both endpoints. [Pinned turning antecedent, #3018](https://github.com/Samsen879/a303656/commit/cc0989183b8f2375167f3bfd83b07d09dc3d3fa2) · [Literal endpoint multipliers](https://github.com/Samsen879/a303656/pull/2353)

**Bulk packet.** Put \(\theta=\beta/2\), choose one split prime \(p_0\in[X^\theta,2X^\theta]\), and set
\[
Y=X^{3\theta/2},\qquad N=X^{1/3-\theta/8}.
\]
Sum \(N\le|\xi|<2N\) at eligible squarefree reduced split denominators \(D\le Y\) with \(p_0\mid D\). For a given \(D\), sum the signed numerators before taking an absolute value, and keep the signs of the frequencies separate. The sum of these magnitudes is \(o(H/\log v)\), uniformly at the original endpoints and phases. The packet is nonempty in true bulk at \(B=H/\log\log X\). It is disjoint from the turning-row result and lies below #3015's bulk threshold \(X^{17/48}\).

## The survivor count continues past distance one

Use the determinant-six coordinates of #3018, with \(g\in\{1,3\}\), \(n=6/g\), primitive top \((s,t)\), even bottom \((c,b)\), and \(sb-tc=n\). Put \(A=s^2+t^2\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\); then the physical integer is \(m(j)=a_0+A(x+j)^2\). A frequency with split part \(D\) is uniquely \(\xi=k/(108D)\), \((k,D)=1\), with original harmonics \(d=Df,\ h=kf\). Its row term uses the full marks modulo \(108D\) satisfying the actual phase and \(D\mid m(j)(m(j)+24)\), with normalization \(1/(108D)\). The signed optional polynomial
\[
y(D)\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f} y(p)R_p(A)/p
\]
is unchanged and has magnitude \(O(L^4)\) by the root bound \(R_p(A)\le4\) and the harmonic sum of \(\tau_4\). [Original Brun coefficients](https://github.com/Samsen879/a303656/pull/2276) · [Exact marked contraction](https://github.com/Samsen879/a303656/commit/cc0989183b8f2375167f3bfd83b07d09dc3d3fa2)

In the Möbius term \(\ell\mid(k,D)\), write \(r_0=D/\ell\). The projected period is \(108r_0\). The phase and the gate \(r_0\mid m(j)(m(j)+24)\) survive, and each projected mark has exactly \(\prod_{p\mid\ell}R_p(A)\) original lifts by CRT. For endpoint \(Y_i=Z+iH\) put \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\); on these bulk rows \(R_i>0\). For one marked residue \(r\) and one exponential of the disk transform, put \(\delta=\operatorname{dist}(x+r\pm F_i,108r_0\mathbf Z)\). Geometric summation over the numerator and partial summation with the literal endpoint multiplier give
\[
O\!\left(\ell^{-1}\min(1,(N\delta)^{-1})\right).
\tag{1}
\]
Indeed the coefficient \(P(\xi/\lambda_{Y_i})/\xi\) has sup norm plus variation \(O(1/N)\) on its actual support in the dyadic band. The geometric sum is \(O(108r_0\min(N,1/\delta))\), and the normalization is \(1/(108D)\). This uses the same signed-numerator step as #3015 and keeps its literal \(q=108d\) band. [Pinned geometric localization](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

Here is the bulk extension. It also applies to any subset of the bulk rows with \(A\le U\), \(1\le U\ll_C X\). There are \(O(U)\) such rows. Select the nearest shift \(j\) in the projected progression, so \(|x+j\pm F_i|=\delta\). For \(\delta\le w\),
\[
|m(j)-Y_i|\ll_C \sqrt{UX}\,w+Uw^2.
\tag{2}
\]
Unlike in the turning argument, use this out to \(w=\sqrt{r_0}\), which can grow. At these distances \(m(j)\) is a genuine nonnegative paired norm of size \(O_C(X(1+r_0))=O_C(X^{4/3})\), since \(r_0\le v^{29}<X^{1/3}\). This permits the same divisor estimate \(O_{C,\epsilon}(X^\epsilon)\) on the representation product for every such integer, after renaming the exponent. No restriction of the pullback to \(m(j)\asymp X\) is made. The injection is the original ordered signed pair \((gs-b',gt+c',gs+b',gt-c')\) at the shifted bottom. The residue gate gives \(2^{\omega(r_0)}\) possible value classes modulo \(r_0\), since each split prime is coprime to 24. The exact lifted multiplicity is at most \(4^{\omega(\ell)}\). Thus the normalized count of close marks is
\[
\ll_{C,\epsilon} X^\epsilon
 \frac{4^{\omega(\ell)}2^{\omega(r_0)}}{\ell}
 \left(1+\frac{\sqrt{UX}\,w+U w^2}{r_0}\right),
 \qquad 0<w\le\sqrt{r_0}.
\tag{3}
\]
All counts are at the given real endpoint.

## Bulk balance and the aggregate

Use the global mark cap \(O(4^{\omega(D)}U/\ell)\) for distances past \(\sqrt{r_0}\). With (1) this costs \(O(4^{\omega(D)}U/(N\sqrt{D\ell}))\). For distances at most \(\sqrt{r_0}\), sum (3) at \(1/N\) and then in dyadic distance intervals with weight \(O(1/(Nw))\). The constant term costs \(O(X^\epsilon4^{\omega(D)}/\ell)\), the linear term \(O(X^\epsilon4^{\omega(D)}L\sqrt{UX}/(ND))\), and the quadratic term \(O(X^\epsilon4^{\omega(D)}U/(N\sqrt{D\ell}))\). The logarithm is \(O(L)\) since any nonempty \(N\) is \(O_C(X/B)\) and \(r_0\le X^{1/3}\). In particular the near quadratic term and the far cap balance at \(\sqrt{r_0}\).

After the \(\tau(D)\) projections, the optional \(L^4\), and the original upper minus lower endpoints, the per-\(D\) bound is
\[
O_{C,\epsilon}\!\left[
X^\epsilon L^5 8^{\omega(D)}
 \left(1+\frac{\sqrt{UX}}{ND}+\frac{U}{N\sqrt D}\right)\right].
\tag{4}
\]
Set \(U=2X\) for all the bulk rows. The linear term is then no larger than a constant times the last term. Summing on \(D\le Y,\ p_0\mid D\) via \(D=p_0 e\) and the usual eight-fold divisor sums gives
\[
\ll_{C,\epsilon} X^\epsilon L^{12}
  \left(\frac{Y}{p_0}+\frac{X\sqrt Y}{Np_0}\right).
\tag{5}
\]
For the displayed \(Y,N\), the second exponent before \(X^\epsilon\) is \(2/3-\theta/8\), and the first is \(\theta/2\). Take \(\epsilon=\theta/32\) for a power saving \(3\theta/32\) before logarithms. The fixed-modulus prime number theorem guarantees \(p_0\) in its stated range for all sufficiently large \(X\); \(Y<v\). The bound holds for each such \(p_0\), with no summation over choices of \(p_0\). [Prime number theorem in fixed arithmetic progressions](https://abel.math.harvard.edu/~elkies/M229.26/index.html)

For nonemptiness use \(g=1\), primitive \((s,t)\equiv(11,8)\bmod216\) in \(X/16<A<X/8\). The annulus contains marked rows for both phases by the original seed and primitive annulus count of #3015, uniformly for every start. Here \(A,R_i\asymp_C X\), so each exact \(\lambda_{Y_i}\gg_C X/B\). The packet is inside the plateau for every allowed \(B\), including \(H/\log\log X\). At \(d=p_0\) choose modes \(\xi=j+1/p_0\) in the band. The base is trivial on the shift, the primitive prime character on the nonempty proper active root set is nonzero, and the original singleton Brun coefficient is \(-1\). Moreover \(0<\xi(F_1-F_0)\ll_C X^{-\theta/8}\). A zero disk difference could then only come from \(\xi(F_1+F_0)\in\frac12+\mathbf Z\). It cannot occur at two consecutive \(j\): their difference would make \(F_1+F_0\) integral, and its fraction after multiplication by \(1/p_0\) could not be \(1/2\) for odd \(p_0\). Thus genuine original terms occur.

## A native quadratic adverse control

For a split prime \(p\), fix a square root \(S\) of \(-1\bmod p\). Choose the native affine row
\[
(s,t;c,b)=(11+216M,8+216M;2,2),\qquad s+t\equiv S\bmod p,
\]
with positive \(M\) chosen so \(A\asymp X/2\). Such a row is primitive and has determinant six. With \(p\asymp X^\theta\), one can place \(A/X\) arbitrarily close to \(1/2\) as \(X\) grows, since the spacing of \(M\) in its congruence is \(p\ll\sqrt X\). Its \(A\equiv4\bmod p\) and \(m(j)\equiv4j(S+j)\bmod p\). The full active \((D=p,\ell=1)\) progression \(j\equiv0\bmod108,\ j\equiv-S\bmod p\) is in phase 181. Every such representative has \(j^2+1\equiv0\bmod p\), hence \(|j|\ge\sqrt{p-1}\).

Take \(Z=a_0+A/4\), an original real bulk start. Its lower radius is \(1/2\); the closest marked shift has \(\delta=|x+j-1/2|\ge\sqrt{p-1}-1\). The exact physical displacement is \(A(\delta^2\pm\delta)\). Thus a uniform replacement of (2) by a bound linear in \(\delta\) fails on actual survivor progressions. For the exact replay take \(p=2333\), \(S=-108\bmod p\), since \(108^2+1=5p\). The nearest shift is \(j=108\), with \(2\sqrt p<\delta<3\sqrt p\), and displacement \(A(\delta^2+\delta)\). It is more than 108 times the linear scale \(A\delta\). This shows the need for the quadratic term in this localization bound. It does not establish a lower bound for the whole signed packet.

The original discrete count remains closed upper disk minus closed lower disk. A literal integral equality atom is charged once in the full signed count at \(O_\epsilon(X^\epsilon)\) by the two-square and signed divisor bounds. The inherited smoothing comparison is for that full sum. The new estimate leaves lower bulk frequencies and other denominator families unresolved, and gives no critical Boolean bound. [Original endpoint comparison](https://github.com/Samsen879/a303656/pull/2353)
