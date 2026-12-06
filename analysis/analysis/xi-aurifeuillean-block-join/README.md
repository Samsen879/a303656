# Split literal Xi slope factors by Aurifeuillean identities and join all allocations

Actual Aurifeuillean splits of 11/12 native cyclotomic words include new literal slope primes 19441 and 19927. Whole independent block reallocation and exact height reduces to 9825×75384 terms, one verified original five-row match, no sixth. Root actual coordinate replay passed; unknown internal composite splits not covered.

The Aurifeuillean split gives a new supply of **actual literal slope factors**. I used it to test every independent allocation of the resulting minus-side blocks and every allocation of the plus-side gcd blocks, with both \(3\)-exponents free. This is a different family from the previous one-deletion, one-addition exchange.

The exact join found **one** pair passing the heads and five base rows. It is the original accepted target \(U\bmod2^{32}=174009051\). Both integer norm coordinates, ordinary height, all six inert reads, and the five full \(p^2\) rows verify. **No sixth row occurs in this family.**

### New factors and exact coverage

For each \(d=6k\mid69768\) with \(k\) odd,
\[
 \Phi_d(3)\mid \Phi_6(3^k)
 =(3^k+1-3^{(k+1)/2})(3^k+1+3^{(k+1)/2}).
\]
The signed factors are odd and coprime, so their gcds with \(\Phi_d(3)\) give an exact split, including prime-power multiplicities. Eleven of the twelve literal words split nontrivially. For example, \(\Phi_{54}(3)\) splits into the actual primes **19441 and 19927**, both of order \(54\) for base \(3\). The two pieces at \(d=17442\) each have 4,109 bits.

I refined these factors against the literal words and the accepted allocation. The search reallocates **all available powers of the 23 resulting minus-side blocks**, freezing the other minus-side support. On the plus side it reallocates all available powers of the **18 gcd-refined blocks**. This gives 12,582,912 and 393,216 prime-to-\(3\) allocations, respectively, before height.

The norm-\(13\) formula separates \(26U\) into one term per axis. Rigorous rational bounds on the logarithms discard branches that cannot reach the necessary individual height windows, even after adding a \(3\)-power. The survivors contribute **9,825 left terms and 75,384 right terms** to the CRT join. The one match is then reconstructed in full integers and checked against the original geometry. Blocks that remain composite are allocated as whole blocks. Their unknown internal splits remain outside this result.

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
exact modular counts 9825 75384 1
genuine witnesses [(-2, 174009051, (73, 1181, 29, 5501, 53))]
```
