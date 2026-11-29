**No translated torus power that hits even one target of the existing offset-4 progression can give a ninth uniform norm in \([0,44]\).** This holds in every degree and also for regular maps from products of one-dimensional rational torus torsors with a rational hit. The eight actual integer witnesses, all 47 negative gates, and the exact \(e=73\) residue remain on the original progression.

### All translated powers that hit the progression

Write \(T=\{Y+W\sqrt5:Y^2-5W^2=1\}\), \(\beta=9+4\sqrt5\), and
\[
t(P)=500(W/5)^4+180(W/5)^2.
\]
Let \(P_m=\beta^{R+Mk}\), with \(R,M\) fixed below. Consider a map \(Q\mapsto A Q^n\), \(A\in T(\mathbb Q)\), \(n\ge1\). Suppose there is a rational \(Q_0\) with \(t(AQ_0^n)=t(P_m)\) for some \(k\ge0\). Equality of targets gives equality of \(W^2\), so the hit is one of \(\pm P_m,\pm P_m^{-1}\). Sign and inversion preserve \(t\). After translating the source by \(Q_0\) and using these symmetries, the map is \(Q\mapsto P_m Q^n\).

The exact rational-function norm shifts are
\[
\begin{array}{c|l}
n\text{ odd}&0,4,5,17,18,26,29\\
n\text{ even}&0,4,5,16,17,18,26,29.
\end{array}
\]
For odd \(n\), taking the field norm along the degree-\(n\) map descends a Gaussian norm for \(f\) to one for \(f^n\), and the square \(f^{n-1}\) can be removed. For even \(n\), \(P_m\) is a rational square because \(R\) and \(M\) are even. The map therefore factors through the doubling identity that gives \(16\).

The new exclusion panel works **relative to \(P_m\)**. In each row choose \(p\equiv3\bmod4\), a signed torus point \(P\) modulo \(p^2\), and let \(j\) be the odd part of \(p-\left(\frac5p\right)\). The replay checks
\[
(P\beta^{-R})^j=1\bmod p,\qquad (\beta^M)^j=1\bmod p.
\]
Thus \(P P_m^{-1}\) has odd order modulo \(p^2\) for every \(k\), since the reduction kernel has exponent \(p\). It has a \(2^a\)-th root modulo \(p^2\) for every \(a\). That root has \(Y+1\) a unit, so \(s=W/(Y+1)\) gives a rational-parameter congruence class. If the row has \(v_p(t(P)+o)=1\), the pulled-back shift has that valuation throughout this class. Integer specializations in the class can avoid any finite set of poles of the proposed coordinates. This excludes a rational-function norm. The panel covers all 37 shifts outside the eight, and odd-degree descent handles the odd part of any \(n\).

**A genuine quartic control.** The map \(Q\mapsto\beta^R Q^4\) hits every original target by taking \(Q=\beta^{Mk/4}\). At the inert prime \(7\), \(\beta^R\equiv(0,2)\) has order four, while fourth powers reduce to \(\pm1\). Every rational norm-one point is \(7\)-integral, since a denominator would give a nonzero solution to \(Y^2-5W^2=0\bmod7\). Thus \(\beta^R\notin\pm T(\mathbb Q)^4\). The former \(t+7\) witness at the identity modulo \(7\) is outside this coset. The relative panel replaces it with \(t+7\equiv59\cdot9\bmod59^2\).

The result covers a pointed one-dimensional torus torsor by identifying it with its torus at the rational point. Over an algebraic closure a regular map to \(\mathbb G_m\) is a constant times a Laurent monomial. Descent forces every source torus with nonzero exponent to have the same quadratic splitting character as \(T\). For a product of such torsors, an integral unimodular change of coordinates reduces the monomial to one power with exponent the gcd of its exponents. Unused variables can be specialized at rational constants avoiding poles. This leaves open covers with additional zeros or poles on the open source, as well as isolated extra integer representations.

### Quadratic twists without a rational hit

There is also a restriction without the hit hypothesis. A rational translate \(Q\mapsto A Q^2\) preserves the uniform norm at \(16\) **if and only if** \(A\in\pm T(\mathbb Q)^2\).

For \(q=u/\bar u\) in the norm-one torus, the square class \(\delta(q)=[u\bar u]\) is well-defined and multiplicative, with kernel the torus squares. Away from \(q=-1\) it is represented by \((1+Y)/2\), and \(\delta(-1)=[-5]\). At the odd divisor \(1+5Z^2=0\) of \(t+16=4(1+5Z^2)(4+25Z^2)\), the residue field is \(E=\mathbb Q(\sqrt{-5},\sqrt{-6})\), with \(Y^2=-24\). It lacks \(i\), and
\[
(1-Y/4)^2=-(1+Y)/2.
\]
The translated lift adjoins a square root of \(\delta(A^{-1}q)\). For its residue fields to contain \(i\), the rational class \(\delta(A)\) must become square in \(E\). The possible classes are \(1,-5,-6,30\). A norm from \(\mathbb Q(\sqrt5)\) has even \(3\)-adic valuation, eliminating \(-6,30\). This leaves precisely the claimed translates, which preserve the norm by reparametrization and sign. The replay includes the strict control \(A=\beta\), whose quadratic translate fails at \(16\) modulo \(9\).


### Replay

Run `python translated_torus.py`. This classifies uniform identities, not extra integer values at isolated points.
