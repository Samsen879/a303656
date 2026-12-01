I excluded **every degree-two rational \(T\)-map over \(K=\mathbb Q(\sqrt{10})\) whose pair of branch values is invariant under \(T\mapsto-1/T\)**. This covers maps with two finite, nonzero branch values, beyond the earlier power and translated-power charts.

Two exact controls separate the requirements. One excluded chart has a \(K\)-rational lift at the literal frozen index \(t=0\). A different reciprocal discriminant passes the \(-D(\theta)\) square test, yet its conic has no \(K\)-point. Neither result decides whether \(W\) is an integer Gaussian norm at any frozen index.

### Inversion symmetry excludes the chart

Write
\[
F(T)=T^8+356T^6+49286T^4+356T^2+1=10000T^4W,\qquad
L=K(\theta),\quad F(\theta)=0.
\]
The root-field calculation is short. Set \(v=-178+40\sqrt{-11}\) and \(\beta=\theta^2\), with \(\beta+\beta^{-1}=v\). Over \(G=K(i)\), \(v\) has degree two. The norms of \(v-2\), \(v+2\), and their product are \(50000\), \(48576\), and \(50000\cdot48576\), all nonsquares in \(G\). Thus \(\beta\) is quadratic over \(G(v)\). If \(\beta=s^2\) there, then its conjugation sends \(s\) to \(\pm1/s\), and \((s+\bar s)^2\) would give a square root of \(v+2\) or \(v-2\) in \(G(v)\). This proves \([G(\theta):G]=8\) and \(i\notin L\).

A degree-two rational map has two distinct geometric branch values. The invariant pairs give, up to square class, these discriminants:
\[
cT,\qquad c(T^2-bT-1),\qquad c(T^2+1),\qquad c\in K^\times,\ b\in K.
\]
For the exchanged pairs, the automorphism \(\theta\mapsto-1/\theta\) fixes \(u=\theta-\theta^{-1}\). The norms of \(-D(\theta)\) to its fixed field are respectively \(-c^2\) and \(-c^2(u-b)^2\). Neither can be a square because \(i\notin L\).

For the fixed pair \(\{i,-i\}\), put \(z=-c(\beta+1)\in K(\beta)\). If \(z\) is square in \(L=K(\beta)(\sqrt\beta)\), then \(z\) or \(z/\beta\) is square in \(K(\beta)\). Both have norm \(c^2(v+2)\) to \(K(v)\), whose norm to \(K\) is \(c^4\cdot48576\), nonsquare. Thus none of the three discriminants passes the necessary test.

### Exact controls

**A literal frozen lift.** Keep \(T_t=\gamma^{E+St}\), and set \(\lambda=T_0-T_0^{-1}\). The rational map
\[
\phi(U)=\frac{1+\lambda U^2}{1-\lambda U^2}
\]
has branch values \(\pm1\) and satisfies
\[
\phi\!\left(\frac{\gamma^{E/2}}{T_0+1}\right)=T_0.
\]
For another frozen index, a lift exists exactly when \(Z_t/Z_0\) is a rational square. Indeed, the preimage equation is \(U^2=T_t(Z_t/Z_0)/(T_t+1)^2\), and \(Z_t/Z_0\) is a rational 5-adic unit, so it is square in \(K\) exactly when it is square in \(\mathbb Q\). The exact return modulo \(197\) excludes \(t\equiv1,5\pmod7\). For \(t=3+7u\), the lift modulo \(197^2\) excludes every \(u\not\equiv74\pmod{197}\), by odd valuation of the ratio.

**A square test that passes.** Take
\[
D(T)=-367949(T^2+1)+2299102T.
\]
For \(s=\theta+\theta^{-1}\) and \(P(s)=s^3+2s^2+6426s-12148\), the replay checks
\[
-D(\theta)=\left(\frac{(\theta+1)P(s)}{10(s+2)}\right)^2.
\]
However, its conic has no \(K\)-point. At the split prime \(p=130267\), the leading coefficient \(A=-367949\) is a nonsquare unit and \(\Delta=B^2-4A^2\) has valuation one. The completed-square equation
\[
(2AT+BV)^2-4AY^2=\Delta V^2
\]
has even valuation on the nonzero left side and odd valuation on the right when \(V\ne0\). The case \(V=0\) forces all three coordinates to vanish.

A concrete next target is a non-antipodal \(D\) with both \(-D(\theta)\) square in \(L\) and \(D(1)\) square in \(K\). The latter gives a rational point on the nonsingular conic. The former then pairs the factors above \(F\) under Gaussian conjugation. All remaining divisor orders of \(W\) are even, and evaluation at \(T=1\), where \(W=5\), resolves the constant norm class. That would give a function-field chart. A frozen lift with integer norm coordinates would still need its own check.



Run `python3 verify.py` for the literal Pell lift controls and conic obstruction. The underlying frozen root field and the nine-positive, 47-negative, e=73 checker are in #2187. A branch-value exclusion is not a pointwise H91 norm obstruction, nor does the split-at-F square test alone give a parametrizable cover.
