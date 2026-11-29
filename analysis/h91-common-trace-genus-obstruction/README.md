**The frozen \(+1\) formula cannot be transplanted by rational reparameterization onto the eight-positive auxiliary family. The auxiliary \(+4\) formula cannot be transplanted that way onto the frozen nine-positive family either.** The two substitutions force common-trace curves of genus \(5\) and \(3\), respectively. The obstruction applies even if the substituted inputs are allowed to be arbitrary rational functions, and even after a rational orthogonal change of the two output coordinates.

The \(e=73\) gate is compatible with both models. Their literal traces have the **same** residue \(Z\equiv9824008\bmod4259^2\). The two literal CRT progressions are nevertheless disjoint, as their targets are \(8\) and \(0\bmod49\).

### Why the formulas force a common trace

Write \(t(Z)=500Z^4+180Z^2\). The auxiliary model has \(A^2=1+125Z^2\), with the half-power relation \(Z=2yw/5\), \(y^2-5w^2=1\) used for its eighth identity. The frozen model uses \(Z=2yw\), \(y^2-250w^2=1\).

The auxiliary \(+4\) pair
\[
\left(10Z^2+\frac{4(1-A)}5,\quad 20Z^2+\frac{8+2A}5\right)
\]
has squared norm
\[
t(Z)+4+\frac45(A^2-1-125Z^2).
\]
Thus an arbitrary rational substitution for \(A\) on the frozen curve can preserve the identity only if it supplies the auxiliary **direct** trace square \(1+125Z^2\).

For the frozen \(+1\) pair, set \(V=4w^2(1+250w^2)\). Its squared norm is identically
\[
(20000w^4+280w^2)^2+(10000w^4-360w^2-1)^2
=500V^2+180V+1.
\]
Equality with \(t(Z)+1\) forces \(V=Z^2\), since the other factor \(500(V+Z^2)+180\) is positive at real specializations. Consequently \(Z/(2w)\) supplies the frozen half-power coordinate \(y\). The transplant onto the eight-positive auxiliary curve therefore forces **both doubled traces**, without assuming the donor Pell equation in advance.

### Genus and literal controls

Over \(\mathbb C\), write \(u=y+\sqrt d\,w\). The doubled trace has \(u^2-u^{-2}=cZ\) for a nonzero constant \(c\). The identities
\[
(u+i/u)^2=cZ+2i,\qquad (u-i/u)^2=cZ-2i
\]
give two independent linear square classes. The direct trace instead gives the single quadratic class whose roots are the two finite branch points. The auxiliary and frozen finite branch sets are \(\{\pm i/\sqrt{125}\}\) and \(\{\pm i/\sqrt{250}\}\), which are disjoint. The square classes are independent by their valuations at these distinct roots. At infinity all odd pole classes have the same local square class, so inertia there still has order two.

| Common trace | Degree over the \(Z\)-line | Branch points | Genus |
|---|---:|---:|---:|
| Direct/direct | 4 | 4 | 1 |
| Direct/double | 8 | 5 | 3 |
| Double/double | 16 | 5 | 5 |

The genus follows from Riemann–Hurwitz with ramification index two. A nonconstant rational reparameterization would give a map from a genus-zero curve to one of these positive-genus curves. The bounds also apply to other smooth parameter curves: a transplant in the first direction requires genus at least \(3\), and in the second at least \(5\). These statements concern the specified formulas. They leave isolated representations by other coordinates open.

There is a nonzero rational **direct/direct** control:
\[
Z=\frac{12}{155},\quad A=\frac{41}{31},\quad B=\frac{49}{31},\qquad
A^2=1+125Z^2,\quad B^2=1+250Z^2.
\]
Neither sign of either trace has a rational half-power lift, since the four candidates \((1\pm A)/2,(1\pm B)/2\) are negative or have denominator \(31\) in lowest terms.

At \(p=4259\) the exact \(e=73\) equation for \(v=Z^2\) is \(1000v^2+360v+73\equiv p\cdot4017\bmod p^2\). Modulo \(p\) it has roots \(933,3496\), of which only \(3496\) is square. Its derivative is a unit, so every integer trace passing the gate has \(v\equiv12312006\bmod p^2\), hence \(Z\equiv\pm9824008\bmod p^2\). Both literal seeds use the positive residue. Their separation at \(49\) comes from the auxiliary \(2t-23\equiv-7\bmod49\) gate and the frozen \(7^4\mid t\) guard. The replay checks the original 47 negatives on each progression.



## Replay

Run `python common_trace.py`. The obstruction is for the stated formulas and their nonconstant rational reparameterizations, not for isolated integer representations.
