**Two explicit infinite integer families realize the pairs \(4/20\) and \(10/25\), respectively, while retaining all 47 negative blocks and the exact \(e=73\) residue.** Each pair is realized by genuine Gaussian coordinates at the same \(t\). The construction uses the inherited CRT residues and a primitive displacement. The resulting targets lie outside the integral Pell polynomial, so this gives no new frozen norm or full H91 realization.

### Paired norm construction

Write \(N(a)=a_1^2+a_2^2\). The two identities use a primitive integer vector \(d\).

| Required offsets | Target | Equation for \(a\) | Second vector |
|---|---|---|---|
| \(4,20\) | \(t=4N(a)-4\) | \(a\cdot d=1-N(d)\) | \(a+2d\) |
| \(10,25\) | \(t=5N(a)-10\) | \(2a\cdot d=1-3N(d)\) | \(a+3d\) |

Expanding the second norm gives \(t+20=4N(a+2d)\) and \(t+25=5N(a+3d)\), respectively. The factors 4 and 5 are themselves Gaussian norms, so these are integer two-square identities.

At each of the 24 inherited odd-prime rows, keep the frozen target residue modulo \(p^2\). Both required normalized norms are units modulo \(p\). Indeed the negative row imposes \(ct+e\equiv0\bmod p\), and none of the corresponding \(c\,o-e\) for the selected positive offsets \(o\) is zero or as large as \(p\) in absolute value. The norm map over \(\mathbb F_{p^2}\) supplies both unit norms, and a unit coordinate gives a lift modulo \(p^2\). Their difference specifies the local \(d\), which is nonzero modulo \(p\) because the normalized norm difference is 4 or 3. At \(3,7,11,19,23,31\), use local vectors at \(t=0\) modulo \(p^4\). The dyadic choices below give \(t\equiv128\bmod256\).

CRT now gives \(a_0,d_0\bmod L\). A primitive lift \(d=(x,y)\) is elementary. Fix a nonzero representative \(x\), remove from \(|x|\) all prime powers supported on \(L\) by repeated gcds, and call the remainder \(n\). Choose \(y\equiv d_{0,2}\bmod L\) and \(y\equiv1\bmod n\). Local primitivity handles the primes dividing \(L\), so \(\gcd(x,y)=1\). Bézout then corrects \(a_0\) by a multiple of \(L\) to solve the exact dot-product equation. Adding any multiple of \(L(-y,x)\) preserves that equation and every CRT residue. Both resulting target polynomials have positive quadratic leading coefficient.

The negative certificates persist for the entire families. The 24 odd-prime rows retain their original residues modulo \(p^2\), while the other 23 blocks use \(64\mid t\) and the six divisibilities \(p^4\mid t\). In particular
\[
2t+73\equiv4259\cdot4017\pmod{4259^2}.
\]
The imposed \(v_2(t)=7\) certifies the scope. For integral \(Z\ne0\), the Pell polynomial \(20Z^2(25Z^2+9)\) has even binary valuation when \(Z\) is even and valuation 3 when \(Z\) is odd.

### Strict shared-coordinate control

If the two representations share one coordinate, the \(4/20\) pair forces \(t=x^2-4\) or \(x^2+5\), by factoring a difference of squares equal to 16. Both fail \(e=73\) already modulo 4259.

For \(10/25\), the shared-coordinate forms are \(t=x^2+39\) and \(t=x^2-9\). The first fails at 4259. The second has a lift \(x=10951116\bmod4259^2\) with the exact \(e=73\) residue and gives **five** true offsets \(9,10,13,18,25\). It also gives \(t+34=x^2+25\), violating a required negative block. The primitive-displacement construction avoids that shared-coordinate restriction for the named pairs.


### Replay

Run `python replay.py` with Python 3.8 or later. The two families are separate; neither proves a new frozen Pell positive nor the full H91 pattern. For all parameter values, each odd prime power condition persists by CRT. For a small prime, every nonzero constant of the negative forms has absolute value below its fourth power, so its valuation is fixed when the target is divisible by that fourth power. The retained binary residue fixes all binary obstruction tests for the listed forms.
