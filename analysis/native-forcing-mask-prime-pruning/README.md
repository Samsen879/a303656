At the native endpoint \(H=634=3^2+5^4\), **every local rejection certificate of modulus at most \(1{,}016{,}064\) uses only the useful physical primes \(2,3,7\)**. Seven earlier shifts suffice to rule out all odd primes from 31 upward without generating their residue catalogues. Three more small tests remove 23, 19, and 11. A separate check proves that 7 is necessary at this cap.

The pruning also gives a second proof of the exact minimum modulus, independent of the weighted quota. The witness is \(n=2{,}776{,}010=634+540^2+1576^2\).

### The pruning rule

Let \(S\) be the distinct earlier numerical shifts. A row at \(p^e\) chooses one residue \(a\) for the target, keeps \(a-H\) locally representable as two squares, and rejects each \(h\in S\) for which \(a-h\) is locally impossible. The cost of a certificate is the product of its row moduli, with at most one row per prime. CRT combines their residue choices into one target class.

Suppose the cost cap is \(M\), and the surviving prime catalogue consists of a known set of small primes and a group \(P\) of odd primes \(3\bmod4\). Suppose also that at most one prime from \(P\) can occur. For example, the product of the squares of the two smallest distinct primes in \(P\) can exceed \(M\).

Choose any forcing set \(F\subseteq S\). Compute the attainable coverage masks \(A\subseteq F\) from the small primes at cost at most \(\lfloor M/(\min P)^2\rfloor\). Keep the cheapest product \(m\) for each mask, and discard a mask if a superset costs no more. The dynamic program processes one prime at a time and unions one of its masks with the current state, or skips the prime. Superset dominance remains valid after any subsequent union.

For \(D=F\setminus A\), let \(g(D)\) be the gcd of the differences from any one member of \(D\), with \(g(D)=0\) for \(|D|\le1\). **Any certificate using a prime \(p\in P\) must leave a retained state satisfying**
\[
mp^2\le M,\qquad p\mid g(D).
\]
Indeed, its \(p\)-row must reject every remaining shift in \(D\). A rejected shift has positive odd valuation at \(p\), so all of \(D\) must equal that row’s target residue modulo \(p\). Passing to a dominating state only decreases the cost and shrinks \(D\). When every retained state has \(|D|\ge2\), the test can generate candidate primes by factoring the small differences alone. It needs no residue catalogue at those primes. The divisibility condition is necessary; actual rejection still depends on the prime-power digits and endpoint legality.

### Exact native counts

There are 26 earlier exponent labels and 25 distinct shifts, with 28 occurring twice. At \(M=1{,}016{,}064\), the first group has at most one member because \(31^2\cdot43^2>M\). For its seven forcing shifts \(\{2,6,26,34,52,82,126\}\), the odd \(3\bmod4\) prime divisors of the retained gcds are exactly \(\{3,7,19,23\}\). The three subsequent passes find no gcd divisible by their respective reserved prime.

| Reserved prime or group | Other rows’ budget | Full-mask states | Projected states | After dominance | Tested transitions after dominance |
|---|---:|---:|---:|---:|---:|
| \(p\ge31\) | 1,057 | 333 | 77 | 39 | 922 |
| \(p=23\) | 1,920 | 512 | 132 | 58 | 1,257 |
| \(p=19\) | 2,814 | 611 | 148 | 69 | 941 |
| \(p=11\) | 8,397 | 885 | 309 | 105 | 741 |

The five shifts \(\{6,8,10,26,126\}\) cannot all be rejected by 2 and 3 alone at cap \(M\). With 7 reserved, the full-shift table has exactly one retained state passing the residue test: cost \(20{,}736\) with uncovered shifts \(\{6,34\}\). Thus any certificate costs at least \(20{,}736\cdot49=M\). The literal rows \(202\bmod256,\ 59\bmod81,\ 13\bmod49\) attain the bound at the stated witness. They preserve the endpoint and reject all 25 earlier shifts.

For the same weighted quota at the strict cutoff \(M-1\), the odd catalogue drops from **87 primes and 2,070 undominated rows** to **2 primes and 23 rows**. Across the same 54 dyadic branches, tested quota transitions drop from **15,656 to 803**, and peak quota states from **14 to 12**. Including the four pruning passes gives **4,664 tested transitions** before the two independent minimum checks. These counts measure transition tests, excluding catalogue generation and dominance comparisons.

The minimum here is the **certificate modulus**. The explicit witness proves the minimum shift for that integer. The pruning gives no bound on the least witness integer and no inference for a prescribed target.

### Standalone replay

Run with `--literal --compare` to check the head catalogues by direct residue enumeration and reproduce the unpruned comparison. With neither flag, the proof builds no catalogue above 23.

The catalogue uses the usual local two-square tests. At an odd inert prime, a nonzero residue is rejected exactly when its visible valuation is odd. At 2, a nonzero residue is rejected when its visible odd part is \(3\bmod4\) with both bits available. Zero is allowed. Split odd prime powers accept every residue. In the reduced generator, a dyadic row can add a rejection at degree \(e\) only at \(a=h+3\cdot2^{e-2}\). An odd inert row can add a rejection only at even \(e\), over a lower digit \(a\equiv h\bmod p^{e-1}\). At that lower digit, the listed top digits distinguish the shifts and endpoint, and all unlisted digits behave identically. A lift adding no rejection can be replaced by its cheaper projection, which still keeps the endpoint legal.

Both optional literal and unpruned comparison checks independently passed.
