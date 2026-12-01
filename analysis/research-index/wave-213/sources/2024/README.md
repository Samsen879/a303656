# Force a global two-square denominator for rational ordinate supports

**The literal curve forces the coefficient denominator of every rational support with an ordinate to be a sum of two integer squares.** This is an all-prime restriction. In particular, a single inert prime to odd exponent in the denominator excludes the support, even when every prime in the signed panel passes. The only inert prime dividing the leading coefficient of the literal sextic is \(863\), and the denominator restriction holds there too.

There is a second global restriction on the integer numerator evaluated at \(t\). Neither result decides the original \(T\) or \(C\), which remain **UNKNOWN**.

### Two global norm restrictions

Let \(S\in\mathbb Q[X]\) be monic and separable, coprime to the literal \(H=(t-X)G(X)J(X-t)\), and suppose \(H\) is square in \(\mathbb Q[X]/S\). Write \(P=DS\), where \(D>0\) is the least positive integer clearing the coefficients. Then:

1. **\(D\) is a sum of two integer squares.**
2. Let \(M\) be \(G(t)J(0)\) with all factors of \(3\) and \(7\) removed. Then **\(P(t)>0\)**, and the part of \(P(t)\) coprime to \(M\) is a sum of two integer squares. This part can be extracted by repeated gcd with \(M\), without factoring \(M\).

For the first statement, the \(p\)-adic exponent of \(D\) is the sum of the depths of the nonintegral roots. This follows from multiplicativity of coefficient content, or by taking the constant term of the factor containing only negative-valuation roots. A component with residue degree \(f\) contributes \(f\) times the absolute integer-normalized valuation of its root.

If \(p\equiv3\bmod4\) and \(J_6\) is a unit, the ordinate at a nonintegral root \(\alpha\) has the square class of \(-J_6\alpha^{34}\), hence that of \(-1\). It requires even residue degree, making the denominator contribution even. The literal factorization is
\[
\sqrt{J_6}=4\cdot673\cdot863\cdot694635737\cdot45456921049.
\]
Only \(863\) is inert. At \(863\), \(v_p(J_6)=2\) and the coefficient of \(X^5\) in \(J(X-t)\) is a unit. Put \(a=-v_p(\alpha)>0\). For \(a<2\), that fifth-degree term dominates and \(v_p(H(\alpha))=-33a\). An ordinate forces the integer-normalized valuation of \(\alpha\) even. For \(a=2\), the denominator contribution is even directly. For \(a>2\), the sixth-degree term dominates and the square class is again \(-1\). Thus every inert prime occurs to even exponent in \(D\).

For the second statement, at an inert prime outside \(G(t)J(0)\), an integral support root reducing to \(t\) sees \(H\) as \(X-t\) times a unit. Its distance valuation is therefore even. Other integral roots contribute zero valuation to \(S(t)\), and the nonintegral contributions have even parity by the denominator argument.

At the two additional primes \(3,7\), put \(a=v_p(\alpha-t)>0\). The literal depths \(2,8/3,8\) give even integer-normalized distance valuation at the ties. For \(2<a<8/3\) and \(a>8\), the ordinate valuation has respectively the parity of \(5v(\alpha-t)\) and \(v(\alpha-t)\) in the integer normalization. For \(0<a<2\) and \(8/3<a<8\), its normalized square class has a nonsquare base-field unit, forcing even residue degree. The replay checks the coefficients for both primes. Thus \(v_p(P(t))\) is even there too. Finally, \(H(x)<0\) for every real \(x>t\), since \(G(x)>0\) there and \(J(x-t)>0\). Every real support root is below \(t\), and complex pairs contribute positively to \(S(t)\). This proves \(P(t)>0\) and the two-squares claim.

### What no finite panel can certify

Fix any finite panel with a nonempty open set of compatible local supports, including a fixed common sextic sign if desired. Choose an inert prime \(r\) outside the panel. CRT on the integer numerator can preserve all the local neighborhoods while imposing an exact denominator exponent \(v_r(D)=1\): include \(r\) once in \(D\), and make the numerator’s constant coefficient a unit at \(r\). A separate prime can impose Eisenstein irreducibility. Even a nonempty open real condition can be preserved by allowing a growing denominator power at a fresh split prime, which makes the real coefficient grid arbitrarily fine. The resulting supports pass the finite panel and fail the global denominator condition.

The controls below make that distinction literal. Both pass the same positive signed tests and ordinates at \(23,31,47\), with four outer roots at each prime. Their exact denominators are \(D_0=23^6 31^6 47^6\) and \(3D_0\). The second support cannot have a rational ordinate, since its denominator has odd valuation at \(3\).


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. All-prime denominator norm obstruction, including the exceptional inert prime 863. Also proves positivity of P(t) and the two-square condition after removing specified bad primes. Exact rational finite-panel controls distinguish a valid denominator norm from an unobserved odd inert denominator. No global T/C solution.
