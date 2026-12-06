# Exact boundary updates for the frozen H91 panel

For the frozen H91 weighted panel, **every integer shift from \(-2{,}269{,}918\) through \(10{,}000{,}000\) stays strictly below the product of complete-period component means**. The next shift to the left, \(-2{,}269{,}919\), is strictly above it. The width remains \(665{,}920{,}626\). [Pinned #3074 replay](https://github.com/Samsen879/a303656/tree/cc5d51c83ec93b5742b30dbdb23f61cc3e8d31cf/analysis/h91_frozen_full_signed_window)

Let \(S(h)\) be the exact weighted sum on \([L+h,U+h]\), let \(\mu\) be the comparator, and put \(G(h)=S(h)-(U-L+1)\mu\). Over the entire certified shift range,
\[
-240.935120817935219\ \le G(h)< -0.087785929009906 .
\]
The minimum is attained at \(h=3{,}309{,}353\). The maximum is attained at both \(h=-2{,}269{,}917\) and \(h=-2{,}269{,}918\).

| Shift \(h\) | Inclusive endpoints | Exact outward enclosure for \(G(h)\) |
|---:|---|---|
| \(-2{,}269{,}919\) | \([-335174676,330745949]\) | \([0.912148020791942,\ 0.912148020791943)\) |
| \(-2{,}269{,}918\) | \([-335174675,330745950]\) | \([-0.087785929009907,\ -0.087785929009906)\) |
| \(3{,}309{,}353\) | \([-329595404,336325221]\) | \([-240.935120817935219,\ -240.935120817935218)\) |
| \(10{,}000{,}000\) | \([-322904757,343015868]\) | \([-163.954823555492030,\ -163.954823555492029)\) |

The left reversal has a single-row explanation. Moving left one step adds index \(-335174676\), whose weight is \(1\), and removes \(330745950\), whose sole active row is \(15139\) at address \(538\bmod757\). Its weight is \(1/15140\). The discrepancy therefore increases by exactly \(15139/15140\).

### Boundary certificate

For the frozen point weight \(F\),
\[
S(h+1)-S(h)=F(U+h+1)-F(L+h).
\]
Each row is neutral off its root addresses. At either boundary, a root \(a\bmod T\) gives one arithmetic progression of update distances. Merge those progressions in order, multiply **all** local factors at a tied distance on each side, then subtract the two products. Between event distances the exact sum is constant. This proves the uniform bound by checking the extrema of the merged prefix sums. The method uses the signed weights reconstructed from #1434. [Frozen weights and lifts](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/verify.py)

The two sweeps used 442 progression streams. They visited 511,632 event distances on the left (including the reversal) and 2,253,430 on the right. The optional exact CRT check compares the boundary update with independent full-window evaluations at the reversal and extrema.

## Replay
Download the immutable #3074 `replay.py` and the two original Python inputs linked there. Run `python3 -I -B replay.py SOURCE_1434_DIR SOURCE_3074_REPLAY`, with `--verify-crt` to recompute all named endpoints directly. The source checks exact SHA-256 pins. This result concerns supplied finite weights and a fixed width, not an all-start or natural-density statement.
