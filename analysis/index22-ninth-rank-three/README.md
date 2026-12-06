**Exactly 14 of the 44 rank-three eighth-capable parents reach \(11^9\).** Their total is
\[
2\cdot11^{20}+22\cdot11^{22}
=1{,}792{,}205{,}986{,}500{,}339{,}864{,}511{,}464.
\]
Together with the separately certified rank-two lines, this gives **36 live mod-\(121\) parents** and **\(3{,}461{,}040{,}258{,}761{,}968{,}117{,}244{,}090{,}049{,}408\)** original-coordinate roots modulo \(11^9\) for the frozen index-22 seed.

| Rank-three eighth-layer family | Ninth-layer result |
|---|---|
| \(v=0,\ a=5\) | Only \(s=5\), with \(11^{20}\) roots |
| \(u=0,\ a=0\) | Only \(s=7\), with \(11^{20}\) roots |
| \(v=0,\ a=6\) | Surviving scalar branches by \(s=0,\ldots,10\) are \(0,1,2,0,2,0,1,2,0,3,0\) |
| \(u=0,\ a=9\) | Surviving scalar branches by \(s=0,\ldots,10\) are \(0,0,1,2,3,0,1,0,2,0,2\) |

Every surviving scalar branch in the last two rows contributes \(11^{22}\) roots.

### Ninth-layer certificate

On the first two families, the original row-30 carry divided by \(11^8\) is constant on the complete eighth-layer chart. It is \(10-2s\) on \(v=0\) and \(7-s\) on \(u=0\), modulo 11. On its zero parents, rows 29, 28, and 15 successively remove one direction from the weight-3, weight-4/5, and weight-6 digits. This leaves nine free digits, followed by four head-kernel digits and seven top digits.

On the split families, a nonsingular principal binary section gives 264 scalar branches at layer eight. The radical has one weight-2 direction and two pure weight-3 directions. On each scalar branch the ninth-layer row-29 carry is constant. Exactly 22 branches have carry zero. There, row 28 removes one weight-3 direction and row 15 removes one weight-6 direction. Eleven free digits remain before the same four head-kernel and seven top digits.

The replay keeps the integer sections unreduced. After the weight-6 head section is substituted, the integral unit graph gives a lower set of 72 nodes for a generic chart and 83 for a split branch. These sets include all products of the section increments of valuation below 9. The checker pins the 44-parent eighth-layer packet ledger and tests original-coordinate positive/negative pairs on both components in both strata. Each pair shares its mod-\(11^6\) prefix. It also checks constant-row vetoes against the full original Jacobian. [Frozen evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)



The other 22 live parents and their branch counts were replayed separately in [#495](https://github.com/Samsen879/a303656/pull/495). These are finite modular counts for the frozen seed, not a claim of a rational or integral lift.

## Replay

Run `python rank_three_ninth.py`.
