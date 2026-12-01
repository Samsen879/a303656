**Every rational line through the native seventh-power point gives an irreducible degree-seven polynomial, even over any quadratic field.** This rules out a class of shifted factorizations and coprime quadratic-norm compositions on the literal expression. For integral shifts, any factor of \(C\) extracted from coefficient content must already divide the common content of the shift direction. **Literal \(C\) remains UNKNOWN.**

### The 5-adic obstruction

Set
\[
a=3^{113},\quad b=5^{200},\quad w=7986363-a-b,\quad
u_0=3^{61},\quad v_0=5^{10}.
\]
The original numerator is exactly
\[
441\cdot39929\,C=F(u_0,v_0,1),\qquad
F(U,V,Z)=aU^7+bV^7+wZ^7.
\]
The useful literal structure is \(v_5(a)=0,\ v_5(b)=200,\ v_5(w)=1\).

Let \(K/\mathbb Q_5\) be a finite extension of ramification index \(e\). At a projective zero of \(F\), the nonzero terms have valuations in the residue classes \(0,4e,e\bmod7\). If \(7\nmid e\), these are distinct, so the term of least valuation cannot cancel. Thus every field carrying a projective zero has ramification index divisible by \(7\). The bound is attained by the line \(V=0\), where \(aU^7+w\) is Eisenstein after division by \(a\). [Local degree and ramification formula](https://math.mit.edu/classes/18.785/2015fa/LectureNotes10.pdf)

In particular, for every rational direction \((u,v)\ne(0,0)\),
\[
f(t)=F(u_0+ut,v_0+vt,1)
\]
has degree seven. Its leading terms cannot cancel because their valuations are distinct modulo \(7\). A root of any proper factor over \(\mathbb Q_5\) would have degree less than seven, contradicting the ramification condition. The same argument applies over a completion at \(5\) of any quadratic field, since that base has ramification index \(1\) or \(2\).

This gives an exact coprime-composition veto. At the polynomial prime \(f\), a rational-function norm from any quadratic field has even valuation: \(f\) stays irreducible after adjoining that field, and conjugation preserves its valuation. Therefore multiplying \(f\) by any rational function coprime to \(f\) cannot produce a product of such norms. This also covers nonsplit binary quadratic forms after completing the square, since the conversion only adds a constant multiplier. The statement concerns identities along the shifted line. Numerical factorization of the specialized value \(f(0)\) remains a separate problem.

### Exact factor bound after specialization

For integer directions put \(q=\gcd(u,v)>0\). The literal checks give
\(\gcd(C,42ab u_0v_0w)=1\). Then
\[
\boxed{\quad
\gcd(C,q)\ \mid\ \gcd(C,\operatorname{cont}(f))\
\mid\ \gcd(C,q^2).
\quad}
\]
The lower divisibility follows from the constant term and the powers of \(q\) in all nonconstant coefficients.

For the upper bound, divide the direction by \(q\). At a prime \(p\mid C\), write \(A=au_0^7,\ B=bv_0^7\), and let \(r,s\) be the normalized direction coordinates divided by \(u_0,v_0\) modulo \(p\). If the first two nonconstant coefficients both vanished, we would have
\[
Ar+Bs=Ar^2+Bs^2=0.
\]
The primitive direction and the unit coefficients force \(r=s\ne0\). This gives \(A+B=0\bmod p\), hence \(w=0\bmod p\) from \(F(u_0,v_0,1)=0\bmod p\), a contradiction. At least one of the first two coefficients is therefore a unit in the normalized direction. Scaling back gives the bound \(q^2\). In particular, every primitive integral direction has content coprime to \(C\).

There is also a support test for **nonlinear polynomial shifts**. Let \(X,Y,Z\in\mathbb Z[t]\) have constant terms \(u_0,v_0,1\). Define \(\Delta\) as the gcd of the coefficients of \(X-u_0Z\) and \(Y-v_0Z\). For every \(p\mid C\),
\[
p\mid\operatorname{cont}F(X,Y,Z)\quad\Longleftrightarrow\quad p\mid\Delta .
\]
The reverse implication is immediate by reduction. For the forward direction, cancel the common polynomial gcd over \(\mathbb F_p\). A nonconstant solution of the resulting diagonal relation would have pairwise coprime coordinates \(f_1,f_2,f_3\). After removing any common Frobenius powers, a nonzero Wronskian of two summands is divisible by \((f_1f_2f_3)^6\). Taking the two smaller degrees \(n_2,n_3\) gives \(6n_1\le n_2+n_3-1\) for the largest degree \(n_1\), which is impossible. If one coordinate vanishes identically, the other two have constant ratio directly. The reduced map is therefore constant and, at \(t=0\), equals \([u_0:v_0:1]\). This gives \(p\mid\Delta\).

Thus polynomial content only selects primes where the supplied shift already collapses modulo that prime. The stronger exponent bound above is for affine lines.


### Independent replay and scope

Run `python3 -B verify.py`. The nonlinear support argument is over the good residue primes dividing C; none divides 2·3·5·7 or the frozen coefficients. Nonzero summands that become Frobenius powers are replaced by their roots before applying the Wronskian inequality. Numerical factorization of C remains open.
