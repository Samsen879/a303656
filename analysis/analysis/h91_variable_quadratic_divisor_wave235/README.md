I found an obstruction for an infinite family of variable quadratic covers. On the frozen H91 orbit, a split fiber in this family requires the cover parameter to grow at least as \(Z^{2/5}\). An exact divisor test also excludes some unbounded parameter families at every height, including families that pass the \(2\)-adic and \(5\)-adic square tests. The protected replay passed all nine positive identities, all 47 negative checks, and the exact \(e=73\) gate. There is no new tenth witness.

### Exact split-fiber test

For \(k\ge22\) with \(k\equiv\pm3\bmod25\), put
\[
c=\frac{k^2-9}{5},\qquad
\Delta_k(Z)=4k^2Z^2+5-c^2.
\]
The cover \(Y^2=\Delta_k(Z)\) comes with the identity
\[
W(Z)=(10Z^2-c)^2+Y^2.
\]
It is genuinely quadratic over \(K(T)\), where \(K=\mathbb Q(\sqrt{10})\) and \(T=X+\sqrt{250}Z\). Substituting \(Z=(T-T^{-1})/(2\sqrt{250})\), the numerator of the radicand, up to a nonzero scalar, is \(T^4-\bigl(2+250(c^2-5)/k^2\bigr)T^2+1\). Its middle coefficient is less than \(-2\), so the numerator has simple roots.

The frozen orbit has \(Z>0\) and \(Z\equiv8\bmod10\). Because \(5\mid c\), the radicand is \(4\bmod5\). A rational number that is square in \(K\) is either a rational square or ten times one. The second case has odd \(5\)-valuation and is impossible here. Thus a split frozen fiber is equivalent to an integer square \(\Delta_k(Z)=Y^2\), and it would directly supply integer coordinates for \(W\).

There is a square in \(\mathbb Q_2\) **exactly when \(k\equiv2\bmod4\)**. For odd \(k\), \(8\mid c\) and \(\Delta_k\equiv5\bmod8\). For \(4\mid k\), \(c^2\equiv9\bmod16\) and \(\Delta_k\equiv12\bmod16\). For \(k\equiv2\bmod4\), \(c\equiv-1\bmod32\) and \(\Delta_k\equiv4\bmod32\), which gives a \(2\)-adic square. All the named covers pass the \(5\)-adic square test.

In the surviving class put \(M=(c^2-5)/4>0\). The split-fiber condition is exactly
\[
\boxed{\quad e\mid M,\qquad 1\le e\le\sqrt M,\qquad e+M/e=2kZ.\quad}
\]
Indeed, the factors are \(e=(2kZ-|Y|)/2\) and \(f=(2kZ+|Y|)/2\). Conversely, the displayed test gives \(Y=M/e-e\). The exact factor equation also forces
\[
k\mid25e^2-11.
\]
To see this, reduce \(25ef=(k^4-18k^2-44)/4\) modulo \(k/2\) and use \(f\equiv-e\bmod k/2\). Both factors are odd, so \(25e^2-11\) is even, upgrading divisibility from \(k/2\) to \(k\).

This gives a search by the **smaller factor** \(e\). For each prescribed \(e\), only divisors \(k\) of the explicit positive integer \(25e^2-11\) can occur. For example, \(3\mid k\) is impossible because \(11\) is nonsquare modulo \(3\). Therefore every \(k=78+300j\), \(j\ge0\), passes the two local square tests above and has no split frozen fiber.

### Height bound and controls

The divisibility yields \(e\ge\sqrt{k+11}/5\), and \(M<k^4/100\). Consequently
\[
Z=\frac{e+M/e}{2k}
<\frac{k}{20}+\frac{k^{5/2}}{40}
<\frac{k^{5/2}}{20}.
\]
In particular a split requires **\(k^5>400Z^2\)**. This holds when \(k\) varies with the frozen index as well as when \(k\) is fixed. Since every frozen \(Z\) is at least \(2496966\), it excludes every admissible \(k\le1000\) simultaneously.

- **Frozen negative control, \(k=22\).** Here \(c=95\) and \(M=2255\). The only possible smaller divisor satisfying the forced congruence is \(e=11\). Its divisor sum is \(216\), which would require \(44Z=216\).
- **Exact split control in a neighboring coefficient class.** At \(k=542,\ Z=60,\ c=58751\), the original polynomial satisfies \(W(60)=(-22751)^2+27902^2\). This control lies outside the frozen orbit and \(5\mid c\) family. Indeed, \(c\equiv1\bmod5\) makes its radicand \(3\bmod5\) at every frozen \(Z\).


### Replay
Run `python3 -I -B replay.py h91_crossphase.py` using the [pinned protected fixture](https://raw.githubusercontent.com/Samsen879/a303656/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py). Root replay passed all 9 positive identities, 47 negative checks, the exact e=73 boundary and both split-fiber controls. No tenth witness.