# Complete balanced semiprime blocks on the gap-24 turning rows

Use \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(L=1+\log X\), and the original smoothing range \(X^\eta\le B\le H\). Keep every real \(X/3\le Z\le X\), the literal \((Z,Z+H]\), and each phase \(\alpha=73,181\bmod216\) separately. Use the original #3015 turning rows \(Z-H<a_0\le Z+H\), at both endpoints. Put \(\theta=\beta/2\), \(P=X^\theta\), and let \(\mathcal D\) be **all** \(pq\) with distinct split primes \(P\le p<q\le2P\). No sparsity or disjointness is imposed on the denominators. The primes are eligible eventually. [Pinned signed-endpoint antecedent #3023](https://github.com/Samsen879/a303656/commit/bebc6b15418240e9a7d2dcc1d4274ff8edb5f341) · [Literal multipliers](https://github.com/Samsen879/a303656/pull/2353)

**Bound.** For either sign of the frequencies, sum the literal dyadic packet \(N\le|\xi|<2N\) on the turning rows at each reduced split denominator \(D\in\mathcal D\). Take the magnitude after summing the signed numerators, and sum these magnitudes over \(D\). For \(1\le N\le c_C X^{1/6}\), with a sufficiently small fixed \(c_C>0\), the result is
\[
O_{C,\theta}\!\left(H X^{-1/6}L^4(N+L)\right).
\tag{A}
\]
This is uniform in the real start, each phase, and the allowed smoothing widths. At the #3023 turning scale \(N=X^{1/6-\theta}\) it gives \(o(H/\log v)\) for the complete block, of cardinality \(\asymp P^2/(\log P)^2\). It also pays the entire range \(1\le|\xi|\le X^{1/6}/L^7\) on these rows by dyadic summation, with a cut final band. These ranges are genuinely retained at \(B=H/\log\log X\). [Prime count in the fixed progression \(1\bmod4\)](https://abel.math.harvard.edu/~elkies/M229.26/index.html)

## The exact coefficients and the moving endpoint

