# Rule out recurring nonpolynomial rational kernels on the H91 Pell orbit

**Rational formulas with a genuine denominator do not evade the polynomial-kernel obstruction.** A fixed rational function on the Pell conic that is integral at infinitely many frozen indices is already a polynomial on the conic. Thus the only fixed rational kernel formulas that can work infinitely often remain \(W/m^2\) with a fixed positive integer \(m\). In particular, a fixed formula \(W/J(X,Z)^2\) with nonconstant rational \(J\) cannot extract the square part infinitely often.

There is also a new exact frozen phase where any valid \(W/m^2\) must have **\(357858961\mid m\)**. Both primes responsible for this restriction have valuation two in the original \(W\), so this obstruction to small \(m\) persists where both primes pass the two-square parity condition.

### Denominator growth on the Pell orbit

Put \(K=\mathbb Q(\sqrt{10})\) and \(U=X+5\sqrt{10}Z\). On the original orbit \(U=\gamma^n\) is an algebraic integer unit with conjugate \(U^{-1}\). Write a reduced rational expression as
\[
 H=U^k A(U)/B(U),
\]
where \(A,B\in\mathcal O_K[U]\) are coprime, \(B(0)\ne0\), and \(k\in\mathbb Z\). Let \(a,b\) be their degrees. Let \(M\ge1\) bound their sums of absolute coefficient values in both embeddings.

If \(H\) is defined and integral at \(U=\gamma^n\), then \(B(U)\mid A(U)\) in \(\mathcal O_K\). By the resultant identity, \(B(U)\) divides the nonzero \(\operatorname{Res}(A,B)\). Hadamard's inequality on the Sylvester matrix gives
\[
 \left|\operatorname{Norm}\operatorname{Res}(A,B)\right|
 \le M^{2(a+b)}.
\]
For \(U\ge2M^2\), the leading and constant coefficients of \(B\) have absolute values at least \(1/M\) in either embedding, by their nonzero integer norms. Therefore
\[
 |B(U)|\ge U^b/(2M),\qquad
 |\bar B(U^{-1})|\ge1/(2M).
\]
Combining the bounds, if \(b>0\), yields
\[
 U^b\le4M^{2(a+b)+2}.
\]
In particular \(\gamma^n\le4M^{2(a+b)+2}\) whenever the reduced denominator is nonconstant, including the case \(U<2M^2\).

This also applies to formulas chosen independently at each height. For example, **no reduced expression with \(b>0,\ a+b\le10^6,\ M\le10^{10^6}\) is integral at any frozen index**. The replay checks the integer comparison against \(\gamma>2^{26}\) and \(n\ge E\). The coefficient budget here is for the reduced Laurent representation.

For a fixed expression, a nonconstant denominator therefore permits only finitely many integer evaluations. If \(B\) is constant, a rational function defined over \(\mathbb Q\) descends from the Laurent ring to the polynomial coordinate ring of the Pell conic: its terms pair as \(c_jU^j+\bar c_jU^{-j}\), and the symmetric and antisymmetric combinations are polynomials in \(X,Z\). The preceding polynomial classification now gives \(W/m^2\). If \(H=W/J^2\) works infinitely often, equality in the function field forces \(J=\pm m\).

A concrete control is \(H=W/(1+Z^2)^2\). At the off-orbit point \(Z=0\) it gives kernel \(5\) and the genuine coordinates \((3,4)\) for \(5W=25\). In reduced Laurent form it is
\[
 \frac{100P(U)}{(U^4+998U^2+1)^2},
 \qquad
 P(U)=U^8+356U^6+49286U^4+356U^2+1.
\]
Modulo \(U^4+998U^2+1\), the polynomial \(P\) reduces to \(690000U^4\), so the displayed denominator does not cancel. On the actual frozen orbit, \(Z_n\equiv3\bmod5\), making the denominator divisible by \(5\) and \(W\equiv4\bmod5\). This formula fails integrality on the entire frozen orbit.

### An exact simultaneous constraint on \(m\)

The original \(W\) evaluator gives
\[
\boxed{
t\equiv7746345092202937268419016
\pmod{11454861165570559458861613}
\quad\Longrightarrow\quad
v_{5483}(W)=v_{65267}(W)=2.
}
\]
The phase is the CRT intersection of two exact valuation-two lifts. At the base root of each prime, the displayed representative instead has valuation one. Along its mod-\(p\) Pell-step period \(d\), the divided carry modulo \(p^2\) is affine in the step count: \(\gamma^{Sd}\equiv1\bmod p\), so the binomial expansion modulo \(p^2\) is linear. The replay checks the slopes, the roots of the carries, and the periods modulo \(p^3\).

On this phase, \(W/m^2\) can be the actual kernel only if \(v_{5483}(m)=v_{65267}(m)=1\). Also \(5\nmid m\) everywhere on the frozen orbit. Thus every fixed \(m<357858961\) is excluded on the joint phase, even though both inert primes pass the even-valuation condition there. This does not establish two-square representability at any of those indices.


### Replay

Run `python3 -I -B replay.py protected.py`. Resultant integrality and quadratic unit growth force a fixed rational formula with infinitely many integral evaluations to be polynomial on the Pell conic. The exact two-prime v=2 phase forces both primes into any fixed m for W/m². No tenth witness.
