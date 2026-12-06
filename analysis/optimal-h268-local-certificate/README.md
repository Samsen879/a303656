The minimum physical modulus for an \(H=268\) local congruence certificate is **\(3,415,104\)**. This is \(4/9\) of the modulus in #487. The smaller certificate has the literal witness
\[
\boxed{544880=54^2+736^2+3^5+5^2}.
\]
I also verified that **the old literal target \(3,106,208\) still requires modulus \(7,683,984\)** in the same certificate model. The improvement comes from choosing a different residue class. [Original #487 certificate](https://github.com/Samsen879/a303656/pull/487/files)

Here a local congruence certificate keeps the endpoint \(n-H\) locally representable and excludes each earlier numerical shift \(h\) by showing \(n-h\) is not a sum of two squares modulo a prime-power factor. The optimum below allows any prime and depth in that model. The literal witness establishes endpoint representability over the integers.

## The shorter certificate

| Row modulus | Old residue | New row modulus | New residue |
|---:|---:|---:|---:|
| \(16\) | \(0\) | \(64\) | \(48\) |
| \(81\) | \(20\) | \(9\) | \(2\) |
| \(49\) | \(0\) | \(49\) | \(0\) |
| \(121\) | \(17\) | \(121\) | \(17\) |

All old low residues are preserved. The frozen \(16,49,121\) rows leave the earlier shifts \(8,32,86,128,134,152,206\). The row \(2\bmod9\) leaves just \(128\) of those. The dyadic lift supplies the missing rejection:
\[
48-128\equiv 48=16\cdot3\pmod{64},\qquad
48-268\equiv36=4\cdot9\pmod{64}.
\]
The first has forbidden odd unit \(3\bmod4\), while the endpoint has odd unit \(1\bmod4\). Precision \(32\) cannot distinguish the required odd-unit bit for \(128\) under the frozen residue \(0\bmod16\). This exchanges a factor \(9\) in the 3-row for a factor \(4\) in the dyadic row.

There are **22 source labels and 21 distinct numerical shifts** strictly below \(268\). The duplicate is \(28=3+25=27+1\). The replay generates the full list from the powers and checks the 21 distinct values.

## Exact modulus lower bound

For an odd inert prime, a remainder modulo \(p^e\) is legal precisely when it is zero or its valuation is even. At \(2\), a nonzero remainder of valuation \(v\) is legal if \(e-v=1\) or its odd unit is \(1\bmod4\). The inert rule follows by dividing both square coordinates by \(p\) whenever their sum is zero modulo \(p\). Every unit is represented modulo \(p\) by intersecting two sets of size \((p+1)/2\), then lifting a nonzero coordinate. For the dyadic rule, division by \(1+i\) reduces the norm valuation until the norm is odd. An odd unit \(1\bmod4\) is a square plus \(0\) or \(4\) modulo the required power of \(2\), using that units \(1\bmod8\) are squares. Split-prime rows can be discarded because every residue is a sum of two squares at their prime powers.

The finite catalogue uses the **first precision of each rejection**. Given any useful row, truncate it to the deepest first-rejection precision of the labels it rejects. This preserves its entire rejection mask and endpoint legality. At an odd inert prime such a precision is even. If the precision is \(e\), the row shares a prefix modulo \(p^{e-1}\) with an earlier shift. Among the child digits of such a prefix, it suffices to try the digits occupied by the 21 shifts or the endpoint, plus one empty digit. All empty digits have the same effect at this precision. At \(2\), first rejection at precision \(e\) requires the literal residue \(h+3\cdot2^{e-2}\bmod2^e\) for some earlier \(h\). These rules generate a complete catalogue for minimization without scanning all residues.

Within each prime, keep the least power for each mask and discard masks dominated by a superset of no greater cost. Then process the primes once. For each union mask keep the least product, using either no row at the new prime or exactly one catalogue row. Induction on the processed primes proves the recurrence. Replacing a dominated row can only help reach the full mask.

At the strict cutoff \(3,415,103\), every useful row has \(e\ge2\), so the relevant primes are \(2\) and the inert primes at most \(1848\). The replay processes **147 primes**, ending at \(1847\), and obtains **12,546** retained union masks. The full mask is absent. The only retained masks of size 20 omit \(6,126,128\), respectively, with least products \(28,224\), \(69,696\), and \(853,776\). The literal new certificate attains the next modulus \(3,415,104\).

## Why the old target cannot be trimmed

For \(n_0=3,106,208\), each residue is fixed at \(n_0\bmod p^e\). Factoring just five remainders gives the following minimal rejecting rows within the old budget. The entries are prime powers.

| Earlier shift | Possible rejecting row |
|---:|---|
| \(4\) | \(2^4\) |
| \(152\) | \(3^2\) |
| \(6\) | \(11^2\) or \(271^2\) |
| \(128\) | \(3^4\) or \(719^2\) |
| \(126\) | \(7^2\) or \(19^2\) |

The first two force \(16\cdot9\). With those factors present, \(271^2\) exceeds the old budget, forcing \(11^2\). The same argument then forces \(3^4\) in place of \(719^2\). Finally, with \(16\cdot81\cdot121\) present, \(19^2\) exceeds the budget, forcing \(7^2\). Their product is the old modulus exactly.



## Replay

Run `python optimal268.py` to verify the strict lower-bound catalogue and both literal certificates.
