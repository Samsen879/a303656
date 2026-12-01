# Signed early-only projection: genuine opposite single-row controls

The original determinant-six gap-24 two phases have native single-row early-only coefficients of order at least 1/log v in each sign. Negative witnesses obstruct uniform row-by-row little-o for every nonempty early cut; the positive existence statement is for the fixed cut J=1. This does not obstruct cancellation across physical rows or imply the unresolved full-window Boolean estimate.

## Native obstruction to a rowwise bound

In each phase there are infinitely many actual targets \(X=m\) on non-axial rows in that strip, with
\[
\mathscr L(z_{\rm early},t_{\rm late})-\mathscr L(t)
\le -c/\log v
\]
for **every** early cut \(J\ge1\). To construct them, take \(k\equiv1\bmod1080\) and use the determinant-six row
\[
j=(u k^4-3)/5,\qquad a=u+j,\qquad c=10+2k^4,\qquad b=2k^4,
\]
with \(u=10k+o(k)\) in the appropriate phase class modulo \(1080\). Then
\[
ab-jc=6,\quad
m=(a-b)^2+(j+c)^2,\quad m+24=(a+b)^2+(j-c)^2.
\]
Here \(m\sim8k^{10}\), \(R_m\sim8k^8\), and the top direction tends to the diagonal.

Choose fifteen split primes between \(k^{5.4\beta}\) and \(k^{5.5\beta}\). Each has a root of \(m(u)\) in the free parameter \(u\). In the non-isotropic case this follows from the split factorization of the quadratic norm, and in the isotropic case the determinant makes it linear and nonconstant. CRT fits the requirements in \(u=10k+O(k^{0.96})\), since \(82.5\beta<0.96\). All fifteen primes belong to the actual top bin. The top factor \(U_0-V_0\) decreases when a hit is added and is already \(-7/8192\) at fifteen weights equal to \(1/2\). All other \(U_j\) are nonnegative, and the remaining single-\(V_j\) terms are subtracted. Hence the partly physical polynomial is nonpositive, while \(\mathscr L(t)\gg1/\log v\).

For the fixed cut \(J=1\), the same native family also gives positive controls. Avoid the entire top bin by a union bound in the free parameter \(u\): the total root density is at most \(\log2+o(1)<1\) and the number of primes is \(o(k^{0.96})\). Then \(z_p=0\) in the top bin, and the exact bin factorization gives a positive coefficient \(\gg1/\log v\).

On each constructed row the other lattice points are at distance \(\gg X\ell^2\) from the target for nonzero row shift \(\ell\). Thus for every \(Z\in[m-3H/4,m-H/4]\) the paired smoothed **single-row** sum has the indicated sign and magnitude \(\gg1/\log v\). At the literal starts \(m-H\) and \(m\), the sharp window respectively includes and excludes the target. This obstructs a uniform rowwise little-\(o\) estimate and cancellation from the two endpoints alone. It leaves cancellation across rows open.


## Exact replay

Run python3 verify.py. It checks both Gaussian norm identities, both original mod-216 phases, the actual Brun coefficients and bins, the top-norm Euler correction, the nonaxial critical-depth strip and the inclusion/exclusion at the two literal endpoints. The extra modular graph identities in the verifier are exact local identities only. This draft does not claim a completed global signed estimate.
