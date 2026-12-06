# Exact third-digit Smith transport and finite-depth gate degree

**The third fixed-parent digit has an exact gate of degree at most four.** Its quartic coefficients come entirely from feedback through Smith pivots of valuation \(r-1\). A genuine source cubic enters this layer only at \(r=2\). I verified a quadratic source whose two low rows have identical first corrections, yet whose second corrections give a quartic gate. At \(p=5\), no one-variable cubic system can reproduce that gate’s accepted digits while preserving the two earlier gates and the original-coordinate weight.

### Third-digit normal form

Let \(p\) be odd, \(r\ge2\), and fix a parent \(x\bmod p^r\) of \(F\in\mathbb Z_{(p)}[X]^m\). Assume \(F(x)\equiv0\bmod p^r\). Choose integral lifts of an old Smith frame \(UJV\equiv D_0\bmod p^r\), with nonzero pivots \(d_i=p^{a_i}\), \(a_i<r\). Here \(J,Q,C\) are the linear, quadratic, and cubic Hasse terms at \(x\). Put
\[
c=UF(x)/p^r,\qquad
T=(UJV-D_0)/p^r,\qquad
q(z)=UQ(Vz),\qquad S(z)=Tz+q(z).
\]
The source precisions for \(p^{2r+3}\) are \(F(x)\bmod p^{2r+3}\), \(J\bmod p^{r+3}\), \(Q\bmod p^3\), and \(C\bmod p\) when \(r=2\). In the normalized equations, the source cubic has factor \(p^{2r}\), which survives modulo \(p^{r+3}\) exactly at \(r=2\).

Require \(d_i\mid c_i\) in the low rows and \(p^r\mid c_i\) in the high rows. Write \(\ell(s)=((-c_i/d_i)_{\rm low},s)\) for the affine section in the free variables. Let \(P_j\) select the low rows with \(r-a_i=j\) and place them in their corresponding variable positions, with zeros elsewhere. Then
\[
\sigma=-P_1S(\ell)\pmod{p^2},\qquad
\tau=-P_1DS(\ell)\sigma-P_2S(\ell)\pmod p.
\]
The low coordinates are \(\ell_{\rm low}+p\sigma_{\rm low}+p^2\tau_{\rm low}\bmod p^3\). The exact high gate is
\[
\boxed{
G_3=
c_H/p^r+S_H(\ell)+p\,DS_H(\ell)\sigma
+p^2\!\left(DS_H(\ell)\tau+q_H(\sigma)
+\mathbf 1_{r=2}\,UC(V\ell)_H\right)
\pmod{p^3}.}
\]

To see the low correction, divide each low equation by \(d_i\). Its nonlinear term has factor \(p^{r-a_i}\). Modulo \(p^3\), rows of valuation \(r-1\) need the constant and first-order terms of \(S\), rows of valuation \(r-2\) need its constant term, and the other rows require no correction. Taylor expansion of the high equations then gives the displayed formula.

**Exact degree test.** Let \(\iota s=(0,s)\), and let \(B_q\) denote the polarization of \(q\). Over \(\mathbf F_p\), define
\[
\sigma_2=-P_1q(\iota s),\qquad
\tau_3=-P_1B_q(\iota s,\sigma_2).
\]
The quartic coefficient of \(G_3\), after removing its factor \(p^2\), is exactly
\[
B_{q_H}(\iota s,\tau_3)+q_H(\sigma_2).
\]
Its vanishing is equivalent to formal degree at most three in the fixed free coordinates. In particular, degree at most three follows when \(P_1=0\). A nonzero quartic survives invertible affine changes of the free coordinates and constant invertible output mixing. This coefficient criterion also applies at \(p=3\), where agreement as field functions can conceal degree.

**Exact weight and carry.** With \(d\) free variables, each accepted \(s\bmod p^3\) contributes
\[
W=p^{\,\sum_i a_i+rd}
\]
original-coordinate roots. Each low equation fixes its coordinate modulo \(p^{r+3-a_i}\), leaving \(p^{a_i}\) choices. Each free coordinate has \(p^r\) choices above its fixed three digits. For an accepted \(s_2\bmod p^2\), the next digit satisfies
\[
D\bar G_3(\bar s_2)\eta=-G_3(\widetilde s_2)/p^2\pmod p.
\]
Thus its contribution is zero or \(W p^{d-\operatorname{rank}D\bar G_3(\bar s_2)}\). The right-hand side uses the integer carry at the chosen representative.

