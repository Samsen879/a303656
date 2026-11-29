The Pell-75 progression has a new uniform integer identity at **\(t+72\)**. The projection template gives exactly the shifts \(5,8,72,317,\ldots\). Inside \([0,44]\), I also proved a stronger obstruction: **even arbitrary rational-function coordinates on the Pell-75 conic give exactly the seven old shifts \(0,5,8,17,18,26,29\)**. All 47 negative gates and the exact \(e=73\) residue hold on the unchanged progression.

### Exact projection classification

Write \(t=500Z^4+180Z^2\) on \(Y^2-75Z^2=1\). In the projection template the coordinate vector is
\[
uZ^2+\lambda u+\mu YJu,\qquad Ju=(-u_2,u_1),
\]
where \(u,\lambda,\mu\) are rational and \(\|u\|^2=500\). This includes arbitrary rational orientations of the leading vector. Matching the middle and constant coefficients gives
\[
1000\lambda+37500\mu^2=180,\qquad o=500(\lambda^2+\mu^2).
\]
With \(j=75\mu\) these imply
\[
45o-104=(150\lambda-2)^2,\qquad j^2=25-(150\lambda-2).
\]
If \(o\) is an integer, both rational square roots here are integers. The condition \(45\mid(25-j^2)^2+104\) is equivalent to \(3\mid j\) and \(5\nmid j\). Indeed, modulo \(9\) it forces \(j^2=0\), and modulo \(5\) it requires \(j^4=1\).

Consequently the **complete set of integer shifts** in this template is
\[
\boxed{\quad o=\frac{9a^4-50a^2+81}{5},\qquad a\in\mathbb Z,\quad 5\nmid a.\quad}
\]
For sufficiency, orient \(u=(20,10)\) and choose the sign of \(a\) so that \(a\equiv1\) or \(2\bmod5\). The coordinates are
\[
20Z^2+\frac{6(3-a^2)-2aY}{5},\qquad
10Z^2+\frac{3(3-a^2)+4aY}{5}.
\]
They are integers on the literal orbit because \(Y\equiv1\bmod5\). Taking \(a=-3\) gives
\[
\boxed{\quad t+72=
\left(20Z^2+\frac{6Y-36}{5}\right)^2+
\left(10Z^2-\frac{12Y+18}{5}\right)^2.\quad}
\]
The small coordinate check is \(42120+72=204^2+24^2\) at \((Y,Z)=(26,3)\). The CRT below proves the same identity with all 47 gates at every \(m=R+Mk\), \(k\ge0\).

### Completeness in the original range

Parametrize the conic by
\[
Z=\frac{2s}{1-75s^2},\qquad Y=\frac{1+75s^2}{1-75s^2}.
\]
The replay checks 11 parameter classes modulo \(p^2\), using only \(p=3,7,11,19\). For each of the other 38 shifts in \([0,44]\), at least one class has denominator prime to \(p\) and \(v_p(t+o)=1\) throughout. A rational sum of two squares has even valuation at these primes. If a rational-function identity existed, an integer specialization in that class could avoid the finitely many poles and would contradict the valuation.

The same proof excludes any **fixed** rational-function formula working on infinitely many members of the CRT progression, since their distinct conic parameters would force an identity. Individual additional representations remain a separate question. Three strict integer controls do hold throughout the actual progression:
\[
t+1\equiv67\cdot35\pmod{67^2},\qquad
t+10\equiv11\cdot6\pmod{11^2},\qquad
t+20\equiv23\cdot16\pmod{23^2}.
\]
In particular, the \(t+1\) obstruction separates this family from the frozen Pell-250 family, which has an integer representation at that shift.


### Replay

Run `python pell75_projection.py`. The new positive at offset 72 lies outside 0–44. Completeness on 0–44 is for rational-function identities on the conic only; isolated integer values are not generally excluded.
