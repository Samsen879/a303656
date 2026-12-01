**The split \(18445783=613\cdot30091\) gives 218,752 new true minus bodies, and the entire new family is excluded against complete plus29.** The exclusion uses ordinary height, the mod-3 head, and the simultaneous base residues for rows \(956353\) and \(5301533\). Every original seven-row target must pass those gates. The unrestricted seventh remains open.

I projected the ten #2058 minus addresses onto the 72 active blocks other than \(18445783\), retaining the existing one-in/one-out rule on those 72 blocks. For each of the **13,672** distinct projected addresses I allocated exactly one of \(613,30091\) to \(a\), then released the eight original allocations of \(2,956353,5301533\). Both split factors are prime, and \(18445783\) is coprime to \(S\) and to every other minus block. Thus every address gives a true divisor. The new family is disjoint from N6 even after exchanging \(a,b\), since N6 allocates the composite block intact.

| Check | Exact count |
|---|---:|
| True non-3 minus bodies | 218,752 |
| Minus phase states in the certified necessary envelope | 267,677 |
| Interior-minus matches against all 8,749 necessary plus endpoint words | 0 |
| Endpoint-minus states passing the exact minus-side height bound | 62 |
| Endpoint states with roots at both large primes separately | 39 |
| Common-phase quotient word matches | 112 |
| Lifted phase classes modulo 1292 | 224 |
| Word matches with an ordinary-height phase | 8 |
| Word matches with an ordinary-height phase **in a required class** | **0** |

For completeness, \(U\equiv2\bmod3\) forces exactly one axis to have an endpoint phase. On the interior-minus branch, plus reciprocity lets us use phase zero and the complete 8,749-word height catalog. On the endpoint-minus branch, the common quotient has kernel \(\langle(3,3)\rangle\), so its match recovers a **single common phase** modulo 1292 for each pair of roots. The ordinary-height interval for that phase is then computed with integer comparisons from
\[
d^2+(S/d)^2\le 2V-a^2-b^2 .
\]
This closes the other phase branch over all \(805{,}306{,}368\) plus29 words.

**Literal control.** On anchor `1696183643`, insert `3391809627362115990942509466241`, remove `1743831169`, and use special multiplier \(2\cdot30091\) with minus phase zero. Plus word `439080712` requires phase \(248\) or \(894\bmod1292\). At the literal representatives 248 and 894, both large-prime residues are \(1\) and ordinary height fails. The actual ordinary-height phase is 283. It gives tag `3061855195`, both heads, and both original Gaussian identities. Its residues are \((438557,3478936)\), so it fails the simultaneous large-row gate. This tests the distinction between quotient compatibility and physical feasibility on a body outside N6.


### Read-only replay

Extract the exact portable N6 archive from #2140 and enter its `n6` directory. Check `sha256sum -c SHA256SUMS.txt` and run this draft's `verify.py` there. The original N6 manifest SHA-256 is `9ca3d70468cb01d6914eb3ed42e2d30f3a2d15fc5c05c25b6594c0941ee8e7f9`. The full independent run reproduced the 267677 envelope, 62 endpoints, 112 words, 224 classes and eight height words, zero intersection. The source N6 proof and this split exclude disjoint families.
