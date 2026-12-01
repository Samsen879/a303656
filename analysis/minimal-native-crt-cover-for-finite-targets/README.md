At the pinned target \(n=2026\), the least CRT modulus stays **\(1{,}707{,}552=2^5 3^2 7^2 11^2\)** as the exponent ceiling grows from \(d\le2\) to the full physical table \(d\le4\). The table gains ten distinct nonnorm residuals, all rejected by the prime powers already paid for. At \(n=386\), taking the cheapest obstruction independently for each row gives modulus \(3{,}415{,}104\), while the exact optimum is **\(10{,}368=2^7 3^4\)**.

### Exact optimization

For every physically admissible pair \((c,d)\), set \(r=n-3^c-5^d\ge0\). A positive residual is rejected modulo \(M\) exactly when at least one of these divisibility requirements holds:

- \(p^{v_p(r)+1}\mid M\) for an inert prime \(p\equiv3\bmod4\) with \(v_p(r)\) odd.
- \(2^{v_2(r)+2}\mid M\) if the odd part of \(r\) is \(3\bmod4\).

The zero residual and actual two-square residuals pass every modulus. The odd-prime rule follows because a sum of squares divisible by an inert prime has both coordinates divisible by that prime. The dyadic rule reads the odd unit modulo \(4\) at its first visible depth. At smaller depths the residue is zero or agrees with \(2^{v_2(r)}\). The converse local representations combine by CRT.

Thus each nonnorm residual gives a row of alternative prime-power requirements. For each prime \(p\), choose depth zero or one of the depths appearing in its rows. A choice \(p^e\) covers **all** rows requesting \(p\) at depth at most \(e\), at a single cost \(p^e\). Process one prime at a time and keep the least integer product for each attained coverage mask. This gives the exact numeric minimum with integer arithmetic. Before the DP, a row can be removed whenever rejecting another row always rejects it. Components with disjoint prime sets can be optimized independently and their minima multiplied.

There is also a smaller way to **verify** an optimum. For the upper bound, factor the proposed modulus, apply its local tests to the whole table, and give actual two-square coordinates for every surviving row. For the lower bound, completely factor just a subtable whose optimum already equals the proposed modulus.

### Literal certificates

For \(n=2026\), the lower-bound subtable already occurs at \(d\le2\):

| Residual | Alternative prime powers |
|---:|---|
| 2024 | \(11^2,\ 23^2\) |
| 1992 | \(3^2,\ 83^2\) |
| 1944 | \(2^5,\ 3^6\) |
| 1778 | \(7^2,\ 127^2\) |

The middle pair costs at least \(2^5 3^2=288\), accounting for the shared prime \(3\). Its primes are disjoint from the first and last rows, so the minimum is at least \(121\cdot288\cdot49=1{,}707{,}552\). The upper-bound replay certifies that modulus on the whole \(7\times5\) physical table. The distinct nonnorm counts for \(d\le2,3,4\) are \(14,17,24\). For example, the new residual \(1892=4\cdot11\cdot43\) is already rejected by \(11^2\).

For \(n=386\), residuals \(384,380,378,352\) give the alternatives
\[
(512,9),\quad(16,361),\quad(81,49),\quad(128,121).
\]
Any modulus below \(10{,}368\) must use \(9\) on the first row, since \(512\) together with either choice on the third row exceeds the bound. Then \(49\) on the third row costs at least \(9\cdot49\cdot121\) once the fourth row is included. With \(81\) on the third row, using \(128\) on the fourth gives \(10{,}368\); using \(121\) instead still leaves the second row to pay for. The full-table optimum uses \(81\) for residual \(378\) even though \(49\) is cheaper on that row alone: the modulus already needs \(3^2\) and can upgrade it to \(3^4\) at a marginal factor of \(9\).

The same target gives a counterexample to freezing the old optimum. For \(d=0\), the minimum is \(512\). At \(d\le1\), the optimum is \(5184\), while the cheapest extension **divisible by \(512\)** is \(41472\). The optimum can reuse prime costs and also replace previously selected depths.



Run `python3 verify.py` for exact optimization, certified plateau, full-table classification, and the optimum-replacement example. Scope: one physically finite table at a time. This is a reusable exact certificate optimizer, not local-to-global for unrestricted exponents.
