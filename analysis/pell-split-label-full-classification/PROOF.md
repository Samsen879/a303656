# The complete list of split original labels above 32

**Theorem.** For all nonnegative integers a,b with s=3^a+5^b>32, the number 15(s−4)(s−32) is a square exactly for (a,b)=(2,2),(3,2),(6,2), giving shifts 34,52,754.

The [small-slice proof, #3560](https://github.com/Samsen879/a303656/commit/58e6718cf266d75118f9d5afcbb27f0774f75fa9) gives exactly those solutions if a≤7 or b≤2. For the rest, a≥8,b≥3. The [parity invariant, #3561](https://github.com/Samsen879/a303656/commit/41e92f87753f128104eb7f2ca115d0dc9edd5a41) and [odd-b exclusion and masks, #3562](https://github.com/Samsen879/a303656/commit/695148696c7979194a4d412b77b62f7e244604c7) now give four charts. Let S_j be the shift in the specified chart, j≥0, with S_(j+2)=62 S_(j+1)−S_j−1080. We must have 3^a+5^b=S_j in at least one chart.

| Adjacent seeds (S_0,S_1) | a mod 4 | b mod 60 |
|---|---:|---|
| (34,754) | 2 | 2 |
| (274,15874) | 2 | 2 |
| (112,5812) | 3 | 2 or 22 |
| (52,2032) | 3 | 2 or 22 |

## Synchronized residues, not separate projections

Start with class moduli (A,B,J)=(4,60,1) and the table's residue rows (a,b,0). At modulus m form three ordered cycles: the powers of 3 starting from 3^8 mod m, powers of 5 starting from 5^3 mod m, and shift pairs starting with the chart's ordered seed. The replay checks that both power orbits return to the initial tail value and that the shift orbit returns to the whole initial ordered pair. This certifies periods (p,q,h) respectively with the ordered offsets a−8, b−3 and j; the equality is asserted only on the designated tails. The inverse of the shift update exists modulo every m, so no additional transient is omitted in that orbit.

Refine the three class moduli to (lcm(A,p),lcm(B,q),lcm(J,h)). Enumerate every lift of every current triple to the new product of residue spaces. Retain a lift exactly when its ordered residues satisfy the target equality mod m. Inductively, reductions of any genuine high-exponent solution necessarily occur among the rows after every step. This keeps the same indices across all moduli and never claims sufficiency of a surviving row.

Even-a panel, in order: 9,7,27,61,31,275,19,433,41,81,17,43,1321,37,151,125. Both even charts give survivor counts 2,2,2,2,2,2,2,1,1,1,1,1,1,2,1,0. Just before the last modulus, class moduli are (831600,831600,526680) and the individual rows are (6,2,1) and (6,2,526678), respectively. All their lifts are excluded modulo 125.

Odd-a panel, in order: 8,61,7,31,27,275,19,41,433,81,1009. Both odd charts give counts 2,1,1,1,1,1,1,1,1,1,0. Before the last modulus, class moduli are (1080,2160,1260) and the individual rows are (3,2,419) and (3,2,840), respectively. All lifts are excluded modulo 1009.

This is a finite certificate for the full unbounded high-exponent region, not a finite search over a,b,j. The literal low-exponent controls give roots 30,120,2850 of the original test quantity. Hence the three shifts are exactly the original labels above 32 to which the [split-factor reflection tool #3557](https://github.com/Samsen879/a303656/commit/54b1bdd24365654e7fa53b13f489f51fc65e0533) applies. This does not resolve simultaneous failure of the three hard shifts 2,6,10, arbitrary other labels, or A303656 itself.

Run `python3 -I -O -B replay.py` (Python 3.9 or later).
