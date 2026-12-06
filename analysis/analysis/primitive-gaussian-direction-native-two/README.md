I found **two original-exponent, ordinary-height targets with two true sums of squares** using a non-axis Gaussian rectangle. One retains the complete Fano rows at **1181 and 53** and all six tested inert-prime exclusions. The other retains **1181, 29, and 53**, with a verified failure at 7. Both use the original labels \(H=25+3^{184756}\) and \(h_2=25+3^{45220}\). The full seven-prime target remains open.

| \(U\bmod 2^{32}\), where \(n=25+U^2\) | Complete Fano rows | \(U\bmod p^2\) in that order | Inert control |
|---:|---|---|---|
| 3983127259 | \(1181,53\) | \(591682,1114\) | All seven remainders coprime to \(7,11,19,23,31,101399\) |
| 2750686779 | \(1181,29,53\) | \(61411,726,743\) | Rows \(1,3,5,7\) have valuation exactly 1 at \(7\) |

Both targets satisfy \(H<n\le2H\) and \(U\equiv2\pmod3\). Their \(U\bmod64\) residues are 27 and 59, respectively.

### Exact criterion for a movable Gaussian direction

Set \(b=3^{46189},\ a=3^{22610},\ A=(b^2-a)/2,\ B=(b^2+a)/2\). Choose positive \(u\mid A,\ v\mid B\) and write \(s=A/u,\ t=B/v,\ F=s^2+t^2,\ C=u^2+v^2\). A primitive Gaussian direction \(\gamma\) gives orthogonal sides \(u\gamma,iv\gamma\). Write \(D=N(\gamma)\). The unique base vertex with the prescribed norm increments \(A,B\) is
\[
Z=\frac{\gamma}{2D}\bigl(s+it-D(u+iv)\bigr).
\]
Here \(D\) is odd because \(B=2v\operatorname{Re}(Z\overline{i\gamma})+v^2D\) is odd.

For odd \(D\), an integral rectangle of this form exists **if and only if**
\[
 s\equiv u,\quad t\equiv v\pmod2,\qquad
 D\mid\frac{F}{\gcd(s,t)},\qquad
 \text{every prime dividing \(D\) is \(1\bmod4\)}.
\]
Indeed, integrality requires \(\bar\gamma\mid s+it\), followed by the two parity tests, since \(\bar\gamma\) is a unit modulo 2. For a split prime \(p=\pi\bar\pi\), a primitive divisor can use only one orientation. Its available depth is
\[
\max\{v_\pi(s+it),v_{\bar\pi}(s+it)\}
=v_p(F)-v_p(\gcd(s,t)).
\]
Choosing the available orientation independently at each prime proves sufficiency. Every pair of nonzero perpendicular integer side vectors can be written with a common primitive direction in this way. Thus the criterion covers every integer orthogonal rectangle with these prescribed increments.

For the new witnesses \(D=13\), with \(\gamma=3\pm2i\). The two actual Gaussian coordinates are \(2Z(Z+u\gamma+iv\gamma)\) and \(2(Z+u\gamma)(Z+iv\gamma)\). Their norms are \(n-H\) and \(n-h_2\) for the same \(n\).

### An obstruction to rotating the previous factor pair

For any \(D\) in this chart, \(U=b^2+2N(Z)\) satisfies
\[
2DU=F+CD^2,\qquad (CD-U)^2=U^2-CF.
\]
The Fano row at \(73\) requires \(U^2\equiv1\pmod{73}\). In the previous \(53\)-marked axis witness, \((u,s,v,t)\equiv(0,66,24,46)\pmod{73}\). Independently exchanging either divisor with its complement gives \(1-CF\equiv20,42,42,20\pmod{73}\). Both values are nonsquares. **All four orientations of that factor pair fail at \(73\) for every primitive twist**, even before imposing height. The test uses no division modulo \(73\), so it also covers \(73\mid D\). It applies to any replacement with the same four residues.

### Standalone replay

This Python replay uses exact cyclotomic division and verifies the two norm identities, all 49 split-prime reads, the inert controls, and the four negative orientations. It ran in under one second.

Run `python3 -I -B check.py` for the standalone exact replay.
