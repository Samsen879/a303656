# Complete variable-head optimization at a native endpoint

**The minimum modulus at \(H=126=1+5^3\) is \(4{,}608\)** when both head rows may vary or be omitted and at most two inert primes \(p\ge7\) may be used. The optimum uses \(386\bmod512\) and \(2\bmod9\), with no reserved prime. Both rows hold at \(3458=126+14^2+56^2\) and reject all 14 distinct earlier shifts.

The exact minima under the different head constraints are below. A reserve row is counted when it has a nonempty rejection mask. A free head row may be omitted.

| Head constraint | 0 reserve rows | 1 reserve row | 2 reserve rows |
|---|---:|---:|---:|
| Both free | **4,608** | 17,424 | 853,776 |
| Dyadic row fixed at \(0\bmod128\) | infeasible | 139,392 | 6,830,208 |
| 3-adic row fixed at \(0\bmod9\) | infeasible | infeasible | 334,680,192 |
| Both rows fixed as above | infeasible | infeasible | 334,680,192 |

Omitting either head prime is infeasible at every price in this reserve scope. The table minimizes the certificate modulus. The integers in the replay are explicit witnesses.

### Full-depth catalogue

A row \(a\bmod p^e\) is legal when \(a-H\) is a two-square residue. Its mask consists of the earlier shifts \(h\) for which \(a-h\) is impossible. Let \(L_p\) be the maximum \(v_p(x-y)\) over distinct earlier shifts and the endpoint together.

**Dyadic compression.** A nonzero residue \(2^v u\bmod 2^e\) with \(u\) odd is rejected exactly when \(e-v\ge2\) and \(u\equiv3\bmod4\). For necessity, remove the common power of 2 from the two coordinates. A pair with one odd coordinate has norm \(1\bmod4\); a pair with both odd has norm \(2\bmod8\). For sufficiency, with one unit bit visible the residue \(2^v\) works. With two or more visible bits and \(u\equiv1\bmod4\), subtract either 0 or 4 to obtain a square \(1\bmod8\), or use \(1\bmod4\) at the two-bit precision. Multiplication by the norm \(2^v\) preserves representability. The zero residue is legal.

A lift to depth \(e\) adds a rejected shift only at
\[
a\equiv h+3\cdot2^{e-2}\pmod{2^e}.
\]
It therefore suffices to test one candidate per shift per depth. A lift adding no rejection projects to a cheaper row with the same mask and a legal endpoint.

All depths above \(E=L_2+4\) can be discarded. Projection to depth \(E\) leaves at most one shift or endpoint \(z\) with an unresolved unit, since such an element agrees with the row modulo \(2^{E-1}\). If the deep row rejects \(z\), then \(z\) is a shift. Replace the projection by \(z+3\cdot2^{E-2}\bmod2^E\). This rejects \(z\) and preserves the two unit bits for every other element, whose distance from \(z\) has valuation at most \(L_2\).

This cutoff is **sharp for the native \(H=126\) catalogue**. Here \(L_2=5\), and the mask of \(386\bmod512\) has no superset through depth eight. In particular, \(386-2=3\cdot128\) rejects the shift 2, while the projection \(130\bmod256\) leaves only one unit bit visible. The replay also checks the wrapped negative residues \(-6,-10\), which both pass modulo 4 and have opposite status modulo 8.

**Odd inert compression.** A rejection requires a visible odd valuation. Only even depths can add a rejection. At such a depth, test each occupied parent prefix with the last digits read by the shifts or endpoint, plus one unused digit if available. All unused digits above that prefix give the same statuses. Stop at the first even \(E\) with \(E-1>L_p\). Any deeper row can be projected, with at most one status unresolved. If a shift \(z\) still needs rejection, use \(z+p^{E-1}\bmod p^E\). This preserves the other valuations and makes \(z\)'s valuation odd.

For the reserve palette, keep all allowed prime divisors of differences among the shifts and endpoint, plus the two smallest remaining allowed primes. At any remaining prime, all these elements occupy distinct classes modulo \(p\). A useful row there covers one shift, which can be rejected at price \(p^2\). At most two such primes are used, so they can be replaced by the two cheapest available ones. The retained reserve palette is \(7,11,19,23,31,43,47,59,67\).

The exact DP processes each prime once. Its state records the union of rejected shifts, which heads were used, and the reserve count. It either skips the prime or buys one mask from its catalogue. The cheapest product for a state suffices because every later choice depends only on that state. Fixed heads are inserted at their specified price. This gives 7,566 final states in the unrestricted run.

### Standalone replay

The checker compares compressed menus with literal residues on small powers and all digits above occupied prefixes on larger powers. It independently checks the dyadic test against actual modular square sums through \(2^9\).

Run `python3 verify.py`. Reserve columns mean exactly the displayed number of nonempty reserve masks; the minimum for at most two is the smallest of the three entries.
