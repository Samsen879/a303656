# Close the complementary exact H91 order-955001 component

### Implicit modulus and exact orientation

Write \(W^m=a+b\sqrt{10}\) and \(c=2a\). At a target prime, exactly one split orientation of \(W\) has order \(5m\). In that orientation \(\zeta=W^m\) has order five, and
\[
\zeta-\zeta^{-1}=c,\qquad
\zeta+\zeta^{-1}=-c^2-3.
\]
It follows that the rational modulus
\[
Q(c)=c^4+5c^2+5=\prod_{d\mid m}R_{5d}(38)
\]
contains the target primitive factor. The required orientation is
\[
s=-20b(c^2+2)\pmod{Q(c)}.
\]
Indeed \(40b^2=c^2+4\), so \(s^2=10\bmod Q\) and \(a+bs=(c-c^2-3)/2\) is a fifth root of unity. Consequently \(B^m=1\) in this scalar quotient, and the original phase can be evaluated with \(n\bmod m\).

The verifier represents residues in four base-\(c\) digits and folds high terms using \(c^4=-5c^2-5\). It evaluates the literal \(P((A^jB^n)^2)\) in that ring. For the absolute signed value \(v\) of the resulting digits, the terminal step is
\[
\gcd\!\left(v,(c^4\bmod v)+5(c^2\bmod v)+5\right)=1.
\]
The implicit replay took 26 seconds and never expanded \(Q\). Its base digits have at most **2,505,411 bits**. Convolution scratch and the expanded terminal residue can exceed the old \(2,600,000\)-bit modulus-width gate. The hard process cap was enforced throughout.

An independent explicit replay confirmed that \(Q\) has **10,021,642 bits** and gave the same gcd. The old explicit gate has a genuine obstruction here. Over any coefficient field unramified at \(199,4799\), fixing the primitive fifth root leaves a trace orbit of size \(\varphi(m)=950004\). Each monic factor evaluated at \(38\) therefore exceeds \(36^{950004}>2^{4{,}750{,}020}\), and none of the protected primes divides \(Q\).

The **991** control reproduced orientation **694** and literal \(P=282\bmod991\). The **199** control reproduced orientation **127**, bare clock depth **one**, and ordinate depth **two**. The frozen nine positives, 47 negatives, and \(e=73\) passed at main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Rational \(w_1\) remains open.

The standalone published source is the exact explicit counterpart, not an implementation of the implicit digit optimization. The root compiled it and checked the literal gcd and controls under the 64 MiB address-space cap. Combined with #2688 on the complementary split class, this excludes the full eligible Gaussian-inert exact order m=955001. The broader residual counts and independent 273625 result are not part of this replay.
