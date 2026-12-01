# A303656 Per-profile mod-43 slack improves the genuine window bound

This audit rebuilds the per-profile refund from literal native powers and the exact frozen #1529 totals. This independently reproduced asymptotic improvement supersedes #2056, not the effective #2057 result. The staged P6 package was used as research evidence. Downloaded code was never run.

## Upper support and variance gates

The old inverse input continues to use its exact support parameter ell and pair-aware variance V. Verified against the pinned #1529 scorer and the P6 proof, the new ell and variance bounds are used only to bound the inverse-moment slack from below. In particular, an upper bound for ell cannot safely replace the original support lower bound in the old inverse envelope.

The old support expression is U times one minus the sum of single-row peaks. The checker builds the common postseed exponent histogram at 43, 127 and 271. Each first period divides 315, and the corresponding second periods 7, 7 and 3 are coprime to the seed period 5. Thus the old seed live count k gives denominator k times the corresponding second period, without independent resampling across the row primes. For the other four rows it uses the old prior capacity. The descending fill maximizes the sum of squares for the available mass because moving mass to a larger occupied coordinate, up to capacity, increases the sum of squares. The peak bound is the largest capacity divided by that mass.

For the variance, every subset-collision probability is bounded by the smallest single-row collision in that subset. The original pair-aware expression also takes minima over pair channels and is no larger. Round all positive subset coefficients and row energies upward. At fixed energy order the independent contraction assigns each nonempty subset to its least-energy index; equal-energy ties are immaterial. Its integer subtotal is identical to summing all subset minima. The outer A0 factor is rounded upward on the positive subtotal, and the deducted 1−A0 is rounded downward. The checker computes the first rounding via h−floor(h·(G−ceil(G·A0))/G), which avoids multiplying two large integers near their grid scales. The resulting upper variance and upper ell in (0,1) give an upper breakpoint because 1+V/(1−ell) increases in both inputs. All profile rounding and aggregation is integer or Fraction arithmetic, with bounds on the high-growth fixed-width products and sums.

## Convex slack and score grid

For x above b the slack (x−ell)(x−b)²/(ell b² x) increases in x and decreases in ell and b. The slack is continuously zero below its breakpoint and convex. Conditional Jensen therefore applies to the exact 43-target means. Round those means downward, the ell and b inputs upward, and both quotient steps downward as specified on the Q=10⁶ and inverse 10⁻¹² grids. The denominator rounding is upward. The two parity minima are minima over all compatible states, covering the actual frozen phase winners.

For each selected address, let r=(C−D)·d0·1575/k. The two-point terminal envelope has derivative in its inverse-budget input a equal to r·u·(u−1)²/[A(r+u)(u−1+r(ua−1))²]. In the admissible domain a≥1 this is positive and decreases with a, so the inherited upper a_max gives a derivative lower bound over the full interval of the refund. The implementation recomputes the lower derivative separately for every k and rounds the per-address score decrement down. It applies that decrement once to the original #1529 score. The P6 uniform refund is subsumed, with no deduction from #2056's already-refunded total.

## Physical aggregation and source pins

The checker creates arrays in literal target order (7,19,31,11,71). It computes the right counts directly from the two-axis exponent grid, evaluates all 36 eligible phases with the old tie order, and keeps every physical occurrence. The mod-7 active states participate in the chooser. The selected k≥1095 then implies mod-7 silence because an active 7 root removes 525 of the 1575 labels. The resulting winning phase/live-count histogram must match the frozen selector SHA. The strict rational caps use the maximum of the even and odd slice numerators separately, and the full denominator 216·3220063.

The accepted [#2057 source](https://github.com/Samsen879/a303656/pull/2057) is pinned at 44316a4502ed45df8908caa74749ac0c0664dcf1. Its frozen score blob also matches the #1592 score file pinned in Wave 226 byte-for-byte. The effective accepted rates remain those of #2057; the C2 arithmetic here is asymptotic. Literal C/T, the historical priority scopes, and the H91 controls carry forward.

Run `OPENBLAS_NUM_THREADS=1 python3 -I -B independent.py` in this directory. The independent run uses NumPy's exact integer array operations and the standard library.

## Independent result

The parity minima are 936661 and 1329073 inverse ticks. The 216 refunds serialize to SHA-256 `9ca70635a4c3d3daae37364f520b342550b4a87c570bdc90cecd35bdf7e1212e`. The deduction was 307629486708650255 ticks.

| Scope | Upper numerator before final ceiling | Denominator before the 10^-18 scale | Strict cap (ppm) | Gap in numerator units |
|---|---:|---:|---:|---:|
| Whole window | 155939737338825054521745 | 695533608 | 224.201585006408 | 604838319 |
| Every fixed even slice | 724518507232836995665 | 3220063 | 225.001345387602 | 863261 |
| Every fixed odd slice | 730589153260238940927 | 3220063 | 226.886602299471 | 2545746 |

The worst slices remain 71 and 179. The actual-integer asymptotic transfer is inherited from the frozen chain. This is not a pointwise representability result and does not show that the global exception rate is zero. The separate finite companion is accepted at its own original rates and thresholds. [Full exact receipt](receipts/independent.stdout)
