**The unpaid irregular retained powers cost less than one limiting tick.** Under the frozen partition, this leaves **\(6{,}270{,}632\)** of the \(6{,}270{,}633\)-tick allowance. The same calculation also replaces the old unmarked retained-power budget with **\(174{,}773\) ticks**, including the regular powers. Recomputing the base and tower charges raises the allowance for the remaining primitive branch to **\(130{,}689{,}130\) ticks**. I have no bound of that strength on the remainder, so **\(s=67\) remains unproved**.

### Closing the irregular-power branch

Use \(Q\) as it stands, with \(q_Z\mid Q\) and no requirement that \(Q\) contain the full order LCM. A base-3 lift is irregular exactly when \(3^{p-1}\equiv1\pmod{p^2}\), since \((p-1)/\operatorname{ord}_p3\) is prime to \(p\).

Dorais and Klyve’s published exhaustive base-3 search covers \(Y=2^{49}\). Below \(Y\), the only irregular primes are 11 and 1006003. The first is excluded from the high-core space. For \(p=1006003\), the first missing power is \(p^4\), since \(p^3\le Z<p^4\). Its entire mixed-cofactor charge is bounded by
\[
\sum_{\nu\ge4}\sum_m\frac{\rho(p^\nu m)}{p^\nu m}
 \le \frac{41/25}{(p-1)p^3}.
\]
Above \(Y\), allow **every prime**. A retained prime must be omitted at exponent at least two. The inherited prime-union tail therefore bounds this part by \(T(Y)/Y<28Y^{-7/4}+16Y^{-2}\). The two charges together are below **0.346 ticks even before** multiplying by the centered coefficient \(\beta=5/4-\Theta\). This uses the published exhaustive search as an input. The replay checks the range and the charge. [Dorais–Klyve, §4.1 and Table 5](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.pdf) · [Inherited cofactor and prime tail]

### Exact reduction of the unmarked power mass

For regular base-3 lifting, write \(d=p^\nu m\), \(p\nmid m\), with \(\nu>v_p(Q)\). If \(p^{\nu-1}\nmid\operatorname{ord}_m3\), the shared-exponent law satisfies
\[
\rho(p^\nu m)=\frac1p\,\rho(p^{\nu-1}m).
\]
Hold the second exponent fixed. Shifting the first by \(\operatorname{lcm}(\operatorname{ord}_{p^{\nu-1}}3,\operatorname{ord}_m3)\) preserves the lower address and runs through all \(p\) top digits. Thus the law of the **sum** is uniform over each lift of its lower address, giving the exact collision identity.

The free-digit branch costs at most \(28{,}523\) ticks. Summing the missing powers gives the bound
\[
\frac{41}{25}\sum_{p\mid Q}
  \frac1{p(p-1)p^{v_p(Q)}}.
\]
For \(p\le Z\), use \(p^{v_p(Q)+1}>Z\) and \(\sum_{p\ {\rm eligible}}1/(p-1)\le(7/6)\log81\) over those primes. For retained \(p>Z\), the sum is below \(Z^{-2}\).

The linked branch requires \(p^{\nu-1}\mid\operatorname{ord}_m3\). Its cofactor charge is bounded by \(I(p^{\nu-1})\), giving \(146{,}250\) unmarked ticks by the same split at \(\lfloor\sqrt Z\rfloor\) used for the regular primitive-power payment. Combining the free, linked, and irregular bounds **before rounding** gives \(174{,}773\). This covers the unmarked base mass. The primitive branch continues to charge the earlier \(87{,}161\) for regular powers and one tick for irregular powers, each in its own part of the centered ledger. [Prior primitive-power bound] · [Frozen base-mass ledger]

### Updated whole-window ledger

The \(529{,}544{,}394\)-tick ordinary two-axis term and \(10{,}177\)-tick \(3/Z\) term give a new unmarked mass ceiling of **\(529{,}729{,}344\)**. With the existing \(3/2\) prefix transfer, the base charge becomes \(354{,}472{,}232\), and the squared phase-prefix charge stays \(59{,}765\). The reweighted \((4,4)\) calculation bounds that root mass by \(239{,}953{,}763\) and the \(17\)-tower charge by \(14{,}334{,}659\), before its separately reserved orphan tick.

The resulting primitive allowance is **\(153{,}872{,}357\)**. Subtracting the disjoint charges already established, including the new irregular tick, leaves **\(130{,}689{,}130\)**. The remaining conductors need a bound on the low conditional subgroup and smooth shared-clock branch. Both physical endpoints, the adaptive weight, and the denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\) stay in the transfer. [Tower mass replay] · [Prefix and primitive ledger]


Run `python3 -I -B check.py` for exact independent arithmetic and native top digit control. The known exhaustive Wieferich result is a cited input; the replay does not redo that historic exhaustive search. No s=67 theorem follows yet.
