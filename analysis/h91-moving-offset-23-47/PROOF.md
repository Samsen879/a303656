**A second full native Pell progression is excluded for every rational offset.** Take
\[
j=105,\qquad n=35100345+Lt,\qquad t\ge0,\qquad L=4760034221002200000.
\]
At the literal \(w_1\), every address passes the fixed local panel at \(2,3,5,7,11,13,19,31,41,43,59,103,9438893953\). Yet \(V\equiv19\cdot23\pmod{23^2}\) throughout, so \(V\) cannot be a sum of two squares. The exact moving-offset criterion therefore rules out every rational offset on this progression.

### Rigid obstruction at 23

For the native pair \(a+5b\sqrt{10}=\gamma^j\beta^n\), expand the original norm auxiliary as
\[
V=5a^4-2464a^2b^2+303600b^4.
\]
Modulo \(23\), the last coefficient vanishes and the middle coefficient is \(-3\). Since \(3/5\) is a nonsquare modulo \(23\), \(23\mid V\) forces \(23\mid a\). Primitivity makes \(b\) a unit there, and \(v_{23}(303600)=1\), so \(v_{23}(V)=1\) with no deeper escape.

Modulo \(23\), \(\gamma/31=\beta\), the order of \(\beta\) is \(24\), and its real coefficient vanishes exactly at exponents \(6,18\bmod24\). Thus
\[
v_{23}(V)=1\quad\Longleftrightarrow\quad j+n\equiv6\pmod{12}.
\]
This condition is disjoint from the earlier \(11\)-obstruction \(j-n\equiv3\pmod6\). Together they exclude exactly one quarter of the full native exponent grid.

For the new \(j=105\) progression, the literal fixed-\(w\) values are \(F_w\equiv16\pmod{128}\), \(2819\pmod{3125}\), and \(1\pmod{11}\). The first residue has valuation four and odd unit \(1\bmod8\). The second is a square unit modulo \(5\). The replay checks square units at all the other listed primes and verifies that the \(L\)-step preserves the full panel.

### Lifting obstruction at 47

Write \(A=\gamma/31\) and \(B=\beta\). Modulo \(47\), \(B\) has order \(48\) and \(A=B^{38}\). In \(A^jB^n=x+y\sqrt{10}\), put \(z=(y/5)^2\). Then \(V/d^2=100z^2+36z+5\) vanishes precisely when
\[
h=38j+n\bmod48\ \in\ \{7,17,31,41\}.
\]
The derivative along the norm-one group is \((200z+36)2xy/25\), a unit at every root. Modulo \(47^2\), the exponent steps \(A^{48}\) and \(B^{48}\) have respective increments \(2\cdot47\sqrt{10}\) and \(11\cdot47\sqrt{10}\). Thus the next lift is one affine equation in the two exponent digits. Binomial lifting and the unit derivative give one next \(n\)-digit at every depth for each fixed \(j\). Within each root class, the exact natural density of odd valuation is \(47/48\).

The actual pairs \((j,n)=(100,9)\) and \((100,921)\) have \(v_{47}(V)=1\) and \(2\), respectively. Both pass the \(11\) and \(23\) valuation gates, and both have \(F_w\equiv9\pmod{11}\). The latter pair passes the \(47\) parity gate alone.

The \(47\)-root classes miss the \(11\)-obstruction and intersect the \(23\)-obstruction in \(16\) of the \(48^2\) residue cells. The combined exact fraction excluded by these three mechanisms in growing boxes of native exponent pairs is therefore
\[
\frac14+\left(\frac4{48}-\frac{16}{48^2}\right)\frac{47}{48}
=\frac{2245}{6912}.
\]
This is a density on the full native exponent grid. The original \(j=100\) progression, including \(k=T\), remains excluded by \(11\). Other rational \(w_1\) branches remain open.

The oriented positive control \((a,b)=(7969,504)\) still gives \(F=6360495053733130^2\) at integer offset \(1995589395946\). Both \((17,1)\) controls and the frozen nine positives, 47 negatives, and \(e=73\) safeguard replayed successfully.


