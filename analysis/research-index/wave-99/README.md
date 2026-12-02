# A303656 audit · Wave 99

## #1447 · Latest independently replayed integer zero-event bounds

For the true integer window \(X<n\le2X\), the event is absence of a representation \(n=a^2+b^2+3^c+5^d\) in nonnegative integers. The bounds below apply to its upper limiting proportion as \(X\to\infty\). For each fixed residue modulo 216, the denominator is the number of integers in that slice of the same window. [Pinned #1447](https://github.com/Samsen879/a303656/tree/c51fd9bf2506a7582436644ca7a199e06b4ba7fd/analysis/a303656-full-sparse-zero-bound-v2)

| Scope | #1185 numerator | #1447 numerator | New cap in ppm |
|---|---:|---:|---:|
| Overall | 224883775765992 | **224883764869477** | **224.883764869477** |
| Each fixed mod-216 slice | 227576280560369 | **227576261407869** | **227.576261407869** |

The denominator is \(10^{18}\) in each row. Slices 23 and 131 share the worst certified cap. The proof gives no effective finite \(X_0\) or density-one conclusion.

### Complete replay

Wave 99 ran the frozen #1447 command end to end, with **all 216 slices**, 36 phases, and 114 distinct eligibility lists. The exact frozen #367 `replay.py`, #1174 `refine.py`, and #1185 `two_buckets.py` were checked against the three input SHA-256 pins in `scope.json`. The fresh run exited 0 in **142.148235 seconds** with Python 3.12.14, NumPy 2.3.5, and `OPENBLAS_NUM_THREADS=1`.

- Old score-table SHA-256 `53e7b48081218b6e9afd8dce5751cbe88f0dec2b2b292ceddc29c900213d71dc`
- Old bucket-table SHA-256 `68014fc60d9299642cb51427d05ebd9b9345c7bb8f11debe2bfa471c15d12e95`
- The 809,028 unique and 330,480 evaluated #1185 profiles, all existing column summaries, and `new 224883764869477 227576261407869` reproduced.

### Selector, sparse certificate and rounding

The separate source-contract check expands the pinned overlays and compares the assembled #1185 and #1447 programs. The selector still takes the first eligible phase among those maximizing the five-preprime survivor count. The strict `>` comparison preserves the ties. The overlay adds a priority pass for residues 23, 131, and 11 and leaves the actual winners, weight aggregation, 63-to-21 foldback checks and all 3,220,063 seed addresses per slice in the original path. Original dot products use radix splitting and the \(2^{63}\) guard. The new nonnegative correction uses a separate \(M\max(d)<2^{63}\) guard with the same nonnegative weights and \(M=3{,}220{,}063\). [Pinned #1185](https://github.com/Samsen879/a303656/tree/bed256cc8a54b7b67944029cbfbfc004016ff1e2/analysis/zero-event-joint-43-127-two-buckets)

For mean-one five-row survival \(R\ge\ell>0\) with variance \(\le V\), write \(b=1+V/(1-\ell)\) when \(\ell<1\). The quadratic majorant for \(1/x\) has pointwise gap \((x-b)^2(1/\ell-1/x)/b^2\) on \(x\ge\ell\). Keeping the gap only above \(b\) gives a convex function \(g\) because its second derivative there is \(2/(\ell b^2)-2/x^3\) and its right derivative at \(b\) is zero. Taking expectations of the quadratic gives at most \(1+V/(\ell b)\). Jensen allows deduction of the mean gap after conditioning on the two actual independent uniform targets, which still read the same exponent pair. The conditional mean equals \(U(n-A_i-B_j+H_{ij})/n\), with \(U=43\cdot127/(42\cdot126)\). The exact cubic lower bound replaces \(1/x\) by \(1/U\) in the cubic remainder of the gap. Prefix moments sum the background and all nonzero pair intersections restore the exact positive-part square and cube sums for this polynomial. When \(b\ge U\), the deduction is zero. When \(\ell=1\), the mean-one support forces \(R=1\) almost surely. [Pinned #1440](https://github.com/Samsen879/a303656/tree/0734d9b615e8eb3edaa1a8beda8be3e007842b34/analysis/a303656-sparse-double-mark-inverse-moment)

The overlay still uses the #1174 inverse scaling \(J=K_5\mathbb E(1/R)/m\) and the same zero-event envelope. It rounds each new score upward at \(10^{20}\) and takes the smaller of that score and the old valid integer upper score. This amounts to subtracting a nonnegative integer difference at the frozen seed address. Prioritizing candidates can only choose where to compute this second valid score. Uncomputed profiles retain the prior score, including all 57 slices with zero deduction. The final threshold compares the **unrounded integer sums**, including the old second-highest slice, whose old sum exceeds the final threshold. [Pinned #1174](https://github.com/Samsen879/a303656/tree/4cdf769f052c159a84baeed12cc673a5a8f04725/analysis/zero-event-conditional-marker-43)

| Integer total | Old | New |
|---|---:|---:|
| Sum across 216 slices | 15641422393918328298680785 | 15641421636029034686665985 |
| Maximum slice | 73280996071006191054645 | 73280989903780501662171 |

A second full pass captured the unrounded totals for every residue in `slice-totals.json`. The eight strict candidates at the final cap were 23, 35, 95, 107, 131, 143, 203, and 215. Its largest new dot-product guard was 19834449935852398, below \(2^{63}\). The aggregate deduction is 757889293612014800. The two maximum slices each deduct 6167225689392474. Independent exact ceilings divide the new totals by \(216\cdot100M\) and \(100M\), respectively, where the factor of 100 converts the \(10^{20}\) scale to \(10^{18}\).

### Integer transfer

This replay changes the finite certificate for a fixed terminal zero event. It preserves the #367 split/nonsplit model, constant and normalization, chosen phase support, conditionally uniform remaining targets, and inverse-moment-to-zero envelope. The terminal comparisons hold simultaneously for the finite set of phases, so the frozen seed-dependent selection is permissible. The inherited #212 transfer uses positive finite split-coordinate comparisons, the terminal nonsplit comparison on the selected phase, the actual Gaussian \(L^2\) approximation, and Portmanteau for the closed event \(\{0\}\). Equidistribution on each fixed mod-216 cell has the same \(O(Q(X)/X)\) error and the cellwise \(L^2\) error is bounded by \(216+o(1)\) times the total error. The new marking computation operates inside that same finite seed conditioning and introduces no stronger independence or integer-transfer premise. [Pinned #367 replay](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py) · [Pinned #212 proof](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density)

## #1448 · Single-seed triple-marker improvement

On literal seed 566731091 and phase \((0,5)\), with #357's \(V=85488999/10^{12}\), the new revealed targets are 43, 127 and 883. Direct enumeration of the original \(315\times35\) exponent grid recovered 9,387 active addresses, 429 distinct double hits and 441 distinct triple hits. Three-way inclusion–exclusion gives the actual conditional means from the same exponent pair. On a zero triple-intersection cell the three pair-hit shifts are nonnegative. For \(f(z)=z_+^2\) or \(z_+^3\), each forward increment increases with its base argument, so the sum of isolated increments is a lower bound for the joint increment. A nonzero triple-intersection cell uses the actual union through a single exact correction. The original cell \((3,19,367)\) has all three pair hits and the triple hit equal to 19. The dense computation verified that its square correction is negative. [Pinned #1448](https://github.com/Samsen879/a303656/tree/d8adafa748d368c556ddb663352ce7aed445d052/analysis/a303656-sparse-triple-mark-inverse-moment) · [Pinned #357](https://github.com/Samsen879/a303656/tree/7614d43e483b732b31262726feb8f69b39131615/analysis/r12-weighted-crt-separator-spectrum)

The direct collision moments gave a true variance ceiling of 75217916 at scale \(10^{12}\), below the archived input 85488999. The independent run evaluated all 4,822,063 target cells with integer-scaled hinges. At scale \(10^{15}\), the downward-rounded exact double deduction is **2208908619**, the sparse triple lower deduction is **2303407756**, and their gain is **94499137**. The dense evaluation of the triple cubic polynomial gives **2303620509** at the same scale. The independently recovered signed sparse repair is \(-19999\) with downward rounding. #1448 supplies one seed's deduction and no additional global cap.

## Bundle

Run `python3 -I -B check.py` to validate the manifest and source/receipt hashes and rerun the source-contract check. Run `python3 -I -B check.py --full` to rerun the archived commands. This addendum records the new #1447 caps while retaining the original priority evidence for #367, #356, #693 and #765–774.
