For a fixed eligible \(p\) and its verified zero digit \(z_p\), there is an **exact emptiness certificate that never expands the resultant**. It separates primes at the clock cap from the gcd whose valuation parity matters. The literal recurrences still need an arithmetic certificate for that separation.

### A certificate for strict-odd emptiness

Keep \(E=n+Hz_p\), and use the integer programs
\[
C=L_p(2X(B^H))=pC_p,\qquad
R=31^{4j}F(w+w^{-1}),\qquad w=A^{2j}B^{2E}.
\]
Using \(C\) avoids an exact division in the input program. The prime \(p\) is excluded from the larger-partner test. At every eligible \(q\mid C\), the two depths are \(s=v_q(C)\) and \(f=v_q(R)\), and the obstruction is \(0<f<s\) with \(f\) odd.

The certificate consists of integer programs and exact proofs of these identities:
\[
\begin{aligned}
C&=UV, & R&=UW, & aU+bV&=1,\\
V&=dV_1, & R&=dR_1, & cV_1+eR_1&=1,\\
d&=\delta(x^2+y^2).
\end{aligned}
\]
Here \(U,V,d>0\), and \(\delta\) is a squarefree product of explicitly excluded primes \(3\bmod4\), including \(p\) if needed.

The first row certifies that every prime in \(U\) has reached its cap. The second certifies \(d=\gcd(V,R)\), so at a strict hit its valuation is exactly \(f\). The last row gives even valuation at every eligible prime \(3\bmod4\). Conversely, if the strict-odd intersection is empty, take \(U\) to contain the full \(C\)-powers at all capped primes. For this choice, \(d=\gcd(V,R)\) contains exactly the strict hit powers. Removing the odd powers at excluded primes by \(\delta\) leaves a sum of two squares. Thus the identities characterize emptiness, with no claim that their witnesses always have small programs.

For comparison, a positive certificate at a specified eligible \(q\) can use an odd exponent \(f\) and exact identities \(R=q^f r\), \(C=q^{f+1}c'\), together with \(r\not\equiv0\bmod q\). If the quotients have short programs, the last check needs only modulus \(q\), even when \(q^f\) is too large to write.

### What the resultant can certify, and where it stops

Keep the quadratic resultant \(K\) as a program. A short, exactly verified relation \(D=aC+bR+cK\) with a small explicit \(D\ne0\) would suffice. Every eligible common hit of depth \(m=\min(v_q(C),v_q(R))\) has \(v_q(K)\ge m\), hence \(q^m\mid D\). Reading \(C\) and \(R\) modulo \(D^2\) then recovers the exact hit and strict-depth gcds. This route requires a small scalar covering the **raw** common support, including capped primes. The split certificate above avoids that requirement.

There is a literal obstruction to obtaining a small scalar from ordinary written two-input Bézout coefficients. In the native real embedding,
\[
B^{H(p-1)}\le C<B^{H(p-1)+1},\qquad
B^{4E}\le R<B^{4E+4j+1}.
\]
The first bound is the Lucas quotient. The second uses \(31A<B\) and \(F(w+w^{-1})<50000w^2<Bw^2\). Since \(p\equiv3\bmod4\), \((p-1)-4z_p\) has absolute value at least two. I checked the literal inequality \(4n+4j+2<H\). It follows that the larger of \(C,R\) exceeds the smaller by a factor greater than \(B^H\). In any two-input relation \(0<|aC+bR|<\min(C,R)\), the coefficient on the smaller input therefore has magnitude greater than \(B^H-1\). Its explicit binary representation exceeds \(26H>10^{43}\) bits. This bound applies to the stated unnormalized \(C\) and ordinary written coefficients. It leaves compressed coefficients and identities involving \(K\) open.

A uniform formal identity involving all three inputs also has a common-zero obstruction. If \(X,Y\) stand for the two free torus coordinates \(A^{2j},B^2\), choose \(Y\) primitive of order \(p\) and \(X=\rho Y^{-E}\) for a root \(\rho\) of the reciprocal quartic. Then \(C,R,K\) all vanish. For \(K\), use the actual relation \(bE\equiv k\bmod Hp\). Thus formal torus and recurrence identities alone cannot yield a nonzero constant from these inputs. A successful identity must use arithmetic information from the literal specialization.

**The missing input is a short, exactly provable integer factor or Bézout relation on the literal programs.** Either a small scalar relation or the capped split with its two coprimality proofs would suffice. I obtained neither for the literal clock, so its matched strict-odd intersection remains unresolved.

Run `python3 -B verify.py` for the literal size inequalities and synthetic split controls. The latter check the arithmetic certificate format, not a matched literal clock pair.
