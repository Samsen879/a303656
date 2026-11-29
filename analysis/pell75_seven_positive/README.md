**Seven true positives on a new H91 family, with all 47 negatives and the exact \(e=73\) residue.** The positive shifts are \(0,5,8,17,18,26,29\). The family uses an auxiliary Pell equation of discriminant parameter \(75\). Every member has \(v_{67}(t+1)=1\), so the family is disjoint from the earlier \(\sqrt{250}\) family, which represents \(t+1\).

### Construction

Set
\[
Y+Z\sqrt{75}=(26+3\sqrt{75})^{R+Mk},\qquad
t=500Z^4+180Z^2,\qquad k\ge0,
\]
where \(R,M\) are given below. The six old polynomial identities in \(Z\) give shifts \(0,5,17,18,26,29\). The seventh is
\[
\boxed{\quad
t+8=\left(20Z^2+\frac{12-2Y}{5}\right)^2+
     \left(10Z^2+\frac{6+4Y}{5}\right)^2 .
\quad}
\]
Here \(Y^2-75Z^2=1\), and \(Y\equiv1\bmod5\) follows from the unit \(26+3\sqrt{75}\). Thus both coordinates are integers. The small check \(Y=26,\ Z=3\) gives \(42120+8=172^2+112^2\). The CRT below supplies the full negative certificate for the progression \(R+Mk\).

The discriminant choice comes from an elementary projection. For integer vectors \(u,b\), decompose \(b=w+v\) with \(w\) parallel to \(u\) and \(v\) perpendicular to \(u\). On \(Y^2-DZ^2=1\),
\[
\|uZ^2+w+Yv\|^2
=\|u\|^2 Z^4+
 \bigl(2u\mathbin{\cdot}b+D\|v\|^2\bigr)Z^2+\|b\|^2.
\]
The desired middle coefficient determines \(D\). For \(u=(20,10)\) and \(b=(2,2)\) it gives \(D=75\). The same test also rejects a tempting alternative. On \(Y^2-200Z^2=1\), taking \(u=(10,30)\), \(b=(0,3)\) gives
\[
2t+9=\left(10Z^2+\frac{9-9Y}{10}\right)^2+
     \left(30Z^2+\frac{27+3Y}{10}\right)^2.
\]
On every even power of \(99+7\sqrt{200}\), \(Y\equiv1\bmod10\). That entire branch therefore violates a required negative, regardless of the CRT.

For the successful branch, the 38 odd-prime rows below force valuation exactly one. The other nine rows follow from \(64\mid t\) and their offsets’ odd parts being \(3\bmod4\), which remain unchanged modulo \(4\) after removing the power of two. The CRT fixes
\[
2t+73\equiv4259\cdot4017=17108403\pmod{4259^2}.
\]
To choose a row, I intersected the current exponent class with the actual unit orbit modulo the witness prime. After a collision, the candidate lifts modulo \(p^2\) form an affine function of the lift digit, since a unit step fixing the phase modulo \(p\) is \(1+pA\bmod p^2\). Two consecutive lifts suffice to find valuation one if any lift does. The replay uses the resulting rows directly and requires no search.

The \(t\)'s are strictly increasing, and their count up to \(X\) is \(\log X/(4M\log(26+3\sqrt{75}))+O(1)\). This gives a new independent family. The original five-positive octic, the frozen nine-positive family, and the full H91 pattern remain separate results.


### Replay

Run `python pell75.py`. The independent family has seven positive offsets, not a tenth positive for the older frozen family. Its negative witness at t+1 proves disjointness from that family.
