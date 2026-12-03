# Divisor compression in the genuine transverse displacement hyperbola

Use the original unselected Gap-24 phases \(73,181\bmod216\), literal real \(H=CX^{2/3}\) windows, and start intervals \(J\subset[X/3,X]\) of length \(\Delta\ge C_BX^{5/6+b}L^{46/3}\), with \(L=1+\log X,\ \beta/2<b<\beta<1/87\). The weights and split-anchor labels are the original ones. Use genuinely transverse macroscopic rows, with \(|u_2/Q_2-u_1/Q_1|>X^{-1/5}\) and \(c_*\sqrt X\le\|s_i\|\le\sqrt X\); \(s_i\) is the native canonical half-determinant origin. We work on the large primitive displacement remainder \(\|p\|>X^{1/4}\) and \(\ell\ne0\). The original \(M\asymp X^{1/6}\) consecutive quotient bands and all literal endpoint supports may be kept as further masks.

Write \(\rho_i=(Q_i,u_i)\), \(\rho_2-\rho_1=g p\) for \(g>0\) and primitive \(p\), and use the integer data of the original transverse hyperbola:
\[
 d=\det(\rho_1,p),\quad E=\det(p,s_1),\quad
 \ell=\det(p,s_2-s_1),\quad
 (x+g)(E+\ell)\equiv3\bmod |d|,\quad xE\equiv3\bmod |d|.
\]
Write \(T=g\ell\) for the integer displacement determinant and \(K_\times=g|d|\) for the absolute top determinant. For fixed source, \(g,\ell\), and \(|d|\le D\) with \(g\) and \(D\) in their original ranges, the number of possible live labelled partners is
\[
 \ll_\varepsilon X^\varepsilon(1+\sqrt{D/g}).
 \tag{1}
\]
The estimate uses a short lattice projection and a divisor count. It is uniform in the original physical start and does not grow with the size of \(\ell\). It pays narrow blocks of nonzero determinant values even when the primitive displacements are macroscopic.

## 1. Original skew projection and compression

Multiplying the two original congruences gives the necessary integer condition
\[
 d\mid gE(E+\ell)+3\ell .
 \tag{2}
\]
In fact multiply the first congruence by \(E\) and use \(xE\equiv3\). There is no division modulo \(d\) in (2).

Fix the source and set \(A=\|\rho_1\|^2\), \(r=(\rho_1\cdot s_1)/A\). Expanding the primitive displacement in the determinant-3 source basis gives \(3p=E\rho_1+d s_1\). Projection on \(\rho_1\) shows
\[
 |E+rd|=3|\rho_1\cdot p|/A\ll 1/g .
 \tag{3}
\]
Here the physical top lengths are \(\asymp\sqrt X\) and \(g\|p\|=\|\rho_2-\rho_1\|\ll\sqrt X\). In particular the constant in (3) is uniform in both original real endpoints. This is distinct from a bound on either coordinate \(E\) or \(d\) separately.

Take an integer \(B\asymp\sqrt{gD}\), \(B\ge1\). Ordinary one-dimensional Dirichlet approximation provides \(1\le v\le B\) and an integer \(u\) with \(|vr-u|\le1/B\). Put \(z=vE+ud\). By (3), \(|z|\ll 1+\sqrt{D/g}\). After multiplying (2) by \(v^2\), it becomes the necessary condition
\[
 d\mid P(z),\qquad P(z)=g z(z+v\ell)+3v^2\ell.
 \tag{4}
\]
This multiplication need not preserve equivalence. The only use of (4) is for an upper bound, so divisibility does not rely on \(v\) being a unit modulo \(d\).

The quadratic \(P\) cannot vanish at a real integer \(z\) in this native nonzero-displacement-determinant sector. Its discriminant is \(v^2T(T-12)\). If it were an integer square, then \(T(T-12)\) would be an integer square as well, since a rational square root of an integer is integral. The factorization \((T-6-w)(T-6+w)=36\) shows that the only such integer \(T\)'s are \(-4,0,12,16\). On the original pool \(g\) is divisible by \(1080\), since both top coordinates use the same class modulo \(1080\). Hence \(T=g\ell\ne0\) excludes all four exceptions. This is where the actual native top class supplies a decisive arithmetic exclusion.

All variables in (4) are polynomially bounded in \(X\): \(g\ll\sqrt X\), \(D\ll X/g\) can be imposed from the top determinant, \(v\ll\sqrt X\), and \(|\ell|\ll X/g\) follows from the actual origin lengths. Thus each \(z\) has \(O_\varepsilon(X^\varepsilon)\) signed divisors \(d\). For each \(d,z\), \(E=(z-ud)/v\) is fixed, hence \(p\) and the partner top are fixed. The original fixed-top macroscopic chart has boundedly many translate integers, hence boundedly many candidate bottoms, regardless of a possible bottom-norm tangent. Each has \(O_b(1)\) true labels. This proves (1), with the actual phase, anchor and endpoint tests allowed on all candidates. There is no division of an approximate congruence, and no count of a zero polynomial value.

## 2. Dyadic and mixed-mean consequences

