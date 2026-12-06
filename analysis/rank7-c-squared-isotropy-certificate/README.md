# Complete C² congruence certificate for two-square isotropy

For the odd literal C and the available unit A with a square root of -A modulo C, the certificate is both sound and complete. Checking and recovering a witness from a supplied pair does not require factoring C. Finding the pair is still open. Run `python3 -I -S -B verify.py`.

**A solution to one congruence modulo \(C^2\) is a complete, factor-free certificate of rational isotropy.** It also yields integer two-square coordinates by Gaussian Euclid. For the literal \(C\), I verified the local conditions away from primes dividing \(C\), but found no solution to that congruence. The natural lift using the known Gram identity requires a stronger square-root oracle and can fail even on a true positive. **\(C\) remains UNKNOWN.**

### Exact certificate and recovery

Use the original reduced Gram form \((A,B,H)\) with \(AH-B^2=C\). The replay verifies \(\gcd(C,ABH)=1\) and reconstructs a root \(\rho^2\equiv-A\bmod C\). The certificate is a pair of integers \(X,Z\) satisfying
\[
\boxed{X^2-AZ^2\equiv-C\pmod{C^2}.}
\]

Given such a pair, put \(d=\gcd(C,X,Z)\). For each \(p^e\parallel C\), the congruence forces \(v_p(X^2-AZ^2)=e\). Thus \(2v_p(d)\le e\), so \(d^2\mid C\). Put \(M=C/d^2\). After division by \(d^2\),
\[
(X/d)^2\equiv A(Z/d)^2\pmod M.
\]
For \(p\mid M\), at least one of \(X/d,Z/d\) is a unit modulo \(p\). The congruence forces both to be units. Consequently
\[
r_A=(X/d)(Z/d)^{-1}\pmod M,\qquad
r=\rho r_A^{-1}\pmod M
\]
give roots of \(A\) and \(-1\), respectively. The Gaussian gcd of \(M\) and \(r+i\) has norm \(M\). Multiplying its coordinates by \(d\) recovers an integer norm witness for \(C\). If \(M=1\), the witness is simply \((d,0)\).

Conversely, whenever \(C\) is a two-square norm the displayed congruence has a solution. At an odd \(p\mid C\), the known root of \(-A\) gives \((A/p)=(-1/p)\). For a split prime, lift \(\sqrt A\) and solve by the two linear factors of \(X^2-AZ^2\). For an inert prime, the exponent \(e\) is even. After scaling \(X,Z\) by \(p^{e/2}\), the target is a unit, and the norm \(x^2-Az^2\) represents it by finite-field norm surjectivity and Hensel lifting. CRT combines these local solutions. Thus the certificate is complete as well as sound.

### Where the literal construction stops

All other local places of \(X^2+CY^2=AZ^2\) pass. At odd \(p\mid A\), the Gram equation gives \(B^2\equiv-C\bmod p\) with \(B\) a unit. At odd \(p\nmid AC\), the unit target is represented by a split product or an unramified quadratic norm. At \(2\), the literal values \(C\equiv1\) and \(A\equiv5\bmod8\) give the explicit \(2\)-adic point
\[
(X,Y,Z)=\bigl(\sqrt{A-4},\,2/\sqrt C,\,1\bigr).
\]
The real place passes as \(A>0\). The remaining places are precisely the divisor primes of \(C\), and their individual obstruction is exactly odd inert valuation. The accessible aggregate \((A/C)=(-1/C)=1\) does not decide those individual signs.

The natural Gram-anchored attempt fixes \(X=B\), leaving \(Z^2\equiv H\bmod C^2\). Since \(AH\equiv B^2\bmod C\) and \(A,B,H\) are units, this requires a root of \(A\bmod C\), equivalently a root of \(-1\bmod C\). That is stronger than the desired certificate. On \(49\) with \((A,B,H)=(13,30,73)\), the anchor cannot work even modulo \(7\), since \(73\) is nonsquare there. Yet \((X,Z)=(210,21)\) satisfies the full certificate modulo \(49^2\) and recovers \((7,0)\). This is the precise limit of the anchored lift.

### Standalone replay

