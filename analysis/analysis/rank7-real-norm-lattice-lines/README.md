# Exclude a 450-bit rank-7 real norm strip by exact lattice lines

A continued-fraction unimodular basis turns each entire line into one exact quadratic discriminant, excluding first-power norm witnesses through c³floor√N, a 5,616,900-fold enlargement. Exact batched factor probe still gives gcd 1. Root complete replay passed, no larger exponent or literal C/T decision.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** An exact lattice-line test extended the completed first-power norm range by a factor of **5,616,900**. It found no solution of \(X^2-NY^2=C\) with \(X=c+Nt\) and \(0<|t|\le c^3\lfloor\sqrt N\rfloor\), where \(c=2370\). This is a 450-bit bound on \(|t|\). The run tested 810,437 discriminants after an exact residue sieve. None was a square. A separate factor probe on the same lines returned gcd \(1\). The complete replay took about 26 seconds.

### One quadratic test per lattice line

After choosing the sign of \(X\) so that \(X\equiv c\bmod N\), the equation becomes
\[
Y^2-Nt^2=2ct-1.
\]
Take a unimodular basis \((q,p),(q_2,p_2)\) from the continued fraction of \(\sqrt N\), and write \((t,Y)=a(q,p)+b(q_2,p_2)\). Put
\[
A=p^2-Nq^2,\qquad B=pp_2-Nqq_2,\qquad \Delta=pq_2-p_2q\in\{1,-1\}.
\]
For fixed \(b\), the equation is quadratic in \(a\). Its discriminant divided by four simplifies to
\[
H(b)=Nb^2+2cp\Delta b+Cq^2-p^2.
\]
The two possible numerators for \(a\) are \(cq-Bb\pm\sqrt{H(b)}\), each divided by \(A\). This tests the whole line without iterating its points.

For completeness, put \(s=\lfloor\sqrt N\rfloor\), \(W=s+\lfloor\sqrt{\max(0,N-2c-1)}\rfloor\), and let \(T\) be the bound on \(|t|\). Every witness with \(Y\ge0\) satisfies \(|Y-|t|\sqrt N|\le(2c+1)/W\). Applying the signed version of this bound in the determinant defining \(b\) gives
\[
|b|\le
\left\lfloor \frac{q(2c+1)}{W}+\frac{T|A|}{p+qs}\right\rfloor.
\]
Choosing consecutive convergents around denominator \(\sqrt{TW/(2c+1)}\) gives \(O(1+\sqrt{Tc/s})\) lines. For the literal computation the radius was \(5{,}373{,}227\).

The factor probe uses the separate exact identity \(H(b)\equiv-(cb-p\Delta)^2\bmod C\). It batches the linear terms \(cb-p\Delta\) over all lines. It produces a proper split on \(145\) and an odd inert factor on \(33\) in ranges containing no norm witness. The endpoint control at \(t=85\) recovers \((X,Y)=(9271,888)\) for \(145\). The literal computation leaves larger \(|t|\) and higher odd norm exponents open.

### Standalone replay

Run `python3 -I -B check.py` in this directory.
