# Exact depth-weighted covering at fixed actual integer height

**At \(n=610{,}802\), the minimum certificate modulus for \(H=2312\) is \(905{,}578{,}537{,}780{,}224\)**, both with at most four reserve primes and with no reserve-count cap. It is attained by the head rows \(498\bmod1024,\ 62\bmod81\) and the reserve rows \(17\bmod49,\ 115\bmod121,\ 336\bmod529,\ 1627\bmod3481\).

| Fixed integer \(n\) | Minimum modulus with at most four reserves | Minimum modulus without a reserve cap |
|---:|---:|---:|
| 610,802 | 905,578,537,780,224 | 905,578,537,780,224 |
| 123,313 | Infeasible | 94,526,239,615,271,611,152,516, using six reserves |
| 354,074,066 | 11,739,221,923,968 | 11,739,221,923,968 |

### Finite menus and exact DP

Fix \(n\) with \(n-H\) an actual two-square norm. For each smaller shift \(h\), let \(d_p(h)\) be the first depth at which the row at prime \(p\) can reject \(n-h\).

- At 2, the threshold is \(v_2(n-h)+2\) if the odd part is \(3\bmod4\). This includes odd remainders, with \(v_2=0\).
- At 3 and the allowed inert reserve primes, the threshold is \(v_p(n-h)+1\) if \(v_p(n-h)\) is odd.
- Otherwise the prime has no rejection threshold for that shift.

Each prime’s menu consists of omission and the distinct finite thresholds. A row of depth \(e\) covers exactly the shifts with \(d_p(h)\le e\) and costs \(p^e\). Between thresholds the mask is constant, so the cheapest depth suffices. The residue of every row is \(n\bmod p^e\). The endpoint norm preserves legality at every depth.

Process each prime once. A state records the uncovered set \(D\), the reserve count \(k\), and the least modulus product \(m\) attaining them. A transition buys one menu entry or omits that prime. Discard a state if an uncovered shift lies outside the union of all remaining prime masks. At the same stage, \((D,k,m)\) dominates \((D',k',m')\) whenever \(D\subseteq D'\), \(k\le k'\), and \(m\le m'\). Every continuation for the second state can finish the first at no greater price or reserve count.

At \(610{,}802\), with the same suffix test in both runs, dominance reduces the cumulative retained state count from **9,393 to 908**, and the peak from **676 to 136**.

### Independent tight price certificate

At \(610{,}802\), these six shifts have pairwise disjoint sets of possible rejecting primes. The table lists the minimum depth for each prime.

| Shift | Possible \((p,e)\) | Cheapest row cost |
|---:|---|---:|
| 754 | \((2,10),(2383,2)\) | \(2^{10}\) |
| 8 | \((3,4),(11311,2)\) | \(3^4\) |
| 10 | \((7,2),(839,2)\) | \(7^2\) |
| 34 | \((59,2),(647,2)\) | \(59^2\) |
| 82 | \((11,2),(347,2)\) | \(11^2\) |
| 106 | \((23,2),(3319,2)\) | \(23^2\) |

Each shift needs its own prime, so multiplying the six cheapest costs is an unconditional lower bound at this integer. The displayed rows attain it. The replay checks an analogous tight product at both control integers.

The \(354{,}074{,}066\) control also shows why the full head masks are unsuitable for modulus minimization. Its optimum uses dyadic depth 7 and 3-adic depth 4. Requiring both heads at full rejection depth raises the dyadic depth to 9 and the minimum modulus to **46,956,887,695,872**, exactly four times as large.

### Standalone replay

Run `python3 verify.py`. The disjoint-support product is an independent price certificate for each actual integer. The dynamic program covers all legal prime-power depths at those integers, not global free-height modulus or unrestricted height.
