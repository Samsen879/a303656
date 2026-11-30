# Precision limitation of opaque interval products for the rank-seven CM gcd

Depends on #910. This is an information loss theorem for the deliberately restricted quotient-recovery model; it is neither a bit-complexity lower bound for known factorial products nor a limitation on symbolic cancellations. Run `python3 -I -S -B verify.py` to verify the literal parameters and matched integer completions.

**The literal binomial gcd was not evaluated.** I proved a resource bound for a specific product-tree approach: if it keeps only residues of uncancelled interval products modulo powers of \(C\), the sum of the precision exponents on at least one side must exceed \(2^{414}\). Below that budget, the residues do not determine the unsaturated gcd. This is a bound on that oracle model, not on algorithms that exploit symbolic cancellation or additional arithmetic information. Rank-seven \(C\) remains **UNKNOWN**.

### The product-residue obstruction

After cancelling one factorial, the binomial in #910 is
\[
X=\binom{2k}{k}
=\frac{\prod_{j=k+1}^{2k}j}{\prod_{j=1}^{k}j},
\qquad k=\frac{3C-3}{4}.
\]
Partition each interval into disjoint blocks. For block \(i\), retain its product modulo \(C^{s_i}\), with \(s_i\ge1\). The quotient-recovery step treats these products as opaque and must recover \(\gcd(C,X)\) from their residues and the fact that the quotient is integral.

Fix \(p^a\parallel C\). An interval of length at least \(pa s_i\) has at least \(a s_i\) multiples of \(p\), so its product is zero modulo \(p^{a s_i}\). If this happens to a block on **both** sides, the gcd is ambiguous even when all the other block products are held fixed as exact integers.

To prove the ambiguity, write the quotient as \(X=Au/(Bv)\), where \(u,v\) are the two blocks that vanished and \(A,B\) are the other products. Let \(M\) be the least common multiple of the prime-to-\(p\) parts of the two block moduli, and put \(A_0=A/p^{v_p(A)}\). By CRT choose \(X'\equiv X\bmod MA_0\) with any prescribed \(p\)-valuation, and \(L\equiv1\bmod MA_0\) with arbitrarily large \(p\)-valuation. Then set
\[
v'=vL,\qquad u'=BvLX'/A.
\]
For sufficiently large \(v_p(L)\), both are integers with the original block residues. At primes other than \(p\) the congruences follow from \(LX'-X\equiv0\bmod MA_0\). At \(p\) both blocks still vanish to their recorded precision. The new exact integral quotient is \(X'\). Choosing its valuation to be \(0\) or \(a\) gives different gcds with \(C\).

Thus at least one side must have **no** vanished block at \(p\). Summing the strict length bounds on that side gives
\[
\sum_i s_i>\frac{k}{pa}.
\]
The literal \(C\) is composite by the exact base-2 Fermat failure, so it has some divisor prime \(p\le\sqrt C\). For that prime, \(pa\le2\sqrt C\): this is immediate for \(a=1\), and for \(a\ge2\) follows from \(p^a\le C\) and \(a\le2p^{(a-2)/2}\). The literal comparison \(k>2^{415}\lceil\sqrt C\rceil\) now gives the claimed budget. Neither the proof nor the replay needs to identify \(p\).

The open computational step is a way to retain the valuation difference **before** the two products vanish, without generating those interval residues at the stated precision. The result does not exclude a special-index identity that performs that cancellation. No such economical identity was certified here.

