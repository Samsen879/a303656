# Reduced denominators in the physical high-dual term

Keep \(W=695533608,\ a=644012603,\ s=3^{10}+5^8,\ t=3^{12}+5^8\), \(\Delta=t-s\), the divisor boxes \(I=(X^{.550},X^{.551}]\) and \(J=(X^{.552},X^{.553}]\), and the physical half-open window \((X,X+Y]\) with \(X/(\log X)^C\le Y\le X\) for fixed \(C\). The weights can be the exact centered inert Möbius coefficients from the preceding result. In fact the new estimate holds for any two separated complex weights bounded by two, vanishing on nonunits of \(W\). This includes centered coefficients on nonsquarefree moduli.

On a dyadic block \(u\asymp U,\ v\asymp V\) and fixed ordered unit classes modulo \(W\), the literal compatible floor phase is, modulo an integer independent of the endpoint,
\[
x_T=(T-t)/(Wuv)+\Delta\bar v/(Wu)-j_0\bar v/W,\qquad j_0=(a-s)\bar u\bmod W.
\]
To see this write \(N=s+u(j_0+Wl)\) and impose \(l\equiv(\Delta-uj_0)\overline{Wu}\bmod v\), then apply reciprocity to the floor argument. Both remainders are units modulo \(W\), so compatibility forces \((u,v)=1\). At nonzero endpoint frequency \(k\), split the inverse phase modulo \(Wu\) using CRT. The \(W\)-factor is constant on the two classes. The remaining multiplier is \(A=k\Delta\bar W\bmod u\). In particular \((A,u)=(k,u)\). With \(e_q(x)=\exp(2\pi i x/q)\), the exact inverse expansion is
\[
1_{(u,v)=1}e_u(A\bar v)=\frac1u\sum_{0\le j<u}S(A,-j;u)e_u(jv),\qquad
S(A,B;u)=\sum_{(x,u)=1\bmod u}e_u(A\bar x+Bx).
\]
The \(j=0\) term is already accounted for by the preceding dual bounds. Here we treat \(j\ne0\), using its reduced fraction \(j/u=b/q\), \((b,q)=1\), \(d=(j,u)\), and \(u=dq\).

## Exact prime-power reduction

Write \(d=d_0d_1\), with \((d_0,q)=1\) and all prime factors of \(d_1\) dividing \(q\). Then
\[
 S(A,-db;d_0d_1q)=0\quad(d_1\nmid k),
\]
and otherwise the exact identity is
\[
 \frac{S(A,-db;d_0d_1q)}{d_0d_1q}
 =
 \frac{c_{d_0}(k)}{d_0q}
 S\big((k/d_1)\Delta\bar W\bar d_0,-b;q\big).
 \tag{1}
\]
All inverses on the right are modulo \(q\). CRT splits off the modulus \(d_0\), giving the Ramanujan sum since its second coefficient is zero and multiplying the first coefficient by a unit preserves that sum. For \(p^c\parallel d_1\) and \(p^e\parallel q\), the second coefficient at modulus \(p^{c+e}\) has valuation \(c\). If the first coefficient has smaller valuation \(w<c\), take out \(p^w\). The resulting modulus has exponent at least two, and one argument is a unit while the other is divisible by \(p\). Splitting its units into lifts \(x+l p^{c+e-w-1}\), \(l\bmod p\), gives a zero sum, because the derivative of the phase is a unit modulo \(p\). This proves the necessary divisibility. When \(d_1\mid k\), both arguments on modulus \(d_1q\) contain \(d_1\), every unit modulo \(q\) has precisely \(d_1\) unit lifts, and extraction proves (1). No squarefreeness has been used.

## Averaging the high-dual slice

Fix \(k\ne0\) and \(Q\ge2\). For the range \(1<q\le Q\) the completed inverse sum before the moving-endpoint phase is
\[
\ll X^{o(1)} \sqrt{QV}\sqrt{V+Q^2}
\tag{2}
\]
for \(1\le |k|\le X\) and the ranges in question. The same bound holds after intersecting this range with the actual high-dual set, or an arbitrary mask on \((u,j,k)\) independent of \(v\).

