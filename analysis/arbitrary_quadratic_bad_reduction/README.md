**Every quadratic cover that could add a ninth uniform shift must have bad reduction at a specific prime.** The obstruction applies to arbitrary rational branch polynomials and to hits at any of the four half-parameters giving a literal target. It leaves a global square-class problem for branch polynomials with the required bad reduction.

The existing eight positive shifts, all 47 negatives, and \(2t+73\equiv17108403\bmod4259^2\) are unchanged.

### Exact divisor test

Use the half-power parameter \(s\) on the offset-4 auxiliary conic. Put
\[
N=4s(1+5s^2),\qquad H=5(1-5s^2)^2,\qquad
f_o(s)=500(N/H)^4+180(N/H)^2+o.
\]
A quadratic rational cover is described by \(u^2=D(s)\), where \(D\) is a rational polynomial of degree at most two with nonzero binary discriminant. A linear polynomial includes the case with a branch at infinity.

Let \(h\) be an odd-multiplicity irreducible factor of the numerator of \(f_o\), let \(\theta\) be a root, and suppose \(E=\mathbb Q(\theta)\) lacks \(i\). The exact test at this divisor is
\[
\boxed{\quad D(\theta)=0\quad\text{or}\quad -D(\theta)\in E^{\times2}.\quad}
\]
The first case doubles the order by ramification. Otherwise the order stays odd, and each lifted residue field must contain \(i\). A split lift leaves copies of \(E\), while a nonsplit lift introduces \(i\) exactly when its square class is \(-1\).

At a rational hit the source conic is rational. These tests at all odd divisors are then sufficient **together with the scalar test** that the nonzero value at the hit is a rational sum of two squares. Indeed, pairing conjugate factors on the rational source leaves a rational constant, whose norm status is determined by that value. Here the scalar test concerns the actual integer \(t+o\), which remains unresolved for the nine shifts below.

### Forced bad reduction

Write \(D=\mu(a s^2+bs+c)\) up to rational squares, with primitive integer coefficients and signed squarefree \(\mu\). The exponent in the fourth column is a **lower bound** on \(v_p(b^2-4ac)\). In the rows marked \(2\), this valuation must also be even.

| Shift \(o\) | Forced prime \(p\) | Surviving reduced forms up to square scale | Minimum exponent | Possible prime support of \(\mu\) |
|---:|---:|---:|---:|---|
| 2 | 11 | 2 | 2 | \(2,5,71\) |
| 7 | 109 | 110 | 1 | \(2,5,23\) |
| 9 | 7 | 12 | 1 | \(2,3,5\) |
| 10 | 11 | 2 | 2 | \(2,5,31\) |
| 14 | 43 | 4 | 2 | \(2,5,11\) |
| 19 | 83 | 4 | 2 | \(2,5,7\) |
| 23 | 7 | 12 | 1 | \(2,5,17\) |
| 25 | 19 | 24 | 1 | \(2,5,11\) |
| 35 | 11 | 2 | 2 | \(2,5,47\) |

The other 28 missing shifts fail at the literal targets themselves.

For the content bound, take any simple residual factor \(g\) of \(h\bmod p\). It gives a root in an unramified local extension. If \(p\mid\mu\), odd valuation can be avoided there only if \(g\) divides the primitive branch polynomial modulo \(p\). Simple factors of total degree greater than two therefore rule out \(p\mid\mu\). The replay first bounds the exceptional primes by leading coefficients and discriminants, then tests simple factors at those primes too.

For the table, the content valuation is even at the chosen prime and can be removed by a square. For each simple \(g\), the finite-field norm of \(-D\) at its root must be square or zero. The replay tests this resultant condition alongside square-or-zero evaluation at the literal hit. It includes the reductions of all four possibilities \(\pm s_0,\pm1/(5s_0)\). **Every survivor has rank one modulo \(p\).** In the exponent-two rows its nonzero diagonal coefficient is nonsquare. Completing the square at the hit expresses the discriminant, up to a unit square, as a norm from the unramified quadratic extension. Its valuation is even.

These are necessary conditions on arbitrary branch polynomials. In particular, a polynomial with good reduction at the indicated prime cannot add that shift.

### Why a finite field-local panel leaves a global question

Fix a literal half-parameter \(h_0\). For any prescribed finite set of primes, the nondegenerate conic
\[
u^2=\varepsilon^2-(s-h_0)^2
\]
has the rational hit \((h_0,\varepsilon)\). Choosing nonzero rational \(\varepsilon\) sufficiently divisible at those primes makes
\[
-D(\theta)=(\theta-h_0)^2
\left(1-\frac{\varepsilon^2}{(\theta-h_0)^2}\right)
\]
square in every tested completion of every divisor field. This follows from Hensel lifting near \(1\). The construction passes the finite divisor tests and the rational hit. It supplies neither the global square roots nor the literal scalar norm.

A strict same-hit control is \(D=77^2-56(s-h_0)^2\) for shift \(2\). It passes every divisor completion at \(11\) and has a rational hit. At \(7\) it has odd content, and the shift has eight simple quadratic residual factors. Thus the global norm fails even though there is no rational residual root at \(7\) to detect it by the earlier rational-point test.


### Replay

Run `python -B quadratic_branch_bad_reduction.py`. This published scope is limited to the mathematical hypotheses above.
