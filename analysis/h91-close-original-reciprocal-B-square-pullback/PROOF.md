# No ordinary rational point on the final H91 B+ square pullback

Use the exact original reciprocal branch statement [#3321](https://github.com/Samsen879/a303656/pull/3321) and the sole surviving genus-one/square reduction [#3330](https://github.com/Samsen879/a303656/pull/3330). This closes that specifically identified family of reciprocal changes with nonzero rational product, not arbitrary integer cofactors or A303656 itself.

**The surviving \(B_+/\delta=11\) square test has no ordinary rational point.** The genus-one quotient has rank exactly one. At \(47\), its rational points reduce into ten certified disks. Nine give a nonsquare unit in the exact square test. In the tenth, the test has order four and leading coefficient \(-25\), again a nonsquare at \(47\).

### Elliptic model and rank

Set \(t=m-1\) on \(w^2=3036m^4-6160m^2+3125\). An explicit birational map is
\[
X_0=\frac{2(w+1)-176t}{t^2},\qquad
Y'=\frac{(X_0^2-12144)t+176X_0-24288}{2},\qquad X'=X_0-88.
\]
It gives
\[
E':\quad Y'^2=X'(X'^2+12320X'-4400).
\]
At \(O\), the inverse chart tends to \((m,w)=(1,1)\): the inverse numerator has pole order three and the denominator pole order four, and substitution gives \(m-1\) tending to zero and \(w\) to one. At the other nine residue disks the inverse denominator and the norm-line denominator are units, as replayed. The points \((m,w)=(1,1)\) and \((-1,-1)\) map to \(O\) and \(T'=(0,0)\), respectively. The map back to the original curve is \(Q=(3036m^2,-3036mw)-U\), using the **minus** sign on the ordinate. The test below uses the original signed \(X\) and positive norm root \(m\).

Here is the rank certificate. For \(E:y^2=x(x^2-6160x+9487500)\), the first 2-isogeny screen gives an upper set of 16 classes, the positive divisors of \(3795\). Positivity follows from the real equation, and reduction modulo \(16\) removes every even class. The odd good-place unit classes pass the finite-field isogeny test and lift smoothly, so the explicitly replayed bad-prime conditions suffice to put 3 and 11 in the relevant Selmer group. The companion screen modulo \(64,9\) leaves \(1,-11\), both represented. On \(E\), the classes \(5,3795\) are represented by \(P=(3125,3125)\) and \(T=(0,0)\). The locally soluble classes \(3,11\) are independent modulo those two classes.

The Cassels–Tate pairing of \(3\) and \(11\) is nonzero. For the class \(3\), the conic point \((1030,1,20)\) gives the tangent numerator \(20Z-10U^2+9900V^2\). Its Hilbert symbols against \(11\) at \(2,3,5,11,23\) are \(+,+,+,-,+\). The omitted odd places are silent by the identity
\[
\bigl(20Z-10U^2+9900V^2\bigr)\bigl(20Z+10U^2-9900V^2\bigr)
 =1100(U^2-1030V^2)^2.
\]
Outside \(2,5,11\), the two factors cannot both vanish for primitive \(U,V\), so each has even valuation. The real symbol is trivial. Thus the original represented image has size four and the companion image has size two, giving rank one without a finiteness assumption on the Tate–Shafarevich group. The replay records the local points and verifies their Hensel precision. [Fisher, *Higher descents on an elliptic curve with a rational 2-torsion point*, §3](https://arxiv.org/pdf/1509.03234)

### Saturation-safe exclusion at \(47\)

On \(E'\), \(P'=(1,89)=\phi(P)\) and \(T'\) generate an odd-index subgroup. To see this, \(P'+T'\) has nontrivial \(X'\)-squareclass. If \(P'=2R\), then either \(P\) or \(P+T\) would lie in the dual-isogeny image, contrary to their classes \(5\) and \(759\). Torsion is exactly \(\{O,T'\}\): good reduction at \(7\) bounds its order by eight, the other 2-torsion is nonrational, and doubling to \(T'\) would require \(X'^2=-4400\).

At \(47\), \(E'(\mathbb F_{47})\) has order \(40\), while \(P'\) has order \(10\) and \(5P'=T'\). The quotient of the full reduction group by this cyclic subgroup has order four. An odd saturation index therefore cannot enlarge the rational reduction image.

Put
\[
a=10(m^2+1),\quad b=45-44m^2,\quad C_0=20m^2,\quad D=11a^2+b^2,
\qquad
X=\frac{11aC_0+b m w}{D},\quad Y=\frac{bC_0-a m w}{D}.
\]
For \(j=0,\ldots,9\), the residues of \(g=(X+m)/22\) at \(jP'\) are
\[
30,\ 23,\ 45,\ 11,\ 29,\ 0,\ 38,\ 10,\ 26,\ 46.
\]
Every nonzero entry is a nonsquare modulo \(47\). The zero is the disk of \((m,w)=(-1,-1)\). There the exact identities
\[
Y(bC_0+a m w)=-100m^2(m-1)^2(m+1)^2,\qquad
g=-\frac{Y^2}{2(X-m)}
\]
give
\[
\frac{g}{(m+1)^4}\equiv-25\pmod{47}.
\]
Indeed, \(bC_0+a m w\equiv40\) and \(X-m\equiv2\) in the disk. Thus every noncentral point in the disk fails the square test. The centre itself has \(m=-1\) and \(g=0\), outside the original positive, nonzero gate.

This excludes the exact signed \(\delta=11\) test even before imposing the earlier local \(c\) gates. The earlier reported local comparison (not used to prove exclusion here) is the control \(Q=138P\): its original signed trace passes the recorded local \(B_+/11\) tests at \(2,3,5,7,11,23\), but the positive-\(m\) square test fails at \(7\).

Together with the earlier \(A\)-pair and \(\delta=110\) exclusions, this closes the norm-producing cases for the original reciprocal changes with nonzero rational \(ab\). It does not give a pointwise conclusion about arbitrary frozen integer cofactors. The frozen nine identities, 47 negative gates and exact \(e=73\) are inherited and receive no new integer conclusion.

### Independent replay

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -

The root replay independently constructs exact Hensel neighborhoods for both Selmer classes, calculates the Hilbert symbols with certified preservation of the tangent squareclass, and recomputes all 10 residual elliptic disks. The divisor whose twice is the tangent pushout divisor represents the companion rational 2-torsion as in [Fisher §3](https://arxiv.org/pdf/1509.03234); each place uses an actual local point rather than a raw modular square. The algebraic identity in the proof treats the remaining primes. The finite control and rank argument do not require Mordell–Weil generator saturation at any odd prime.
