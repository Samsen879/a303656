# A distinct-prime weighting obstruction with an equality matching test

**At \(H=2312=3^7+5^3\), no certificate can reject all 37 distinct earlier shifts using free or omitted head rows at 2 and 3 and at most three inert reserve primes \(p\ge7\).** The obstruction holds at every modulus price. It uses the geometric residue classes of the reserve primes, so it excludes all deeper physical lifts as well.

The full-depth head catalogue gives 1,126 distinct residual sets, of which 63 are minimal under inclusion. Ten incompatible quadruples eliminate 48 of those minima. Integer weight certificates eliminate another 14. The last has a fractional cover of weight three, but an integral cover would require reusing a prime.

### Distinct-prime weight bound

Let \(D\) be the residual shifts and give each \(h\in D\) a nonnegative weight \(w_h\). For an allowed prime \(p\), define
\[
c_p=\max_a\sum_{h\in D:\,h\equiv a\pmod p}w_h.
\]
Each physical row can reject shifts only within one such class. Since each prime supplies at most one row, any completion with at most \(k\) rows requires
\[
\sum_{h\in D}w_h\ \le\ \text{sum of the \(k\) largest distinct-prime capacities }c_p.
\]
Only primes dividing pair differences can have capacity above \(u=\max_h w_h\). The right side is computable from those factors and \(k\) extra entries equal to \(u\). The same bound works with physical rejection masks in place of geometric classes when those masks are available.

This bound strictly improves on a bound that lets the strongest prime repeat. For the native residual \(\{6,8,34,134,634,706\}\), give weight one to each point except 706. Only 7 has capacity two, and the next two capacities are one, so total weight five exceeds capacity four. If prime reuse were allowed, two individually legal rows at different residues modulo 49 and a row modulo 121 would cover all six shifts. The replay verifies those three rows.

### The tight case

The remaining residual is \(D=\{8,26,82,126,368,634,730\}\). Give all points except 368 weight one. Every prime has capacity at most two, and the total weight is six. Equality forces three rows to partition the six positive-weight points into pairs. The row also covering 368 has only two possibilities:

- **Prime 11 with \(\{82,126\}\).** Among the four remaining points, 8 must pair with 730 using 19. The leftover pair \(\{26,634\}\) also requires 19.
- **Prime 19 with \(\{26,634\}\).** Pairing 8 with 730 would reuse 19. Pairing 8 with 126 leaves \(\{82,730\}\), which has no allowed prime.

Thus the required pair-to-prime matching fails in both branches. The six half-weight rows in the replay cover every point fractionally and use at most one unit per prime. This certifies that the strict linear weight test alone cannot settle this residual.

### Full-depth scope and replay

For each head prime, let \(L\) be the maximum pair valuation among the shifts and endpoint. The dyadic cutoff is \(E=L+4=13\). A lift can first reject \(h\) only at \(a=h+3\cdot2^{e-2}\bmod2^e\). Above \(E\), projection leaves at most one unresolved element \(z\). If it needs rejection, \(z+3\cdot2^{E-2}\) does so while preserving the two unit bits of every other element. At 3, first rejections occur at even depths. Test all digits above occupied parent prefixes and stop at the first even \(E\) with \(E-1>L\), here 8. Any deeper rejection of the lone unresolved shift \(z\) is reproduced by \(z+3^{E-1}\). In either catalogue a row adding no rejection projects to a cheaper legal row with the same mask.

The replay checks the compressed head masks against every residue through both cutoffs. It uses integer weights and pair differences for the reserve proof, with no reserve-row tuple search.

Run `python3 verify.py`. All head data are recomputed; the reserve part uses necessary geometric classes, so the negative result applies to physical rows at all depths.
