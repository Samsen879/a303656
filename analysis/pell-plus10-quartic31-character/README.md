# A factor-free quartic character for supplied Gaussian norm divisors

Uses #960's prescribed branch test and the classical Gaussian quartic reciprocity theorem. The character is conditional on an actual Gaussian norm, and does not assert one in the protected progression. The explicit recovery example lies outside protection.

**Quartic reciprocity pins the \(31\)-adic genus of every possible integer witness at \(k=6721\).** Every such witness must lie in the good branch, regardless of how its Gaussian prime factors are oriented. The character giving this prediction is identically \(+1\) on the frozen progression, so it supplies no new obstruction to the existence of a witness. I also recovered exact coordinates on an unprotected Pell input using the trace \(H\) itself to generate a modular root. The protected \(+10\) case remains open.

### A factor-free character for any supplied divisor

Put
\[
H=9+50Z^2,\qquad D=\frac{H^2-31}{50}=\frac{t+10}{10}.
\]
For even \(Z\) with \(31\nmid D\), let \(C\) be any positive divisor of \(D\). If \(w\in\mathbb Z[i]\) has \(N(w)=C\), then
\[
\boxed{\quad
w^{240}\bmod31=\left(\frac{2H}{C}\right).
\quad}
\]
The right side is a Jacobi symbol. It is computable from \(H\) and \(C\) without factoring the block or knowing a Gaussian representation. The equation predicts the character **conditional on a block being a norm**.

To prove it, \(D\) is odd and \(5\nmid D\), so a split prime \(p\mid D\) satisfies \(H^2\equiv31\pmod p\). For a primary Gaussian prime \(\pi\) above \(p\), quartic reciprocity against the primary inert prime \(-31\) has sign \(+1\), since \((31^2-1)/4=240\) is even. It gives
\[
\pi^{240}\bmod31
 =\left(\frac{-31}{\pi}\right)_4
 =(-H^2)^{(p-1)/4}\bmod p
 =\left(\frac{2H}{p}\right).
\]
The quartic symbol is real here, so conjugating \(\pi\) preserves it. Units have trivial character. Inert rational prime factors of \(w\) also have trivial character because \(\mathbb F_{31}^{\times}\) has order \(30\), and they occur to even exponent in \(N(w)\). Multiplication proves the formula. [Eisenstein’s original quartic reciprocity paper](https://gdz.sub.uni-goettingen.de/dms/load/img/?DMDID=DMDLOG_0026&PPN=PPN243919689_0028)

On the frozen progression, \(H\equiv9\pmod{31}\) and \(D\equiv1\pmod{31}\). Since also \(H,D\equiv1\pmod8\), quadratic reciprocity evaluates the full character directly:
\[
\left(\frac{2H}{D}\right)
=\left(\frac{D}{H}\right)
=\left(\frac{-31}{H}\right)
=\left(\frac{H}{31}\right)=1.
\]
Here \(50D\equiv-31\pmod H\) and \((50/H)=(2/H)=1\).

To see exactly which branch this pins, write \(w=x+iy\) for a putative norm of \(D\), and \(U=5(x+y), V=5(x-y)\). In the norm-one group \(T\subset\mathbb F_{31^2}^{\times}\) of order \(32\),
\[
\frac{U+iV}{H}=(4+4i)\bar w .
\]
The factor \(4+4i\) is a square in \(T\), since its square is \(i\) and it has order eight. For a rank-one Gram line \([r:s]\), the left side is \((r+is)^{-30}\), whose square character in \(T\) is the quadratic character of \(r^2+s^2\). Thus the good genus is precisely \(w^{16}=+1\), equivalently \(w^{240}=+1\). This excludes the wrong branch for **any global witness**. Using that exclusion to assert a witness exists would require the missing step of proving \(D\) is a Gaussian norm.

### Exact coordinate recovery control

For an explicitly available \(D\), let \(o\) be the odd part of \(D-1\). Start at \(H^o\bmod D\) and square until a verified root \(r^2\equiv-1\pmod D\) appears, stopping after the \(2\)-adic depth of \(D-1\). Euclidean descent and a final exact square check can then return integer coordinates. Neither primality nor factorization is assumed by this certificate interface. A failed check leaves the result undecided.

For the genuine unprotected Pell unit with \(Z=2496966\), **one squaring** gives \(r=1213055080304626520564873937\). The descent yields
\[
t+10=53193779594459^2+128868272936097^2.
\]
A separate control at \(Z=186\), outside the Pell progression, has full Jacobi character \(+1\) but is a nonnorm because \(v_{139}(D)=1\). Its represented divisor \(669577=61^2+816^2\) has character \(-1\). This checks that the block prediction is nonconstant even when the full test is vacuous.

### Standalone replay

The final part verifies the original 47 negative conditions for the unchanged progression, including the \(4259\) witness at \(e=73\) and exact \(v_3(2t-27)=3\).

