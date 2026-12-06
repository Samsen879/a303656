# Exact effective numerator/denominator gates for rank-7 circle radii

**The circle-chart resultant gives an elementary height bound.** For a nonzero rational radius \(s=a/b\) in lowest terms, \(b>0\), the chart is globally obstructed whenever
\[
|s|\ge 2^{446}b^{27}.
\]
A congruence on \(a\) strengthens this bound for a natural family of denominators. The proof uses exact polynomial coefficients and integer gaps. It does not require factoring \(F\), testing more primes, or classifying the genus-53 curve. The frozen \(C\) remains **UNKNOWN**.

### Square gap and denominator constraint

With the literal \(F\) and \(T_0=5^5\), write \(R(s^2)=F(T_0+s)F(T_0-s)\). Recall that the global circle chart requires this product to be square. Let \(P(X)\) be the monic degree-27 polynomial obtained by matching the top 28 coefficients of \(P(X)^2\) to \(R(X)\), and put \(W=R-P^2\).

Here \(P\) has integer coefficients. In fact, \(F(T_0+s)=E(s^2)+sO(s^2)\), and \(O\) has even coefficients because \(F\) has only even powers. Thus \(R(X)=E(X)^2-4X(O(X)/2)^2\). The square-root expansion at infinity is integral, using the formal identity \(\sqrt{1-4Z}=1-2U\) with \(U=Z+U^2\). Its polynomial part is \(P\).

The replay certifies, by coefficient bounds at \(X=2^{33}\), that for every \(X\ge 2^{33}\),
\[
P(X)>\tfrac12X^{27},\qquad 0<W(X)<2^{891}X^{26}.
\]
For \(X=s^2\), define the integers \(N=b^{108}R(X)\) and \(Q=b^{54}P(X)\). The resulting gap satisfies
\[
0<\sqrt N-Q
=\frac{b^{108}W(X)}{\sqrt N+Q}
<\frac{2^{892}b^{54}}{s^2}.
\]
The displayed height bound puts this gap strictly between zero and one.

There is also a stronger gate when \(a^{54}\equiv1\pmod{b^2}\). If \(N\) were square, the integer \(\delta=\sqrt N-Q>0\) would satisfy
\[
b^2\mid\delta(\delta+2).
\]
Indeed, \(b^2\mid N-Q^2\) since \(\deg W\le26\), and \(Q\equiv a^{54}\pmod{b^2}\). For \(b\ge2\), the divisibility forces \(\delta\ge b\). For an odd prime-power denominator, the two factors differ by two, so one contains all of \(b^2\) and \(\delta\ge b^2-2\). Thus, under the numerator congruence, the chart is also vetoed when
\[
s^2\ge 2^{892}b^{53},
\qquad\text{or, for odd prime-power }b,\qquad
s^2\ge \frac{2^{892}b^{54}}{b^2-2}.
\]

An exact control shows the extra reach. For \(b=3,\ a=2^{444}3^{28}+1\), direct integer evaluation gives \(1<\sqrt N-Q<7\), so the unit-gap test alone cannot decide it. The candidates \(2,\ldots,6\) all fail \(9\mid\delta(\delta+2)\).

### Standalone replay


Run `python -I -B verify.py`. Root independently reproduced the integer coefficient bounds and the congruence-only countercontrol. Restricts the auxiliary chart radii, not any raw literal C representation.
