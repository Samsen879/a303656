# A303656 audit · Wave 103

Both sources were open drafts at readback. The priority evidence for #367, #356, #693 and #765–774 retains its existing scope.

## #1464 · Full four-marker reprojection

The verified event is the absence of a representation \(n=a^2+b^2+3^c+5^d\) with nonnegative integer coordinates and exponents. Both limits refer to the actual window \(X<n\le2X\), with each fixed-slice limit using its own mod-216 denominator. [Pinned #1464](https://github.com/Samsen879/a303656/tree/e77824bdbf86e2c0d1175545f5f57a15c7c1f218/analysis/a303656-zero-event-four-marker-156-full-projection)

| Limsup scope | #1454 cap, ppm | #1464 cap, ppm | #1464 numerator at \(10^{18}\) |
|---|---:|---:|---:|
| Overall | 224.883760290489 | **224.883760290295** | 224883760290295 |
| Each fixed mod-216 slice | 227.576254883743 | **227.576254883171** | 227576254883171 |

The worst slices remain **35 and 143**. The exact corrections improve **156 address–phase pairs** and reduce **159 of 216 slices**. The upper limits give no effective finite threshold or pointwise representation result.

### Replay and independent address aggregation

- The frozen overlay ran the full **36 phases and 114 distinct selector lists covering all 216 residues**. Its executable dependency is the exact #1454 overlay and the inherited #1447, #367, #1174 and #1185 files. The symbolic three-marker input #1448 and the four-marker construction #1455 are preserved separately. Both frozen table hashes reproduced, and live stdout matched the pinned transcript byte for byte. [Pinned #1454](https://github.com/Samsen879/a303656/tree/e7d1dd2a005b94fd5c7ad0e39f3054ce0fdde30f/analysis/a303656-zero-event-triple-mark-416-full-projection) · [Pinned #1455](https://github.com/Samsen879/a303656/tree/a2dc38d09329d17a5b6af1a47b22e9f58a41814c/analysis/a303656-zero-event-four-marker-sparse-certificate)
- The two pre-existing corrections and the new four-marker comparison remain distinct. If \(s_3\) is the complete #1454 upward score at a literal address and its frozen winner phase, and \(s_4\) is the complete proposed upward score, the extra deduction is \(s_3-\min(s_3,s_4)\). The independent pass asserted this identity at all 156 pairs and asserted uniqueness of each literal address and phase key. It independently rebuilt the physical \(315\times5\) active grid for each selected address, then its seven \(v\)-lifts and four marker labels. It compared the exact tuple multiplicities with the kernel input. The coarse 63-cell profile is used for priority only, since the 211 label can distinguish its folded coordinates.
- At each eligible list the independent pass reconstructed the first-wins maximum directly from the frozen selection counts for every affected literal address. It made one lookup by winner phase at that address and subtracted the complete score difference once. All sums used Python integers. This independently verified the physical support and the corrections' reprojection, using the pinned inverse-score evaluator as the source of \(s_3,s_4\). The resulting correction matched the frozen overlay for every list, and all 216 old unrounded totals matched the independently archived Wave 101 #1454 ledger.
- The new correction summed to **13513706914306**. The unrounded new total was **15641421317531544207558399** and the maximum **73280987802786772131906**. Slices 23 and 131 matched the control value **73280987666011697411998**. With \(M=3220063\) seed addresses per residue, exact rational ceiling after division by \(216\cdot100M\) and \(100M\) gives the stated numerators. The ledger records every slice's old value, new value, correction and affected address count.
- The numerical window transfer is the inherited #212 theorem on the original #367 event and the same frozen phase selector. The overlay preserves the one-per-address choice, inverse-moment scaling and existing support normalization. [Pinned #212](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density) · [Pinned #367](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py)

### Four-marker bound and screening

At a fixed triple target, write \(X_3\) for the conditional mean and \(J_j\) for the normalized mass also hitting fourth target \(j\). Then \(\sum_jJ_j=X_3\), \(J_j\le H=U_3h_{\max}/n\), and the next conditional mean is \(211(X_3-J_j)/210\). Its conditional variance is at most \((211HX_3-X_3^2)/210^2\). Taking the triple expectation and using \(\mathbb E X_3=1\), \(\mathbb E X_3^2\ge1\) gives the displayed screening budget. Since \(g(x)\le(x-1)^2/(\ell b^2)\), this yields the rational refund cap used to prioritize candidates. Each scored gain was also checked against that budget.

For exact scoring, a negative triple intersection is attached to a distinct positive pair contained in it. Its net shift is nonnegative by containment. Together with the remaining pair and fourth-order shifts, the sum gives inclusion–exclusion from the marginal background. For \(x_+^2\) and \(x_+^3\), convexity bounds the actual joint increment below by the sum of the separate nonnegative increments. The cubic lower bound on the convex gap then supplies a valid inverse-moment reduction. Upward rounding of the resulting complete candidate score is done before taking the minimum with the old complete score.

## #1465 · Adjacent-hit identity and three actual winners

The frozen script and the independent replay agree on all three winners and their score improvements. The independent replay reselected each phase from literal target and exponent grids, reconstructed the active support and recomputed the relevant variance inputs and sparse moments for all five four-marker choices plus the five-marker choice. It preserved the deterministic Hall matching from the pinned implementation, since the particular matching can affect the numerical lower bound. [Pinned #1465](https://github.com/Samsen879/a303656/tree/2675acab942e39fe40e855d8ae8f5b58517d5a36/analysis/a303656-zero-event-five-marker-sparse-certificate)

| Seed / slice | Winner | Active pre-prime sites | Best four-marker deduction at \(10^{15}\), floor | Five-marker deduction at \(10^{15}\), floor | Upward-score reduction at \(10^{20}\) |
|---|---|---:|---:|---:|---:|
| 566731091 / 11 | \((0,5)\) | 1341 | 2334244403 | 2336877449 | 61176304 |
| 511407899 / 35 | \((0,3)\) | 1350 | 2470820420 | 2473689351 | 66212761 |
| 657836027 / 35 | \((0,9)\) | 1350 | 2470817933 | 2473687093 | 66218046 |

For any fixed target and one active point, sort its \(m\) hit positions. Consecutive hits give exactly \((m-1)_+\) edges, so \(1-m+(m-1)_+\) is its no-hit indicator. Summing this pointwise identity gives the asserted nonnegative adjacent decomposition for any number of markers. The test checked every pattern up to eight positions and recomputed the literal active target \((1,32,704,9,334)\), where \(9387-388+42=9041\). Dropping the negative fifth-order contribution from inclusion–exclusion would give 9042.

The six-marker obstruction concerns one-to-one pairing between 20 triple intersections and 15 pair intersections. The adjacent identity avoids that specific pairing constraint. Efficient aggregation with a growing number of intervening no-hit conditions is still open. The three-winner comparison gives local five-marker certificates only. The all-slice cap comes from #1464.

## Replay

Run `python3 -I -B check.py` to validate source pins, receipt hashes and the independently reconstructed slice ledger and to rerun both local five-marker jobs. Add `--full` to run both full 216-slice jobs with a single OpenBLAS thread. Wall times and commands are in `receipt-index.json`. All work stayed local.
