**For the frozen Pell-250 family, \(+2\) and \(+10\) are the only unfilled offsets that survive the single affine square-cover construction described below.** The selection holds even for rational cover shifts chosen afresh at each protected index. Both survivors have genuine off-progression norm controls, but neither has a certified protected integer witness.

### Factorization and cover selection

The unfilled offsets are \(2,4,8,9,10,20,25\). In the original \(Z\) coordinate, \(+9\) splits into two even quadratics, and \(+20\) splits into the conjugate pair
\[
t+20=20(5Z^2+Z+1)(5Z^2-Z+1).
\]
The other five quartics are irreducible over \(\mathbb Q\). Indeed a factorization into monic quadratics of the even quartic either has no linear terms, requiring \(81-5h\) to be a square, or has opposite linear terms and equal constants, requiring \(h/500\) to be a square. There are no real linear factors.

A different construction for the irreducible offsets uses the Pell trace \(Y\):
\[
125(t+h)=P_h(Y)=Y^4+88Y^2+125h-89.
\]
Adjoin one square \(w^2=Y^2+c\), with rational \(c\), and require the resulting quartic in \(w\) to be a Gaussian norm over \(\mathbb Q(w)\). Since the quartic is monic, Gaussian factorization lets any such norm be written using a monic Gaussian quadratic. The zero cubic and linear coefficients force its squared norm to have the form
\[
(w^2+b)^2+(aw+d)^2,\qquad ad=0.
\]
The constant-imaginary branch would require \(d^2=-25(81-5h)\), which fails for all seven offsets. The other branch has the exact parametrization
\[
a\ne0,\qquad
c=44-\frac{a^2}{4}-\frac{25(81-5h)}{a^2},\qquad
b=44-c-\frac{a^2}{2}.
\]
At any integer trace where \(w\) is rational, this gives rational Gaussian coordinates for \(125(t+h)\). Divide by \(10+5i\), then remove denominators by Gaussian gcd descent, to obtain integer coordinates for \(t+h\).

### Why only \(+2\) and \(+10\) survive on the protected orbit

The real coordinate of this norm is \(x=Y^2+44-a^2/2\). On the frozen progression, \(Y\equiv1\bmod16\) and \(64\mid t\). A rational two-square representation of an integer has integral coordinates at \(2\), so \(a\) must be even in \(\mathbb Z_2\). Consequently \(x\equiv3\) or \(5\bmod8\), hence \(x^2\equiv9\bmod16\). The other square must satisfy
\[
(aw)^2\equiv125h-9\pmod{16}.
\]
Among the seven unfilled offsets this leaves exactly **\(2\) and \(10\)**. For these two, the dyadic condition really does lift: for any nonzero even \(a\), \(P_h(Y)-x^2\equiv1\bmod8\), so one can take its square root in \(\mathbb Q_2\) and divide by \(a\) to obtain \(w\).

There is also an exact distinction between fixed and moving cover shifts. The only **integral** shifts \(c\) in the classification are \(-182,10\) for \(+9\) and \(30,318\) for \(+25\). All are \(2\bmod4\), so none can equal a difference of integer squares. For any nonzero rational \(c\) that does lift at an integer \(Y>0\), its reduced denominator must be a square \(d^2\), and
\[
d\,|c|\ge Y.
\]
This follows from \(|w-Y|\ge1/d\) after choosing \(w\ge0\). Thus the surviving \(+2\) and \(+10\) constructions require genuinely moving parameters to reach unbounded protected heights.

At the off-progression trace \(Y=1\), \(a=10\) gives \(c=5/4\) for \(+2\) and \(c=45/4\) for \(+10\). The actual scaled Gaussian pairs are \((-5,15)\) and \((-5,35)\). These verify the two constructions without asserting a protected hit. The replay rechecks all 47 original negatives, especially \(e=73\), on the unchanged orbit. No GitHub writes were made.


Run `python -I -S check.py`. If an integral (c) occurs, (a^2) is a root of the monic integer polynomial ((a^2)^2-4(44-c)a^2+100(81-5h)), hence (a) is integral; reduction modulo 4 makes it even. A zero shift would give (b^2=125h-89), excluded by the exact table. The finite list of integral shifts therefore tests every integral shift of this construction. All constants are those of the fixed nine-positive family, not a global exclusion of offsets.
