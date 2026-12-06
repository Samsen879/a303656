**The literal two-anchor line has an exact local-solvability boundary.** At every odd prime, the unrestricted line is locally soluble unless that prime is \(3\bmod4\) and has odd valuation in \(C\). The line also has a \(2\)-adic point, and the unit branch at \(53\) survives to every depth. Thus further local testing of the unrestricted line can give a negative verdict only by detecting a genuine odd inert factor of \(C\). An integral point remains a separate question. **Literal \(C\) is still UNKNOWN.**

### The local criterion

Keep the two literal anchors \(z,u\) from the preceding turn. Set \(\delta=z-u\) and \(M=C-u^2\). The line is
\[
B^2+(uV+\delta)^2=CV^2.
\]
The literal computation verifies \(\gcd(C,u\delta)=1\).

The following argument applies to any positive odd target \(D\) in place of \(C\) with \(\gcd(D,u\delta)=1\).

- **Odd \(p\nmid D\).** Write \(\delta=p^e d\) with \(d\) a unit, and set \(V=p^e T,\ B=p^e Y\). If \(M=D-u^2\) is a unit, the completed-square equation modulo \(p\) is
  \[
  (MT-ud)^2-MY^2=Dd^2.
  \]
  Its nonzero right side is represented: the two sets of scaled squares used to solve it each have \((p+1)/2\) elements in \(\mathbb F_p\), so they intersect. The resulting point is nonsingular and lifts. If \(p\mid M\), the scaled equation is linear in \(T\bmod p\), with unit coefficient \(-2ud\), so it also lifts.
- **\(p\mid D,\ p\equiv1\bmod4\).** Take \(V=0\) and \(B=\delta\sqrt{-1}\) in \(\mathbb Z_p\).
- **\(p\mid D,\ p\equiv3\bmod4\).** Any solution has \(V\) a unit, since \(V\equiv0\bmod p\) would force \(B^2\equiv-\delta^2\bmod p\). The valuation of a nonzero sum of two squares at \(p\) is even, so \(v_p(D)\) must be even. Conversely, if \(D=p^{2m}d_0\) with \(d_0\) a unit, substitute \(uV+\delta=p^m R,\ B=p^m S\). The reduced equation modulo \(p\) is
  \[
  R^2+S^2=d_0(\delta/u)^2.
  \]
  This has a nonsingular solution by the same square-set argument and lifts to the full equation.

For literal \(C\), \(F(2)/4\equiv1\bmod8\), where \(F(V)=CV^2-(uV+\delta)^2\), so \(V=2\) gives a \(2\)-adic point. The real place is soluble since \(M>0\). At the rational level, a point on the line is equivalent to an **ordinary** two-square representation of \(C\): divide a point by \(V\) in one direction, and scale a representation \(C=x^2+y^2\) by \(V=\delta/(x-u)\) in the other, choosing the sign of \(x\) to avoid \(x=u\). Rational two-square representations of an integer imply integer ones by the inert-valuation criterion.

### The entire literal unit branch at \(53\)

Here \(v_{53}(\delta)=v_{53}(M)=1\). For any \(w\in53\mathbb Z_{53}\), let \(s\) be the unique lift satisfying
\[
s^2=C-w^2,\qquad s\equiv u\bmod53.
\]
Then
\[
V=\frac{\delta}{s-u},\qquad B=Vw
\]
is an exact solution with \(V\) a unit, because \((s-u)(s+u)=M-w^2\) has valuation one and \(s+u\) is a unit. Conversely, every solution with \(V\) a unit is obtained this way, by taking \(w=B/V\) and \(s=u+\delta/V\).

Thus the necessary class \(V\equiv21\bmod53\) contains solutions at every depth. As a finite replay, \(w=53\) gives
\[
(V,B)\equiv(31945765609422,\ 12113936192619)\pmod{53^8}.
\]
This is a parametrization in \(\mathbb Z_{53}\), not an integral witness.

### Exact integral controls on the same target

Take \(D=4793=68^2+13^2\) and \(u=68\). The anchor norm \(M=169=5^2+12^2\) is square. Both \(z=4\) and \(z=64\) are genuine anchors. Both lines have points at every place, even with the coefficient primitivity condition \(\gcd(V,z-u)=1\) locally: the only prime dividing \(z-u\) is \(2\), where odd \(V\) works. Their integral outcomes differ.

| Anchor \(z\) | Anchor norm | Exact integral outcome |
|---:|---:|---|
| \(4\) | \(4^2+69^2\) | \(V=34,\ B=698\) works, with \(\gcd(B,4793)=1\) |
| \(64\) | \(11^2+24^2\) | No integral point |

The integral check is complete. Put \(L=169V-68(z-68)\). The transformed equation factors as
\[
(L-13B)(L+13B)=4793(z-68)^2.
\]
Check the signed divisor pairs and require the inverse formulas for \(V,B\) to be integral. For \(z=64\), none qualify. This makes the gap precise: **even everywhere locally primitive line points need not give an integer point on that line.** The square-\(M\) factorization used for this control does not apply to literal \(C\), whose \(M\equiv5\bmod8\).

### Standalone replay

Run `python3 -I -S -B verify.py`.

Verified output:

```text
literal 1 21 31945765609422 12113936192619
controls [(-3656, 47192), (34, 698)] []
```