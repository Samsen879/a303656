At the same onset **\(X\ge 2^{837\,533\,784}\)**, the physical A303656 exception ceiling falls from \(9.1992319437238274\%\) to **\(8.1863289781211298\%\)**. The safe ceiling is **\(8.1892391673049866\%\)**. Both strict scalers passed. The improvement is \(1.0129029656026976\) percentage points, mostly from the retained Euler bound. The saturation kernel gives a smaller, separately measured saving.

The bounds hold for every real \(X\) in the half-line, with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). The two-reservoir \(Q'\), full \(Q_I'\), original signed test, label multiplicities, and both endpoints \(X-\sigma,2X-\sigma\) carry through.

### Retained prime mass

Let \(Z=2^{26}\), \(T=2^{29}\), and
\[
P=\prod_{Z<p\le T}p,\qquad
G=\gcd\bigl(P,L_3(27225)L_5(10000)\bigr).
\]
The cut protects all primes through \(T\), so \(G\) contains exactly the retained primes in this band. The exact computation gives \(\operatorname{bitlength}(G)=118823\), hence their contribution to \(\sum_{p\mid Q',\,p>Z}1/(p-1)\) is at most \(118823/[26(Z-1)]\).

Above \(T\), every retained prime divides one of the lower reservoirs. Their combined log mass is less than \(K=322279758\log 2\). With the inherited ordinary-prime slope \(\epsilon=27/10000\), the cumulative log mass above \(T\) is bounded by \(2\epsilon T+\min(K,(1+\epsilon)(x-T))\). Partial summation bounds its reciprocal contribution by
\[
\frac{T}{(T-1)\log T}
\left[2\epsilon+(1+\epsilon)\log\!\left(1+\frac{K}{(1+\epsilon)T}\right)\right].
\]
The directed near and far ceilings sum to less than \(0.017652\). The replay uses \(V=0.019\) for the full and inert Euler inflations. It also uses \(V\) for the terminal signed mass fraction, since that fraction is \(1-\prod_{p>Z,\,p\mid Q_I'}(1+1/p)^{-1}\le V\). I kept the original split inflation and soft threshold, so the signed low payments are identical. 

### Saturation and the omitted tail

Let \(z=z(\eta)\in(0,1]\) solve \(z^2+\eta z^3=1\). The smaller profile’s stop is \(t_n^0z^3\), where \(t_n^0=n/(c_*^{3/2}\sqrt h)\) and \(\eta=\lambda n\sqrt h/(c_*^{3/2}p)\). Thus its singular integral acquires exactly the factor \(z\). The affine bound remains \(2\lambda/p\), with \(\lambda=200/191\).

The kernel \(K(p,h)=z(\kappa\sqrt h/p)/(p\sqrt h)\) decreases in each variable and has positive mixed partial. In fact, writing \(u=\eta z\), \(q=u/(2+3u)\), its log derivatives in \(p,h\) are \(-1+q\) and \(-(1+q)/2\), and \(dq/d\log\eta=4u(1+u)/(2+3u)^3>0\). Consequently the mixed derivative in log coordinates is \(K[(1-q)(1+q)/2+(dq/d\log\eta)/2]>0\).

For the removed primes, the replay uses this saturation with \(\kappa=\lambda1501/4\). It is valid also above the adaptive range. The ratio \(h^{1/6}z(\kappa\sqrt h/p)\) increases with \(h,p\), and at \(h=40\cdot25800,\ p=T\) it exceeds \(9\). This lets the saturated bound dominate the older single-coset term there and beyond. The directed supplement uses the actual \(p\) distribution’s log-mass bound. For mass rank \(q_0\) in bits, the prime is at least
\[
T+\max\!\left(0,\frac{q_0(693147/10^6)-2\epsilon T}{1+\epsilon}\right).
\]
Using that lower price argument and \(h\ge25800\) gives a 512-panel left sum. Assignment to the smallest removed prime and extension to all its powers and coprime cofactors are unchanged.

The old affine row is also reduced from \(3/p\) to \(2\lambda/p\). In the single-coset Jacobi range \(mh>p^{3/2}/2\), the term \(\sqrt p/(mh)\) is covered by the existing singular term because its coefficient exceeds \(2^{1/3}\). Only \(1/p\) remains there. The polynomial and adaptive ranges obey the same \(2\lambda/p\) allowance.

| Directed tail payment, in \(10^{-24}\) units | New ceiling |
|---|---:|
| Base affine row | 15638413049480724 |
| Removed-prime supplement | 66715759225497833 |
| Complete tail | **363352844221111871** |

With \(z=1\) in the same new rank calculation, the supplement is `66719409384093308`. Saturation itself therefore saves `3650158595475` of the displayed tail units. The larger numerical gains come from retained prime mass, the affine row, and the prime-rank bound. 



Reproduce from the parent tree with `python3 -I -B a303656-stage-L20-ranked/replay_retained_saturation.py . full hex --verify-near`. Optional `--verify-modulus` independently rebuilds the previously byte-pinned complete modulus.
