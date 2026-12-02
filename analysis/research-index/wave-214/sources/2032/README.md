# Classify polynomial kernel formulas on the H91 Pell conic

**A polynomial kernel formula can recur indefinitely only if it takes a fixed square divisor out of \(W\) itself.** More quantitatively, any degree-\(\le4\) formula with integer numerators and a common denominator all bounded by \(10^6\) is excluded on the genuine frozen phase
\[
\boxed{t\equiv1485919140\pmod{2129858011}.}
\]
The coefficients may be chosen independently at each index in this exclusion. The phase has a narrower subphase with \(v_{65267}(W)=2\), so the obstruction applies even where that prime passes the two-square parity test.

### Polynomial classification on the Pell conic

Work in \(\mathbb Q[X,Z]/(X^2-250Z^2-1)\). Over \(K=\mathbb Q(\sqrt{10})\), introduce \(U=X+5\sqrt{10}Z\), so the coordinate ring becomes \(K[U,U^{-1}]\). The original norm identity gives
\[
 10000U^4 W(Z)=P(U)
 =U^8+356U^6+49286U^4+356U^2+1.
\]
This \(P\) is irreducible over \(K\). Here is an exact test. Over \(L=K(\sqrt{-11})\), its factors are \(U^4+cU^2+1\) and its conjugate, where \(c=178+40\sqrt{-11}\). A reducible quartic of that shape requires at least one of \(c^2-4,2-c,-2-c\) to be a square. Indeed a linear factor makes \(c^2-4\) a square. In a monic quadratic factorization, the linear coefficients are opposite, and either both vanish or both constant coefficients are the same element of \(\{1,-1\}\).

Modulo 31 with \(\sqrt{10}\mapsto14\), the embedding \(\sqrt{-11}\mapsto19\) gives \(c^2-4\mapsto29\). The embedding \(\sqrt{-11}\mapsto12\) gives \(2-c\mapsto26\) and \(-2-c\mapsto22\). All three are nonsquares. These reductions extend to the integers of \(L\) because the order spanned by \(1,\sqrt{10},\sqrt{-11},\sqrt{-110}\) has discriminant prime to 31. Finally, a root of \(P\) generates \(\sqrt{-11}\) over \(K\), and the irreducible quartic over \(L\) then gives degree eight over \(K\).

Now let \(H(X,Z)\) be a fixed rational polynomial on the conic. If \(H\) is coprime to \(W\), a Bézout identity on the Laurent ring bounds their common integer divisors after evaluation. Equivalently, the explicit resultant bound below applies after clearing the denominators of \(H\). The all-kernel lower bound \(2^{59}h(\log n)^3>n\) then excludes \(H(X_n,Z_n)=h\) once \(n\) is large enough. If \(W\mid H\), write \(H=WJ\). A nonconstant \(J\) defined over \(\mathbb Q\) has a positive largest Laurent exponent, since conjugation exchanges \(U\) and \(U^{-1}\). Hence \(|J(\gamma^n)|\to\infty\), incompatible with \(1/J(\gamma^n)\) being a positive integer square. The only fixed polynomial formulas that can work infinitely often are therefore
\[
 H=W/m^2,\qquad m\in\mathbb Z_{>0}.
\]
Such a formula works exactly where the square part of \(W\) is \(m^2\). This leaves a genuine arithmetic question about the original values.

### A bound even when the coefficients vary

Write \(H=A/d_0\) with \(A\in\mathbb Z[X,Z]\) of degree at most \(d\), coefficient bound \(B\), and \(d_0>0\). Define
\[
 \widehat A(U)=100^d U^d A\left((U+U^{-1})/2,\,
                  \sqrt{10}(U-U^{-1})/100\right).
\]
It has integral coefficients in \(K\) and degree at most \(2d\). If \(H(X_n,Z_n)=h=\operatorname{sf}(W_n)\), then \(h\) divides the evaluations of both \(\widehat A\) and \(P\) in the integers of \(K\). When \(W\nmid H\), their nonzero resultant is therefore divisible by \(h\), and its absolute norm is divisible by \(h^2\).

Every root \(\rho\) of \(P\) has \(|\rho|<15\): for \(|\rho|\ge1\), the quartic relation gives \(|\rho|^2-1\le|\rho^2+\rho^{-2}|=\sqrt{178^2+17600}<223\). Bounding \(\widehat A(\rho)\) in the resultant product, in both embeddings of \(K\), gives
\[
 \boxed{h\le\left(\binom{d+2}{2}B\,22500^d\right)^8.}
\]
Thus a coprime formula of fixed degree needs numerator height growing at least as a constant times \((n/(\log n)^3)^{1/8}\). In particular \(d\le4,\ B\le10^6\) gives \(h<10^{203}\), impossible anywhere on the frozen orbit.

In the remaining case \(W\mid H\), degree at most four forces \(H=cW\) by the Laurent exponents. Reducing \(X^2=1+250Z^2\) preserves integer coefficients, and \(W\) is primitive. Hence \(d_0c\) is integral. To give a kernel, \(c=1/m^2\), so \(m^2\mid d_0\). If \(d_0\le10^6\), this quotient cannot remove a square factor of \(65267\).

At the native root \(t=8118\bmod32633\), the original \(W\) has \(v_{65267}(W)=1\) at the displayed representative. Its next divided carry has slope \(37887\bmod65267\), giving
\[
 t=8118+32633\cdot45534=1485919140,\qquad
 W\equiv48059\cdot65267^2\bmod65267^3.
\]
The Pell step repeats modulo \(65267^2\) after \(2129858011\) indices, proving squarefulness on the entire stated phase. It repeats modulo \(65267^3\) after \(139009442803937\) indices, proving exact valuation two on that narrower subphase. No low-budget polynomial kernel formula is possible there. Other kernel constructions remain open, and no tenth protected positive was obtained.


### Replay

Run `python3 -I -B replay.py protected.py`. Irreducible Laurent P, a resultant bound, and exact squareful frozen phase give a bounded-degree coefficient obstruction conditional on #2031. Protected 9/47/e73 and modular controls replayed. No tenth.
