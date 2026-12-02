# Signed endpoint packets with no common split prime

Use \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(L=1+\log X\), and the original \(X^\eta\le B\le H\). Keep every real start \(X/3\le Z\le X\), the literal interval \((Z,Z+H]\), and phases \(73,181\bmod216\) separately. In the original determinant-six rows write \(n=6/g\), \(sb-tc=n\), \(A=s^2+t^2\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\). A shift \(j\) gives the paired norms \(m(j)=a_0+A(x+j)^2\) and \(m(j)+24\). Use exactly the #3015 row sectors
\[
\mathcal T:\ Z-H<a_0\le Z+H,\qquad
\mathcal B:\ a_0\le Z-H.
\]
Rows above \(Z+H\) have no endpoint disk. [Literal endpoints](https://github.com/Samsen879/a303656/pull/2353) · [Turning survivor estimate](https://github.com/Samsen879/a303656/commit/cc0989183b8f2375167f3bfd83b07d09dc3d3fa2) · [Bulk survivor estimate](https://github.com/Samsen879/a303656/commit/6f489fb)

**The packets.** Set \(\theta=\beta/2,\ P=X^\theta\). Choose \(\lfloor P^{3/4}\rfloor\) pairwise-coprime semiprimes \(D=pq\), with distinct split primes \(p,q\in[P,2P]\). For each \(D\), sum all original modes with reduced split part \(D\) in the dyadic band \(N\le|\xi|<2N\), separately for each sign. Use \(N=X^{1/6-\theta}\) on \(\mathcal T\) and \(N=X^{1/3-\theta}\) on \(\mathcal B\). The sum over this family of the magnitudes of the signed packets is
\[
O_{C,\epsilon}\bigl(X^\epsilon L^6(P^{3/4}+H P^{-1/4})\bigr)
=o(H/\log v).
\tag{A}
\]
For example \(\epsilon=\theta/16\) gives power saving \(3\theta/16\) before logarithms. The estimates include the literal endpoint multipliers, all original starts and both phases. Both bands occur at \(B=H/\log\log X\). The fixed-modulus prime number theorem gives enough split primes to use disjoint pairs, and the primes are \(\le v\) eventually. The result also holds for any smaller such family. [Prime number theorem in fixed arithmetic progressions](https://abel.math.harvard.edu/~elkies/M229.26/index.html)

## A common localization bound at one exact endpoint

Use the #3018/#3020 coordinate \(\xi=k/(108D)\), \((k,D)=1\). The original harmonics are \(d=Df,\ h=kf\). Retain the full marks \(r\bmod108D\) satisfying the native phase and \(D\mid m(r)(m(r)+24)\). At each row the signed optional polynomial \(y(D)\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f}y(p)R_p(A)/p\) is unchanged and bounded by \(O(L^4)\). Here \(R_p(A)\le4\) is the exact root count. Möbius expansion of \((k,D)=1\) gives progressions \(k=\ell u\), \(\ell\mid D\). Put \(r_0=D/\ell\). A projected mark modulo \(108r_0\) retains the native phase and the gate at \(r_0\); its exact fiber is \(\prod_{p\mid\ell}R_p(A)\) by CRT. [Original signed Brun factors](https://github.com/Samsen879/a303656/pull/2276)

Consider any row set of size \(O_C(T^2/X)\) with \(A\ll_C X\), \(T\ll_C X\), at a literal nonempty endpoint \(Y_i=Z+iH\) with \(R_i=Y_i-a_0\ge0\) and \(\sqrt{A R_i}\ll_C T\) on the set. Write \(F_i=\sqrt{R_i/A}\) and, for one mark and one sign of \(F_i\), \(\delta=\operatorname{dist}(x+r\pm F_i,108r_0\mathbf Z)\). Then the sum over rows and marks of the positive envelope
\(\ell^{-1}\min(1,1/(N\delta))\), with the absolute optional polynomial and all \(\ell\mid D\), is
\[
\mathcal E_D(N,T)
 \ll_{C,\epsilon}X^\epsilon L^5 8^{\omega(D)}
      \left(1+\frac{T}{N\sqrt D}\right).
\tag{1}
\]
This is the survivor bound with its row scale exposed. For completeness, the nearest projected shift \(j\) at distance \(w\) gives an actual paired norm within \(O_C(Tw+Xw^2)\) of \(Y_i\). Through distance \(w_\ell=T\sqrt{r_0}/X\), it has size \(O_C(X(1+r_0))\), so each value contributes \(O_{C,\epsilon}(X^\epsilon)\) ordered pairs of two-square representations. The row and selected shift inject into these representations. There are \(2^{\omega(r_0)}\) value residue classes, and at most \(4^{\omega(\ell)}\) original marks per projected shift. Thus the normalized close-mark count is at most a constant times
\[
\frac{X^\epsilon 4^{\omega(D)}}{\ell}
 \left(1+\frac{Tw+Xw^2}{r_0}\right).
\]
Sum the dyadic distance weights through \(w_\ell\), using the row cap \(O_C(4^{\omega(D)}T^2/(X\ell))\) for larger distances. The quadratic part and row cap both cost \(O_C(4^{\omega(D)}T/(N\sqrt{D\ell}))\) before the divisor and logarithmic allowances. When \(1/N>w_\ell\), the row cap itself is no larger than this bound. This proves (1) with the optional \(L^4\) and \(\tau(D)\) projections. This argument permits \(w_\ell\) on either side of one and uses the literal quadratic displacement.

## Subtract before localizing

Suppose both nonempty endpoints have their exact multipliers equal to one throughout the band. Set \(F_0=0\) if the lower disk is empty. The signed transform difference on the row is exactly
\[
\int_{F_0}^{F_1}\bigl(e(\xi y)+e(-\xi y)\bigr)\,dy .
\tag{2}
\]
The geometric sum in a projected numerator progression at \(y\), with \(1/(108D)\) normalization, is bounded by
\[
\frac{O(N)}{\ell}\min(1,1/(N\delta(y))),\qquad
\delta(y)=\operatorname{dist}(x+r\pm y,108r_0\mathbf Z).
\]
If \(\Delta F=F_1-F_0\ll1/N\), the distance is 1-Lipschitz and this envelope at \(y\) is at most a fixed multiple of the envelope at \(F_1\). Integrating (2) therefore multiplies the upper-endpoint envelope in (1) by \(O(N\sup\Delta F)\) on that row set. The anchor is always the exact **upper physical endpoint**, including when the lower disk is empty. This avoids replacing the upper integer relation by one centered at a row-dependent turning value. At rows outside the common plateau we can still use (1) separately for either literal endpoint, by the #3015 variation bound for the exact dyadic multiplier divided by \(\xi\). [Signed numerator localization and cutoff](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

On \(\mathcal T\), take \(T=\sqrt{XH}\). There are \(O_C(H)\) rows by the annulus bound and \(A\asymp_C X\) there. The nonempty endpoint scales have \(\lambda_{Y_i}\ge\sqrt{A/B}\gg_C X^{1/6}\), so they have the exact flat multiplier in the chosen band. Also \(\Delta F\le\sqrt{H/A}\ll_C\sqrt{H/X}\), even when the lower disk is empty. Therefore \(N\Delta F=O_C(X^{-\theta})\), and (1)–(2) cost at most \(O_{C,\epsilon}(X^\epsilon L^5 8^{\omega(D)}(1+H/\sqrt D))\) at each denominator.

## Bulk product strata

On \(\mathcal B\), \(R_0\ge H\), \(R_1\le2R_0\). Let \(W=\sqrt{A R_0}\) and \(T_0=NH\) for the bulk \(N\). For \(T\ge T_0\), the set \(W\le 2T\) has \(O_C(T^2/X)\) rows. To see this, for \(A\le X/100\) one has \(R_0\gg X\) and hence \(A\ll T^2/X\). For \(A>X/100\), the bound on \(W\) gives \(R_0\ll T^2/X\), and the monotone formula \(a_0=g^2A+n^2/A-12\) puts \(A\) in an annulus of squared-radius width \(O_C(T^2/X)\). Its boundary error is \(O_C(\sqrt X)\), absorbed because \(T_0\asymp_C X^{1-\theta}\gg X^{3/4}\).

For \(W\le T_0\), use (1) at both actual endpoints, with \(T=T_0\) and their exact multipliers. This costs \(O_{C,\epsilon}(X^\epsilon L^5 8^{\omega(D)}(1+H/\sqrt D))\). For each higher dyadic block \(T<W\le2T\), \(T=2^j T_0\), the literal scales satisfy \(\lambda_{Y_i}\ge W/B\ge N\), so the entire band is flat at both endpoints. Now \(\Delta F\le H/W\) by rationalizing the root difference. Use the signed estimate (2), which multiplies (1) by \(O(NH/T)\). The \(T\)-dependent term becomes \(H/\sqrt D\), and the constant term remains bounded. There are \(O_C(L)\) blocks. In genuine bulk with \(A,R_0\asymp X\), each radius is of order one but their difference is \(O_C(H/X)\). The factor \(NH/X\) is obtained by subtracting the endpoints and would be lost by taking their magnitudes first.

Thus in either sector a single denominator costs at most \(O_{C,\epsilon}(X^\epsilon L^6 8^{\omega(D)}(1+H/\sqrt D))\). Summing over the prescribed pairwise-coprime semiprimes gives (A). At these frequencies the older separate-endpoint bounds have principal size \(\sqrt{XH}/(N\sqrt D)\) in the turning strip or \(X/(N\sqrt D)\) in the bulk, each of order \(H\) even for one \(D\asymp P^2\). Summing those bounds does not give (A).

## Actual retained modes and exact interval conventions

For each start there are primitive native rows in turning with \(A\asymp X\), \(R_0\asymp H\), and in bulk with \(A,R_0\asymp X\). One may use the #3015 congruence class \((s,t)\equiv(11,8)\bmod216\) with \(g=1\), and the annuli \(Z-H/2<A<Z-H/4\) and \(X/16<A<X/8\), respectively. They have positive primitive main terms and \(O(\sqrt X\log X)\) errors. Both phases have base marks. The selected bands are in the plateau on these rows, uniformly down to \(B=H/\log\log X\) and indeed for all allowed \(B\). At \(d=D\) the coefficient \(\rho_v(D)=+1\) by degree two. A mode of the form \(\xi=j+1/D\) has trivial base shift character and nonzero active prime characters: each prime sees a nonempty proper subset of its roots of unity. The exact endpoint difference is nonzero for some such mode in either band. Turning has \(|\xi|F_i=o(1)\) on the chosen rows. In bulk \(0<\xi(F_1-F_0)<1\) eventually, and \(\xi(F_1+F_0)\in1/2+\mathbf Z\) cannot hold for two consecutive \(j\) since \(D\) is odd. This establishes nonempty native packets, without assuming any sign after the full optional sum.

The discrete interval is still the closed upper disk minus the closed lower disk. A singleton contributes zero to (2), and an integral endpoint atom costs \(O_\epsilon(X^\epsilon)\) once in the full physical signed count by the original weighted divisor bound. The inherited smoothing comparison is for the whole signed sum. Modes outside the two specified row packets, other denominator families, and the critical Boolean estimate remain unresolved. [Original endpoint comparison](https://github.com/Samsen879/a303656/pull/2353)
