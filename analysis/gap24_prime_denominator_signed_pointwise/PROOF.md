# Pointwise saving at a first noninteger gap-24 frequency

Let \(H=CX^{2/3}\) with fixed \(C>0\), \(v=X^\beta\), \(0<\beta<1/87\), and use the original window \((Z,Z+H]\) with real \(X/3\le Z\le X\). Keep each original phase \(\alpha=73,181\bmod216\) separately. Use the original signed Brun coefficients \(\rho_v(d)y(d)\), supported on squarefree split \(d\le v^{29}\) with prime factors at most \(v\).

**Theorem.** Fix an eligible split prime \(p\equiv1\bmod4\), \(5\le p\le v\), and a sign \(\epsilon\in\{-1,1\}\). Sum the complex reduced-frequency term \(\xi=\epsilon/p\) over all original primitive rows and all original harmonics with that reduced frequency. The latter are \(h=108\epsilon f\) at \(d=pf\). The endpoint-subtracted sum is
\[
O_C\bigl(X^{7/12}(1+\log X)^{14}\bigr)=o(H/\log v).
\]
The constant is uniform in the eligible denominator \(p\), the sign, the phase, and the real start. This holds for sharp disk Fourier coefficients and for the smoothed coefficients of #2353 for its full permitted \(X^\eta\le B\le H\). In particular it covers each of the first noninteger modes \(1/5,-1/5\). It concerns this family of frequencies and leaves the rest of the retained series and the critical Boolean count unresolved. [Original signed Brun sieve](https://github.com/Samsen879/a303656/pull/2276) · [Original windows and cutoff](https://github.com/Samsen879/a303656/pull/2353)

## Exact active character

Write an original row as
\[
\begin{pmatrix}gs & gt\\c & b\end{pmatrix},
\quad g\in\{1,3\},\quad n=6/g,\quad sb-tc=n,\quad (s,t)=1,
\]
with \(s\) odd and \(t,c,b\) even. Put \(A=s^2+t^2\), \(x=(sc+tb)/A\), and \(a=g^2A+n^2/A-12\). Translating the bottom row by \(k(s,t)\) gives \(x+k\) and \(m=a+A(x+k)^2\). The two physical norms at the translated bottom row \((c',b')=(c,b)+k(s,t)\) are
\((gs-b')^2+(gt+c')^2=m\) and \((gs+b')^2+(gt-c')^2=m+24\).

Let \(\Lambda_\alpha=|R_{1,\alpha}|/108\) be the original base gate density in \(k\). The period is 108 because the difference of \(m(k+108)\) and \(m(k)\) is a multiple of 216. Equivalently take the proportion of solutions of \(s b'-t c'=n\bmod216\) whose norm minus 12 equals \(\alpha\bmod216\). The solution line has 216 points because \((s,t)\) is unimodular. On this line the phase selects \(c'\) even, since \(b'\) is always even. Thus \(\Lambda_\alpha\) is a function of \((s,t)\bmod216\), with exact parity and phase retained.

Let \(\mathcal L_p(s,t;g)\) consist of bottom residues \((c_*,b_*)\bmod p\) satisfying the determinant and either \(m=0\) or \(m=-24\bmod p\). For each pair choose a lift to an integral determinant row above the same \((s,t)\) and write \(x_{c_*,b_*}\) for its row coordinate. Such a lift exists by shifting any integral bottom row along \(k(s,t)\), since this parametrizes the full solution line modulo \(p\). One can preserve parity by adding a multiple of \(p\) to \(k\). The exponential \(e(\xi x_{c_*,b_*})\), where \(e(y)=\exp(2\pi i y)\), is independent of the chosen lift. Its phase records the active character.

For any split prime \(r\), the number \(R_r(A)\) of local bottom roots is
\[
R_r(A)=4-2{\bf1}_{A=0\ (r)}
-{\bf1}_{gA=n\ (r)}-{\bf1}_{gA=-n\ (r)}\le4.
\tag{1}
\]
Indeed in \(k\) the two discriminants divided by four are \(-(gA-n)^2\) and \(-(gA+n)^2\), with disjoint roots since \(r\nmid24\). If \(A=0\bmod r\), the identity \((sc+tb)^2+n^2=A(c^2+b^2)\) gives two distinct linear roots in total.

For an endpoint difference \(\Delta_\xi\) of the Fourier disk transforms, the exact signed term at one primitive row is
\[
\Delta_\xi\ \frac{\Lambda_\alpha\,y(p)}p
\left(\sum_{(c_*,b_*)\in\mathcal L_p}e(\xi x_{c_*,b_*})\right)
\sum_{\substack{f:\,(f,p)=1}}\rho_v(pf)\prod_{r\mid f}\frac{y(r)R_r(A)}r .
\tag{2}
\]
This follows from the progression Poisson formula modulo \(108pf\). The exponential on \(k\) depends only on \(k\bmod p\). CRT sums the unobserved coordinates modulo the optional primes \(r\mid f\) and retains the exact base fraction and each active exponential. The signs \(\rho_v(pf)\) stay in the optional polynomial. The formula also applies with the endpoint multipliers since they are independent of \(f\) and the bottom origin.

