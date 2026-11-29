**No rational direct/direct common trace can pass the native \(e=73\) gate at 4259.** The obstruction already holds modulo 4259, even though the trace equations have a \(4259\)-adic solution with the exact required valuation \(v_{4259}(2t+73)=1\). The two mod-49 branches behave differently. The auxiliary branch \(t\equiv8\pmod{49}\) is impossible already modulo 7. The frozen branch \(t\equiv0\pmod{49}\) has a nonzero rational common trace.

Write the common-trace equations as
\[
 A^2=1+125Z^2,\qquad B^2=1+250Z^2,\qquad t=500Z^4+180Z^2.
\]
The result concerns every rational triple \((Z,A,B)\) on these equations, with no restriction to either literal Pell progression.

### Elliptic model and rational reduction image

For \(Z\ne0\), set
\[
 s=\frac{5Z}{A+1},\quad v=B(1-5s^2),\quad
 x=\frac{v+1}{2s^2}+\frac{15}{2},\quad y=\frac{x}{s}.
\]
The two trace equations give \(v^2=25s^4+30s^2+1\), hence \(s^2(x-5)(x-10)=x\). The elliptic model and inverse on this chart are
\[
 E:\ y^2=x(x-5)(x-10),\qquad
 s=x/y,\quad
 Z=\frac{2s}{5(1-5s^2)},\quad
 A=\frac{1+5s^2}{1-5s^2},\quad
 B=\frac{(2x-15)s^2-1}{1-5s^2}.
\]
At \(Z=0\), the four sign choices for \((A,B)\) extend to the four points of \(E[2]\). At any prime \(p\nmid10\) where \(Z\) is a unit and \(A,B\) are integral, the forward formulas have unit denominators and yield \(x,y\) units. Indeed, \(1-5s^2=2/(A+1)\) and \(s^2(x-5)(x-10)=x\).

**The exact image of \(E(\mathbb Q)\) in \(E(\mathbb F_{4259})\) is the subgroup killed by \(1420\).** Here is a rank and saturation proof that does not require a full Mordell–Weil generator.

Translate \(X=x-5\) to \(E_0:y^2=X^3-25X\). Its 2-isogenous curve is \(E':y^2=X^3+100X\). On \(y^2=X^3+bX\), use the squareclass map \(X\), with values \(1\) at infinity and \(b\) at \((0,0)\). Its kernel is the image of the dual isogeny. This follows from the isogeny formulas: a nonzero square coordinate \(X=u^2\) lifts by solving \(X'^2-4u^2X'-4b=0\), whose discriminant is \(16(y/u)^2\). The nonzero 2-torsion preimage of \((0,0)\) exists exactly when \(b\) is square. The standard index formula is \(2^r=|\alpha(E_0)|\,|\alpha(E')|/4\). [Cremona, *Elliptic Curve Algorithms*, §3.6](https://johncremona.github.io/book/fulltext/chapter3.pdf)

The image on \(E_0\) consists of all four classes \(1,-1,5,-5\), supplied by its 2-torsion. On \(E'\), the possibilities are \(1,2,5,10\). The point \((5,25)\) supplies class 5. Class 2 would give \(w^2=2m^4+50n^4\) with \(\gcd(m,n)=1\). Modulo 5 first forces \(5\mid m,w\). Dividing by 25 then forces \(5\mid n\). This excludes class 2 and, by multiplication by class 5, class 10. Thus the rank is exactly one.

Let \(P=(1,6)\) on \(E\). Good reduction at 11 gives \(\#E(\mathbb F_{11})=12\) and \([4]\bar P=(3,8)\), so \(P\notin3E(\mathbb Q)\). Good reduction at 7, where the group has order 8, excludes rational 3-primary torsion. Consequently, if \(G\) generates the free rank-one quotient, \(P=mG+T\) has \(3\nmid m\). At 4259 the group has order \(4260=3\cdot1420\), and \([1420]\bar P=O\). Rational torsion reduces to points killed by \(1420\), so \([1420]\bar G\) is killed by both \(3\) and \(m\). This proves containment in the claimed subgroup. For equality, \(\bar P\) has order 710 with \([355]\bar P=(5,0)\). The rational 2-torsion point \((0,0)\) supplies a second coset and gives all 1420 points.

### The two gates

- **Mod 49.** If \(t\) is integral at 7 then \(Z\) is integral there, by the leading term of \(t\). The simultaneous trace-square test modulo 7 allows precisely \(Z=0,\pm2\), giving \(t=0,5,5\), respectively. This excludes the auxiliary value \(8\bmod49\). For the frozen value, \([2]P\) gives the genuine rational triple
  \[
  (Z,A,B)=
  \left(\frac{1494696}{566395},-\frac{3344161}{113279},
  -\frac{4728001}{113279}\right).
  \]
  Here \(Z\equiv0\pmod{49}\), so \(t\equiv0\pmod{49}\). This triple has \(2t+73\equiv1020\pmod{4259}\).

- **Native \(e=73\).** Put \(p=4259\). If \(v_p(Z)<0\), then \(v_p(2t+73)=4v_p(Z)<0\). Otherwise \(p\mid2t+73\) requires \(1000(Z^2)^2+360Z^2+73=0\) modulo \(p\). Its roots are 933 and 3496, of which only 3496 is square. At \(Z=2754\), the two signs of each trace give the following points. At \(Z=-2754\), the resulting points are their negatives.

  | \(Q\in E(\mathbb F_p)\) | \([1420]Q\) |
  |---|---|
  | \((746,1202)\) | \((21,2697)\) |
  | \((1336,497)\) | \((21,1562)\) |
  | \((2965,4221)\) | \((21,1562)\) |
  | \((3864,673)\) | \((21,2697)\) |

  Both outputs have order 3. All eight points therefore miss the rational reduction image. In contrast, the local triple modulo \(p^2\) is
  \[
  (Z,A,B)=(9824008,10772747,10085461),\qquad
  2t+73\equiv4017p\pmod{p^2}.
  \]
  The trace roots are units and lift by Hensel. The same local conditions at 4259 and on the frozen branch at 7 can even use a single integer trace input \(Z=789804491\), which is \(0\bmod49\) and \(9824008\bmod p^2\). Its trace square roots at those two places do not extend to a common rational pair.

This rules out the direct/direct construction with the **named** 4259 negative certificate, including for integral traces and with the literal progressions dropped. It leaves individual integer norm representations on either Pell progression, and \(e=73\) certificates at other primes, open.



## Replay

Run `python direct_trace.py`. The obstruction concerns the direct/direct family and the named inert prime, not all H91 constructions.
