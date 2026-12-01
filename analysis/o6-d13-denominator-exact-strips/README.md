**The rational seven-row correction has no native prime support in either reduced coordinate.** For the middle source pair \(ab=A\), write the correction as \(\lambda_*=u_*/v_*\) in lowest terms. The replay gives
\[
\gcd(u_*,3^{69768}-1)=\gcd(v_*,3^{69768}-1)=1.
\]
An integer correction \(u/v\) in the same unit chart requires \(u\mid b\) and \(v\mid a\). In particular, \(uv\mid 3^{69768}-1\). The modular-order test for this necessary condition works without factoring the frozen integer.

I used it to obtain two exclusions:

- **At the original \(P^2,Q^2\) precision**, all four exact-reading sign branches have an empty determinant strip, specified below, for reduced denominators \(v\le v_*\).
- **At \(P^3,Q^3\) precision**, the full ordinary-height interval is empty of genuine corrections with reduced denominator \(v\le65536\), across all four signs. The other parts of the rational control’s CRT word stay fixed, so the orientation, both heads, all seven exact rows, and all 42 inert conditions are retained throughout the chart.

These are scoped integrality obstructions. The full ordinary-height chart at \(P^2,Q^2\) remains open.

### Denominator reconstruction at the original precision

Let \(M\) be the CRT modulus of the rational control. In each sign branch \(\epsilon=(\epsilon_P,\epsilon_Q)\), let \(u_\epsilon/v_*\) be the representative nearest the height midpoint, with the same fixed denominator \(v_*=101M+1\). All four representatives are reduced. The signs come from preserving the literal \(U\) readings: at a large prime \(p\), the difference between two readings factors as the difference of the squared multipliers times a unit, so equal readings modulo \(p^k\) give the two signs modulo \(p^k\).

For a correction in the branch, the normalized determinant
\[
D=\frac{u v_*-u_\epsilon v}{M}
\]
is integral. For \(1\le v\le v_*\), it determines the only possible denominator:
\[
v\equiv -M D\,u_\epsilon^{-1}\pmod{v_*},
\]
using \(v_*\) as the representative of zero. This is an exact one-dimensional reconstruction. Checking \(|D|\le 2^{18}\) gave the following counts.

| Signs at \(P,Q\) | Denominators coprime to \(M\) | Divide \(3^{69768}-1\) |
|---|---:|---:|
| \(+,+\) | 102852 | 0 |
| \(+,-\) | 102900 | 0 |
| \(-,+\) | 102695 | 0 |
| \(-,-\) | 102869 | 0 |

In particular this excludes the entire interval \(\lvert\lambda-u_\epsilon/v_*\rvert\le 2^{18}M/v_*^2\) for denominators at most \(v_*\). The determinant inequality itself gives a wider interval when \(v\) is smaller.

### Ordinary height at the next precision

For a supported denominator \(v\), the numerator is in one progression \(u\equiv zv\bmod M'\), where \(M'=MPQ\) at the cubic precision. Its exact interval is
\[
\left\lceil Lv/a\right\rceil\le u\le\left\lfloor Hv/a\right\rfloor.
\]
There are exactly 51 denominators at most \(65536\) that divide \(a\) and are units at \(M\).

| Signs at \(P,Q\) | Numerators in height interval | Reduced pairs | Numerators dividing \(3^{69768}-1\) |
|---|---:|---:|---:|
| \(+,+\) | 542737 | 499213 | 0 |
| \(+,-\) | 542737 | 499236 | 0 |
| \(-,+\) | 542734 | 499224 | 0 |
| \(-,-\) | 542734 | 499222 | 0 |

The denominator-one case gives a useful exact negative control. At \(P^2,Q^2\) each sign has \(3{,}015{,}499{,}367{,}300\) integer multipliers in the height interval. At \(P^3,Q^3\) the four signs together have just one, in the \(+,-\) branch. Its rational reconstruction satisfies the Gaussian identities, ordinary height, orientation, both heads, all seven exact rows and all 42 inert tests. It also shares the rational positive’s two cubic readings. But its numerator \(u\) has \(\gcd(u,b)=1\), so the corrected \(b'=b/u\) has denominator exactly \(u\).


Run `python3 -I -B denominator306.py stock13.py`; independently matched all native support, four strip receipts, four ordinary-height bounded-denominator receipts and exact rational controls. Original full-height P²/Q² case remains open.
