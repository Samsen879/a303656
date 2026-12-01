# Verify literal D=1 joint repairs of physical row 73 and inert 11

**Four literal \(D=1\) joint moves repair both 73 and inert 11 while retaining \(5501,1181,956353\).** Each changes both divisor coordinates from target `318189851`, including after reciprocal swaps. Each passes both heads, ordinary height, all 42 inert checks, and both integer Gaussian norm identities at the original labels.

Their complete physical profile is \(\{73,1181,5501,956353\}\). Both 29 and 53 are absent, so these are four-row repairs. No six-row witness was found.

| \(U\bmod 2^{32}\) | Minus chamber and addresses | Plus address | \((L,R)\bmod11\) | Certified \(n/H\) interval |
|---:|---:|---:|---:|---:|
| 821490395 | 0, 34275, 335672 | 30179941721 | \((5,10)\) | \([1.2879,1.2880)\) |
| 956629147 | 0, 202425, 77859 | 33690027440 | \((5,6)\) | \([1.6067,1.6068)\) |
| 444167003 | 1, 197024, 303770 | 30799414210 | \((8,10)\) | \([1.1086,1.1087)\) |
| 2399319451 | 2, 123609, 38988 | 34833123930 | \((7,10)\) | \([1.3665,1.3666)\) |

Here \(L=a^2+(A/a)^2\) and \(R=d^2+(S/d)^2\). For the last witness, the physical reads \(U\bmod p^2\) in the order \(73,1181,5501,956353\) are `(5328, 761744, 533596, 516179099162)`.

### Structural blocker and exact enlarged scope

At 11, \(A\equiv2\) and \(S\equiv3\), so all four divisor factors are units. The possible traces are \(L\in\{5,7,8\}\) and \(R\in\{6,9,10\}\). The original labels forbid \(U^2\in\{1,3,5\}\bmod11\), and \(2U=L+R\). The exact pass table is:

| \(L\backslash R\) | 6 | 9 | 10 |
|---:|:---:|:---:|:---:|
| 5 | pass | fail | pass |
| 7 | fail | pass | pass |
| 8 | fail | pass | pass |

The source target has trace \((5,9)\). Labels 1 and 5 actually have valuation one at 11, witnessed by remainder \(55\bmod121\). The negative control `378435099` repairs the four physical rows but has trace \((7,6)\). Its only inert failure is 11.

There is also a **component-lock obstruction**. Allow the minus divisor to vary, but keep its contribution \(L\) fixed modulo \(5501,1181,956353\). On the full 21-factor plus catalog, including every admissible \(3\)-phase, the only plus divisors retaining those three base rows are the source \(d\) and \(S/d\). They both have \(R\equiv9\bmod11\). For a pure plus rephase \(d\mapsto d3^j\), the three exact orders of 9 are \(22,10,34\). Even allowing either sign for \(U\), the only permitted phase class is zero modulo each order. Thus \(1870\mid j\). The ordinary-height plus interval already rejects \(d/3\) and \(3d\), so a pure rephase cannot supply the repair under the component lock.

The **unlocked** search varied the first 36 active minus factors about `318189851`, all four allocations of the two large primes, and the full 21-factor plus catalog. It indexed all signs at \(73,1181,5501,956353\). The index folds each target residue \(b\) into each plus record \(R\) by storing \(b-R\), so the minus side makes one lookup per height-projected record.

| Stage | Exact count |
|---|---:|
| Plus representatives after reciprocal identification | 217,958 |
| Height-projected minus records | 1,596,827,068 |
| Joint pairs at the four prime-level rows | 26 |
| Exact ordinary-height pairs | 20 |
| All four physical rows | 18 |
| All four physical rows and inert 11 | 16 |
| All four physical rows and all inert checks | 4 |
| All six requested physical rows and all inert checks | 0 |

The five-row control `1038281819` adds 53 to the repaired quartet and passes inert 11. It misses 29 and fails inert 19. The zero-six result covers the stated enlarged family. Fixed \(\Xi\) and \(D=13\) are separate.


### Replay

Build `g++ -O3 -std=c++17 fold.cpp -o fold`; run `python3 -I -B repair.py controls` and `python3 -I -B repair.py lock`; optional `full` runs the enlarged search. The exact root control and lock receipts are included. Exact root controls and component lock replay. Four real repaired quartets retain 5501/1181/956353 and repair 73/inert 11, but lose 29/53. Full enlarged 1.59-billion projected search supplied as optional source and reported worker counts, not rerun at root. No sixth or fixed Xi.
