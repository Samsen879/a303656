# A literal resultant excludes the nonzero two-torsion trace

**There is a new global obstruction. The unique nonzero \(2\)-torsion class in \(J(\mathbb Q(i))\) is not a trace.** The certificate is an exact odd valuation at \(2447\) of the literal \(G\)-\(J\) resultant. This removes the torsion ambiguity in lifting a mod-2 difference to the exact class \(T\). Separately, higher 11-adic jets add no obstruction once the paired residue equations are solvable in the reduction of the global group. **Neither \(T\) nor the literal \(C\) is decided.**

### A global torsion obstruction and an exact descent criterion

Write \(\Gamma=\operatorname{Pic}^0(H_-)(\mathbb Q(i))\), and let \(\sigma\) be conjugation. Over \(\mathbb Q(i)\), the two branch factors \(G(X)\) and \(J(X-t)\) are irreducible. For \(G\), the mod-2 and mod-5 degree partitions prove rational irreducibility, and its odd degree prevents splitting over a quadratic extension. For \(J\), reduction at the split prime 73 proves irreducibility over \(\mathbb Q(i)\). In the monic odd model this gives
\[
\Gamma[2]=\{0,\tau\},\qquad
\tau=\Big[\sum_{J(\beta-t)=0}W_\beta-6B\Big].
\]

Evaluate \(G\) on rational degree-zero divisors and take the parity of the \(2447\)-adic valuation. This defines a character \(\chi_G\) on rational Picard classes that kills traces. For shared support, use the leading unit in a local parameter. The orders of \(G\) at branch points are even, so parameter changes and the corresponding tame-symbol terms contribute squares. At the conjugate infinities the terms are Gaussian norms. Since \(2447\equiv3\bmod4\), their valuations are even.

The evaluation on \(\tau\) has no shared zeros or poles. It gives
\[
G(\tau)=
\frac{\operatorname{Res}_X(J(X-t),G(X))}
     {\operatorname{lc}(J)^{27}G(t)^6}.
\]
The denominator is square, and the exact numerator is \(2447\cdot1012\bmod2447^2\). Thus \(\chi_G(\tau)=1\), proving \(\tau\notin(1+\sigma)\Gamma\).

Consequently, for the literal anti-invariant \(T\),
\[
\boxed{\quad
T\in(1-\sigma)\Gamma
\iff
[T]\in(1-\sigma)(\Gamma/2\Gamma).
\quad}
\]
For the reverse implication, write \(T-(1-\sigma)P=2Q\) in \(\Gamma\). Then \((1+\sigma)Q\) is \(2\)-torsion. It is a trace, so it cannot equal \(\tau\). Hence it is zero, \(2Q=(1-\sigma)Q\), and \(P+Q\) realizes the exact difference. The quotient here is the **actual Mordell–Weil image**, so this does not turn an ambient étale or Selmer solution into a global solution.

There is also an exact paired criterion for a rational Picard class \(A\):
\[
\exists E\in\Gamma:\ (1-\sigma)E=T,\ (1+\sigma)E=A
\quad\Longleftrightarrow\quad
T+A\in2\Gamma\ \text{and}\ \chi_G(A)=0 .
\]
If \(2E=T+A\), the defect in the two equations is the same \(2\)-torsion class. The character decides whether it is zero or \(\tau\). The character condition is essential: the test pair \((\tau,\tau)\) has sum zero and admits no paired solution.

In particular, an **actual rational** unbranched degree-16 ordinate divisor with the full original branch word and even \(v_{2447}S(t)\) would realize \(T\) globally. The branch word gives \(T+A\in2\Gamma\) by Kummer injectivity, and the degree-27 branch norm gives \(\chi_G(A)=v_{2447}S(t)\bmod2\). This is a criterion for a genuine rational divisor. The literal two-square condition on \(C\) remains the separate scalar requirement for the original fixed-\(J\) representation.

### What higher 11-adic precision can detect

Suppose \(P\in\Gamma\) solves the paired equations modulo 11 for fixed global targets \(T,A\). Put
\[
e_-=T-(1-\sigma)P,\qquad e_+=A-(1+\sigma)P.
\]
These are global classes in the reduction kernel, respectively anti-invariant and invariant. At precision \(11^n\) that kernel is killed by \(11^{n-1}\), since its successive quotients are additive in characteristic 11. Choose \(m\) with \(2m\equiv1\bmod11^{n-1}\). Then the exact global class \(P+m(e_-+e_+)\) solves both equations modulo \(11^n\).

Thus higher jets give no extra test **even within the exact global group**, once there is a solution in its mod-11 reduction. The earlier ambient finite coset does not establish that a global class has that reduction. Nor does the existence of a possibly different global class at each precision establish either equation over \(\mathbb Q(i)\).

The ambient solution also lifts at the polynomial level. Lift the recorded \(D_{11}\) with leading coefficient \(K\), where \(K^2=\operatorname{lc}J\). For every such lift, \(F-zD^2\) has degree 32, square leading unit and distinct residual factors of degrees 4 and 28. Coprime Hensel lifting and splitting over the unramified quadratic extension give \(F-zD^2=P^2+Q^2\) in \(\mathbb Q_{11}[z]\), with \(\deg P,\deg Q\le16\). This proves an exact local polynomial representation. A corresponding factorization over \(\mathbb Q(i)\), or the actual global mod-2 difference certificate above, is still missing.


### Reproduce

Run `python3 -I -B verify.py` with SymPy. The independent check computes the literal integer resultant, its odd inert valuation and a separate simple-root lift at 2447; it also checks the branch irreducibility certificates and coprime two-factor 11-adic seed. The equivalence is in the actual Mordell–Weil group modulo 2. An ambient Kummer or Selmer solution alone cannot satisfy it. The literal two-square C and global T are not resolved.
