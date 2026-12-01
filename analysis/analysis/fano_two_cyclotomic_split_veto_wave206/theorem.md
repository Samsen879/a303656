**The seven remaining five-row cases have a new exact two-split obstruction.** It covers every pair of blocks with cyclotomic orders in \(\{5168,15504,46512,139536\}\), with every other catalogue block kept whole or omitted. It works whether the two smaller fragments land on the same side or opposite sides of the plus divisor.

Let \(u,v\) be the smaller fragments, let \(g\) be the gcd of their two cyclotomic orders, and put \(N=13\cdot5301533\cdot1181=81394436149\).

- **Same side.** No witness has \(uv<gN\). The exact height and base-row tests left five formal products, all coprime to the product of the two blocks.
- **Opposite sides.** Write \(u>v\) by orienting the plus divisor as \(d\) or \(S/d\). No witness satisfies \(2(u-v)v<gN\). This rules out every \(uv<gN/2\), and also larger products when the fragments are close. The exact search found 81,555 reconstructions satisfying both order congruences. None passed the subsequent small-fragment and literal-height checks.

No distinct five-row or sixth-row witness was found. Other block pairs and splits outside these inequalities remain open. Fixed \(\Xi\) is separate.

### Why the common order helps

Every prime in either tested block has its literal cyclotomic order, so \(u\equiv v\equiv1\bmod g\). If the smaller pieces are on the same side, the oriented divisor has the form \(wuv\), where \(w\) is the whole-block product times the 3-head endpoint. An address modulo \(N\), combined with \(uv\equiv1\bmod g\), gives at most one product below \(gN\).

In the opposite-side case the oriented divisor is \(wu/v\), with \(w\) including the entire denominator block. Set \(t=(u-v)/g\). The row address fixes
\[
t/v\equiv (u/v-1)g^{-1}\pmod N.
\]
The two blocks are coprime, so \((t,v)=1\). When \(2tv<N\), Legendre’s criterion recovers \(t/v\) from the continued fraction of the residue divided by \(N\). The literal height bounds also prune the whole-block product before reconstruction. If the oriented height interval is \([L,H]\) and the denominator order is \(m_v\), then
\[
1<u/v<1+\frac{gN}{2(m_v+1)^2}.
\]
After reconstruction the verifier checks \(Lv\le wu\le Hv\) as an integer inequality, together with the individual fragment bounds and the remaining rows.

The replay includes **two genuine ordinary-height controls** on coarser partitions. One takes \(17\) and \(577\) on the same side and has physical row \(29\). The other takes \(577\) on one side and \(97\) on the other. It recovers the shifted fraction \(10/97\). Both controls have the original heads, both exact integer norm coordinates and all six inert checks. For a negative control, the tested pair of orders \(5168,15504\) admits the formal product \(224314615722209\) in one case, but its gcd with the two blocks is 1.

### Standalone replay

Run `python3 -I -B check.py`. Exact finite controls passed; independent audit pending. Two-split ranges specific to the orders and inequalities stated. Uses #1953 and #1958.
