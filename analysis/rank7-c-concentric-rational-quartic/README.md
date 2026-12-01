I constructed a different rational norm overlap with an exact local criterion. On the literal input, **the new curve is everywhere locally soluble if and only if \(C\) is a sum of two squares**. Its rational-point condition imposes an additional global twist condition. **Literal \(C\) and the genus-16 target remain UNKNOWN.**

### Concentric norm overlap

Let \(T=39929C\), \(\beta=a+\sqrt T\), \(a=\lfloor\sqrt T\rfloor\), and \(M=T-a^2\). Thus \(N(\beta)=-M\). On the literal input, \(M\) is a nonsquare 424-bit integer, \(\gcd(M,T)=1\), and \(T\equiv1\pmod{24}\).

Use two rational companions sharing \(x+3\sqrt T\):
\[
\gamma_0=(x+3\sqrt T)(x+\sqrt T),\qquad
\gamma_1=\frac{(x+3\sqrt T)(x+2\sqrt T)}{\beta}.
\]
Their norm product is a negative rational square exactly when
\[
\mathcal Q:\qquad y^2=M(x^2-T)(x^2-4T).
\]
There is no integer progression restriction on \(x\). A rational point gives the norm-\(-1\) element
\[
\frac{\beta(x+\sqrt T)(x+2\sqrt T)}{y}.
\]
If this element is \(u+v\sqrt T\), then \(T=(u/v)^2+(1/v)^2\). Dividing the resulting Gaussian number by \(173+100i\) gives a rational Gaussian norm representation of \(C\), which implies an integer two-square representation.

The quartic maps to the full rational 2-torsion curve
\[
E:\quad V^2=X(X-MT)(X-4MT),\qquad (X,V)=(Mx^2,Mxy).
\]
Thus the global calculation is on a quadratic twist of the fixed curve \(V^2=X(X-1)(X-4)\), with the specified abscissa class \(X\in M\mathbb Q^{\times2}\).

There is also a direct support bound. For coprime integers \(X,Z\) representing \(x=X/Z\), the gcd of \(X^2-TZ^2\) and \(X^2-4TZ^2\) divides \(3T\). At \(p\mid T\), \(p\ne3\), an even valuation of \(T\) gives an even common valuation: at equal depths the difference \(3TZ^2\) bounds the common valuation exactly. The squarefree part of the common divisor therefore divides \(3\operatorname{sf}(T)\). This avoids the independent composite collision blocks of the earlier overlap.

### Exact local criterion

The argument works for any positive nonsquare integer \(T\) with \(T\equiv1\pmod{24}\) and a primitive integral anchor of norm \(-M\), where \(M>0\) and \(\gcd(M,T)=1\).

- At \(2\) and \(3\), \(T\) is a local square. The quartic has a simple rational branch root, and taking a sufficiently small nonzero square ordinate gives a nearby affine point by Hensel lifting. The same argument works at every prime dividing \(M\), since the primitive anchor makes \(T\) a square modulo that prime.
- At \(p\ge5\) with even \(v_p(T)\) and \(p\nmid M\), rescale \(x,y\) by the corresponding powers of \(p\). The resulting four branch roots are distinct over the algebraic closure of the residue field. The smooth genus-one reduction has a point by the Hasse bound, and it lifts. A point reducing to infinity or to a branch root can be perturbed to have finite abscissa and nonzero ordinate.
- At \(p\ge5\) with odd \(v_p(T)\), the valuations of \(x^2\) and \(T\) differ for every nonzero \(x\in\mathbb Q_p\). The quotient \((x^2-4T)/(x^2-T)\) is a unit congruent to \(1\) or \(4\bmod p\), hence a square. Thus local solvability is equivalent to \(M\) being a square in \(\mathbb Q_p\). Reducing \(N(\beta)=-M\) modulo \(p\) gives \((M/p)=(-1/p)\). Exactly the primes \(p\equiv3\bmod4\) with odd \(v_p(T)\) obstruct.

There is a real point for large \(x\). Since \(39929=173^2+100^2\), the odd inert valuation criterion for \(T\) is exactly the one for \(C\).

The width choice also generalizes. Replace \(2\) by any rational \(\lambda\notin\{0,\pm1\}\). The same criterion holds if \(T\) is a local square at \(2\) and at the primes where \(\lambda\) or \(1-\lambda^2\) fails to be a unit.

### Controls and replay

- **Rational point:** \(T=337,\ a=18,\ M=13\) gives \((x,y)=(18,416)\).
- **Local obstruction:** \(T=721,\ a=26,\ M=45\) fails at \(7\), where \(v_7(T)=1\) and \((45/7)=-1\).

Run `python3 -I -B check.py` for the independently replayed exact input, positive and obstructed controls. The local equivalence is an exact reformulation, not a solution of literal C. No rank claim for the literal curve.
