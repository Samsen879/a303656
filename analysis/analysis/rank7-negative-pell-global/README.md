# Rule out the literal integral negative Pell branch at all heights

Quartic reciprocity and the opposing literal signs exclude x²−CNy²=−1 at every integral height. Exact positive-Pell failure is equivalent to the remaining Ca²−Nb²=1 equation; neither is a direct decision of the actual two-square C or T. Root small controls and literal signs replayed; independent proof queued.

**The literal third-order equation \(x^2-CNy^2=-1\) has no integer solution at any height.** This replaces the previous bounded exclusion for that sign. Here \(N=C-2370^2\) is the certified neighboring prime. For norm \(+1\), the method fails to split \(C\) **if and only if**
\[
Ca^2-Nb^2=1
\]
has a solution in positive integers. Every such solution has \(a\equiv3\bmod4\) and \(4\mid b\). I have neither solved that equation nor recovered a literal factor. **The two-square status of \(C\) and the genus-16 class \(T\) remain UNKNOWN.**

### Global negative-Pell obstruction

The argument applies to any prime \(N\equiv5\bmod8\), even \(c\) coprime to \(N\), and nonsquare \(C=N+c^2\). An integer solution of \(x^2-CNy^2=-1\) would force every prime divisor of \(C\) to be \(1\bmod4\). Under this necessary condition, write \(C=s^2A\) with \(A>1\) squarefree. The factors \(A,N\) are mutual quadratic residues at every prime of the other factor: \(A\equiv(c/s)^2\bmod N\), and \(N\equiv-c^2\bmod p\) for \(p\mid A\).

For this decomposition of the squarefree discriminant \(AN\), the rational quartic symbols must agree if the real field has a unit of norm \(-1\). Proposition 5 of Fouvry and Klüners identifies equality with total reality of the corresponding cyclic quartic extension unramified at finite places. Their Lemma 8 gives equality of the narrow and ordinary class groups when a norm-\(-1\) unit exists, which then forces total reality. [Fouvry–Klüners, *On the negative Pell equation*, Lemma 8 and Proposition 5](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n3-p13-p.pdf)

In the present family the symbols are
\[
[A,N]_4=\left(\frac cN\right),\qquad
[N,A]_4=\left(\frac2C\right)\left(\frac cC\right).
\]
The first uses \((s/N)=(N/s)=(-1/s)=1\). The second follows prime by prime from \(N\equiv-c^2\) and \((-1/p)_4=(2/p)\). The odd part of \(c\) has the same Jacobi symbol against \(C\) and \(N\), since \(C\equiv N\) modulo that odd part. The product of the two quartic symbols is therefore \((2/N)=-1\): if \(4\mid c\), the residues \(C,N\bmod8\) agree, and if \(c\equiv2\bmod4\), they differ by \(4\) and the single factor of \(2\) in \(c\) cancels the change. The literal signs are **\((-1,+1)\)**. No factorization of the literal \(C\) enters the check.

This resolves the integer equation only. For instance, \(41=5+6^2=4^2+5^2\) has the rational negative-norm point \(14^2-205=-3^2\) and still has no integer negative unit. Also, \(261=5+16^2=3^2\cdot29\) shows why removing square content requires care: the unscaled equation fails modulo \(3\), while \(12^2-5\cdot29=-1\) in the squarefree reduction.

### What remains for positive units

Let \(x+y\sqrt{CN}\) be the fundamental positive norm-one unit in \(\mathbb Z[\sqrt{CN}]\). The two gcds \(\gcd(x\pm1,C)\) give saturated complementary blocks. If they are trivial, all of \(C\) lies on one side of the coprime pair \((x+1)/2,(x-1)/2\). These are integers since \(CN\equiv5\bmod8\) forces \(4\mid y\) and \(x\) odd.

If \(N\) lies on the same side as \(C\), the two terms are a square and \(CN\) times a square. The fundamental unit would be the square of a smaller positive unit or of a negative unit. Minimality and the global obstruction rule out both. Thus the terms are \(Ca^2,Nb^2\) in some order.

The branch \(Nb^2-Ca^2=1\) is impossible on the literal input. Modulo \(8\) it forces \(b\) odd and \(a\equiv2\bmod4\). The equation makes \(N\) a square modulo the odd part of \(a\), giving \((a/N)=(2/N)=-1\). But \(ca\) is a square root of \(-1\bmod N\), so \((ca/N)=-1\). This would require \((c/N)=+1\), contrary to the literal value \(-1\).

Conversely, \(Ca^2-Nb^2=1\) produces a positive unit with real part \(Ca^2+Nb^2\equiv-1\bmod C\). It is an odd power of the fundamental positive unit, so the fundamental unit has that same uniform sign. Every positive unit then gives a trivial split. The congruences on \(a,b\) follow from reduction modulo \(8\) and from \((a/N)=(c/N)=-1=(-1/a)\), using the equation modulo \(a\).

### Standalone replay

The checker takes the previously certified primality of the literal \(N\) as input. I reran its 38-row ECPP certificate. The continued-fraction code below runs only on the three small controls.

Run `python3 -I -B check.py` in this directory.
