# Certify four literal D=1 five-row Fano witnesses

**Four original-exponent \(D=1\) targets now pass five complete physical rows** \(\{73,1181,29,53,956353\}\). Each independently replays at \(H<n\le 2H\), with both heads, all 42 inert checks, and two actual integer Gaussian norm certificates at the original labels.

| \(U\bmod 2^{32}\) | Minus addresses | Plus exchange \((i,j,k)\) | Certified \(n/H\) interval |
|---:|---:|---:|---:|
| 2097339163 | 3294714, 17702807 | 13, 16, 20205 | \([1.9670,1.9671)\) |
| 4139063835 | 2383320, 19545621 | 3, 17, 20488 | \([1.1018,1.1019)\) |
| 3103411675 | 3734748, 2972934 | 3, 17, 20488 | \([1.0272,1.0273)\) |
| 3545903195 | 6650278, 9522086 | 3, 17, 20488 | \([1.3220,1.3221)\) |

These are new \(D=1\) witnesses. The earlier \(D=13\) five-row target and fixed \(\Xi\) remain separate.

### What guided the exchange

I checked each missing row at the 107 four-row addresses, allowing a unit-ratio change on one axis and freezing the other. The table counts addresses where the added row is attainable at its full \(p^2\) read on that axis, before requiring an actual divisor or height.

| Missing row | Addresses missing it | Minus axis | Plus axis |
|---:|---:|---:|---:|
| 73 | 11 | 11 | 2 |
| 1181 | 87 | 87 | 56 |
| 53 | 9 | 9 | 7 |
| 5501 | 107 | 7 | 78 |
| 956353 | 7 | 7 | 7 |
| 5301533 | 100 | 100 | 76 |

For an axis with factors \(x,y\) and frozen contribution \(T\), a unit ratio \(r\) changes the total to \(2U(r)=x^2r^2+y^2r^{-2}+T\). I solved \(U(r)=\pm1\bmod p\). At a regular root, the \(p\) next digits give all \(p\) lifts of that sign, and at most seven are forbidden by the literal labels. A singular root has one common \(U\bmod p^2\) across its lifts, so it needs a direct physical read. In this packet, the \(p^2\) test preserved every nonempty prime-level entry in the table.

The successful move exchanged one actual factor from each side of the plus divisor, then rephased its power of 3. Write \(d_0=3^{18189}z\) for the old plus divisor at address `35424943221`. The new divisors are
\[
d=(z/f_j)\, f_i\,3^k ,
\]
where the \(f_i\) are the ordered factors in the replay. Exact divisibility holds on both sides: \(f_j\mid z\) and \(f_i\mid S/(3^{22610}z)\). The second successful shelf inserts \(f_3=193\). I then chose a new minus address in the established 48-factor menu for each exchanged plus divisor.

The finite search used the base join at \(1181,956353\) and the dyadic head. It checked \(73,29,53\) jointly on the complementary factor products, then evaluated the full physical rows. The six plus shelves below gave 15 exact-height targets with the requested quintet. Four passed the inert screen.

| Plus exchange \((i,j,k)\) | Projected pairs | Full quintet at exact height | All inert checks |
|---:|---:|---:|---:|
| 13, 16, 20205 | 2,792 | 4 | 1 |
| 13, 11, 18045 | 2,769 | 2 | 0 |
| 3, 12, 18432 | 1,659 | 1 | 0 |
| 1, 17, 20490 | 1,710 | 4 | 0 |
| 1, 4, 18192 | 1,701 | 0 | 0 |
| 3, 17, 20488 | 1,611 | 4 | 3 |

The search scope is those six plus divisors, the specified 48-factor minus menu, and the specified five-row profile. In particular, an adjacent target with fingerprint `593037339` has the full quintet, both integer norm certificates, and ordinary height, but fails the inert check at 23 on label 1.


### Reproduction

Run `python3 -I -B replay.py`. The standalone script verifies the four literal witnesses and inert-failing controls. It does not rerun the six-shelf search. Compare #1995. Root independently reconstructs four real integers after exact one-factor plus-divisor exchanges. Each passes the five complete physical rows {73,1181,29,53,956353}, both original Gaussian norms, both heads, ordinary height, and all 42 inert checks. Root exact readback includes four inert-failing controls. No sixth row, no fixed Xi change. The six-shelf search counts are reported separately from the witness replay.
