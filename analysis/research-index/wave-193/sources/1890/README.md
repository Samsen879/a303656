# Recover outgoing prime 8017 and certify bounded six-row exchanges fail

Finds an actual Gaussian norm-8017 prime in the accepted five-row slope chart, not in the stripped fixed Xi residuals. Exact continued-fraction reconstruction excludes five bounded exchange branches including the 8017-extended denominator range. No sixth witness. Exact original coordinates and all root checks replayed.

I recovered **\(8017\) as a genuine outgoing prime factor of the accepted five-row trace**, with Gaussian factors of norm \(8017\) in both coordinate constructions. It belongs to the accepted slope chart, **not** either stripped fixed-\(\Xi\) residual. The same calculation gives a complete exclusion of bounded exchanges that would add a sixth row while preserving the five. No sixth-row witness was found.

The replay reconstructs the original target \(U\bmod2^{32}=174009051\), verifies both integer coordinate pairs, and checks ordinary height, both heads, all six inert reads, and the five complete \(p^2\) rows.

### Exact exchange bound

Write the accepted trace as \(2U=X+Y\), \(XY=M\), with \(X\equiv1\bmod3\), \(Y\equiv0\bmod3\). Every other target on the **same slope** with the unit \(3\)-head can be ordered the same way. Its trace factors are
\[
 X'=Xa/b,\qquad Y'=Yb/a
\]
for reduced positive integers \(a,b\). A genuine exchange requires exactly \(b\mid X\) and \(a\mid Y\). These conditions allow shared prime powers. For height, put \(V=\lfloor\sqrt{2b_{\rm amp}^4+25}\rfloor\) and \(J=\lfloor\sqrt{V^2-M}\rfloor\), where \(b_{\rm amp}=3^{46189}\). The exact upper gate is \(V-J\le X'\le V+J\). Here \(M>b_{\rm amp}^4\) supplies the lower gate.

The heads and the required base rows give a finite CRT menu for \(a/b\bmod N\). For every residue \(r\) in that menu, **all exchanges with \(2ab<N\)** are recovered by continued fractions: \(k=(rb-a)/N\) satisfies
\[
 \left|\frac rN-\frac kb\right|=\frac{a}{Nb}<\frac1{2b^2}.
\]
Thus \(k/b\) must be a convergent. If a known factor \(s\) is required to divide the outgoing denominator \(b\), reconstruct \(a/(b/s)\) at \(sr\bmod N\). This extends exact coverage to \(2ab<sN\) in that branch.

| Rows required | Required \(s\mid b\) | \(N\) | Height survivors | Full \(p^2\) survivors | Genuine exchanges |
|---|---:|---:|---:|---:|---:|
| Five plus \(956353\) | 1 | 267693434114019453312 | 4041 | 3050 | 0 |
| Five plus \(5301533\) | 1 | 1483955793351199708032 | 3893 | 2936 | 0 |
| Five plus \(956353\) | 8017 | 267693434114019453312 | 4082 | 3123 | 0 |
| Five plus \(5301533\) | 8017 | 1483955793351199708032 | 4075 | 3025 | 0 |
| All seven | 1 | 1419185574838799894375527296 | 16325 | 12280 | 0 |

The ratio \(26832721513/19363468117\) gives a concrete factor-discovery control. It passes the height inequalities and all six required physical readouts for the \(5301533\) branch. Its denominator has gcd \(8017\) with \(X\), but its numerator has gcd \(1\) with \(Y\). Thus it exposes a genuine prime and fails as an integer exchange. The two Gaussian gcds recover \(-84+31i\) and \(-31+84i\), both of norm \(8017\).

### Standalone replay

Run `python3 -I -B check.py` in this directory.
