I obtained a stricter bound on **every primary factor of the literal \(m=5\) Smith gcd**. If \(p^k\parallel\Delta_5\), then
\[
\boxed{\log_2(p^k)<\tfrac{13}{10}\,2^{262}.}
\]
This improves the earlier \(2^{264}\) ceiling and applies at the full original cap \(p^k\). I also evaluated a 12,089-bit intermediate and proved \(\gcd(P_d,s_2,M)=1\) for it. The product \(\Delta_5\) and \(H_B\) remain unknown.

### Bound on the literal primary factors

Use the frozen \(d=S/(657\cdot275\gcd(E,S))\), \(N=9d\), and \(\lambda=19+6\sqrt{10}\). The signed physical cap gives \(\lambda^{5184d}=-1\bmod p^k\). Thus the fixed algebraic unit
\[
H=-\lambda^{576}
\]
has exact order \(N\) in reduction and satisfies \(H^N=1\bmod p^k\). Its archimedean weight is half that of \(\lambda^{1152}\). The original assigned spectral folds \(x=\alpha^5,\ y=\beta^{11}\) also have order \(N\).

The relation lattice of \(H,x,y\) modulo \(p\) has index \(N\). Its relations lift through \(p^k\) by uniqueness of prime-to-\(p\) torsion lifts. Set \(\ell_i=w_i|e_i|\) with \(w=(3024,39,86)\), and take \(J\) to be the least positive integer satisfying
\[
5J^3>6(3024\cdot39\cdot86)N.
\]
The body \(\ell_i\le J,\ \sum_i\ell_i\le2J\) has volume \((20/3)J^3/(3024\cdot39\cdot86)>8N\). Applying lattice pigeonholing to its half-body gives a nonzero relation in the full body.

For that relation, take the three reciprocal traces \(z_i\) of the corresponding unsigned powers. The Fricke row
\[
z_0^2+z_1^2+z_2^2-z_0z_1z_2-4
\]
vanishes on the assigned root through \(p^k\), so its integer norm is divisible by \(p^k\). The norm is nonzero. The two fixed spectral discriminants \(160(88\pm89\sqrt{-11})\) have opposite odd valuations at the two places above 23. Together with the independent Pell flip, this lets each of the three units be inverted separately, ruling out a nonzero characteristic-zero relation. At each archimedean embedding, the row is bounded by \(24\cdot2^{2J}\). Its norm therefore has logarithm below \(4J+10\), and the literal integer comparison gives the boxed bound.

### Evaluated intermediate

In the fixed trace ring put
\[
X=D_5(T),\quad Y=D_{11}(-356-T),\quad
A=XY,\quad B=X^2+Y^2-4,\quad C=-D_{576}(38).
\]
Here \(A,B\) are the sum and product of the two relative spectral traces. The cut asks whether they can also be the ordered physical traces \(\operatorname{tr}(v),\operatorname{tr}(Hv)\) for a unit \(v\) at the assigned root. This includes all physical exponents \(v=H^j\).

With \(H-H^{-1}\) a unit, the two trace equations recover \(v\) and its proposed inverse by linear algebra. Their product minus one is
\[
-\frac{A^2+B^2+C^2-ABC-4}{C^2-4}.
\]
The numerator therefore tests this condition exactly at the original depth. Its norm \(M\) has 12,089 bits. Binary Dickson evaluation gave
\[
\gcd\!\left(M,D_{15\gcd(E,S)d}(38)-1\right)=1.
\]
This proves the stated Smith cut on the literal input.

At the native signed prime \(8566145281\), the correctly paired spectral folds and \(H^{35}\) satisfy \((-19,7,1)\) at exact depth one. Changing the last coefficient to 2 fails modulo \(p\). A separate positive conic control at the same prime reconstructs the actual native spectral unit and its inverse modulo \(p^3\). Perturbing the second trace by \(p\) gives exact depth one. The nine positives, 47 negatives, and literal \(e=73\) replayed unchanged.



The evaluation of M is an auxiliary conic cut only. The condition involving tr(v) and tr(Hv) has not been shown necessary for every prime in the original block, so this is not a strict reduction of the total literal gcd. Reproduce the integer comparisons and the pinned gcd with python3 -I -B replay_primary.py.
