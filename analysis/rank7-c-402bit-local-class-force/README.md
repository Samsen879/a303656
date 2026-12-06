The frozen progression has a stronger restriction than the previous joint character test. **Every solution must take a nontrivial proper squareclass contribution from the 402-bit block \(A\) itself.** A prime divisor \(p\mid A\) with both \((39929C/p)=-1\) and \((-6/p)=-1\) would close the entire progression, regardless of its exponent in \(A\). I did not identify such a prime. The 1135-bit block \(B\) does admit an explicit conjugate-ideal splitting. **Literal \(C\) and the genus-16 target remain UNKNOWN.**

### Exact split and character identities

Write \(T_{\rm P}=39929C\), \(M=mn\), where \(m>0\) and \(-n<0\) are the two frozen anchor norms, and \(G=\gcd(m,n)\). The replay verifies that the two blocks from the finite-root resultant support are exactly
\[
d=\frac m2+\frac n3=GA,\qquad
\left(\frac d w\right)^2-4T_{\rm P}=10665B,\qquad
w=41428058655.
\]
In particular,
\[
\rho=\frac{d/w}{2}\pmod B,\qquad \rho^2\equiv T_{\rm P}\pmod B.
\]
Since \(2\rho\) is a unit modulo \(B\), the two ideals
\((B,\sqrt{T_{\rm P}}-\rho)\) and \((B,\sqrt{T_{\rm P}}+\rho)\) in \(\mathbb Z[\sqrt{T_{\rm P}}]\) are comaximal, have index \(B\), and multiply to \((B)\). Thus every prime power in \(B\) has a specified real-quadratic orientation, without first factoring \(B\).

At every prime of \(A\), the identity \(3m+2n=6GA\) instead gives
\[
M\equiv -6(m/2)^2\pmod A.
\]
This substitutes the fixed character \((-6/p)\) for \((M/p)\) at **every** prime of \(A\).

### Complete local selection rule at the primes of \(AB\)

Let \(s\) be the shared positive squarefree class in \(P_0(z)=s v^2,\ P_1(z)=s u^2\). The table classifies local existence for a **fixed** \(s\), including its unit squareclass. Here \(k=v_p(A)\) or \(v_p(B)\) as applicable, and every prime in the table is at least 11. The frozen step \(2h\) is a unit at these primes, so \(U\) ranges over all of \(\mathbb Z_p\).

| Prime and depth | \(p\mid s\) allowed | \(p\nmid s\) allowed |
|---|---|---|
| \(p\mid A,\ (T_{\rm P}/p)=-1\) | Never | Exactly when \((-6/p)=+1\) |
| \(p\mid A,\ (T_{\rm P}/p)=+1,\ k\) odd | Always | Exactly when \((-6/p)=+1\) |
| \(p\mid A,\ (T_{\rm P}/p)=+1,\ k\) even | Exactly when \((-6/p)=+1\) | Always |
| \(p\mid B\) | Exactly when \(k\) is odd or \((-M/p)=+1\) | Always |

For the proof, set \(f_\pm=(U\pm d)^2-D\), \(D=4T_{\rm P}w^2\). The normalizing denominators for \(f_-,f_+\) have product \(16w^2M\) and are units at \(p\mid AB\).

- At a split prime of \(A\), near a root \(r^2=D\), write \(U=r+t\). The two valuations are those of \(t-d,t+d\). Below depth \(k=v_p(d)\) the leading units of \(f_-,f_+\) agree, so their normalized classes agree exactly when \((M/p)=+1\). At depth \(k\) or deeper, at least one valuation is exactly \(k\). At a nonsplit prime of \(A\), both valuations are always zero and the normalized unit classes agree exactly when \((M/p)=+1\).
- At a prime of \(B\), the common root is \(U=0\bmod p\). Below depth \(k=v_p(d^2-D)\), the leading units of \(f_-,f_+\) are opposite, so their normalized classes agree exactly when \((-M/p)=+1\). At depth \(k\) or deeper at least one valuation is exactly \(k\).
- For sufficiency at depth \(k\), the two scaled reductions are linear with different roots. Over \(\mathbb F_p\) any prescribed pair of nonzero quadratic characters occurs at least \((p-5)/4>0\) times. This follows by expanding the two character indicators, using the complete sum \(-1\) for the product of two distinct linear factors. For the omitted class at \(B\), use \(U\not\equiv0,\pm2d\). The two characters are those of \(U(U-2d)\) and \(U(U+2d)\); their product is the character of \(U^2-4d^2\). The corresponding count is at least \((p-9)/4>0\). Away from the common roots at \(A\), either unit sign of \(U^2-D\) occurs. These choices give the required valuations and unit signs directly.

Consequently, at any odd-depth prime of \(A\) with \((-6/p)=-1\), membership in \(s\) is **mandatory**. At even depth the same character forces omission. The literal Jacobi values are
\[
(-6/A)=(T_{\rm P}/A)=-1.
\]
Thus \(s_A=\gcd(s,A)\) must satisfy
\[
(-6/s_A)=-1,\qquad (T_{\rm P}/s_A)=+1 .
\]
It can be neither \(1\) nor the whole squarefree class of \(A\). This rules out all candidates whose proper selection was confined to \(B\).

A root of \(-6T_{\rm P}\) modulo \(A\) would be a shorter obstruction certificate. It would make the two characters equal at every prime of \(A\), forcing a simultaneous-negative prime from the verified Jacobi value. The natural Euler-root attempt has gcd 1 with \(A\). The plain conjugate-norm equation \(x^2+6T_{\rm P}y^2=A z^2\) also fails over \(\mathbb Q_3\): \(A\equiv2\bmod3\) first forces \(3\mid x,z\), then forces \(3\mid y\). These are scoped failures of certificate constructions. They leave the primewise condition on \(A\) open.


`python3 -I -B check.py` independently reproduces the literal support and local controls. No simultaneous-negative prime at 402 bits was found; C remains UNKNOWN.
