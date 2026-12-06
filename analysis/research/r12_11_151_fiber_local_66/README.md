# Exact joined guard fibers and the 27-set local scope for 66

**The extra 5-block guard clears 66 locally at \((1,0)\). The full ledger still stops at 65.** For the literal target case \(\nu_{11}=10,\nu_{151}=0\), exactly **27** sets of 66 rows pass the refined native branch. All 27 fail the unchanged direct phase \((0,15)\). The closest misses by **474,592,271 units of \(10^{-12}\)**. An independent unchanged branch at \((1,6)\) also excludes 66 by a sorted-cost check.

### Exact fiber correction

Take the native \((1,0)\) branch \(E=\{1,5,7,8\}\) with \(D=\{5,7,8\}\). The targets
\[
(\nu_7,\nu_{19},\nu_{151},\nu_{11})=(4,16,0,10)
\]
are realized by \(n\equiv83654\pmod{220913}\).

Rows 31 and 271 have a common 45-point slice after restricting \(x\bmod9\) to \(D\). For each target pair, let \(h_r\) count their **union** of hits with \(x\equiv r\pmod5\). If \(s_r\) counts the survivors of rows 11 and 151 on that fiber of the \(125\times125\) box, the exact joint probability through those two guards is
\[
\frac{\sum_{r=0}^4 h_rs_r}{45\cdot3125}.
\]
The two boxes share \(x\bmod5\). The CRT makes the other coordinates independent in this count.

For \(\nu_{11}=10,\nu_{151}=0\), the survivor vector is \((3000,2375,2375,2375,3000)\). At \((\nu_{31},\nu_{271})=(22,185)\), the hit sets have sizes 6 and 4 and are disjoint. Their union profile \((2,2,0,0,6)\) attains the maximum dot product **28,750**, down from **30,000** through row 151 alone. At the additional actual targets \((\nu_{251},\nu_{2251})=(209,0)\), all four guards give the vector \((2960,2345,2345,2345,2955)\) and maximum dot product **28,340**. The uniform certificate uses the two-guard cap and lets the other two targets vary.

| Row-151 zero case at \(E=\{1,5,7,8\}\) | Joint hit cap through 11 and 151 | Headroom for the 66 cheapest |
|---|---:|---:|
| Row 11 has at most two hits on its \(5\times5\) box | \(16/75\) | 12,542,162,630 |
| Row 11 has three hits, using the pooled cap | \(232/1125\) | 1,826,732,354 |
| Literal row-11 target 10 | \(46/225\) | 3,167,538,106 |

In the first case, the 5-block budget improves because row 11 loses one marginal cell. In the other cases, the joint 31/271 charge improves. The 5/29 event retains its inherited charge. Every original \((1,0)\) domain can afford 66 **individually** in each refined case, and the certified 65 pass every altered leaf.

### Exhaustive native scope

For the literal row-11 target 10, only \(D=\{5,7,8\}\) fits 66. Its sorted replacement penalties force **60 rows in** and **9 out**. Choosing six from the remaining 11 and testing the exact integer budget leaves **27** sets. The 67 cheapest already exceed the native budget by **2,490,976,681**.

All 27 fail \((0,15)\). Separately, the unchanged native \((1,6)\) branch \(E=\{2,4,5,8\}\), with \((\nu_7,\nu_{19})=(4,15)\) realized by \(n\equiv53\pmod{133}\), has minimum 66-row excess **1,227,987,032** over all 15 domains. These are obstructions for the stated ledger. The certified 65 and inherited finite-wing restoration continue to apply to the periodic common-parent problem.


For replay, follow [#302](https://github.com/Samsen879/a303656/pull/302) to stage its pinned dependencies and frozen inputs, add `joint66_local.py` and run `python -B joint66_local.py`. Optional `--map` emits all 27 candidates. The inherited global 65 is unchanged.