### A genuine quartic and an independent cubic control

Fix \(X,Z,Y\equiv0\bmod p^r\) and use the quadratic source
\[
F=\left(p^{r-1}X+Y^2+XY,\quad p^{r-1}Z+Y^2,\quad (X-Z)Y-p^{2r+2}\right).
\]
Writing \(Y=p^rs\), the first two equations give
\[
X/p^r=-\frac{ps^2}{1+ps},\qquad Z/p^r=-ps^2
\]
at their required precisions. Their first corrections are equal. Their difference starts with \(p^2s^3\), and the high gate is \(p^2(s^4-1)\bmod p^3\). Here \(q_H(\sigma)=0\), so the quartic comes entirely from the second low-coordinate correction.

Both earlier gates accept all digits. At \(p=5\) the third layer accepts exactly four first digits. Any one-variable replacement of degree at most three that accepts all residues at the preceding layer has every coefficient divisible by \(p^2\), by interpolation at \(0,1,2,3\bmod p^2\). After dividing, a polynomial of degree at most three over \(\mathbf F_5\) vanishing on four points vanishes everywhere. This rules out a replacement of that degree with the same earlier gates and uniform weight. The exact third-layer original count here is
\[
\gcd(4,p-1)\,p^{3r}.
\]

The independent mixed control uses
\[
\left(p^{r-2}X+Y^2,\quad p^{r-1}Z+Y^2+ZY,\quad ZY+Z^2+XY+Y^3\right).
\]
It gives the gate \(-ps^3+p^2(2s^4-s^3+\mathbf1_{r=2}s^3)\bmod p^3\). The \(r-2\) pivot contributes the negative cubic at the third digit, and the actual source \(Y^3\) cancels it at \(r=2\).

### Finite-depth extension

The same implicit solve works for any finite number \(k\) of digits above \(p^{2r}\). Set \(b=\min_i(r-a_i)\), or \(b=r\) if there are no low pivots. At fixed free coordinates, the low update is a contraction by \(p^b\). Iteration from the affine section gives the low graph modulo \(p^k\), and the high gate still has weight \(W\) per passing residue modulo \(p^k\).

There is a coefficient bound
\[
\deg G_k\le 2+\left\lfloor\frac{k-1}{b}\right\rfloor.
\]
Indeed, each degree-\(j\) source term in the normalized \(S\) has coefficient valuation at least \(b(j-2)\). Substitution in a low update preserves the condition \(\nu_p(\text{coefficient})\ge b(\deg-1)\), because the update supplies another \(p^b\). High substitution then gives \(\nu_p(\text{coefficient})\ge b(\deg-2)\). The bound is sharp for the formal gate in prescribed free coordinates: the source \((p^{r-b}X+Y^2+XY,\;Y^2+XY)\) gives \(s^2/(1+p^b s)\), whose truncated geometric expansion attains it.

### Reproducible checks

I ran the following standard-library replay at \(p=3,5\) and \(r=2,3,4\). It solves the two original low equations, checks the raw high residual, and compares it with the third-digit formula at every free residue. For \(r=2\), the quartic counts across the three levels are \((243,729,1458)\) at \(p=3\) and \((3125,15625,62500)\) at \(p=5\).

Root replay also verifies p=7 and includes the actual truncated inverse from the sharp finite-depth example for multiple depths. Run `python3 -B verify_third.py`.

For the finite-depth result, the two source types coincide in a single scaled expression: after writing \(x+p^rVz\), multiply by \(U\), divide by \(p^r\), and write \(c+D_0z+p^r S_{\rm full}(z)\). For every coefficient of degree \(j\ge2\) in \(S_{\rm full}\), its valuation is at least \(r(j-2)\). If all coefficients of a substituted coordinate of degree \(t\) have valuation at least \(b(t-1)\), a monomial-product expansion gives the asserted \(b(\deg-2)\) bound even with affine translations. Multiplying by the low prefactor \(p^{r-a_i}\) recovers \(b(\deg-1)\), and iterating converges modulo the fixed \(p^k\). The valuation floor is a statement about a polynomial in the prescribed formal free coordinates, not the least possible function degree on the old zero set.

There is no general solution of the resulting gate equations and no claim about unrestricted coordinate changes or integer realizability.