## Primitive-coordinate completion, including pivots divisible by \(p\)

Use the coordinate of larger absolute value as pivot with fixed sign \(\sigma=\pm1\), magnitude \(q\), and other coordinate \(u\). Then \(A=q^2+u^2\), \(|u|\le q\), and \((u,q)=1\). Separate the two charts and split \(u\) by \(u_0\bmod p\). Every such residue has at most four pairs in \(\mathcal L_p\) by (1). If \(p\mid q\) and \(u_0=0\), it has none by the determinant equation.

The pivot identities are
\[
x=c/s+nu/(sA)\quad(s=\sigma q,\ u=t),\qquad
x=b/t-nu/(tA)\quad(t=\sigma q,\ u=s).
\]
In either chart the second term after multiplication by \(\xi\) is a smooth phase \(\gamma(u)\) whose exponential has sup norm one and variation \(O(q^{-2})\) on \([-q,q]\); \(u/(q^2+u^2)\) is monotone there. The first term is governed by the following exact alternatives.

If \(p\nmid q\), CRT splits \(c\) or \(b\) modulo \(pq\). The main factor is
\[
\begin{aligned}
&e\!\left(-\epsilon\sigma n\bar p\,\bar u/q+\epsilon\sigma c_* \bar q/p\right)
&& (s\text{ pivot}),\\
&e\!\left(+\epsilon\sigma n\bar p\,\bar u/q+\epsilon\sigma b_* \bar q/p\right)
&& (t\text{ pivot}).
\end{aligned}
\tag{3}
\]
The bars on \(p,u\) are modulo \(q\), and the bar on \(q\) is modulo \(p\). In the first formula \(c\equiv-n\bar u\bmod q\), while in the second \(b\equiv n\bar u\bmod q\). The active phase is the separate constant on each marked pair. This works even when \(p\mid u\). The inverse coefficient has gcd with \(q\) at most \(n\).

If \(p\mid q\), the inverse of \(u\) exists modulo \(pq\). In the \(s\) chart the determinant forces \(c\equiv(s b_*-n)\bar u\bmod pq\). In the \(t\) chart it forces \(b\equiv(n+t c_*)\bar u\bmod pq\). Thus the main factors in these two charts are
\[
e\!\left(\epsilon\sigma(s b_*-n)\bar u/(pq)\right),\qquad
e\!\left(\epsilon\sigma(n+t c_*)\bar u/(pq)\right).
\tag{4}
\]
The inverse coefficient is a unit at \(p\), and its gcd with \(pq\) equals its gcd with \(q\), at most \(n\). The active mark is now in the inverse coefficient at modulus \(pq\). Congruence modulo \(q\) alone loses this digit.

For a native example take \(g=1,\ (s,t)=(435,2)\) with bottom origin \((432,2)\). Its active mod-5 shifts are \(0,3,4\). The three lifted \(c\)-coordinates give residues \(432,1737,2172\bmod2175\), all of which reduce to \(432\bmod435\). Both original phases have a nonempty base gate on this row. Thus even exact knowledge of the inverse modulo the original pivot does not determine the active character in the \(5\mid q\) stratum.

On a fixed marked branch the product of the base gate, optional polynomial, and \(u\equiv u_0\bmod p\) has an expansion into rational linear twists with coefficient \(\ell^1\) norm \(O((1+\log X)^{12})\). The base has period 216 and bounded norm, and the fixed residue indicator has norm one. For a prime \(r\) the three exceptional sets in (1) each have at most two \(u\)-residues since \(A=q^2+u^2\), so the Fourier norm of \(R_r(A)\) is at most \(4+4+2+2=12\). These formulas may be extended to all \(u\) by the displayed polynomial, since the sum only uses primitive \(u\). Multiplying expansions and using \(|\rho_v|\le1\), \(y(r)\le1\) gives the bound by \(\sum_{f\le v^{29}}12^{\omega(f)}/f\) over squarefree \(f\). This is at most \((1+\log(v^{29}))^{12}\) by the harmonic sum of the twelve-fold divisor function.

For each twist \(e(\theta u)\), complete an interval of length at most \(q+1\) modulo \(Q=q\) in (3), or \(Q=pq\) in (4). Modulo \(q\) an extra endpoint may be split off. The finite transform of the interval with the real twist has normalized \(\ell^1\) norm \(O(\log(2Q))\) by summing the geometric-series bound at the \(Q\) grid points. Weil–Estermann bounds each complete \(K(j,N;Q)\) by \(\sqrt Q\,\tau(Q)\gcd(j,N,Q)^{1/2}\), with the gcd at most \(n\) in both charts. This gives a bound \(O(w_p(q)\sqrt q\,\tau(q)(1+\log X))\) for each twist and every prefix, where \(w_p(q)=1\) for \(p\nmid q\) and \(w_p(q)=\sqrt p\) for \(p\mid q\). Here \(\tau(pq)\le2\tau(q)\) and \(p\le v\). The at most \(4p\) marked branches are averaged with the \(1/p\) in (2). Their number therefore costs only an absolute factor. The argument directly bounds each complex sign of \(\xi\). [Weil–Estermann bound, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291)