On \(K_\times\asymp Q_*\) and \(g\asymp G\), (1) is \(O_\varepsilon(X^\varepsilon(1+\sqrt{Q_*}/G))\) per fixed \(g,\ell\). For a specified nonzero integer \(T\), sum only over \(g\mid T\). The number and reciprocal sum of these divisors are \(O_\varepsilon(X^\varepsilon)\). Thus the degree at one \(T\) is \(O_\varepsilon(X^\varepsilon\sqrt{Q_*})\) after absorbing fixed powers into \(\varepsilon\). This gives a concrete dyadic criterion. If a common allowed menu contains \(U\) nonzero determinant values, the degree in one such top-determinant shell is
\[
 B_T\ll_\varepsilon X^\varepsilon U\sqrt{Q_*}.
 \tag{5}
\]
Alternatively on \(g\asymp G,\ K_\times\asymp Q_*\), a common interval of at most \(U\) possible \(\ell\)'s gives \(O_\varepsilon(X^\varepsilon U\sqrt{Q_*})\), since there are \(O(G)\) choices of \(g\) and \(G\ll\sqrt{Q_*}\). For this second form, \(G\ll\sqrt{Q_*}\) follows on the genuinely transverse large-\(\|p\|\) region: \(Q_*\gg X^{4/5}\) and \(g\ll X^{1/4}\).

Under reversal both \(k\) and \(s_2-s_1\) change sign, so \(T\) is unchanged, \(g\) unchanged, \(\ell\) unchanged and \(|d|\) unchanged. Thus (5) gives a degree in both directions, even for a common measurable menu depending on the real start. Keep the original masks and use \(2w_iw_j\le w_i^2+w_j^2\), with bounded absolute adverse coefficients and the original squared-weight mean \(O(H/L^3)\). In this sector the absolute mixed mean is
\[
 \ll_\varepsilon U\sqrt{Q_*}\,X^\varepsilon H/L^3.
 \tag{6}
\]
The exact real support is \(J\cap[m-H,m)\cap[a_0+H,\infty)\) throughout. Summing dyadic \(Q_*\) up to \(O(X)\) yields \(O_\varepsilon(\mu^2 U X^{-1/6+\varepsilon}L)\), where \(\mu=H/L^2\). Consequently any common block with \(U\le X^{1/6-\delta}\) is negligible in absolute mixed mass. Its part of the actual same-phase triangular term at \(M\asymp X^{1/6}\), followed by the existing Cauchy factor \(\eta=X^{-1/9+\varepsilon}L\), is negligible for \(U\le X^{1/9-\delta}\). Indeed the off-diagonal triangular multiplicity costs at most \(M\) on (6), so the normalized squared Cauchy charge is \(O_\varepsilon(U X^{-1/9+\varepsilon}L^2)\). No near-direction or small-\(\|p\|\) saving is used here.

This is a narrow **displacement-determinant** criterion, not a bound for the full consecutive quotient family. The latter allows many more \(T\)'s. Summing (5) over that unrestricted trace menu does not close the large-primitive transverse correlation.

## 3. Original fixed and growing determinant controls

The exact replay uses two pinned native macroscopic pencil families. For the first, the three original rows \((73,0),(181,0),(181,3)\) have \(\rho_i=\rho_{i,0}+6t h_i,\ s_i=s_{i,0}+t h_i\) with a common positive \(t\). Their transverse pair determinants are **fixed nonzero integers**: since \(6s_i=\rho_i+h_i\),
\[
 \det(\rho_2-\rho_1,s_2-s_1)=\det(\rho_{2,0}-\rho_{1,0},h_2-h_1)/6 .
\]
Their top displacement has bounded gcd and primitive length \(\asymp\sqrt X\). This tests (3)–(4) in the genuinely transverse large-primitive fixed-determinant sector, with no small-origin restoration.

The second family uses the earlier native opposite-sign pencil, with one row at \(t\) and the adverse row at \(-t\); the same leading norm permits the true shared start. Its determinant is an affine function with nonzero coefficient of \(t\), by the same identity, and is \(\asymp \sqrt X\) in the genuine window. It is therefore not admitted by a fixed menu centered on the constant determinants in the first construction. Both controls keep the true anchor hits, exact original Brun weights and adverse coefficients, both endpoints and unselected physical rows. The control marks the scope of the bound and does not assert a failure of a stronger bound on the full residual.

## Replay

Place the pinned #3410, #3386 and #3366 verifiers in their named adjacent directories, then run `python3 -I -B verify.py`. The standard-library replay pins both earlier native fixtures by SHA-256. It checks the exact skew lattice compression and divisibility, nonzero discriminant condition on native data, fixed versus growing determinant, macroscopic origins and large primitive displacement, true labeled anchors, both phases and both endpoint atoms.

- [Original transverse congruence and triangle normalization](https://github.com/Samsen879/a303656/blob/cffaf89c089b2ab6c04b8c4700089500896ad97b/analysis/a303656-gap24-transverse-displacement-jacobian/PROOF.md), SHA-256 640872d79b10228e038873a67983298a0bda0307956b08c48ee65d0c0c4c633b.
- [Original squared-weight mean and physical windows](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 9dcef312cd1d38f45789d889dba249ad27c2815713a4f4c9687f0196840d28c2.
