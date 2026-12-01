**The height-weighted projected join excludes all 14 pinned #2120 minus endpoints against complete plus29.** It reported 638 projected matches across the 14 endpoints, with a maximum of 74 on one endpoint. Zero matched a full target key. The search used 500 eligible right-half records in one reciprocal chamber and did not enumerate complete allocations. The unrestricted seventh remains open.

### Output-sensitive join

Let \(K\) be the exact target keys and \(K_\pi\) their distinct images under a quotient projection. Index the left half by projected key, character sign, and dyadic sign. Sort each bucket by the **exact integer factor**.

For each right factor \(R\), target image, and left dyadic sign, the requested head fixes the phase parity. If \([D_{\min},D_{\max}]\) is the necessary body interval for that parity, the left factor must lie in
\[
\left[\left\lceil D_{\min}/R\right\rceil,\ \left\lfloor D_{\max}/R\right\rfloor\right].
\]
Two binary searches return exactly the projected hits in that interval. Each reported pair has a unique projected key, so deduplicating target images avoids double counting. Full-key comparison, common-phase recovery, exact height, and the original integer evaluator follow.

With \(n_L,n_R\) half records and \(C_\pi\) reported projected pairs, the join takes
\[
O\!\left(n_L\log n_L+n_R|K_\pi|\log(n_L+1)+C_\pi\right)
\]
arithmetic operations and comparisons before the final checks. The previous exact convolution cap of 25 per projected key gives \(C_\pi\le400\) per canonical endpoint. The theorem's output parameter is the projected count. An empty exact result can still have many projected aliases, as the 638 native matches show.

There is also an exact **height-weighted convolution** count. After fixing the two dyadic signs, sort the right products and decompose each left record's allowable right interval into disjoint segment-tree nodes. Attach that left record to those nodes. In each node, convolve the projected histograms of its attached left records and its right records, then sum over \(K_\pi\). Every allowable pair occurs in exactly one rectangle. The total histogram input size is \(O((n_L+n_R)\log(n_R+1))\), plus the convolution costs. This supplies an exact projected count when choosing between projections. The sorted-range join was sufficient for the native replay.

### Failed and successful collision controls

All three controls use literal minus endpoint `43251087`. They reconstruct ordinary-height integer coordinates and pass both heads and both original Gaussian identities.

| Control | Plus word | Phase | \(U\bmod2^{32}\) |
|---|---:|---:|---:|
| Projected alias that fails the full key | `404236998` | 4376 | `2308068187` |
| First word in an exact key collision | `413967195` | 2498 | `4043539035` |
| Second word in that exact key collision | `418311538` | 1432 | `1764182107` |

The first word has full key \((7079208,-1)\). It projects to \((869952,-1)\), as does the required key \((1947471708,-1)\), so projection alone admits it. Its original evaluator finds zero passing exact rows and inert failures \((11,1),(11,5)\).

The other two words are nonreciprocal and share the **exact** refined key \((740731435,-1)\). Both survive exact height and all 42 inert checks. Their phased square residues at the large primes differ, and the shared key is absent from this endpoint's target set. The original evaluator gives zero passing exact rows for each. This is a genuine collision after height and both heads, with success scoped to the address-and-height test.



In the exact N6 archive from [#2140](https://github.com/Samsen879/a303656/pull/2140), enter `n6` and run `sha256sum -c SHA256SUMS.txt`. Get `wave242_opp.py` and its sibling folder `wave236_c3` from the [pinned #2120 directory](https://github.com/Samsen879/a303656/tree/a4ac76e8bccdf226b78c83d22e106c501456e6ea/analysis/native-d1-exact-phase-address-join), preserving their relative paths. Run `python3 -B -u /path/to/verify.py /path/to/wave242_opp.py` in `n6`. The replay pins the source SHA. The 638 are projected candidates; zero reached the full key. The previous cap and common address are in #2179.