In the original determinant-six row let \(n=6/g\), \(sb-tc=n\), \(A=s^2+t^2\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\). Then \(m(j)=a_0+A(x+j)^2\) and \(m(j)+24\) are the actual paired norms. Write \(\xi=k/(108D)\), \((k,D)=1\), with the original \(d=Df,\ h=kf\). Retain the full marked set \(\mathcal R_{D,\alpha}\) of residues \(j\bmod108D\) with the phase \(\alpha\bmod216\) and \(D\mid m(j)(m(j)+24)\). The signed optional coefficient before \(1/(108D)\) is
\[
y(D)P_D(A),\qquad
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f} y(p)R_p(A)/p .
\tag{1}
\]
The original Brun signs stay in this expression, and its absolute value is \(O(L^4)\) by \(R_p(A)\le4\) and the harmonic sum of \(\tau_4\). [Original signed coefficients](https://github.com/Samsen879/a303656/pull/2276) · [Exact marked contraction, #3018](https://github.com/Samsen879/a303656/commit/cc0989183b8f2375167f3bfd83b07d09dc3d3fa2)

At \(Y_i=Z+iH\) write \(F_i=\sqrt{(Y_i-a_0)_+/A}\), using zero when the disk is empty. On turning rows \(A\asymp_C X\), \(F_1\ll_C X^{-1/6}\), and \(\Delta F=F_1-F_0\ll_C X^{-1/6}\). Each nonempty endpoint scale satisfies \(\lambda_{Y_i}\ge\sqrt{A/B}\gg_C X^{1/6}\). With the chosen \(c_C\), the literal multipliers are one on the entire packet and \(N\Delta F\le1\). Thus the exact signed endpoint difference is
\[
\int_{F_0}^{F_1}\bigl(e(\xi u)+e(-\xi u)\bigr)\,du .
\tag{2}
\]
It also applies when only the upper disk is nonempty.

Expand the numerator restriction with \(\sum_{\ell\mid(k,D)}\mu(\ell)\) and put \(r_0=D/\ell\). For a projected mark, the numerator progression has period \(108r_0\) in the spatial variable. Its geometric sum with \(1/(108D)\) normalization is bounded by \((C N/\ell)\min(1,1/(N\delta(u)))\), where \(\delta(u)=\operatorname{dist}(x+j\pm u,108r_0\mathbf Z)\). The distance changes by at most \(\Delta F\), so this envelope is at most a fixed multiple of the one anchored at the literal upper radius \(F_1\). Integrating (2) thus contributes \(N\Delta F\) times that upper-endpoint envelope, with factor \(1/\ell\). This uses the signed numerators and the two disks before taking absolute values. [Signed endpoint coupling, #3023](https://github.com/Samsen879/a303656/commit/bebc6b15418240e9a7d2dcc1d4274ff8edb5f341)

## Pool the denominators at the nearest integer

A projected mark modulo \(108r_0\) retains the exact phase and the gate at \(r_0\). Its fiber among original marks has exactly \(R_\ell(A)=\prod_{p\mid\ell} R_p(A)\) points by CRT. Choose the nearest integer \(j\) in that projected progression to \(-x\mp F_1\), breaking ties by the smaller integer. It is unique for that mark and satisfies
\[
\delta_j=|x+j\pm F_1|\le54r_0\le216P^2,\quad
m(j)\equiv\alpha\bmod216,\quad r_0\mid m(j)(m(j)+24).
\tag{3}
\]
Now pool **all** \(D,\ell\) by this same integer \(j\), before the distance sum. Write \(b_j\) for the number of split primes in \([P,2P]\) dividing \(m(j)(m(j)+24)\). This product is positive: \(m(j)\) is an actual nonnegative norm, and its phase excludes zero. Also \(m(j)\ll_C X P^4\) by (3) and the actual formula for \(m\), allowing the quadratic displacement. Hence
\[
b_j\le \frac{\log(O_C(X^2 P^8))}{\log P}=O_{C,\theta}(1).
\]
For a fixed \(j\), each choice \(D,\ell\) can supply at most one projected mark and its weight is \(R_\ell(A)/\ell\). With \(S_P=\sum_{P\le p\le 2P}1/p\ll1\) over the split primes, the three choices of surviving modulus give
\[
\begin{array}{c|c}
r_0 &\text{total mass at }j\\ \hline
pq&\le\binom{b_j}{2}\\
p&\le4 b_j S_P\\
1&\le 8 S_P^2 .
\end{array}
\tag{4}
\]
The middle row pools complements \(q\ne p\) with reciprocal weight \(R_q(A)/q\le4/q\). The last row pools the fully projected terms with weight \(R_p(A)R_q(A)/(pq)\). No independence of the native congruences and no cancellation between different denominators is required. The nearest-point restriction in (3) can only decrease the entries of (4).

On the integer progression of all \(j\) in (3),
\[
\sum_j \min(1,1/(N\delta_j))\ll 1+\log(2P)/N
\]
by spacing one: pay the two nearest shifts directly and the others by the harmonic sum. By (1), (2) and (4), the sum of the row-packet magnitudes over the complete block is at most \(O_{C,\theta}(L^4\Delta F(N+L))\). There are \(O_C(H)\) turning rows by the annulus area and perimeter count. This proves (A). Dyadic summation to \(X^{1/6}/L^7\) uses \(\sum N\ll X^{1/6}/L^7\) and \(O(L)\) bands, for a total \(O_{C,\theta}(H/L^3+H X^{-1/6}L^6)\).

## Scope and nonemptiness

The #3018 and #3020 survivor counts retained the gates at fixed \(D\). #3023 introduced the signed difference of the two radii but paid the denominator cost termwise on a matching. At the same turning scale, summing its principal \(H/\sqrt D\) allowances over the complete block is of order \(HP/(\log P)^2\) before the other losses. Bound (4) instead caps the total incidence at a single actual shift, uniformly in the size of the block. The proof uses both the \(O(H)\) turning row census and the \(O(X^{-1/6})\) radial width. It gives no corresponding full block estimate in the bulk.

There are native rows at every real start, for instance primitive \((s,t)\equiv(11,8)\bmod216\), \(g=1\), with \(Z-H/2<A<Z-H/4\), by the positive primitive annulus count in #3015. The seed has both original phases. Both nonempty endpoints are in their literal plateau at the claimed scales, including at \(B=H/\log\log X\). At \(d=D=pq\), modes of the form \(\xi=j+1/D\) have a trivial base shift character and a nonzero active character at each prime, since its nonempty proper root set cannot sum to zero with a primitive prime character. The original degree-two Brun coefficient is \(+1\). On the chosen rows \(F_1>F_0>0\) and \(|\xi|F_1=o(1)\) at the stated scales, so the original disk difference at these modes is nonzero. These are genuinely retained original harmonics, without any assumption about the sign after the optional contraction. [Native annulus and original harmonic setup](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

The physical interval still subtracts the closed lower disk from the closed upper disk. The possible full signed equality atom at an integral endpoint is \(O_\epsilon(X^\epsilon)\), charged once, and a noninteger endpoint has none. The inherited smoothing comparison concerns the full signed sum. The higher turning modes, bulk dense blocks, other denominator families, and the critical Boolean bound are outside this estimate. [Original half-open endpoint comparison](https://github.com/Samsen879/a303656/pull/2353)
