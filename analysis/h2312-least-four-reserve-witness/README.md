# Exact least actual witness with at most four physical reserves

**The least \(H=2312\) witness admitting at most four physical reserve primes is \(n=610{,}802\)**:
\[
610{,}802=2312+69^2+777^2.
\]
Its minimum reserve count is exactly four. This minimizes the witness integer with a four-reserve limit, with both heads free and no certificate modulus cap.

The segmented norm bitmap produced 20 true witnesses through \(610{,}802\). The first 19 each leave five shifts with pairwise disjoint prime supports after both heads have made every rejection available to them. The twentieth passes. The search stopped after 10 segments, 9,508 words, and 267,193 square-pair marks, including duplicate representations and segment overlaps.

### Why the fixed-integer test is exact

Fix a bitmap survivor \(n\). For each earlier shift \(h\), set \(r=n-h>0\).

- The dyadic head can reject \(r\) precisely when its odd part is \(3\bmod4\). Depth \(v_2(r)+2\) exposes that obstruction.
- The 3-adic head can reject \(r\) precisely when \(v_3(r)\) is odd. Depth \(v_3(r)+1\) exposes it.
- After removing all shifts these heads can reject, give each remaining shift the support \(\{p\ge7:p\equiv3\bmod4,\ v_p(r)\text{ odd}\}\), with \(p\) prime.

A reserve prime can reject only shifts in its support. Conversely, for each selected prime, choose its depth one beyond the largest odd valuation it needs to expose. Set each row residue to \(n\) modulo its chosen power. These depths may differ, and \(n-H\) is an actual norm, so every row preserves the endpoint. Thus the required reserve primes are exactly a hitting set for the residual supports. The search branches on one unhit support, tries every prime in it, and removes all supports that prime hits.

### Physical certificate at \(610{,}802\)

| Row | Shifts rejected among those left by the heads |
|---|---|
| \(498\bmod1024\) | Dyadic head |
| \(62\bmod81\) | 3-adic head |
| \(17\bmod49\) | \(10,206,1354\) |
| \(115\bmod121\) | \(82,126,368\) |
| \(336\bmod529\) | \(106,152\) |
| \(1627\bmod3481\) | \(34,152\) |

The residual supports of \(10,34,82,106\) are \(\{7,839\},\{59,647\},\{11,347\},\{23,3319\}\), respectively. They are pairwise disjoint, proving the lower bound of four at this integer.

### Replay

The C++20 search marks exactly the sums \(x^2+y^2\) with \(0\le x\le y\) in each segment plus its overlap. For a bit at \(t=n-H\), it requires a norm at \(t\) and a nonnorm at every aligned offset \(t+H-h\). It traverses the surviving bits in increasing order and factors only their residual remainders.

Compile `search.cpp` with `g++ -std=c++20 -O2`; run `python3 verify.py` for the independent exact prefix and all earlier obstructions. This is the smallest integer admitting ≤4 reserves with no modulus cap; it is not the least witness of minimum modulus (#592) or the unrestricted integer minimum (#594).
