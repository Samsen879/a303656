**One shared integer-weight quota certifies the exact \(H=634\) cutoff. Its minimum total weight is 17.** The verifier rules out all local certificate moduli below \(1,016,064\), using at most **14 reachable states** per ledger, compared with **123** for the three-group proof. The endpoint remains attained by the literal witness
\[
2,776,010=540^2+1576^2+3^2+5^4.
\]

## The shared weights

| Weight | Earlier numerical shifts |
|---:|---|
| 2 | \(6,126\) |
| 1 | \(2,4,10,26,32,34,82,86,106,128,152,248,626\) |
| 0 | All other earlier shifts |

For a dyadic branch, let \(R\) be the earlier shifts still requiring rejection. Set the demand to \(\sum_{h\in R}w_h\). An odd row rejecting a set \(A\) earns \(\sum_{h\in A\cap R}w_h\). Every true cover earns at least the demand.

The exact ledger processes each physical prime once. It stores the least product at each saturated score, reading the previous table when adding a row for the current prime. This enforces one row per prime. At cutoff \(1,016,063\), all **54 dyadic branches** fail to reach their demand. The exact maximum score falls short by one in 22 branches, by two in 27, by three in four, and by four in one.

I used affordable false covers to generate separating inequalities. For a tuple of odd rows, write \(d_h\) for its rejection multiplicity minus one on \(R\), and zero elsewhere. The common integer weights must satisfy \(d\cdot w\le-1\) for every affordable tuple. For example, \(26\bmod64\) with odd rows \(20\bmod81,\ 12\bmod49\) has product \(254,016\) and surplus
\[
d=-e_6-e_{10}+e_{26}+e_{152}.
\]
It ties the quota if the weight of \(6\) is lowered to one. The exact ledger checks the resulting weights against the complete catalogue.

## Why total weight 17 is minimal

The replay contains 15 affordable tuples with positive integer multipliers \(c_i\). It regenerates each surplus vector \(d_i\) from the literal residues and verifies
\[
\sum_i c_i=66,\qquad -\sum_i c_i d_i(h)\le4\quad\text{for every earlier shift }h.
\]
For any successful common nonnegative integer vector, each tuple requires \(d_i\cdot w\le-1\). Summing gives
\[
66\le -\sum_i c_i(d_i\cdot w)\le4\sum_h w_h.
\]
Thus the weight sum is at least \(16.5\), hence at least **17**. This lower bound is specific to the common integer-weight quota on these dyadic branches.

## Verification cost and scope

Both checks use the same row catalogue and the same budget pruning. A transition test is one current state paired with one distinct priced score at the current prime.

| Verifier | Peak reachable states | Transition tests | Within-budget transitions |
|---|---:|---:|---:|
| One shared weighted quota | **14** | **15,656** | **4,381** |
| Scalar screening, then three groups | 123 | 63,046 | 9,293 |

The catalogue is finite and complete for this modulus test. A useful row can be truncated to the deepest first-rejection precision it uses. At an odd inert prime this is an even precision \(e\), and the residue shares a prefix modulo \(p^{e-1}\) with an earlier shift. Occupied child digits and one empty child exhaust its distinct effects. At \(2\), first rejection at precision \(e\) requires \(h+3\cdot2^{e-2}\bmod2^e\) for some earlier shift \(h\). Split primes supply no local rejection. These rules leave 87 candidate odd primes, with dominated masks removed within each prime.

There are 26 earlier source labels and 25 distinct numerical shifts. The replay deduplicates \(28\) and verifies the witness using \(202\bmod256,\ 59\bmod81,\ 13\bmod49\).



## Replay

Run `python minimum_weight.py`. The minimum weight refers to the stated shared integer-quota encoding, not witness height.
