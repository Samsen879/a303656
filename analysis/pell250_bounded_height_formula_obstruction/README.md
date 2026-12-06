**The fixed slope \(\rho=2/79\) passes both local tests on the protected subsequence \(k\equiv47\pmod{79^2}\). An effective finite-degree obstruction nevertheless rules out bounded-height rational coordinate formulas there, including formulas with denominators that vary along the Pell orbit.** No tenth positive was certified.

### A fixed nonintegral slope with exact local lifts

Use the unchanged Pell-250 coordinates at exponent \(2(R+Mk)\), with \(U=Z/3\). Put \(F=225(1+30U^2)=3Y^2+222\) and \(G=45(1+150U^2)=3Y^2+42\). The weighted chart asks for
\[
x^2+y^2=F,\qquad (\rho x)^2+z^2=G.
\]
On the stated subsequence, \(1+30U^2\equiv8\cdot79^2\pmod{79^3}\). At \(79\), take \(x=79\cdot4\). The normalized first row has residues \(4^2+58^2\equiv62\), and the second has \(8^2+54^2\equiv57\). Both remaining square roots are units, so both lift. At \(2\), take \(x^2=F\) and \(y=0\). Then \(G-\rho^2F\equiv1\pmod8\), giving the second square root. These are solutions at the two specified places.

### Pointwise obstruction for rational formulas with denominators

Let \(s=Y+5\sqrt{10}Z\), so \(Y=(s+s^{-1})/2\), and let \(K=\mathbb Q(\sqrt{10})\). Suppose the first row is evaluated from
\[
x=P(s)/D(s),\qquad y=Q(s)/D(s),
\]
where \(P,Q,D\) are Laurent polynomials supported on \([-d,d]\), \(D(s)\ne0\), and each coefficient is \(a+b\sqrt{10}\) with integers \(|a|,|b|\le H\). **The polynomials may be chosen afresh at every index.** Then a necessary condition is
\[
s\le 1+\bigl(22700(2d+1)H^2\bigr)^2.
\]

To prove this, the cleared equation is the vanishing at \(s\) of
\[
E(S)=4(P(S)^2+Q(S)^2)-(3S^2+894+3S^{-2})D(S)^2.
\]
This Laurent polynomial cannot be identically zero. The function \(3Y^2+222\) has simple zeros where \(S^4+298S^2+1=0\). At each corresponding place over \(K\), the residue field is
\[
\mathbb Q(\sqrt{10},\sqrt{-74},\sqrt{-3}).
\]
Indeed \((S+S^{-1})/2=\sqrt{-74}\) up to sign, and \((S-S^{-1})/2=5\sqrt{-3}\) up to sign. The field does not contain \(i\): the primes \(5,37,3\) distinguish the three generating square classes, so no product of them represents \(-1\). At a place with this residue field, a sum of two squares has even valuation, including when its coordinates have poles. A simple zero of \(F\) therefore rules out the rational-function identity.

Each coefficient of \(E\) is an algebraic integer and has absolute value at most \(B=22700(2d+1)H^2\) in either real embedding. Its leading nonzero coefficient has absolute value at least \(1/B\), by taking its field norm. For \(s>1+B^2\), the entire lower-degree tail is smaller than that leading term by a geometric-series bound. Hence \(E(s)\ne0\), as claimed.

This excludes every fixed degree-and-height class beyond an explicit index, with **no restriction on denominator roots or on the slope**. For example, \(d,H\le 2^R\) already gives exclusion at every frozen index, since \(s>2^{50(R+Mk)}\). Larger coefficient heights and unrestricted coordinate pairs remain open.

I reran the complete 47-negative verifier on the unchanged progression. The standalone replay below checks the subsequence, both local lifts, the obstruction constants, and the exact \(e=73\) residue. No GitHub writes were made.


Run `python -I -S check.py`. The standalone file checks the two-place construction and e=73. The remaining negative gates are inherited unchanged from the complete fixed progression verifier in [#841](https://github.com/Samsen879/a303656/pull/841). The algebraic obstruction is for finite degree and coefficient height, not nonexistence of unrestricted integer norm coordinates.
