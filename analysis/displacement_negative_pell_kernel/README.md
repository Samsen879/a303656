**The squarefree kernel of \(q(t+17-4q)\) must admit a negative Pell solution.** This excludes whole displacement families with no size cutoff. Kernel \(178\) gives a strict example: the classes \(q=178r^2\) and \(t+17-4q=s^2\) satisfy exact local conditions at all twelve primes of the earlier displacement sieve, and at \(2,3,5\), but no integer pair in that kernel can give simultaneous shifts \(9\) and \(25\).

### A global obstruction and a fixed-kernel decision

Put \(T=t+17\), \(C=T-4q\), and write \(qC=Dh^2\) with \(D\) squarefree. The verified joint criterion gives
\[
J^2-Dh^2=-4,\qquad q,C>0.
\]
If \(J\) is even, then \(h\) is even and division by four gives an integer solution of \(x^2-Dy^2=-1\). If \(J\) is odd, cubing \((J+h\sqrt D)/2\) gives the integer norm-\(-1\) element
\[
\frac{J(J^2+3)}2+\frac{h(J^2+1)}2\sqrt D.
\]
The kernel \(D=1\) forces \(J=0\), \(qC=4\), and, since \(C\) is odd, \(t=0\). It cannot occur on the positive literal progression.

For \(D=178\), use the unit \(U=1601+120\sqrt{178}\) of norm one. Any integer norm-\(-1\) element can be made positive and multiplied by a power of \(U\) to lie in \([U^{-1/2},U^{1/2}]\). Since \(U<57^2\), its \(\sqrt{178}\)-coefficient \(y=(\alpha+\alpha^{-1})/(2\sqrt{178})\) satisfies \(0<y<3\). Neither \(178-1\) nor \(4\cdot178-1\) is square. This rules out **every** displacement with product kernel \(178\), including the locally passing assignment \((d,e)=(178,1)\).

For any fixed nonsquare \(D\) and known positive Pell unit \(U>1\), the same reduction yields an exact decision within that kernel. Reduce the norm-\(-4\) elements \(J+h\sqrt D\) to the finite interval \([2,2U)\), then generate their \(U\)-orbits up to \(16Dh^2\le T^2\). For each term test
\[
T^2-16Dh^2=r^2,\qquad q=(T\pm r)/8\in\mathbb Z_{>0}.
\]
This uses \(O_D(\log(2+T))\) candidate tests once the finite seed list is fixed. A hit recovers both actual coordinates by the verified Gaussian gcd. The replay runs the decision on \(t=64\), where \(D=65\) returns \((q,C,J,h)=(4,65,16,2)\) and both norms are genuine. It does not evaluate the full literal integer at \(R\).

### The two kernels impose additional conditions

For \(q=d r^2\) and \(C=e s^2\), the literal \(T\) is a nonsquare unit at \(5,17,29,41,197\). At any of these primes, \(p\mid q\) forces \((e/p)=-1\), and \(p\mid C\) forces \((d/p)=-1\), by \(4q+C=T\). Thus a square complement forces \(q\) to avoid all five primes, and a square displacement forces the same avoidance on \(C\). In particular the assignment \((d,e)=(1,5)\) is impossible on the literal progression even though \(2^2-5=-1\) passes the negative Pell test.

These restrictions leave unrestricted kernels and the two scalar norms open. The fixed \(R,M\), eight existing positives, 47 negatives, and \(e=73\) residue are unchanged.


### Replay

Run `python displacement_negative_pell.py`. When enumerating a fixed kernel choose nonnegative J and positive h before unit reduction, so the original element starts at least 2. The local/global countercontrol is scoped to kernel 178; other kernels and individual scalar norms are not excluded.
