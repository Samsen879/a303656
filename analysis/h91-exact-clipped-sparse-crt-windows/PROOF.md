# Earliest native six-row four-hit and exact clipped windows for H91

Fix the six original rows and any positive odd caps of [#3192](https://github.com/Samsen879/a303656/pull/3192). Four hits require 10079, 161263 and 1523 base roots, plus exactly one of the three rows sharing 197. Across their two base roots each and the remaining five possible roots, there are 40 candidate parent CRT classes. Their minimum nonnegative representative is **107671037103**, and exact original Pell reads there are (1,1,1,0,1,0), so it is already a four-hit point at cap one. This proves its minimality for every positive finite cap assignment, not only in a finite experimental scan.

For the pre-endpoint interval [0,107671037102] the exact hit-count vectors in order 0…4 are (105103641246,2560048912,7343266,3679,0) at cap one and (105103641030,2560049128,7343266,3679,0) at cap three. Including the endpoint adds one only to the four-hit bin. The zero-hit discrepancy from the exact complete-period mean times this interval length is strictly between −2.537 and −2.536 at cap one, and −5.770 and −5.769 at cap three. These are exact rational enclosures, not floating-point estimates or uniform numerical bounds for every interval.

To count any clipped interval, first expand the binomial moments with signed congruence tables. The two linked valuation rows satisfy hit_10079 times hit_161263 = parent_10079 times hit_161263 at every positive odd cap because their first shared digit is a native mismatch. The three 197 rows have disjoint roots, so no terms with two such hits are needed. Each remaining table product uses standard generalized CRT. For a single resulting modulus m, a length N=q·m+r contributes q times the full-cycle signed mass plus the prefix-array count on the cyclic remainder from lo mod m. Its discrepancy term is the remainder weight less r/m times the full mass, bounded by the total positive and negative weights. Invert the finite binomial transform to recover all hit bins. This does not traverse the raw window length or mistake a complete-period atom weight for a clipped one.

The independent replay joins all 40 parent congruences by explicit CRT idempotents and verifies 243 signed cyclic remainder controls, including wraps. The original source also compares a shifted complete period and actual native pointwise controls at the minimal transition. Passing the six finite tests is not a new frozen norm witness.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_six_row_clipped_windows.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
