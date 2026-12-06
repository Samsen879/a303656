**The new \(166028917=3079\cdot53923\) split sector is excluded at ordinary height against complete plus29.** It contains 15,360 true minus bodies and is disjoint from the J/K and \(64570081\) split sectors, which allocate \(166028917\) intact. The unrestricted seventh remains open.

### Exact joint pruning

Sort the plus catalog by exact trace \(T=d^2+e^2\). For a fixed minus trace \(L=a^2+b^2\), the upper height bound selects the prefix \(T\le 2V-L\). Store the plus-word indices in a bitset for each occupied residue class. Intersect the height prefix, the head, and all requested arithmetic masks. The lowest surviving bit gives the exact minimum trace, and the population count gives the exact number of plus words. Every gate applies to the **same** word. The method avoids constructing the Cartesian product of the residue classes.

Each of the seven original exact rows has a sparse mask. The required entries force \(U\equiv\pm1\bmod p\). For each entry requiring valuation one, lift those two signs to the roots of \(U^2=3^{E_i}\bmod p^2\) and remove them. The frozen rows each have eight forbidden lifts, so an exact row needs two base-residue lookups and eight prime-square exclusions. The six inert primes need 44 further residue exclusions in total. All of these lookups use \(2U=L+T\).

### Native result

I stripped the split block, \(2\), the two large row primes, and the blocks \(5,7,13,19,37,41\) from each #2058 anchor. Each of the ten distinct cores has 1,536 allocations with exactly one split factor on the first minus coordinate. The following counts are for the interior-minus branch. Every row in the table includes ordinary height, both heads, and **all 42 inert checks**.

| Additional exact rows required | Minus states admitting a plus word | Oriented pairs |
|---|---:|---:|
| None | 4,151 | 7,957,697 |
| 73 | 2,065 | 224,477 |
| 73, 29 | 1,390 | 19,603 |
| 73, 29, 53 | 586 | 1,230 |
| 73, 29, 53, 1181 | 6 | 6 |
| Add 5501 | **0** | **0** |

The endpoint-minus branch had 18 states after the necessary height and dyadic checks. Fourteen had roots at both large primes separately. The complete plus29 quotient join gave 62 words and 124 common phase classes. Eight words admitted an ordinary-height phase, and **none** admitted one in a required class.

**Literal coupled failure.** Use anchor `1462114907`, reallocate the small blocks with exponents \((0,0,1,1,1,0)\) in the listed order, place \(2^3\cdot53923\) on the first minus coordinate, and use minus phase 258. Plus words `463816730` and `464471873` pass exact row 73 and exact row 29 respectively, with tags `3757849179` and `470331483`. Both pass height, both heads, both original Gaussian identities, and all 42 inert checks. The exact joint mask for these two rows on this fixed minus state is empty.

A separate original-coordinate control on anchor `1462114907`, small exponents \((0,0,0,1,1,0)\), multiplier \(2^3\cdot956353\cdot5301533\cdot3079\) besides those small blocks, and minus phase 237 uses plus word `503406404`. It gives tag `1817689627`, passes the four exact rows in the penultimate line of the table, and passes all 42 inert checks.



Download the pinned N6 archive attached to [#2140](https://github.com/Samsen879/a303656/pull/2140), SHA-256 `f5697570fac980f7df906f2a6ade68ce2856706672cdaa3265929ae29413d6b0`. Enter its `n6` directory, check `sha256sum -c SHA256SUMS.txt`, and run `python3 -B -u /absolute/path/to/verify.py`. The exact original core ledger hashes to `f668db42fa026a10523c8a311489b48d79ccbef06431e7245843168efc9a8cb9`. The previous intact allocations are in #2155 and #2159.
