# Native D=13: exact square-level pivot at every marked prime

### Exact native carry rule

For actual proposed axes \(a',b'=A/a',d',t'=S/d'\), put \(y=d'^2\). At a marked prime \(p\), use \(x=a'^2\) if \(a'\) is a unit, and \(x=b'^2\) otherwise. The numerator of the literal trace is
\[
N=F_p(x)+G_p(y)=26U',
\quad
F_p(x)=cx+e/x,\quad G_p(y)=169y+S^2/y,
\]
where \((c,e)=(169,A^2)\) in the first branch and \((1,169A^2)\) in the second.

Write \(x=x_0+p\xi,\ y=y_0+p\eta\), with \(x_0,y_0\) the least positive lower residues. On a base sheet \(F_p(x_0)+G_p(y_0)\equiv26\epsilon\pmod p\), \(\epsilon=\pm1\), read the inverse terms at **modulus \(p^2\)** and put
\[
b_0=\frac{F_p(x_0)+G_p(y_0)-26\epsilon}{p}\pmod p.
\]
Then the actual high digit is
\[
U'\equiv\epsilon+p\kappa\pmod{p^2},\qquad
\kappa=26^{-1}\!\left[b_0+
(c-e/x_0^2)\xi+(169-S^2/y_0^2)\eta\right]\pmod p.
\]
For row \(j\), exclude the four distinct digits \((3^{E_i}-1)/(2\epsilon p)\bmod p\) at the indices with odd \(\operatorname{popcount}(i\mathbin{\&}j)\). Choosing any other digit preserves the entire exact row. A sufficient choice is the signed square-level residue of the original seven-row seed, with sign adjusted to the selected lower sheet.

| Marked prime | \(\chi_p(A/13)\) | \(\chi_p(S/13)\) | Guaranteed pivot |
|---|---:|---:|---|
| 73, 956353 | 0 | −1 | Minus |
| 5301533 | 0 | +1 | Minus |
| 1181 | −1 | −1 | Either |
| 29 | −1 | +1 | Minus |
| 5501, 53 | +1 | −1 | Plus |

At the marker primes, \(p\mid A\) makes the reciprocal minus term zero modulo \(p^2\), so its derivative is 1 or 169. At the other primes, stationarity requires a nonzero square coordinate equal to \(\pm A/13\) or \(\pm S/13\). All seven row primes are \(1\bmod4\), so the displayed nonsquare character rules out both signs. This proves the pivot guarantee on every admissible lower sheet. The resulting \(p(p-4)\) top-digit pairs are a local count. A physical construction also requires available factors, orientation, both heads, ordinary height and all inert checks.

### Literal atomic controls and search scope

At 53, two genuine transfers from the first #2339 point have \((x_0,y_0)=(28,9)\), \(\epsilon=-1\), \(b_0=20\), and derivative pair \((0,38)\). The forbidden **plus** digits are \(\eta\in\{14,20,26,33\}\).

| \(U\bmod2^{32}\) | \(\xi\) | \(\eta\) | \(U\bmod53^2\) | Row 53 valuations |
|---:|---:|---:|---:|---|
| 997513883 | 23 | 15 | 2066 | \((1,0,1,1,0,1,0)\) |
| 1730508123 | 52 | 33 | 2596 | \((2,0,1,1,0,1,0)\) |

Both controls pass signed Gaussian reconstruction, both heads, ordinary height and all 42 inert checks. A separate primitive transfer, tag `4649947`, verifies the same rule at \(956353\), with pivot coefficient 1, \(\kappa=360162\), and \(U\bmod956353^2=344442009185\).



Run `python3 verify_pivot.py`. Root checked the original axes and both genuine first/second seven-row seeds, independently reconstructed all three literal carry controls and all original computations, and validated true valuation distinction. This draft certifies the local carry, native physical controls and exact pivot guarantee; a third seven-row point or a new completeness count is not claimed.