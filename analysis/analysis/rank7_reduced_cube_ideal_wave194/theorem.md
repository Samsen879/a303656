**I eliminated the entire reduced \(2,3\)-smooth class branch of the literal rank-7 cube-norm search.** There were 71 possible exponents, \(142\le k\le212\), and none gave a class of order three. The reduction also provides a way to recover an exact norm or proper divisor from a small ideal certificate, without enumerating cubic fields. **The literal \(C\) and genus-16 class \(T\) remain UNKNOWN.**

### Smaller certificates for the cube-norm route

Keep the certified donor \(P=s^2-C\), with \(s=\lfloor\sqrt C\rfloor+452\), and put \(\omega=(1+\sqrt{-P})/2\). A solution of
\[
X^2+PY^2=C^3,\qquad \gcd(Y,C)=1
\]
gives an oriented ideal \(J\) of norm \(C\) whose cube is \((X+Y\sqrt{-P})\). Indeed the element cannot vanish at both primes over any rational prime dividing \(C\). The class of \(J\) has order exactly three. Principality would give an integral norm \(C\), and even the equation \(m^2+Pn^2=4C\) is impossible. It forces \(m\equiv\pm2s\bmod P\) and \(|m|<2s<P/2\).

Choose a reduced ideal \(I\) in the inverse class, with norm \(a\), and write \(I^3=(\alpha)\), where \(\alpha=(x+y\sqrt{-P})/2\). The necessary certificate bounds are
\[
a\le\left\lfloor\sqrt{P/3}\right\rfloor,\qquad
x^2+Py^2=4a^3,\qquad
0<|y|\le\left\lfloor\sqrt{4a^3/P}\right\rfloor,\qquad
\gcd(y,a)=1 .
\]
The bounds on \(a\) and \(y\) have **213 and 107 bits**, respectively, on the literal input. To see the gcd condition, write \(\alpha=u+y\omega\). If a prime dividing \(a\) also divides \(y\), the norm equation forces it to divide \(u\). This would make \(I^3\) divisible by a rational prime ideal \((p)\). But \(I\) is primitive and \(a<P\), so its support has only one orientation at each prime. The same observation excludes \(y=0\). [Background on reduced imaginary quadratic ideal classes](https://studylib.net/doc/10496710/order-computations-in-generic-groups-andrew-v.-sutherland)

There is no orientation search once \((a,x,y)\) is supplied. Compute
\[
r_3=-\frac{x-y}{2}\,y^{-1}\pmod{a^3},\qquad r=r_3\bmod a.
\]
The norm equation gives \(r_3^2-r_3+(P+1)/4\equiv0\bmod a^3\). Thus \(I=(a,\omega-r)\), and \(I^3=(a^3,\omega-r_3)=(\alpha)\), with equality in the last step by the norm. If
\[
C=aU^2+(1-2r)UV+
  \frac{r^2-r+(P+1)/4}{a}V^2 ,
\]
then \(\beta=aU+(\omega-r)V\) has norm \(aC\) and \(\beta^3/\alpha\) is integral of norm \(C^3\). Since \(P\equiv7\bmod8\), an odd-norm integer has integral coordinates in \(1,\sqrt{-P}\). The resulting \((X,Y)\) gives either a proper \(\gcd(Y,C)\) or a root \(X/(sY)\) of \(-1\bmod C\) and exact Gaussian coordinates. The case \(C\mid Y\) would force \(C\mid X\) and give the already excluded norm \(C\).

### Literal check and controls

Since \(P\equiv1\bmod3\), the prime \(3\) is inert in \(\mathbb Q(\sqrt{-P})\) and cannot divide the norm of a primitive ideal. So reduced \(2,3\)-smooth \(a\) must be \(2^k\). The bounds above leave exactly \(142\le k\le212\). The two ideals of norm \(2\) are conjugate, so one Hensel chain suffices. I lifted \(\omega\equiv0\bmod2\) through \(2^{636}\) and Gauss-reduced the ideals at exponents \(3k\). Every reduced leading coefficient was greater than \(1\), certifying that none of those cubes is principal.

The same test hits \(k=1\) for \(P=31\) and \(k=3\) for \(P=367\). The oriented back-lift reproduces the prior cube witnesses \((1201,4)\) and \((12431,1328)\) and recovers \(113=7^2+8^2\) and \(929=20^2+23^2\). The separate \(P=79,C=65\) control has only nonprimitive cube witnesses, extracting \(5\) and \(13\). The \(P=47,C=17\) control has no cube witness and has the verified exponent-five witness. The true negative \(869\) has \(v_{11}=1\).

The unresolved part is finding a short torsion certificate whose reduced norm has an odd split prime, or finding a witness outside the primitive cube route. The 107-bit bound is on one certificate coordinate and does not make the full search tractable by itself.

`python3 -I -B check.py` replays the 71-case literal gate and two small order-three controls. Additional controls in the text concern dependent work, not this replay. Uses the prior donor primality from #1903; source theory and reduced-ideal back-lift pending independent review.
