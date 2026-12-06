# A shared-kernel obstruction for the two signed H91 certificates

**The two signed radicands cannot share an absolute squarefree kernel at any positive integer \(R\) on the frozen H91 orbit.** This holds without the \(R\) size bound and, in fact, on the entire original Pell curve. For positive rational \(R\), a shared positive kernel forces a factor of \(11\) in both the reduced denominator and the kernel. Thus allowing rational denominators still cannot make both radicands positive squares.

This excludes the shared-kernel construction. A single signed radicand can still be square, and I found no tenth frozen witness. The result is independent of the known nine positives and does not remove any of the frozen 47 negative checks or the e=73 boundary.

### Coprime-factor classification

Write \(C=50Z^2+9\), so \(5C=X^2+44\) by the original Pell relation. For \(R=u/v>0\) in lowest terms, set
\[
A_\pm=v^2Q_\pm(R)=11u^2-16v^2\pm4Cuv.
\]
Divide both \(A_\pm\) by the same square, namely \(1\) if \(u\) is odd, \(4\) if \(u\equiv2\bmod4\), and \(16\) if \(4\mid u\). The resulting \(M_\pm\) are odd. With \(g=\gcd(M_+,M_-)\), the exact test for a shared absolute squarefree kernel is that **both** \(|M_+|/g\) and \(|M_-|/g\) are squares. This uses one gcd and two integer square roots.

The obstruction comes from combining this gcd with the \(2\)-adic signs:

- The product \(M_+M_-\) is \(1\), \(3\), or \(5\bmod8\). If it is \(1\), both factors are \(3\bmod4\). Thus a shared absolute kernel requires the same sign, and its *signed* squarefree part is \(3\bmod4\).
- Any odd common prime \(q\) divides \(Cuv\). It cannot divide \(u\). If it divides \(v\), it must be \(11\). Otherwise \(q\mid C\) and \(11u^2\equiv16v^2\bmod q\), so \((11/q)=1\). Such a prime is neither \(5\) nor \(11\). Since \(X^2\equiv-44\bmod q\), also \((-11/q)=1\). Hence \(q\equiv1\bmod4\).

For integer \(R\), \(Q_+(R)>0\). A shared kernel would therefore be positive and \(3\bmod4\), although every prime in it would be \(1\bmod4\). This proves the full integer exclusion.

For rational \(R\) with both radicands positive, the only possible shared kernel is \(11D_0\), where \(D_0\) is squarefree, divides \(C\), and has only primes that split in both \(\mathbb Q(i)\) and \(\mathbb Q(\sqrt{11})\). Also \(11\mid v\). On the frozen orbit, if \(v_{11}(v)=1\), there is the additional necessary condition
\[
v/11\equiv\pm u\pmod{11}.
\]
Indeed, \(D_0\) is square modulo \(11\). Therefore \(A_\pm/(11u^2)\) must both be squares modulo \(11\). These residues are \(1\pm 4C(v/11)/u\). The only nonzero shifts allowing both squares are \(\pm3\), and frozen \(C\equiv9\bmod11\). Both residues are nonzero, so each \(A_\pm\) has valuation exactly one. The same valuation conclusion is immediate when \(v_{11}(v)\ge2\).


## Exact controls and replay

Run `python3 -I -B verify.py`. It exhausts the true residue periods of the dyadic square-removed forms, tests the mod-11 condition, and verifies two non-frozen controls. At C=35, R=16 a shared squarefree kernel really occurs off the Pell condition; at Z=12, R=2788 the minus radicand is a square, the kernels differ, and W(12)=383²+1390². Thus the absence of a shared kernel never licenses an exclusion of an individual sign. The input notation is that of the bounded signed certificate [#2054](https://github.com/Samsen879/a303656/pull/2054). The Pell equation is X²−250Z²=1; every common odd prime other than a possible denominator-11 factor is forced to split in both quadratic fields. No new frozen witness or global nonexistence claim.
