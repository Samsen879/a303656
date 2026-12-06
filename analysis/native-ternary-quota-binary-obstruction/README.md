**Three quotas strictly improve on every common binary focus at the native cutoff for \(H=634\).** The three-quota certificate rules out all local certificate moduli below **\(1,016,064\)**. Eight affordable row tuples defeat every common binary partition of the same canonical dyadic branches. The bound is attained by the literal witness
\[
2,776,010=540^2+1576^2+3^2+5^4.
\]

## Integer-weight quotas

After choosing a dyadic row, let \(R\) be the earlier numerical shifts it leaves. Give each \(h\in R\) a vector \(w(h)\) of nonnegative integer weights. An odd row with rejection set \(A\) supplies the score \(\sum_{h\in A\cap R}w(h)\). The demand is \(\sum_{h\in R}w(h)\). Every true cover meets this demand componentwise, since each required shift contributes at least once.

The verifier processes each odd prime once. For each saturated score vector it retains the least product of row moduli. The transition either skips the prime or adds the score of one row, multiplying by its modulus. All transitions read the previous table. This enforces one row per physical prime and uses exact integer costs. An unreachable demand rules out the branch. A reachable demand describes the relaxed problem, which can count repeated rejections.

This works for general integer weights, including overlaps between quota coordinates. The replay implements a weight coordinate as a sum of integer multiples of label masks. The successful instance uses three disjoint unit-weight groups.

## Three groups close the native cutoff

At \(H=634=3^2+5^4\), there are 26 earlier source labels and 25 distinct earlier numerical shifts. The duplicate value is \(28\). Use the same three groups on every dyadic branch, restricting them to that branch’s remaining labels:
\[
\{2,82,128,268\},\qquad
\{8,14,152\},\qquad
\text{all other earlier shifts}.
\]

At cutoff \(1,016,063\), the scalar quota closes 40 of the 54 dyadic branches. The three quotas close the remaining 14. Their sparse tables have at most **123 reachable score states**. The witness uses \(202\bmod256,\ 59\bmod81,\ 13\bmod49\), with product \(1,016,064\). The replay verifies all 25 rejections and endpoint legality.

For completeness of the row catalogue, truncate a useful row to the highest first-rejection precision it uses. This preserves its rejection mask and endpoint legality. At an odd inert prime, a rejection first occurs at even precision \(e\), and the row shares a prefix modulo \(p^{e-1}\) with an earlier shift. Trying the occupied child digits and one empty child is exhaustive for masks at that precision. At \(2\), first rejection at precision \(e\) requires the residue \(h+3\cdot2^{e-2}\bmod2^e\) of some earlier shift \(h\). Split primes give no local rejection. Cheap superset masks dominate within one prime. These facts justify the finite cutoff and the dyadic branch list.

## Why every common binary focus fails

For a dyadic branch and an affordable odd tuple, let \(d_h\) be the number of its rejections of \(h\) minus one, over the shifts remaining after the dyadic row. Extend \(d\) by zero to the other shifts. A binary focus with indicator \(x_h\) passes both quotas on that tuple exactly when
\[
0\le d\cdot x\le \sum_h d_h.
\]
The following tuples are all within budget and their dyadic rows occur in the verifier’s branch list. Odd rows are \((\text{modulus},\text{residue})\). In the last column, \(e_h\) denotes the unit vector at shift \(h\).

| Dyadic modulus, residue | Odd rows | Surplus vector \(d\) |
|---|---|---|
| \(512,386\) | \((9,2),(49,0)\) | \(e_{14}-e_{128}\) |
| \(128,2\) | \((81,5),(49,17)\) | \(-e_{14}-e_{126}+e_{206}+e_{626}\) |
| \(128,2\) | \((81,20),(49,0)\) | \(e_{14}-e_2\) |
| \(128,2\) | \((81,20),(49,9)\) | \(e_{128}-e_{126}\) |
| \(128,2\) | \((81,20),(49,17)\) | \(-e_2-e_{126}+e_{206}+e_{248}+e_{626}\) |
| \(256,226\) | \((9,2),(121,16)\) | \(e_{368}-e_{128}\) |
| \(128,2\) | \((81,20),(49,46)\) | \(-e_2+e_{32}-e_{126}+e_{368}\) |
| \(512,386\) | \((9,2),(121,43)\) | \(e_{32}-e_{126}-e_{128}+e_{626}\) |

By complement symmetry set \(x_{128}=0\). To exclude tuples 1, 3, 4 and 6, the focus must have \(x_{14}=1,\ x_2=0,\ x_{126}=1,\ x_{368}=1\). Excluding tuples 7 and 8 then forces \(x_{32}=x_{626}=1\). Excluding tuple 2 forces \(x_{206}=0\). But tuple 5 now has \(d\cdot x=x_{248}\), which always lies in its acceptance interval \([0,1]\).

Thus every common binary partition passes at least one affordable counterfeit. The proof concerns a common partition across the dyadic branches. The three-quota proof certifies the full local modulus minimum in that same catalogue.



## Replay

Run `python ternary_quota.py` for the full strict cutoff, eight checked affordable tuples, and literal witness.
