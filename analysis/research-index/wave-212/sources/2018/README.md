# Verify three new both-axis D=1 five-row targets and localized sixth misses

**A joint both-axis search found three additional \(D=1\) five-row targets, and excluded a sixth row in two explicit joint divisor families.** The three new targets each change both divisor coordinates, even after allowing reciprocals of the four previous witnesses. They retain the five physical rows \(\{73,1181,29,53,956353\}\), both heads, all 42 inert checks, and both original integer Gaussian norm certificates.

| \(U\bmod 2^{32}\) | Minus chamber and addresses | Plus address | Certified \(n/H\) interval |
|---:|---:|---:|---:|
| 3574642075 | 2, 2462, 5459 | 30968905746 | \([1.3264,1.3265)\) |
| 2964039003 | 15, 12929, 16253 | 34989976148 | \([1.1426,1.1427)\) |
| 749130907 | 20, 353, 8100 | 35436135962 | \([1.8963,1.8964)\) |

### Sixth-row obstruction

The first family uses the full 21-factor plus catalog and every interior \(3\)-phase. On the minus side it varies the first 28 active factors at seven seed cuts and allows all four allocations of \(956353\) and \(5301533\) between the two complementary factors. This gives 28 chambers. The necessary height windows leave **435,899 plus records and 58,084,686 minus records** before the joint congruence join.

| Joint query | Projected pairs | Outcome |
|---|---:|---|
| \(956353,5501\) | 18,776 | Zero with the required six prime-level rows. All 12 projected records reaching five base rows miss **1181**. Six of those records have exact ordinary height, giving three distinct targets. All three fail inert checks. |
| \(956353,5301533\) | 22 | Zero with the required six prime-level rows. Two new exact-height targets, `3249125339` and `1670766299`, pass both large physical rows, both norm identities, and all inert tests. Their complete profile is \(\{956353,5301533\}\). |
| \(956353,1181\), five-row control | 88,922 | 32 retain all five base rows, 24 have exact height, 22 retain all five physical rows, and 14 pass the inert screen. Reciprocal plus divisors reduce these to seven distinct targets, including the three new ones above. |

I then put **1181 directly into the CRT key** and opened four more minus factors in the five chambers responsible for the 5501 near misses. This second family keeps the same full plus catalog and has 125,106,783 height-projected minus records. The \(956353,5501,1181\) join returned 134 pairs. Exactly two records reached five base rows. They are reciprocal plus choices for **one** actual target, `318189851`. Its full physical profile is \(\{1181,29,5501,53,956353\}\). It misses **73** and fails the inert test at **11**. Thus the first bottleneck can be crossed with actual factors, and the required joint six-row target still fails in that enlarged family.

These results leave other both-axis families open. The \(D=13\) chart and fixed \(\Xi\) are separate.

### Why the join is exact

Write \(L=a^2+(A/a)^2\) and \(R=d^2+(S/d)^2\). The search joins **independently allocated actual divisors** by \(L+R=2U\). For a chosen row \(q\), the index uses \(L+R\bmod (384\cdot956353\cdot q)\), with both signs for each row and \(2U\equiv310\bmod384\) for the heads. The focused query also includes both signs at 1181. The other rows are read from the same pair using the product of all seven primes.

For \(V=\lfloor\sqrt{2B^2+25}\rfloor\), ordinary height implies \(L+R\le2V\). Since \(L\ge2A\) and \(R\ge2S\), each axis has an exact necessary quadratic window. The enumerator uses outward log bounds for those windows. The final checks reconstruct \(a,d,U\) and use integer arithmetic for joint height, physical \(p^2\) rows, inert reads, and both norms.


### Replay

Build `g++ -O3 -std=c++17 joint.cpp -o joint`; run `python3 -I -B joint.py controls`; optional full commands use `5501`, `5301533`, `1181`, and `focus`. The exact root control receipt is included. Root replay certifies three more literal five-row targets changing both divisor axes, plus large-row overlap controls and a 5501/1181 near miss failing 73 and inert 11. Includes complete search sources; search aggregates and full scoped exclusions are from the originating run, not repeated at root. No sixth and no fixed Xi.