## Exact endpoint variation and the summation over pivots

At the two exact real endpoints \(Y_0=Z,Y_1=Z+H\), put \(F_i=\sqrt{(Y_i-a)_+/A}\). Then
\[
\Delta_\xi=2\int_{F_0}^{F_1}\cos(2\pi \xi x)\,dx .
\]
For \(A<X^{1/2}\) each sharp or smoothed transform is \(O(p)\) since \(|\xi|=1/p\). The \(1/p\) in (2) cancels this cost, and \(R_r(A)\le4\) bounds the optional polynomial in absolute value by \(O((1+\log X)^4)\). Counting \(O(X^{1/2})\) such primitive rows gives \(O(X^{1/2}(1+\log X)^4)\).

For \(A\ge X^{1/2}\), both smoothing multipliers equal one at \(|\xi|\le 1/5\) whenever the endpoint disk exists. If \(A\ge B\), the parameter \(\lambda_Y\ge1\). If \(A<B\), then \(a\le9B+36=o(X)\) and \(\lambda_Y\ge\sqrt{A(Y-a)}/B\gg_C X^{1/12}\). Thus the same \(\Delta_\xi\) is exact for smoothed and sharp coefficients on all remaining rows.

The two roots \(F_i\) are decreasing in \(A\) there. The difference is \(F_1-F_0=A^{-1/2}J(a)\) with \(J(a)=\sqrt{(Z+H-a)_+}-\sqrt{(Z-a)_+}\), increasing up to \(Z\) and decreasing to zero thereafter. The sup norm and total variation of \(F_1-F_0\) on \(q^2\le A\le2q^2\) are \(O(\sqrt H/q)\) by the two monotone pieces and the factor \(A^{-1/2}\). For \(q\le\sqrt{X/216}\) one has \(Z-a\gg X\), which improves the bound to \(O(H/(q\sqrt X))\) by rationalizing the difference of the roots. Writing the integral for \(\Delta_\xi\) as this root difference times twice the average of cosine along the segment between the roots, the cosine average has sup norm at most one and variation \(O(\sqrt X/q)\). This uses \(|\xi|\le1/5\) and the sum of the variations of the two roots. The smooth phase \(e(\gamma)\) costs bounded variation. Consequently the sup-plus-variation norms on each monotone half of the \(u\) interval are
\[
O_C\!\left(\frac{H}{q\sqrt X}(1+\sqrt X/q)\right)
\quad(q\le\sqrt{X/216}),\qquad
O_C(\sqrt H/q)\quad(q>\sqrt{X/216}).
\tag{5}
\]
This argument includes both turning points and takes the endpoint difference before estimation.

The factor \(\sqrt p\) when \(p\mid q\) is absorbed by summing those pivots. In fact \(\tau(pk)\le2\tau(k)\), and writing \(q=pk\) yields, uniformly for \(T,L\ge1\),
\[
\sum_{q\le T}\frac{\tau(q)w_p(q)}{\sqrt q}
  \ll\sqrt T(1+\log(2T)),\qquad
\sum_{q\ge L}\frac{\tau(q)w_p(q)}{q^{3/2}}
  \ll L^{-1/2}(1+\log(2L)).
\]
For the first sum the \(p\)-part is bounded by a constant times the usual sum up to \(T/p\). For the second sum it is bounded by \(2/p\) times the usual tail from \(\max(1,L/p)\). The ordinary weighted sums follow from \(\sum_{q\le T}\tau(q)\le T(1+\log T)\).

Partial summation, (5), and the completion bounds now give
\[
O_C\!\left((1+\log X)^{14}
 [\,H X^{-1/4}+H X^{-1/8}+\sqrt H\,X^{1/4}\,]\right).
\]
Indeed the pivot range is \(X^{1/4}/\sqrt2\le q\ll_C\sqrt X\); beyond the upper limit both disks are empty. The first two displayed terms come from the two terms of the small-pivot estimate in (5). The last comes from \(q\asymp\sqrt X\). The largest exponent is \(7/12\) at the stated \(H\), proving the uniform bound.

## Physical interval convention

The literal window still subtracts the closed lower disk from the closed upper one. A sharp disk Fourier coefficient is a Lebesgue integral, with zero integral for a singleton. The possible signed atom at one endpoint is zero unless the endpoint is integral. At an integral \(Y\asymp X\) it is bounded by
\(16\tau(Y)\tau(Y+24)\tau(Y(Y+24))=O_\delta(X^\delta)\) for every \(\delta>0\), from the representation and original signed divisor bounds. This prices equality separately and does not distribute a physical jump over the selected Fourier modes. The inherited \(O(B/\log v)\) endpoint comparison is for the whole original signed sum, and the remaining signed frequencies are still required for the pointwise Boolean result. [Original endpoint comparison](https://github.com/Samsen879/a303656/pull/2353)