For each reduced fraction \(b/q\), the inner divisor transform is the same \(\widehat b_V(b/q)=\sum_v b_v e(bv/q)\) for every compatible \(u\). The sign of the original coefficients and of the Kloosterman sums remains in (1) before bounding the grouped coefficient. Since the second argument of the last sum in (1) is a unit, composite Weil gives a factor \(q^{1/2+o(1)}\). Sum the \(d_1\)'s over divisors of \(|k|\), and use
\[
 \sum_{d_0\asymp U/(d_1q)} |c_{d_0}(k)|/d_0\ll\tau(|k|).
\]
In fact \(|c_d(k)|\le(d,k)\) and for each divisor \(g\mid k\) the sum of \(g/d\) over multiples of \(g\) in one dyadic interval is bounded. After (1), the grouped coefficient is therefore \(\ll X^{o(1)}q^{-1/2}\). Cauchy–Schwarz over the reduced fractions costs \((\sum_{q\le Q}\varphi(q)/q)^{1/2}\ll\sqrt Q\) on this factor. Their circle spacing is \(\gg Q^{-2}\), so the additive large sieve bounds the other factor by \((V+Q^2)^{1/2}\|b_V\|_2\ll (V+Q^2)^{1/2}\sqrt V\). This proves (2). This is an average over the exact grouped denominator and uses no statistical independence.

Use the same endpoint regularization as in the prior result with \(H=\lceil (UV/X)X^{.001}\rceil\). A fixed compact Fourier separation in \(\log(u/U)+\log(v/V)\) costs \(O((1+|k|X/(UV))^{1/2})\): a single derivative and Plancherel bound its Fourier \(L^1\) norm. This leaves separate unimodular twists on both weights, for which (2) is uniform. The Vaaler coefficients have absolute sum \(O(\log X)\). The positive remainder majorants use the absolute divisor weights but admit the same bound for their nonzero-frequency terms. At \(Q=X^{.481}\), including \(X^{.0005}\) for separation, the exponents of the two terms \(V\sqrt Q\) and \(\sqrt V Q^{3/2}\) in (2) are at most \(.794\) and \(.9985\) in either orientation. The zero-frequency remainder cost is \(X^{.999+o(1)}\). After the dyadic sum the new nonzero-frequency contribution is \(O_W(X^{.999})\); it can in particular be absorbed into \(O_W(X^{.9995})\) alongside zero frequencies and the previously removed bands.

The prior bands are \(\min(j,u-j)\le X^{.340}\) and \(|Mj-b'u|\le X^{.300}\) for some integer \(0\le b'\le M\), where \(M=W\prod_{p\le (\log X)/10000,\ p\nmid W}p^2\). The new reduced-denominator band is not contained in their union. The verifier exhibits it on a native physical hit.

## Obstruction to a row-energy gain on the remaining primitive band

Take a prime outer modulus \(u\) in the original box; for large \(X\) such primes exist even in a fixed multiplicative factor of the lower end. For all \(0<|k|\le H\), \(A\) is a unit. Discrete Parseval gives exactly
\[
 \sum_{j\bmod u}|S(A,-j;u)|^2=u(u-1).
\]
All \(j\ne0\) have reduced denominator \(u>X^{.481}\). The previous bands remove \(O(X^{.340}+X^{.300})=o(u)\) indices on this row: for the second band use that \(Mj\bmod u\) is a permutation because \(u\nmid M\). Each removed term has square \(O(u)\) by Weil. Thus the remaining primitive band still has \((1-o(1))u^2\) row energy. This rules out a power saving based only on reducing the unweighted complete row \(L^2\) norm. It is not a lower bound on the true centered correlation. A saving there must account for the actual Fourier weights and their joint dependence on \(k\), the endpoint and the varying moduli.

Run `python3 verify.py` for the exact native range check, prime-power zero and extraction controls, and the exponent checks.

Sources: [composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0), [Montgomery–Vaughan, The large sieve](https://doi.org/10.1112/S0025579300004708), [Vaaler, periodic approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2).
