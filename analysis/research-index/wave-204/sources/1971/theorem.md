**A different native geometry reaches a missing row.** The \(D=1\) chart gives a genuine ordinary-height target with \(U\equiv2839633499\pmod{2^{32}}\), physical rows **\(29,956353\)**, both original heads, both exact integer norm coordinates, and all six inert checks. Two other distinct targets in this chart pass \(956353\) and all six inert checks. None is a six-row witness. The accepted \(D=13\) five-row target is preserved, and fixed \(\Xi\) is separate.

| \(U\bmod2^{32}\) | Minus address | Plus address | Physical rows |
|---:|---:|---:|---|
| 2839633499 | 163183587 | 4463031434 | \(29,956353\) |
| 2841152091 | 163183587 | 4606292282 | \(956353\) |
| 3613405787 | 163183587 | 4498303778 | \(956353\) |

The exact join on the specified 23-block minus and 18-block plus shelves gave 40 projected hits for \(956353\) and zero for \(5301533\). The full height check left 28 divisor pairs giving 14 distinct targets. The duplication is the exact involution \(d\leftrightarrow S/d\). Three of the 14 pass all six inert tests.

### A target-lift criterion on the new geometry

Fix the actual minus divisor in the table. Write \(s=A/a,\ t=S/d\) and \(\ell=a^2+s^2\). In the \(D=1\) chart,
\[
2U=\ell+d^2+t^2,\qquad x=(s-a)/2,\qquad y=(t-d)/2.
\]
Here \(a,s\) are even and \(d,t\) are odd, so the coordinates are integral. The two norm representations follow by multiplying the Gaussian pairs corresponding to the opposite corners of the rectangle. The replay checks both literal identities.

There is an exact way to preserve a physical row while changing the plus divisor. For units \(d,d'\) at an odd prime \(p\),
\[
T_S(d')-T_S(d)
=\frac{(d'^2-d^2)(d'^2d^2-S^2)}{d'^2d^2},
\qquad T_S(d)=d^2+S^2/d^2.
\]
When \(d^4\ne S^2\bmod p\), the two factors cannot both vanish modulo \(p\). Thus equality modulo \(p^j\) is equivalent to
\[
d'\equiv \pm d\quad\text{or}\quad d'\equiv\pm S/d\pmod{p^j}.
\]
The strongest genuine target is in this simple-root case at both \(29\) and \(956353\). Choosing either reciprocal branch independently at each prime preserves the **full physical read** modulo \(p^2\).

Keeping this minus divisor and the actual phase \(v_3(d)=4421\), I verified **one common formal address for all seven physical rows**, preserving the actual reads at \(29\) and \(956353\), both heads, and the six inert tests. Write \(d=3^{4421}z\). The address and modulus for \(z\) are in the replay. An actual divisor \(z\mid S/3^{22610}\) in that progression with
\[
2B<\ell+(3^{4421}z)^2+\bigl(S/(3^{4421}z)\bigr)^2\le2V
\]
would give a genuine seven-row target with exact coordinates. The displayed representative fails divisibility. Existence of a suitable representative is unresolved. Changing the direction alone cannot lift the three genuine pairs in the table, since their exact height intervals for the positive direction norm are all the singleton \(\{1\}\).

### Standalone replay

Run `python3 -I -B check.py`. Root exact code passed; independent proof audit pending. D=1 genuine targets are distinct from accepted D=13 and fixed Xi. Seven-row CRT address is formal only.
