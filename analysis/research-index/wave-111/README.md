# Wave 111 · Certified three-row global projection

The pinned #1513 cohort replay and an independent implementation agree on the exact new upper bounds for the true-integer exception limsup on \(X<n\le2X\). The exception is the absence of a representation \(n=a^2+b^2+3^c+5^d\) with nonnegative integer variables.

| Scope | Previous #1491 cap | Verified #1513 cap |
|---|---:|---:|
| Overall | 224.241204457099 ppm | **224.217363664916 ppm** |
| Every fixed mod-216 class | 226.929032918468 ppm | **226.908261919849 ppm** |

Classes **23 and 131** are worst. The fixed-class denominator counts only integers in the class. The seven-marker panel, \(K_7\), and the true-integer transfer from #208/#212/#238 are inherited unchanged. This is an asymptotic limsup certificate with no effective finite threshold or pointwise conclusion. The original #367, #356, #693 and #765–774 evidence keeps its scope. [Pinned #1513](https://github.com/Samsen879/a303656/commit/85255d93b871c9622987ca2ca99a7ae8f6c767de) · [Previous exact ledger](../wave-108/scope.json)

## Physical selector and exact cohort

The independent audit used the Wave 108 literal selector, rebuilding scores on \(u\bmod9\) and \(u\bmod105\), then gluing at \(u\bmod3\). It checked the full histogram SHA-256 before pricing any partial updates. It selected the first eligible phase attaining the largest live count, including all previous fallback addresses. The 114 eligibility lists cover \(216\cdot3{,}220{,}063\) physical slice addresses.

The cohort tests that the targets modulo **7, 19, 31** are outside their label images **in the actual winner phase**. Their three exclusion rows are then empty. This gives 40 eligible left targets and 16 eligible mod-31 targets per phase. On the remaining \(11\times71\) physical right target pairs, the active rows have common period \((35,5)\). If \(N_u\) counts the surviving \(v\bmod5\) at \(u\bmod35\), the selector count is exactly \(k=9\sum_u N_u\) in the original \(315\times5\) grid. The independent audit checked this against the frozen selector readout for all eligible triples of targets and left addresses, including candidates that lose to another phase.

For a paid row of orders \((a,b)\), an old site and a row site are compatible exactly when they agree on the residues of the two gcds. On the cohort the old fundamental box is \((35,5)\). As \(\gcd(b,5)=1\) on each of 43, 127, 271, the label histogram of the row box at \(u\bmod g\) can be weighted by \(\sum_{\tilde u\equiv u\bmod g}N_{\tilde u}\), where \(g=\gcd(a,35)\) is respectively 7, 7, 5. This is a direct CRT count with exact total \((k/9)(a/g)b\). The per-phase score signatures include \(k\), energy and peak on these three rows. The audit retains each literal right target through pricing and weights it by the qualified left winners on its **full all-phase right-profile class**. This prevents a partial score signature from changing the winner in any slice. Every physical address is counted once. [Frozen #367 selector](sources/pr-367/replay.py) · [Pinned #1513 cohort](sources/pr-1513/cohort379.py)

## Monotone stop and the 120-address control

For any row with \(p\) labels, the collision energy and peak of its posterior probability vector are at least \(1/p\). Truth lies between these trivial floors and the original capacity upper bounds. The moment calculation takes two independent draws of a complete posterior exponent pair, allowing dependence among row collisions in each draw. Each subset collision probability is bounded by each of its single- and two-row collision probabilities. The second-moment expansion has positive coefficients, so the minimum of the available bounds is coordinatewise monotone. The original pair capacities stay fixed. The support floor \(U(1-\sum_i B_i)\) decreases with the peak upper bounds \(B_i\). Together with the variance cap at the old valid value, the inverse correction is increasing in the variance upper bound and decreasing in the support floor. The inherited two-point envelope preserves that ordering, as do the upward energy and score ceilings.

Thus \(L_I\le S_*\le U_I\le S_0\), where the comparison \(S_*\) reads seven exact single rows and retains the same pair capacity bounds. At positive possible gain, \(10(S_0-U_I)\ge9(S_0-L_I)\) certifies at least 90% of the gain in that comparison. Every rejected score stays at its old value. On the accepted cohort, the ratio of the summed gain to summed gain bound is about **91.80%**, and about **92.14%** in each worst class. These are certified lower fractions, since the actual full-seven-row gains were not evaluated globally. [Pinned #1512](https://github.com/Samsen879/a303656/commit/1232c1af64f3dd631730679eff2b07a6204faefb)

For #1512, the two worst classes share the eligibility list and the same 120 seed tuples of their largest old score type, phase \((0,0)\), \(k=1095\). The audit checked the literal phase competition at every one of those 120 seed tuples, then directly enumerated the CRT lifts for all seven marginal label histograms. Exact results at scale \(10^{20}\) are below, counted over one 120-address cohort.

| Quantity | Exact integer |
|---|---:|
| Two-row gain, rows 43 and 271 | 1721275787295718 |
| Three-row gain, rows 43, 127 and 271 | 1879067635916420 |
| Gain with all seven exact single rows | 1959565024328725 |
| Upper bound on gain from three rows | 1988168287394861 |

Three rows capture about **95.89%** of the observed full gain and certify at least **94.51%** in aggregate, with per-address lower ratio \(14600323579203/15536586962864>93.97\%\). Matched visit counts are 4,188 / 6,834 / 1,634,418 for two/three/seven cached rows, against 2,051,640 visits for seven rows without caching. These are weighted label visits. A common unit scaling from equal row shifts preserves the two marginal statistics. The independent audit recovered the raw and canonical per-row signature counts and found 120 distinct three-row keys and 120 distinct seven-row keys, so reuse comes from individual rows. [Pinned #1506 row projection](sources/pr-1506/cell379.py) · [Pinned #1512 controls](sources/pr-1512/budget379.py)

## Exact slice ledger and receipts

- **7,186** signatures scored, **5,756** passed, and **438,233,290** literal slice-address occurrences received updates across **216** slices.
- The gain sum is **1658207220448532392426** and the possible-gain bound on those addresses is **1806262348510123311605**. Classes 23 and 131 each update **1,856,872** occurrences.
- The new score sum is **15595071192610694971827036**, with worst-class score **73065889860241287529932**. The old score is reconstructed from the Wave 108 independent formula. Divide the new sum by \(216\cdot100\cdot3{,}220{,}063\), and the worst score by \(100\cdot3{,}220{,}063\), then take exact ceilings for denominators \(10^{18}\).
- The additional global native control in class 23 is phase \((0,0)\), seed targets \((0,0,0,1,0)\). It has 1,449 live points with gain 2385279323153 and possible gain 2622908120859. The audit matched all three row statistics by literal lifts.
- Both frozen CLI outputs match their published logs. An instrumented frozen run and the independent run match the five exact columns of every slice. The machine-readable ledger uses integer strings for exact totals.

Run `python3 -I -B check.py` for pin and ledger verification, with `--full` to rerun all four receipts. The full replays use Python 3 and NumPy.
