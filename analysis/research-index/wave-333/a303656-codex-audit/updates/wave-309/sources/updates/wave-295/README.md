# Wave 295 same-anchor posterior averaging

The independent audit verifies all four strict whole-window caps in [#2418 at 147a9b88](https://github.com/Samsen879/a303656/tree/147a9b88e92c170be877ff265f33582a32a116a2). Each applies to every real \(X\ge2^{2^s}\) at its own fixed modulus, with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\).

| Onset \(s\) | Posterior moment | Signed ticks | Rounded-once payment | Strict cap in ppm |
|---:|---|---:|---:|---:|
| 62 | \(K_{42}<2/3\) | 780271135 | 1178254234 | 224.202763260644 |
| 63 | \(K_{42}<2/3\) | 527853015 | 755475800 | 224.202340482210 |
| 62 | \(K_{42}<.277\) | 677660607 | 1075643706 | **224.202660650116** |
| 63 | \(K_{42}<.277\) | 457351696 | 684974481 | **224.202269980891** |

These are finite-window exception bounds. The \(s=57\) onset with 224.250412942824 ppm and the tighter later \(s=64\) bound of 224.202051958329 ppm retain their independent scopes. The historical #367, #356, #693 and #765–774 priorities are unchanged. Pointwise universality, a zero rate, original \(C/T\), and the H91 tenth remain unresolved. [All exact invoices](receipts/window.txt)

## Conditional target average

Fix the complete old target history through \(Y=35801\), including the phase and the measurable clipping weights. A pair of exponent addresses \(e,e'\) has joint survival \((q-1)/q\) if their labels coincide modulo the actual intermediate target \(q\), or \((q-2)/q\) if they differ. Different target residues are independent under the CRT target law. The exponent labels continue to share their true simultaneous clocks. With the squared posterior normalization factored as \(U_0^2 V_p\) times the residual product, the exact factor for a target is
\[
 \frac{q-2}{q-1}\left(1+\frac{\mathbf 1_{L_q(e)=L_q(e')}}{q-2}\right).
\]
The two old survival masks remain inside the average. Dropping them after conditioning is a positive upper bound. This identifies the common prior collision at the actual anchor \(p\) and allows the clipping weights to be integrated against the same correlated moments as in Q1. A direct small native calculation at anchor 23 with intermediate primes 7 and 11 gives exact normalized posterior energy \(485926/10209375\), below its same-anchor group bound \(19642/408375\). [Independent literal posterior control](receipts/independent.txt)

Using \(U_0V_p\le\sqrt{(3/5)\log p}\) gives the earlier Q1 kernel multiplied pointwise by at most \(\min(1,U_0/\sqrt{(3/5)\log p})\). The exact product \(U_0\) has 1,913 factors and lies between \(2.484485958\) and \(2.484485959\). At the dyadic cutoff \(2^j\) the latter multiplier can be taken outside the same old sum, giving \(A_j\). The safe row uses \(K_{42}^3\le16K_{32}^2 K_6<8/27\). The tighter row uses the independently certified physical \(K_{42}\le276048209661/10^{12}<.277\). It preserves the original joint distribution of \(\kappa\) and \(S_Y\). The 62 size-dependent signed coefficients and 226,191 physical row evidence are the exact Q1 inputs previously replayed in Wave 294. [Q1 input](https://github.com/Samsen879/a303656/pull/2401) · [Physical moment](receipts/physical-moment.raw.json) · [Signed coefficient receipt](receipts/signed-cap-table.txt)

## Actual shared-order subset and both budgets

For the fixed moduli, \(Z>2^{50}\), so \(q_Z\mid Q\) ensures every inert prime through \(2^{50}\) belongs to the actual \(Q_I\). Each grouped prime \(q\) is chosen uniquely by the largest prime factor \(r\) of \(\operatorname{ord}_q9\). For a nonempty selected subset of intermediate primes, let \(k\) be the least common multiple of their base-9 orders. Conditional on a successful anchor collision modulo \(p\), fixing the other three full exponent addresses leaves one base-9 coordinate uniform on a coset of length \(k/\gcd(k,\operatorname{ord}_p9)\). This uses the actual common exponent period, and the equality at the selected cofactor determines at most one coset image. For each available group selected at least once with \(r\nmid p-1\), the residual order contains \(r\); distinct \(r\)'s multiply. Expanding the positive target product thus charges \(D_r\) to an empty selection and at most \((1-D_r)/r\) to a nonempty selection. Shared groups with \(r\mid p-1\) are charged one. Other intermediate target factors may be dropped since each is at most one.

For \(p\le2^{50}\), the sum of the integer costs \(\lfloor\log_2 r\rfloor\) over shared groups is at most 49 because their product divides \(p-1<2^{50}\). Directed rounding takes the total mass downward and the purchasable mass upward at scale \(10^{24}\). An independent odd-only factor sieve verifies exact order by every prime divisor and rebuilds the rational products. Its separate bounded knapsack keeps only the best \( \lfloor49/c\rfloor \) weights at each equal cost \(c\). Any feasible selection can be improved by swapping in an unused larger weight of the same cost. Both versions agree exactly.

| Prefix bound | Genuine primes | Groups | Retained upper factor |
|---:|---:|---:|---:|
| \(2^{20}\) | 39158 | 10932 | \(877845847/10^9\) |
| \(2^{24}\) | 537193 | 122724 | \(803457356/10^9\) |

The unavailable mass has certified positive lower value \(v\), so the product is bounded by \(e^{-v}\le(1+v+v^2/2)^{-1}\). This proof neither averages exponent order groups independently nor inserts primes missing from the actual modulus. [Both gates and exact lower and upper weights](receipts/independent.txt)

## The \(2^{50}\) terminal remainder

Let \(J(x)\) be the positive sum over actual anchors \(p>x\) of the common posterior majorant after the \(U_0\) refund and before the group refund. The coefficients \(A_j\) bound \(J(2^j)\) at every certified dyadic cutoff with the shared \(\lambda^{-2}\) omitted. For a cutoff \(x\) in dyadic level \(j\), the grouped estimate applies only to \(x<p\le2^{50}\). The total remainder is therefore bounded by
\[
 g_j[J(x)-J(2^{50})]+J(2^{50})
 \le g_j A_j+(1-g_j)A_{50}.
\]
The shared kernel yields this identity before any bounds are substituted. Merely subtracting two separately certified upper bounds would not give a valid interval charge. At \(j=50\) the charge is exactly \(A_{50}>0\). Both directed tables remain nonincreasing, as \(A_j\) and \(g_j\) do. The old cap minimum and single \(\lambda^{-2}\) multiplication apply to this same projection remainder; the signed terminal divisor mass stays independently in the ledger. The actual signed and marked transients both remain paid.

## Narrower valid domain of the s62 tail

The audited \(s=62\) point is \(Z=2^{60}\), \(H_3=32768^2=2^{30}\), \(H_5=17947^2\). Its inherited \(s=63\) proof used the convenient \(2.51/\log H_3<.12\), which does not transfer here. The unchanged printed tail ceiling is nonetheless valid with the sharper published reciprocal-log constant \(2.50637\) and the lower bound from the actual containing LCM. It contains \(3^a-1\) for each unretained anchor, with \(a>H_3\). Since \(3^a-1>3^a/2\), directed rational logs give
\[
 \log(3^a-1)> (2197/2000)a,\qquad
 \log\log(3^a-1)>30\log2+\log(2197/2000)>2.50637/.12.
\]
This preserves the \(3/185\) reciprocal-log allowance after division by the low Euler factor. The upper log-LCM bound, all positive class layers, same-layer mixed clocks, separate \(19/(4Z)\) component and the retained-power charge use the Wave 294 proof. A third independent directed mesh at the exact \(s=62\) parameters gives the sharper ceiling 1453014302 and confirms the paid ceiling 1458936283 at scale \(10^{-24}\). [Rosser–Schoenfeld Theorem 15, equations (3.41)–(3.42)](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.full) · [Directed tail](receipts/tail-independent.txt) · [Complete hybrid proof](sources/hybrid-proof-wave294.md)

The full \(Q\), signed \(Q_I\), lifted split-mark moduli, lattice and weighted AP reserves, and lifted 5- and 17-depths were checked at both fixed points. Both physical shifted evaluations \(X-\sigma,2X-\sigma\) use the same literal label multiset at \(X\) and its multiplicities. The exact diagonal coefficient remains 7. Both scalers agree on the seven outward row ceilings and the single final rounding, with the two reserve ticks and the original denominator. [Physical transfer lineage](https://github.com/Samsen879/a303656/pull/2396)

At the same \(s=62\) point, even setting the entire omitted tail to zero leaves 976697880 safe ticks or 874087352 tighter-moment ticks. Both exceed 790277924, the previous safe \(s=63\) payment. This is an obstruction to a raw-tail-only improvement with these fixed parameters and payments.

The manifest seals the pinned proof bytes, both knapsack receipts, all window receipts and the independent checks. Run python3 -IB verify_bundle.py to authenticate and replay the physical invoices. Use --full for both knapsack replays and the two s62 tail meshes.
