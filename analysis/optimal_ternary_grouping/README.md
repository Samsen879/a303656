**An optimized 3-adic first row gives a strict leading-constant gain.** For the full lower-shift set, choosing a legal residue modulo \(3^{2J}\) deterministically saves at least
\[
\left(\frac1{21}+\frac{1-9^{1-J}}{28}-o(1)\right)\Lambda CD
\]
expected survivors relative to a uniform legal choice modulo 9 followed by the same outer rows. Here \(J\ge1\) is fixed, \(C,D\) are the exponent-box lengths, and \(\Lambda\) is the R92 baseline survival product over the outer primes. At depth four the gain is **\(5/63\)**. These gains use a single residue at the prime 3.

There is also a strict native failure of greedy refinement. At \(H=3126=1+5^5\), the unique best mod-9 choice is **2**, its best mod-81 lift is **29**, and the unrestricted optimum is **55**. With the same six outer rows, these three choices leave **8, 7, and 6** private shifts respectively. The last choice produces a true full-label witness.

### Deterministic gain and its depth limit

Use all distinct \(h=3^c+5^d<H\), with no preinstalled base filter for the gain bound. Let \(W(h)\) be the probability that \(h\) survives the independent, endpoint-compatible outer rows at inert primes \(p\ne3\). Thus \(W(h)\ge\Lambda\). Write \(K_e\) for the minimum weighted survivor count after choosing one legal residue modulo \(3^e\).

The distinct shifts number \(CD-o(CD)\), also within any fixed pair of exponent phases of positive density. Here is an elementary way to control duplicates. For fixed \(\epsilon>0\), there are \(O_\epsilon(C)\) pairs with \(3^c\) and \(5^d\) within a factor \(1/\epsilon\). In each remaining dominance direction, the intervals \([p^j,(1+\epsilon)p^j]\) are disjoint. A collision between directions requires \(\|c\log_5 3\|\le\log_5(1+\epsilon)\). For any fixed \(m\), the fractional parts in a block of \(m\) consecutive \(c\)'s have a positive minimum circular separation. Taking \(\epsilon\) sufficiently small gives at most one such \(c\) per block. The exponent rectangle omits only \(O(C+D)\) pairs at the strict height boundary.

For **modulo 9**, the bulk \(c\ge2\) has \(h\equiv5^d\bmod9\). Let its total weight be \(W\).

- If \(3\mid H\), the mean kill over seven legal rows is \(2W/7\). In each of the two nonzero low-digit classes, the three lifts kill two lifts’ worth of weight on average. The largest row kills at least \(W/3\), giving gain \(W/21\).
- If \(3\nmid H\), three legal rows are zero modulo 3 and kill none of the bulk. The mean kill is at least \(2W_{\rm opp}/7\), where \(W_{\rm opp}\) is the weight with low digit opposite to \(H\). The best of the four active rows improves on the mean by at least \(3W_{\rm opp}/14\). Opposite parity of \(d\) gives \(W_{\rm opp}\ge(\tfrac12-o(1))\Lambda CD\).

The exceptional \(c<2\) labels have weight \(O(\Lambda D\sqrt{\log(2H)})\), by the R92 squarefree-divisor envelope. Hence the gain is at least \((1/21-o(1))\Lambda CD\), and an optimum is a unit row for sufficiently large \(H\).

For **two more digits**, fix any legal unit row \(r\bmod3^{2j}\). All its previous kills persist. In the bulk, 5 has order \(2\cdot3^{k-1}\) modulo \(3^k\), from \(v_3(5^2-1)=1\) and lifting.

- If \(r\ne H\bmod3^{2j}\), all nine lifts are legal. Each bulk shift matching \(r\bmod3^{2j}\) is killed by two lifts, giving additional gain at least \((3^{-2j-1}-o(1))\Lambda CD\).
- If \(r=H\bmod3^{2j}\), seven lifts are legal. Use the bulk shifts matching \(r\bmod3^{2j}\) and differing from \(H\bmod3^{2j+1}\). Their density is \(3^{-2j}\), and each is killed by two legal lifts. This gives at least \((2/(7\cdot3^{2j})-o(1))\Lambda CD\).

The smaller gain in each step sums to the displayed bound. The certified constants approach \(1/12\) as fixed \(J\) increases.

**Depth truncation is quantitative.** For every \(E\ge e\ge1\),
\[
0\le\frac{K_e-K_E}{\Lambda CD}
\ll 3^{-e}+\frac1D+\frac{e}{\sqrt{\log(2H)}}.
\]
Every legal shallow endpoint row has a legal extension. Extra kills in a deeper row occur only for \(h\equiv r\bmod3^e\). When \(c\ge e\), this restricts \(d\) to one class modulo \(\varphi(3^e)\), or gives an empty bulk if \(r\) is a nonunit. For each such \(d\), the R92 divisor expansion and the order bound on 3 give normalized \(c\)-weight \(O(C+\sqrt{\log(2H)})\). The \(c<e\) contribution is at most \(O(eD\sqrt{\log(2H)})\). Thus \(e\) near \(\tfrac12\log_3\log H\) approximates the unrestricted-depth optimum within \(O(\log\log H/\sqrt{\log H})\) in normalized weight.

### Computing the leading coefficient

For fixed depth \(e\), the bounded-denominator formula for \(K_e/(\Lambda CD)\) is the minimum, over legal \(r\bmod3^e\), of
\[
\sum_{\substack{q\le T\\q\text{ squarefree inert}\\3\nmid q}}
\operatorname{Av}_{3^e q^2}
\left[
  \mathbf 1_{\{v_3(r-h)\text{ gives no rejection at depth }e\}}
  \prod_{p\mid q}\delta_p(H,h)
\right],
\qquad h=3^c+5^d.
\]
The average uses the **joint eventual exponent periods** modulo \(3^e q^2\). Here \(1+\delta_p\) is the R92 survival probability divided by its noncollision baseline. For a full outer cutoff tending to infinity, the error is \(O((\log(2T))^{-1/2})+o_{e,T}(1)\), uniformly in \(H\). At fixed \(T,e\), periodic averaging and the duplicate bound give the \(o(1)\) term. The divisor tail follows from \(\sum_{q\le X}\prod_{p\mid q}\max_h\delta_p(H,h)\ll\sqrt{\log(2X)}\) and the order bound. The prime harmonic estimate used here follows from the unconditional estimate at modulus 4. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

The joint average matters. For \(H=2312,\ r=4\bmod9,\ p=7\), the replay gives covariance **\(-1/777\)** between the 3-adic survival indicator and \(\delta_7\).

### Native control and replay

At \(H=3126\), the six outer primes are \(7,11,19,23,31,43\). The exact weighted kills are about **10.449** at the unique best mod-9 row, **11.180** at its best mod-81 lift, and **13.144** at the global mod-81 optimum. An exact ternary trie finds the latter directly: a first mismatching digit at odd index kills the weight on the other children, and while the endpoint prefix is matched, odd-index departures from it are forbidden. The trie visits \(O(e|S|)\) label incidences for shift set \(S\).

The final constructed target is
\[
3126+2088186236072177873547999613^2+
2221547953701862496141194014^2.
\]
All 39 distinct lower shifts are excluded in its final class. The square-coordinate construction supplies the endpoint on a subsequence. The asymptotic gain concerns expected residual weight before derandomizing the outer rows.


### Replay

Run `python3 phase93.py`. The optimization concerns the 3-adic reader of the actual lower-shift set, not arbitrary target representability. The leading coefficient uses joint exponent periods rather than independence.
