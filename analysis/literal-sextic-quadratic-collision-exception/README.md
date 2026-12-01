At \(p=39929\), the exceptional slope \(d\equiv38755\) is **excluded for the full affine supports**. Its three roots in the collision disk can all have nonzero square ordinates, but each support has a separate simple root with nonsquare ordinate. I verified both outcomes for the same residue sector. The earlier 19,964 passing simple slopes still certify only the two clustered roots. Literal \(C\) and global \(T\) remain **UNKNOWN**.

### An all-depth criterion for a double numerator root

Use the corrected pair \(N=A+sB\), \(E=\bar D=z\bar B-s\bar A\), satisfying \(\bar A N+B E=J\). Suppose at an odd split place that the roots \(0,r,r_g\) of \(z,J,g\) are distinct modulo \(p^2\) and all reduce to zero modulo \(p\). Assume \(J\) and \(g\) have simple roots there, \(\bar A(r)/B(r)\) has valuation one, \(E\) has one simple root in the disk, and \(N\) has a residual root of multiplicity exactly two. Work off the shared branch \(N(r)=E(r)=0\).

The denominator root \(z_E\) satisfies
\[
v_p(z_E-r)=1+v_p(N(r)),\qquad
v_p(h(z_E))=3+v_p(N(r)).
\]
The second equality uses \(v_p(z_E-r)\ge2\), so \(z_E\) and \(g(z_E)\) each have valuation one. Thus a square denominator ordinate requires **odd** \(v_p(N(r))\).

If \(v_p(N(0))=1\), both numerator roots have valuation \(1/2\). Their quadratic extension is ramified, and \(h\) has normalized valuation 3 there, ruling them out. Otherwise the two roots have valuation at least one, and their scaled residues are the roots of the quadratic reduction of \(N(pu)/p^2\). Write \(\rho=r/p\bmod p\) and \(\sigma=r_g/p\bmod p\).

- If neither scaled root is \(\rho\), then \(v_p(N(r))=2\).
- If both are \(\rho\), the product of their ordinates has valuation \(4+v_p(N(r))\). Square ordinates make this product a square by taking the quadratic norm, again forcing even \(v_p(N(r))\).
- Consequently exactly one scaled root is \(\rho\). The two residues are distinct, so both roots lift rationally. The other scaled root must be \(0\) or \(\sigma\), since every other residue would give ordinate valuation 3.

This exhausts the quadratic collision disk, including ramified and unramified quadratic clusters. If the other residue is \(u\in\{0,\sigma\}\), the quotient of the denominator ordinate by the numerator ordinate near \(r\) has valuation two. Its unit square class is
\[
-\frac{\bar A(r)/p}{B(r)}
\frac{[z^2]N}{E'(r)}(\rho-u)\pmod p.
\]
This follows by evaluating the pairing at \(r\) and factoring out the two numerator root distances.

### Literal controls and finite support at zero

At \(p=39929,\ i\equiv-14772\), with \((c,d)\equiv(29144,38755)\), the last unit classes are \(14521\) and \(38279\), both squares. Prescribing numerator roots \(r+p^2\) and \(p^2\) and interpolating \(s(z)=-A(z)/B(z)\) at them gives the required residues of \(c,d\). The two numerator ordinates and the clustered denominator ordinate have valuations \(4,4,6\) and units \(19246,24429,8095\), all squares.

The full supports still fail. The numerator root at \(z\equiv-217\) and denominator root at \(z\equiv-36287\) are simple and have nonsquare ordinates for **every** lift of this residue sector. So the exceptional slope adds one full-support exclusion to the 19,964 simple-slope exclusions on the line \(c\equiv29144\). The local shared-root exception, where both ordinates at \(r\) are zero, remains separate. Global affine supports cannot use it by irreducibility of \(J\) over \(\mathbb Q(i)\).

There is also an exhaustive prime list for this method’s **zero residue disk**. The exact factorization is
\[
J(0)=4\cdot3^{16}\cdot5^2\cdot7^{16}\cdot13\cdot17\cdot39929.
\]
The only odd split rational primes supporting that disk are \(5,13,17,39929\). The respective nonzero valuations of \(\bar A(r)/B(r)\) at the relevant embedding are \(2,1,1,1\). The opposite embeddings give valuation zero. This exhausts zero-centered support. Nonzero-centered support still depends on the two fixed resultant norms, whose remaining factors were outside this computation.

### Exact replay

The PARI/GP replay checks the support list, character data, full-support vetoes and three-root positive control.

Run `python3 wave248_quadratic_collision.py` with SymPy (independent exact replay), or `gp -q verify.gp` with PARI/GP.
