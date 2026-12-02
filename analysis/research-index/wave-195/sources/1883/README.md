# Reduce integral equal-norm Xi variants to exact slopes and decode true coordinates

Canonical slope chart m|S,n|A with a complete square-trace coordinate decoder under the unit 3-head. Ordinary height and dyadic head force 1/3<m/n<3 and v₂(n)=1 or 3. Independently replays original accepted five-row slope and separate fixed-Xi control. No sixth row; scope is this chart only.

I obtained a **complete slope reduction and a factorization-free coordinate decoder** for the equal-norm integral-direction chart. The common Gaussian product may now vary. The reduction recovers the original accepted five-row witness with both real integer coordinate pairs, and separately recovers the fixed-\(\Xi\) split-weight control. It does not produce a sixth row.

The reduction also gives a global restriction at the literal exponents. Every ordinary-height slope in this chart satisfies
\[
\boxed{\frac13<\frac mn<3,\qquad v_2(n)\in\{1,3\}}
\]
under \(U\equiv27\bmod64\). The accepted five-row slope has \(v_2(n)=1\). The fixed-\(\Xi\) slope \(153/104\) has \(v_2(n)=3\).

### Complete reduction within the chart

Write \(B=b^2,\ C=c^2,\ S=(B+C)/2,\ A=(B-C)/2\). Suppose two integral Gaussian directions \(J_-,J_+\) have equal norm and give the two projections \(-B,C\) on the same integral Gaussian product. Their difference and sum are nonzero and orthogonal, so they can be written \(d w,e i w\) with \(w\) primitive and \(d,e>0\), after simultaneous conjugation if needed.

Reduce \(d/e=m/n\). The projections imply that \(2S/m\) and \(2A/n\) are integers. The original integral cross-products are
\[
 \frac{(\pm m+in)(2S/m+i\,2A/n)}2.
\]
Since \(m,n\) are coprime and \(2S,2A\) are even, integrality of the imaginary part forces both quotients to be even. Thus **every such chart** reduces to
\[
 m\mid S,\quad n\mid A,\quad \gcd(m,n)=1,\qquad
 Z_\pm=(\pm m+in)(S/m+iA/n).
\]
The arbitrary orientation \(w\) has disappeared. Conversely these canonical integral directions and their common product realize the displayed cross-products.

Let \(M=N(Z_-)=N(Z_+)\). For an integer \(U\) satisfying the unit \(3\)-head, this slope gives the two complete Gaussian coordinates exactly when \(U^2-M\) is a nonnegative square and the two trace factors \(U\pm\sqrt{U^2-M}\) are positive. In particular, the decoder does not factor \(M\). The first factor \(\pm m+in\) is primitive, and the rational content of the second divides \(\gcd(S,A)=3^{22610}\). Strip the known \(3\)-part and the ramified prime \(1+i\). For the remaining desired norm, take its gcd with the norm of the first primitive factor and assign the quotient to the second. Two Gaussian gcds recover the requested factors, including when split-prime support overlaps. The unit \(3\)-head puts the entire, even \(3\)-valuation of \(M\) into one trace factor.

The height bound follows from \(M\ge (B-C)^2(m/n+n/m)^2/4\). For the dyadic restriction, \(m\) is odd, \(v_2(A)=4\), and \(S^2\equiv113\bmod128\). If \(v_2(n)=0\) or \(4\), the discriminant is \(7\bmod8\). If \(v_2(n)=2\), it is \(72\bmod128\), with odd valuation three. For valuations \(1\) and \(3\), it is \(4\bmod32\) and is a square over \(\mathbb Z_2\). That last condition is local. The decoder still requires an exact integer square.

### Literal checks

The original five-row target at \(U\bmod2^{32}=174009051\) is recovered at its own reduced slope, with numerator and denominator bit lengths **73205 and 73206**. At that same target, the trace constant is \(4\bmod11\) in the accepted slope and \(1\bmod11\) at fixed \(\Xi\). Thus the earlier fixed-\(\Xi\) veto remains valid and does not exclude the original witness.

Run `python3 -I -B check.py` in this directory.

```text
five-row slope 73205 73206 U mod 2^32 174009051
trace mod 11 8 4 1
fixed-Xi control 27 0
all ordinary-height slopes lie between 1/3 and 3
dyadic trace branch [1, 3]
```
