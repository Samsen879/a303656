# A303656 audit · Wave 106

Both PRs concern **one literal six-marker seed**, 566731091, at the frozen winner \((0,5)\). The audit independently reselected that phase, recovered 1,341 surviving pre-prime sites and unfolded them to **28,161** distinct six-label rows. Marks are \(43,127,883,211,631,271\), giving a target grid of **173,985,872,558,293** addresses. The sixth row 271 belongs to the new six-row random variable. Its variance \(V\), support lower bound \(\ell\), and \(b=1+V/(1-\ell)\) are used for both the five-target and six-target deductions. At scale \(10^{15}\), rounded down, the two deductions are **2748262671** and **5012838197**. [Pinned #1474](https://github.com/Samsen879/a303656/tree/8eb46f69c5cd309c7044e26da07a5ff08c3d3e41/analysis/a303656-zero-event-six-marker-adjacent-hit) · [Pinned #1475](https://github.com/Samsen879/a303656/tree/8a6f9122f9bdd8016f7fe8475dcb100666ea7056/analysis/a303656-zero-event-six-marker-signed-shift-compression)

## Exact identities and lower-bound step

Fix any target tuple on any finite product grid and let an active point of weight \(w\) have \(m\) hits in the chosen marker order. It supplies \(wm\) to the marginal hit sum and \(w(m-1)_+\) to the sum over endpoint hits with no intervening hit. Its contribution to \(n-\sum_i H_i+\sum_{i<j} W_{ij}^{\rm avoid}\) is therefore \(w[1-m+(m-1)_+]\), exactly its surviving mass. This is a pointwise identity for arbitrary weights \(w\ge0\). The separate hinge estimate for \(z_+^2,z_+^3\) follows because for nonnegative shifts each increment is increasing in its base. It gives a lower bound when summing edge increments individually. The computation of each edge increment is exact.

For one fixed endpoint bucket \(W\), let \(s\) be the whole-posterior marginal hit sum at the interior targets and \(h\) the surviving mass of \(W\). Write \(F_W(s,h)\) for the interior-target histogram. The difference signed measure
\[
D_W=\sum_{s,h}F_W(s,h)(\delta_{s-h}-\delta_s)
\]
gives exactly the old edge sum when tested against any real-valued function \(t\mapsto\Phi(z-\mu t)\). This compression is a linear equality for each finite grid, including when identical shifts cancel.

- Selecting an interior label \(a\) removes just its matching rows and adds \(A_i(a)\) to \(s\). The same shift is added to both \(s-h\) and \(s\), so the pushforward commutes with recursion. Interior labels absent from the bucket all keep the same successor and can be grouped by their full-posterior marginal masses.
- A zero-mass state contributes the zero measure. A terminal positive-mass state contributes \(\delta_{-|W|}-\delta_0\). Negative coefficients carry the subtracted baseline and are essential.
- For an endpoint marginal sum \(\eta=A_i(a)+A_j(b)\), translating \(D_W\) by \(\eta\) and summing across endpoint buckets commutes with the same linear evaluation. Intermediate support is in \([-|W|,\sum_{r\in J}B_r]\), with \(B_r=\max A_r\). After shifting the complete edge, \(\eta\ge |W|\) implies support in \([0,\sum_{r=i}^j B_r]\). The resulting workload bound is **23,559 possible edge queries** on this seed. Actual queries also discard canceled keys and those at nonpositive hinge arguments.
- Reversing the order preserves each unordered endpoint pair, its interior no-hit set and its exterior marginal convolution. Thus the raw edge certificate and its signed representation are exactly equal before rounding under reversal. The other permutations change the interior no-hit sets and can change the numerical lower bound.

The implementations preserve the prior convex inverse-moment envelope on the same six-row random variable. No sixth-row transfer or all-slice cap is inferred from the local calculation. [Pinned #1174 envelope](https://github.com/Samsen879/a303656/tree/4cdf769f052c159a84baeed12cc673a5a8f04725/analysis/zero-event-conditional-marker-43) · [Pinned #1465 adjacent precursor](https://github.com/Samsen879/a303656/tree/2675acab942e39fe40e855d8ae8f5b58517d5a36/analysis/a303656-zero-event-five-marker-sparse-certificate)

## Corrected longest edge and literal full-hit control

At endpoint marks \(43,271\) and labels \((0,24)\), a separate bitmask-state computation found **84** rows. Its independent histogram has **5,098** bivariate keys, **332** linear-projection coefficients and **1,023** nonzero signed shifts. The 332 linear coefficients matched a second computation by per-row excluded-label convolution. The signed coefficients sum to zero and their negative first moment is exactly **1235032142400**, equal to \(84(127-1)(883-1)(211-1)(631-1)\). The signed histogram SHA-256 is `51f5cd113690daae61c3bdde1d3c1bb2727b83a2b518577e9c6788368997fca6`.

This edge lies below the ordinary hinge cutoff even when all 84 rows survive, so forcing it for diagnostics contributes zero to the certificate. At the distinct target \((0,59,785,78,272,24)\), exactly one actual point hits all six marks. Direct adjacency gives the surviving mass \(28161-2244+216=26133\). A separate weighted, exhaustive small-grid check also verified both pointwise identities and the signed pushforward against a non-hinge test function.

## Workload reconciliation and exact replay

The #1475 live transcript matched the pinned log byte for byte. The #1474 live transcript matched all three result lines. Its archived log also has a leading duplicate detail line that the pinned executable does not print. An instrumented run disabled only the forced diagnostic and measured the ordinary six-target counts. The raw and signed original-order six-marker certificates were **equal as exact fractions**, with their common decimal-rational string hash `1572f90de81b63cdb4172bb20d18ba640aeeffe5b64d19eefc2ad195c4cc6be7`.

| Raw pass | Nonempty endpoint buckets | Nonempty recursive misses | Edge items | Edge prefix calls |
|---|---:|---:|---:|---:|
| Five targets in the same six-row envelope | 55737 | 31062 | 4265151 | 8530302 |
| Six targets, ordinary cutoff | 88919 | 82408 | 7906638 | 15813276 |
| Six targets, forced longest-edge diagnostic | 88919 | 88862 | 7911736 | 15823472 |
| Difference from forcing the diagnostic | 0 | 6454 | 5098 | 10196 |

The original-order signed instrumentation found **85,443** eligible endpoint buckets after the hinge cutoff and **33,439** distinct \((\eta,\text{bucket})\) signatures. At original endpoint multiplicity, the signed rows account for **7,561,222** reads. Grouping identical signatures reduces the executed reads to **5,029,716**. Thus the combined reported reduction of about **36.4%** includes both the signed-key cancellation and the endpoint-signature grouping. The signed-kernel edge-prefix count of **3,196** includes only nonzero summed shifts with positive hinge argument.

| Mark order | Deduction floor at \(10^{15}\) | Nonempty cache misses | Signed endpoint reads | Integer updates | Edge prefix calls |
|---|---:|---:|---:|---:|---:|
| 43,127,883,211,631,271 | 5012838197 | 82380 | 5029716 | 60561277 | 3196 |
| 271,631,211,883,127,43 | 5012838197 | 50665 | 5029716 | 56434540 | 3196 |
| 43,127,271,883,211,631 | 5012838198 | 100971 | 18198880 | 245246891 | 4072 |
| 43,883,127,271,211,631 | 5012839097 | 60487 | 20079915 | 227306280 | 3973 |

The full pinned #1475 replay checks original/reverse equality before rounding. The still-large integer update counts explain why a query-count reduction alone gives no runtime guarantee. The general cost of enumerating all reachable suffix states remains separate.

## Retained scope and local replay

The original #367, #356, #693 and #765–774 evidence retains its previous scope. The current #1464 true-integer limsup caps remain \(224883760290295/10^{18}\) overall and \(227576254883171/10^{18}\) for each fixed mod-216 slice.

Run `python3 -I -B check.py` to validate pins, receipts, ledger arithmetic and the independent literal longest-edge replay. Add `--full` for all four archived jobs. Artifacts and receipts stayed local.
