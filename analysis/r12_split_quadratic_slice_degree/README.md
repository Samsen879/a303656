# Split quadratic slice tests and exact growing multiplier degrees

A split monic quadratic gives a **two-slice test** and a small multiplier cutoff at the first new digit. A new native \(\alpha=4\) region passes that test with original rows \(27,29\). Replacing row \(29\) by row \(28\) fails even at a physical eighth-layer root. At higher precision, two genuine quadratic norm-difference rows can require multiplier degree growing exactly linearly with the number of digits.

### Direct cutoff for a split quadratic

Work coefficientwise over \(R_k=\mathbb Z/p^k\mathbb Z\). Suppose the normalized rows are \(Q(U)\) and \(H(U,Z)\), where \(Q\) is monic quadratic with two roots \(a,b\in R_k\) whose difference is a unit. The variables \(Z\) are the remaining graph coordinates. Then
\[
1=AQ+BH
\]
is solvable with polynomial multipliers exactly when \(H(a,Z)\) and \(H(b,Z)\) both reduce to nonzero constant polynomials modulo \(p\). Indeed, division by \(Q\) identifies its quotient with the two slice rings \(R_k[Z]\). On each slice the multiplier \(B\) must be the polynomial inverse of \(H\). Interpolate those two inverses linearly in \(U\), then divide \(1-BH\) by \(Q\).

If \(\deg H=d\in\{2,3\}\), the first-digit cutoff is \(\max(\deg A,\deg B)\le d-1\). More generally, if the nonconstant coefficients of both slice values are divisible by \(p^\nu\), and their degrees in \(Z\) are at most \(d_Z\), finite geometric inversion gives the cutoff
\[
\boxed{\quad d-1+d_Z\left\lfloor\frac{k-1}{\nu}\right\rfloor.\quad}
\]
When the slice values are constant at full working precision, the cutoff is \(d-1\) at every depth.

This also specifies the raw jet precision. For raw rows \(p^rG,p^sH\), with \(r<s\) and \(G\bmod p\ne0\), a coefficient certificate for \(p^s\bmod p^{s+k}\) forces the first multiplier to be divisible by \(p^{s-r}\). This follows by comparing the first nonzero coefficient digit in the domain \(\mathbf F_p[U,Z]\). After that division, only \(G,H\bmod p^k\) enter. In particular, at the first new digit the scalar slice test uses just the leading digit of each normalized row.

### Native two-slice check

In the original index‑76 chart \(\alpha=4\), take \(w=(3,0)\) and raw \((\eta_0,\eta_1)\equiv(4,10)\pmod{11}\). Write
\[
\ell=4+2\eta_2+6\eta_3+5\eta_4+4\eta_5+\eta_6\pmod{11}.
\]
On this regular graph region, the original evaluator gives
\[
G=F_{27}/11^8=5+6\ell^2,\qquad
H=F_{29}/11^9=1+5G\pmod{11}.
\]
The two scalar roots of \(G\) are \(\ell=1,10\), and \(H=1\) on both. Here degree zero suffices:
\[
F_{29}-55F_{27}\equiv11^9\pmod{11^{10}}.
\]

The adjacent row gives a sharp scope control. At actual graph coordinates \(\eta=(4,10,0,0,1,9,0)\), all 33 original equations vanish modulo \(11^8\), and the chosen graph representative satisfies
\[
F_{27}\equiv0\pmod{11^9},\qquad F_{28}\equiv0,\qquad
F_{29}\equiv11^9\pmod{11^{10}}.
\]
Thus rows \(27,28\) cannot certify the target even as an equality on physical residues of this region. That control is an eighth-layer point. The ninth digit \((3,1,8,0,0,0,0)\) at the same fibre reconstructs a separate point satisfying all original equations modulo \(11^9\). The exact fibre counts are \(11^{31}\) and \(0\) at levels nine and ten. [Frozen original evaluator](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [Eighth-layer graph](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent) · [#223 chart](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)

For replay with the previous `row_ideal.py` graph solver, set `X = parent(4)` and start with `inverse(1,0,0,0,(0,)*5)`. At the same 56 weighted Newton nodes, use the following assertions. The unit graph and the free-coordinate weights \(4,4,3,3,3,3,4\) give the coefficient cutoff behind those nodes.

The actual assertions run in `row_ideal_alpha4.py`.

The original ninth-layer residue SHA256 is `f094735daede44b97f2c74b7e5c6e1f705958c2073ff528f80f3fddaae1d0bc6`. The \(11^{31}\) count uses the rank-three digit matrix reconstructed from 36 quadratic nodes, with \(11^4\) compatible digits of weight \(11^{27}\).

### Exact growing-degree family

For any odd \(p\), consider
\[
Q=U(U-1),\qquad H=(1+pZ)(1+U)\pmod{p^k}.
\]
These come from original norm-difference equations. Write \(D(A,B)=(A+B)^2-(A-B)^2\), impose the original gauge \(x_0=1\), and take \(X,T\equiv0\pmod{p^r}\). The rows
\[
D(X,X-p^rx_0),\qquad D(p^rx_0+pT,p^rx_0+X)
\]
reduce to \(4p^{2r}Q,4p^{2r}H\) with \(U=X/p^r,\ Z=T/p^r\).

The minimum total multiplier degree for a **coefficient identity** is exactly \(k\). On \(U=0,1\), the required values of \(B\) are \(f(Z)\) and \(f(Z)/2\), with
\[
f(Z)=(1+pZ)^{-1}=\sum_{j=0}^{k-1}(-pZ)^j\pmod{p^k}.
\]
Their difference has degree \(k-1\). A difference \(B(1,Z)-B(0,Z)\) drops total degree by at least one, forcing \(\deg B\ge k\). Equality is attained by \(B=(1-U/2)f(Z)\), \(A=1/2\).

On **physical residues**, the exact minimum is instead
\[
1+\max\{j:j+v_p(j!)<k\}.
\]
The \(j\)-th finite difference of \(f\) at zero is
\[
\Delta^j f(0)=\frac{(-p)^j j!}{\prod_{i=0}^j(1+pi)}.
\]
The last nonzero difference gives the lower bound, and its truncated Newton expansion gives an interpolant of that degree. The same two-slice difference argument adds one for the multiplier \(B\). I checked the inverse on every \(Z\bmod3^k\) for \(k=6,10\). The physical minimum degrees are \(5,8\), versus coefficient degrees \(6,10\).

Thus the first-digit cutoff is genuinely small, while a precision-independent cutoff fails even for a split monic quadratic and a second quadratic row.

Run `python3 -B split_degree.py` for the exact falling-factorial inverse on all physical residues, and `python3 -B row_ideal_alpha4.py frozen` using the pinned original Python sources from #217, #219 and #223. The latter reconstructs the separate raw graph and its exact selected-fibre counts.

For the physical interpolation formula, dividing the displayed finite difference by \(j!\) gives the integral coefficient \((-p)^j/\prod_{i=0}^j(1+pi)\) of the falling factorial, since the denominator is a \(p\)-unit. Therefore the truncated Newton interpolant is an ordinary integral polynomial on residues, not merely an integer-valued formula with undefined coefficients. Terms with \(j+v_p(j!)\ge k\) vanish as functions, including for negative representatives by periodicity. This is why the physical count can differ from coefficient degree.

The split argument uses monicity and a unit gap at the two roots. Repeated roots, nonunit-separated roots and other native regions are not covered.
