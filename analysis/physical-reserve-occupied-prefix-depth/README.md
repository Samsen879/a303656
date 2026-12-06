# An exact occupied-prefix catalogue for bounded physical reserve depth

At \(H=126\), the head \(0\bmod128,\ 0\bmod9\) leaves exactly three of the 14 distinct earlier shifts. With at most two reserved inert primes \(p\ge7\), the **exact minimum modulus rises from the geometric bound \(6{,}830{,}208\) to \(334{,}680{,}192\)**. The factor of 49 is forced by a two-shift bucket at 7 that needs depth four. The optimum is attained at \(n=659{,}941{,}632=126+1575^2+25641^2\).

### Computing the least legal depth

Fix an endpoint \(H\), a finite set of earlier shifts \(F\), and an odd inert prime \(p\). For a row \(a\bmod p^e\), a shift \(h\) is rejected exactly when \(v_p(a-h)<e\) is odd. The endpoint is legal if its visible valuation is even or if \(a\equiv H\bmod p^e\).

For one shift, writing \(\lambda=v_p(H-h)\), the minimum depth is
\[
e_p(\{h\})=2+2\lfloor\lambda/2\rfloor.
\]
An odd valuation below \(\lambda\) would also reject \(H\). If \(\lambda\) is odd, take \(a=H\bmod p^{\lambda+1}\). If \(\lambda\) is even, take \(a=h+p^{\lambda+1}\bmod p^{\lambda+2}\), giving the endpoint the even valuation \(\lambda\).

For a joint bucket, compute the cheapest row for each actual rejection mask. This requires only the occupied digits:

1. Let \(L\) be the maximum pair valuation among distinct elements of \(F\cup\{H\}\), and let \(E\) be the first even exponent with \(E-1>L\).
2. At each even depth \(e\le E\), use only prefixes modulo \(p^{e-1}\) occupied by a shift in \(F\). For each such prefix, test the last digits occupied by \(F\cup\{H\}\) and one unused digit if there is one. All unused digits have the same rejection mask and endpoint status.
3. Keep the cheapest legal row for each nonempty mask. The price of a required subset \(T\) is the cheapest mask containing \(T\), with infinity if none exists.

An odd depth adds no rejection. A row with no shift in its last parent prefix adds no rejection either. In both cases the cheaper projection preserves the mask and endpoint legality. Above \(E\), at most one element of \(F\cup\{H\}\) can match the row modulo \(p^E\). If that element stays legal, the projection already gives the same status. If it must be rejected, it is a shift \(h\), and \(h+p^{E-1}\bmod p^E\) gives it odd valuation while preserving every other status. Thus the catalogue is complete at all depths. It tests at most \(2|F|+1\) representatives per even depth.

### Charging the bounded reserve

In a state with uncovered set \(D\) and \(r\) rows left, branch on **actual masks** meeting \(D\) in at least \(\max(2,\lceil |D|/r\rceil)\) points. Charge the mask’s minimum prime-power price, remove its actual hits, and mark its prime used. When \(|D|\le r\), also try the singleton suffix. Its exact price is a distinct-prime assignment of the remaining points using their minimum legal singleton prices. An integer-product subset DP suffices.

This gives the exact optimum for the local completion problem. If \(|D|>r\), pigeonhole forces a qualifying mask. If \(|D|\le r\), a completion either has a mask hitting at least two points or can be accounted for by the singleton assignment. Every returned branch consists of legal rows at distinct primes. In particular, the recursion charges only the points a row actually rejects. Charging the entire geometric bucket would overstate the price when another prime can take some of its points.

The prime palette can also be made finite. Keep the allowed factors of all differences in \(F\cup\{H\}\), plus the first \(K\) other allowed primes for an at-most-\(K\) query. At every other prime, the shifts and endpoint occupy distinct classes modulo \(p\), so a useful row hits one shift at price \(p^2\). Any such primes in a completion can be exchanged for the cheapest available ones in the retained list.

### Native proof and controls

- **Full earlier-shift certificate at \(H=126\).** The fixed head leaves \(D=\{14,28,86\}\). The only allowed prime dividing any pair difference is 7, and its collision is \(\{14,28\}\). Two rows must therefore assign both to 7, with 86 assigned to a different prime. Geometrically the reserve costs \(7^2\cdot11^2=5{,}929\). Since \(126-28=2\cdot7^2\), a legal 7-row hitting 28 costs at least \(7^4\). The row \(371\bmod2401\) gives valuations \(1,3,2\) on the remainders for \(14,28,H\), respectively. The row \(9\bmod121\) rejects 86 and preserves \(H\). Thus the exact reserve cost is \(7^4\cdot11^2=290{,}521\). Both rows and the head hold at the stated witness.
- **A shared bucket can avoid the deeper price.** At the same endpoint, on the forcing set \(\{6,14,28\}\), the whole 7-bucket \(\{14,28\}\) still costs \(7^4\). But \(28\bmod49\) rejects just 14, and \(39\bmod121\) rejects 6 and 28. They give the optimum \(5{,}929\) on that forcing set at \(4879=126+28^2+63^2\).
- **Separate singleton depths can miss an all-depth obstruction.** At \(H=3152=3^3+5^5\), take \(\{6,248\}\). The only allowed collision prime is 11. The two shifts and endpoint agree modulo \(11^2\), and the two shifts separate at the next digit. Before their common prefix separates, rejecting either at odd depth rejects the endpoint too. Inside the prefix, at least one shift has valuation exactly 2 whenever the valuations are resolved far enough to distinguish them. Hence no legal 11-row rejects both at any depth. Each singleton separately costs \(11^4\), while the one-row geometric price is \(11^2\).

The full-certificate minimum is for the stated fixed head and reserve. The other controls concern their displayed forcing sets. These are modulus results, with explicit witnesses where supplied, and do not bound the least witness integer.

### Standalone replay

The main case also compares the compressed menus with literal residue enumeration at the small head-residual catalogue powers, then checks the optimum by direct enumeration of distinct-prime row tuples.

Run `python3 verify.py` for full replay.
