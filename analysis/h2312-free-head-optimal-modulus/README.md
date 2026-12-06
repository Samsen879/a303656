# Exact four-reserve modulus with both heads free

**The exact free-head minimum modulus at \(H=2312\) is \(11{,}739{,}221{,}923{,}968\)** with at most four useful inert reserve primes \(p\ge7\). This is 36 times smaller than the fixed-head optimum. It is attained at
\[
470{,}365{,}010=2312+1983^2+21597^2.
\]

The new head is \(82\bmod128,\ 35\bmod81\). These rows leave nine shifts, which the following four physical rows reject.

| Reserve row | Rejected shifts in the residual |
|---|---|
| \(45\bmod49\) | \(10,206,1354\) |
| \(16\bmod121\) | \(82,126,368\) |
| \(60\bmod361\) | \(706\) |
| \(428\bmod529\) | \(106,152\) |

All six rows hold at the displayed integer and preserve the endpoint. Together they reject all 37 distinct earlier shifts. The optimization is over certificate moduli. The displayed integer is an explicit witness.

### Price certificate

With both heads free or omissible, their complete catalogues give 1,126 distinct residual sets. The replay independently checks that none can be covered by three geometric reserve rows, so the price comparison needs exactly four reserve primes.

The four cheapest prime squares restrict head cost to 10,368. This leaves 809 head states, or 381 after dropping each state that leaves a superset of another state’s residual at equal or higher cost. The finite prime palette consists of the allowed prime factors of differences among the shifts and endpoint, plus the four cheapest other allowed primes. Outside those factors, a prime can hit just one shift, so a cheaper unused ordinary prime can take its place in the geometric lower bound.

For a residual \(D\) and an affordable prime set \(Q\), let \(c_p\) be the largest size of a class modulo \(p\) in \(D\). I used the following tests:

1. **Distinct-prime capacity.** Sum the maximum class weights for the four actual prime colors. Test weight one everywhere, then double each point’s weight in turn. Each sum must reach the total point weight.
2. **Color matching.** A class chosen at \(p\) must hit at least \(|D|-\sum_{q\in Q\setminus\{p\}}c_q\) points. Discard smaller classes. Give each point the colors of its remaining classes. For every \(U\subseteq Q\), the number of points whose colors all lie in \(U\) must be at most \(\sum_{p\in U}c_p\). This is Hall’s condition with \(c_p\) slots for each prime color.
3. **Exact class union.** Test the remaining choices of one class per prime. For the sole surviving head–prime-set pair, the budget is already equal to the head cost times the four prime squares. Every physical reserve depth is therefore exactly two.

The Hall step has a native obstruction even when every point has a color. The head of cost 1,296 leaving \(\{2,8,10,26,152,248,626\}\) passes the weight tests at \(Q=(7,11,19,23)\). After the minimum-hit cut, the four points \(2,8,26,152\) can use only 19 and 23, which together have two slots.

| Budget | Affordable head–prime-set pairs | Unit capacity | Weighted capacity | Hall | Exact class cover |
|---|---:|---:|---:|---:|---:|
| At most \(11{,}739{,}221{,}923{,}968\) | 20,729 | 125 | 57 | 26 | 1 |
| Strictly below it | 20,688 | 110 | 50 | 20 | 0 |

The physical depth-two check at equality gives one covering tuple of rejection masks, realized by 17,010 residue tuples for that head and prime set. The displayed witness uses one of them.

### Standalone replay

For the all-depth head bounds, let \(L_p\) be the maximum pair valuation among the shifts and endpoint. At 2, a lift to depth \(e\) first rejects a shift \(h\) at \(h+3\cdot2^{e-2}\bmod2^e\). At \(E=L_2+4\), projection from any deeper row leaves at most one unresolved element \(z\). If \(z\) must be rejected, the same formula at depth \(E\) rejects it and preserves the two unit bits of every other element. At 3, only even depths add rejections. Stop at the first even \(E\) with \(E-1>L_3\). A deeper rejection of the lone unresolved shift \(z\) is reproduced by \(z+3^{E-1}\bmod3^E\). Lifts adding no rejection project to cheaper legal rows with the same mask. The resulting cutoffs are 13 and 8; the replay cross-checks the compressed head prices against literal residues through both.

Run `python3 verify.py` for the full head enumeration, strict and inclusive price counts, exact physical residue tuple count, and one attained integer witness. This does not claim least witness height.
