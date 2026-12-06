# A height-independent prime-credit dual attains the exact H126 modulus

**A single exact multiplicative dual certifies the \(H=126\) minimum modulus \(4{,}608\) over all head residues and with any number of reserve primes.** It is attained by \(386\bmod512,\ 2\bmod9\) at \(3458=126+14^2+56^2\). Since the witness uses zero reserve primes, the same optimum holds under every reserve-count cap.

The comparison is strict. The best disjoint-support product bound is **9**. The best product dual with both head credits fixed at 1 is **768**. Allowing head credits reaches **4,608**.

### A dual valid at every height

For each earlier shift \(h\), choose a rational weight \(W_h\ge1\). For each prime choose a credit \(C_p\ge1\), and fix a positive integer \(d\). For every legal row of price \(p^e\) and rejection mask \(A\), verify
\[
\prod_{h\in A}W_h\le C_p\,p^{ed}.
\]
Every certificate covers every shift and buys at most one row per prime. Multiplying the chosen row inequalities gives
\[
M^d\ge \frac{\prod_h W_h}{\prod_p C_p}.
\]
With at most \(k\) reserve rows, the denominator can instead use the two head credits and the \(k\) largest reserve credits. These inequalities can all be checked by rational cross-multiplication.

To verify all physical residues, let \(L_p\) be the maximum \(p\)-adic valuation of a pair difference among the earlier shifts and endpoint.

- At 2, a new rejection at depth \(e\) occurs only at \(a=h+3\cdot2^{e-2}\bmod2^e\). Stop at \(E=L_2+4\). Projection from deeper levels leaves at most one unresolved element \(z\). If it needs rejection, \(z+3\cdot2^{E-2}\) rejects it while preserving the two unit bits at every other element.
- At an odd inert prime, only even depths add rejections. Test the digits occupied by the shifts or endpoint above each occupied prefix, plus one unused digit. Stop at the first even \(E\) with \(E-1>L_p\). The corresponding repair for a lone unresolved shift is \(z+p^{E-1}\). A row adding no rejection always has a cheaper legal projection.
- Outside the prime divisors of differences among the shifts and endpoint, each useful reserve row rejects only one shift and costs at least \(p^2\). Under cap \(k\), the first \(k\) such primes suffice for a finite replacement argument. Here the stronger direct check applies: every weight is below 49, so **every** outside row satisfies the inequality with credit 1.

### Exact native certificate

Unlisted weights are 1. Both certificates below use \(d=1\) and all reserve credits equal to 1.

| Shift | With head credits | With unit head credits |
|---:|---:|---:|
| 2 | \(4\) | \(4/3\) |
| 4 | \(9\) | \(2\) |
| 6 | \(49/2\) | \(32/9\) |
| 8 | \(9/8\) | \(1\) |
| 14 | \(131072/3969\) | \(27/4\) |
| 26 | \(32/9\) | \(4/3\) |
| 28 | \(2048/441\) | \(2\) |
| 34 | \(2\) | \(2\) |
| 82 | \(2\) | \(1\) |
| 106 | \(64/9\) | \(9/4\) |

The first column uses \(C_2=2048/9\) and \(C_3=524288/35721\), giving exactly \(4{,}608\). The second gives exactly 768.

To see why the unit-head-credit family stops at 768, take the following legal rows with multiplicities \(1,1,1,2,2,2\):
\[
3\bmod4,\quad 0\bmod16,\quad 8\bmod16,\quad
2\bmod32,\quad 62\bmod64,\quad 2\bmod9.
\]
Every earlier shift is rejected at least four times, and the product of the row prices with multiplicity is \(768^4\). Multiplying any unit-head-credit inequalities for this list bounds its dual objective by 768. This is a fractional cover after division by four. Its multiple dyadic rows are what the head credit accounts for.

Finally, prime 43 can reject each earlier shift individually, so the full possible-prime supports all intersect at 43. A disjoint-support product can therefore charge at most one shift. The largest cheapest individual row price is 9.

### Standalone exact replay

Run `python3 verify.py`. This certifies all possible physical head and reserve residue depths by finite catalogue plus a direct infinite-prime tail test. The optimum is for certificate modulus, not least actual witness height.
