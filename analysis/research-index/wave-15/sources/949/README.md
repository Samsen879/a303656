# Exact candidate and seed-height bounds for aligned Pell trace orbits

Depends on #944. Scope is one fixed matrix orbit with growth aligned to the Pell recurrence, not all determinant-31 witnesses. The positive finite orbit is unprotected. The independent replay checks the protected e=73 boundary, not every negative gate.

**A fixed hyperbolic matrix orbit gives at most two trace candidates when its step is aligned with the protected Pell recurrence.** For the natural Pell multiplication step, I also obtain an explicit lower bound on the seed height: placing all the large growth in the step cannot compensate for a small seed. These are restrictions on the determinant-\(31\) certificate family. They do not decide \(t+10\) or yield a tenth protected positive.

### Two-candidate bound

Let \(G\) be either positive Gram matrix of determinant \(31\) from #944. Suppose the proposed unimodular matrices are \(\Gamma_j=\Gamma_0 B^j\), with \(B\in\mathrm{SL}_2(\mathbb Z)\) hyperbolic. If \(\lambda>1\) is the magnitude of its expanding eigenvalue, the half-trace has the form
\[
\frac12\operatorname{tr}(\Gamma_j^{T}G\Gamma_j)
=a r+b/r+c,\qquad r=\lambda^{2j},\qquad a,b>0.
\]
With the two spectral projectors \(P,Q\) of \(B\), evaluate the same quadratic trace on \(\Gamma_0(\sqrt r P\pm Q/\sqrt r)\). Both matrices have determinant of absolute value one. Their half-traces are \(ar+b/r\pm c\), and both are at least \(\sqrt{31}\). Minimizing over \(r>0\) gives the useful constraint
\[
2\sqrt{ab}\ge\sqrt{31}+|c|.
\]

For a Pell unit \(\tau\lambda^j\), the target trace is
\[
H_j=9+50Z_j^2
=\frac{\tau^2r+\tau^{-2}/r+178}{20}.
\]
Its two extreme coefficients have product \(1/400\), in conflict with the constraint above. The trace equality therefore reduces to a **nonzero quadratic in \(r\)**, giving at most two indices. Each still needs the determinant certificate’s two congruences modulo \(5\). This argument uses only the matrix trace and does not invoke the fixed-cover obstruction.

### Uniform seed-height obstruction on the protected step

Take \(B\) to be the multiplication matrix of \(\beta^{2M}\), with \(\beta=39480499+2496966\sqrt{250}\). If the largest entry of \(\Gamma_0\) in absolute value is \(T\), then every entry of \(\Gamma_0 B^k\), for \(k\ge0\), is at most \(9T\beta^{2Mk}\) in absolute value. Either reduced form in #944 consequently gives half-trace at most \(1620T^2\beta^{4Mk}\). The actual target at exponent \(2(R+Mk)\) exceeds \(\beta^{4R}\beta^{4Mk}/20\). Hence
\[
T<\beta^{2R}/180
\quad\Longrightarrow\quad
\text{no trace hit at any protected }k\ge0.
\]
In particular this rejects every seed with \(T\le2^{52R-8}\), since \(\beta>2^{26}\). Neither the enormous step matrix nor the literal target needs to be expanded to certify the inequality.

The inline control is an aligned orbit **outside protection**. Its \(j=0\) hit gives the genuine \(+10\) norm at Pell exponent \(1\). The trace gaps at \(j=\pm1\) are both positive. Since the quadratic already has \(r=1\) as a root, its only possible second positive root lies strictly between \(\lambda^{-2}\) and \(\lambda^2\). Thus \(j=0\) is its only integer hit. The standalone replay includes \(e=73\) checked below on the protected orbit.

