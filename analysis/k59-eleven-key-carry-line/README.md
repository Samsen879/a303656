# Exact obstruction transport on an eleven-key native K5(9) line

The row-29 obstruction transfers along an **eleven-key displacement line** in the fixed \(K5(9)\) gauge. The carry itself changes. At the first new key, \((1736,14474,4542,10447,1292)\), the two carries are **4 and 6**, compared with **6 and 9** at the original key. All eleven keys have genuine \(11^{16}\) roots. Five first fail at \(11^{17}\), and all ten surviving branches on the other six keys first fail at \(11^{19}\).

### Transport law

Put \(p=11\), \(d=(7,0,4,9,0)\), and use the eleven keys \(v_*+p^3jd\bmod p^4\), \(0\le j\le10\), where \(v_*=(2417842081807,41258171,7671102,1491850,529727313)\). One **84-node cubic packet** in \((j,z)\) covers the line. The original free-coordinate increments are divisible by \(p^5\), so terms of degree four and higher vanish modulo \(p^{19}\). At each \(j\), an exact integer translation recenters the packet at a genuine \(p^{16}\) root.

Set \(u=9-2j\) and \(c=2(u^2-1)\) in \(\mathbb F_{11}\). The \(p^{17}\) scalar gate is \(y^2+c=0\). After solving the \(p^{18}\) gate, the original row-29 carry is
\[
\frac{F_{29}}{p^{18}}=4+7c+5uy=1+3u^2+5uy\pmod {11}.
\]
This is a coefficient identity on each surviving branch, including the double roots at \(j=4,5\). The double-root branches use a unit coefficient in a free coordinate at \(p^{18}\). The simple branches use the next normal digit.

If the carry vanished, \(t=u^2\) and \(y^2=2-2t\) would give \((1+3t)^2=25t(2-2t)\), hence \(t^2=8\) in \(\mathbb F_{11}\). That is impossible. The exact original-coordinate totals on the eleven keys at levels \(16,17,18,19\) are **\(11\cdot11^{37},\ 10\cdot11^{39},\ 10\cdot11^{41},\ 0\)**. At level 16 one tail digit is fixed. At level 17 one further digit is fixed for each specified scalar root. At level 18 the unit gate fixes a third digit. The two regular coordinates together leave eight free top digits at each of these levels.

For an original-equation control at \(j=1,y=5\), the lift of
`v=(98539654032455,41258171,47382818,1503829,177096135413950)`
passes all 33 equations modulo \(11^{18}\). Modulo \(11^{19}\), only zero-based row 29 survives, with digit 4. The checker below also tests a failed row-28 choice at the same key and a matched pair on the double-root key \(j=4\). In each control all 32 highest-digit directions leave row 29 unchanged.


Run `python3 -I -S -B verify.py` from this package root. The frozen evaluator and sources are included. Root replay regenerated the literal keys, degree-three packet, original 33 rows, and lifted totals. No other displacement direction or chart is claimed.
