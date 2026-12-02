**The fourth valuation gate, at \(199\), raises the exact full-grid exclusion from \(2245/6912\) to \(8030773/22809600\), about \(35.21\%\).** The strict gain is about 2.728 percentage points. A new \(j=99\) progression passes the prior \(11,23,47\) valuation gates and the fixed-\(w_1\) local panel, yet has \(v_{199}(V)=1\) at every address. It is therefore excluded for every rational offset.

### The \(199\)-gate and its overlap

Keep \(A=\gamma/31\), \(B=\beta\), and \(x+y\sqrt{10}=A^jB^n\). With \(z=(y/5)^2\), the normalized value is \(V/d^2=100z^2+36z+5\). Modulo \(199\), \(B\) has order \(99\) and \(A=B^{45}\). Thus the base state is \(B^h\) with \(h=45j+n\bmod99\).

The exact root labels are \(h=16,41,58,83\). For completeness, set \(Z=(x+72y)^2\) in the split field. At these labels, \(Z=32,122,31,56\), four distinct roots of
\[
10000Z^2V/d^2=Z^4+356Z^3+49286Z^2+356Z+1.
\]
Squaring is injective on the order-\(99\) subgroup, so the quartic accounts for every root label. The norm-one derivatives at the four roots are \(75,160,39,124\bmod199\), all units. The steps \(A^{99}\) and \(B^{99}\) have respective increments \(45\cdot199\sqrt{10}\) and \(16\cdot199\sqrt{10}\bmod199^2\). The next lift is one affine equation in \(45r+16s\bmod199\) for exponent increments \(99r,99s\).

**Reusable joint rule.** Fix a common base clock \(M\). At each selected prime \(p\), assume a simple root on the norm-one group and \(B^M\equiv1+pc_p\sqrt{10}\pmod{p^2}\) with \(c_p\) a unit. For each fixed \(j\) in a root cell, the unit derivative and binomial lifting specify one class of \((n-n_0)/M\bmod p^{e-1}\) for \(p^e\mid V\). The even-valuation fraction in that cell is \(1/(p+1)\). For distinct primes, the higher-digit proportions multiply by CRT, with geometrically vanishing tails. The finite base cells must still be counted jointly.

Here \(M=\operatorname{lcm}(48,99)=1584\) preserves the unit lifting steps at both \(47\) and \(199\). Conditional on a \(199\) root, the earlier mod-\(48\) cells are uniform subject to \(n\equiv h\pmod3\), hence \(n\equiv1\) or \(2\pmod3\). In either class, the \(47\)-root fraction is \(1/12\). The \(47\) roots miss the \(11\) obstruction and overlap the \(23\) obstruction in \(8\) of \(768\) cells. Indeed, substituting \(n=h_{47}-38j\) into \(j+n\equiv6\pmod{12}\) leaves four \(j\)-classes per label, and \(n\equiv-h_{47}\pmod3\) selects two labels. The old exclusion conditional on a \(199\) root is therefore
\[
u=\frac14+\left(\frac1{12}-\frac1{96}\right)\frac{47}{48}
=\frac{1481}{4608}.
\]
The exact new fraction in growing boxes of native exponent pairs is
\[
\frac{2245}{6912}+\frac4{99}\frac{199}{200}(1-u)
=\frac{8030773}{22809600}.
\]
This counts exclusions by these four gates on the full grid. The remaining isolated rational \(w_1\) branches are unresolved.

### Actual progression and depth control

Take \(j=99\), \(n_0=35101060\), and \(S=\operatorname{lcm}(L,99)=157081129293072600000\). On the entire progression \(n=n_0+199St\), \(t\ge0\), the \(11,23,47\) valuations are zero and \(V\equiv74\cdot199\pmod{199^2}\). The literal fixed-\(w_1\) panel passes at \(2,3,5,7,11,13,19,31,41,43,59,103,9438893953\). At \(199\) itself, \(F_{w_1}\equiv119\) is a nonsquare unit.

On \(n=n_0+St\), the next \(199\)-lifting digit is uniquely \(t=165\bmod199\). At the actual address \(n=n_0+165S\), the same prior panel passes and \(V\equiv45\cdot199^2\pmod{199^3}\). This gives a genuine even-valuation control for the new gate.

The oriented integer-offset positive at \((7969,504)\), both \((17,1)\) controls, and the frozen nine positives, 47 negatives, and \(e=73\) safeguard replayed. The repository stayed at `21ca85cc4eb2058ea165ceedabeb60425532a54d`.


