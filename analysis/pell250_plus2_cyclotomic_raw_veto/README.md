**The raw integer \(t+2\) is not a two-square norm on the protected class \(k\equiv58\pmod{1051318}\).** The certificate uses the inert prime \(14207\), selected by an exact order-\(37\) trace calculation. It uses no cover or coordinate restrictions.

This also cuts a class where the previous raw-norm test at \(1319\) passes. On
\[
k\equiv887172806406562\pmod{1205338714243682},
\]
the integer \(t+2\) has **exact valuation two at \(1319\)** and **exact valuation one at \(14207\)**.

### How the order selects the prime

Write \(\beta^{2(R+Mk)}=Y+Z\sqrt{250}\) on the original progression. With \(\gamma=\beta^{4(R+Mk)}\), its trace \(X=\gamma+\gamma^{-1}=4Y^2-2\) satisfies
\[
X^2+356X+3284=16\cdot125(t+2).
\]
At a prime where the raw factor vanishes and \(\gamma\) has exact order \(37\), \(X\) must also satisfy
\[
1+\sum_{j=1}^{18}C_j(X)=0,\qquad
C_0=2,\ C_1=X,\ C_j=XC_{j-1}-C_{j-2}.
\]
That expression is \(\gamma^{-18}\Phi_{37}(\gamma)\). Reducing it modulo \(X^2+356X+3284\) gives \(a+bX\), whose quadratic-algebra norm is \(a^2-356ab+3284b^2\). This fixed integer supplies candidate primes without expanding any protected target. The replay verifies the factor \(14207\) and checks that it reaches the actual orbit with the required order at \(k=58\).

At that index \(t+2\equiv12579\cdot14207\pmod{14207^2}\). The step has period \(74\) modulo \(14207\), and \(74\cdot14207=1051318\) is a period modulo its square. This proves the whole-class veto. The CRT join uses the previous even-valuation class \(k\equiv660370\pmod{659\cdot1319^2}\), whose modulus is coprime to \(1051318\).

The exponent progression is unchanged. I reran the complete 47-negative verifier, and the standalone replay rechecks the exact \(e=73\) residue at the CRT index. This is a new raw obstruction on a specified family. It leaves the unrestricted \(+2\) question open. No GitHub writes or additional workers were used.


Run `python -I -S check.py`. The order and quadratic resultant are used to find an inert prime rather than scan integer target values. The CRT family has even valuation at 1319 but fails the raw norm at 14207, not merely the affine chart.
