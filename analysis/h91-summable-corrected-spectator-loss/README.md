**The exact spectator loss is its hit probability after the earlier rows pass, multiplied by its local odd-valuation probability.** On the frozen orbit, an earlier repair can increase that loss or make it zero. The corrected losses are unconditionally summable for the arithmetic class below, even when rows share an order factor.

### Exact multiplicative loss

Fix an anchor \(t=b\bmod B\) carrying the ladder, the target hit, and the retained reads. Restore spectators in increasing prime order. For an ordinary inert spectator \(r\nmid B\), let \(H_r\) be the event \(r\mid W\), and let \(A\) be the event that the earlier spectators pass. If \(A\) has positive relative density, adding row \(r\) multiplies that density by \(1-\lambda_r\), where
\[
\lambda_r=\frac{r}{r+1}\Pr(H_r\mid A).
\]
Earlier rows read no free \(r\)-digit, since their phase orders divide \(s\pm1\) for smaller odd primes \(s\). At a hit, the ordinary lift gives even valuation with probability \(1/(r+1)\). The loss is positive exactly when an earlier-pass phase and an \(r\)-hit phase have a common lift. Any realizing integer supplies a positive-density CRT progression by freezing its finite valuation reads.

Two exact controls distinguish the possibilities:

- **Positive, amplified loss.** Hold the depth-one ladder and \(v_{161263}(W)=1\) via \(t\equiv3013\bmod10079\cdot161263\). The spectators \(3547,13003\) share period \(197\), with disjoint hit sets \(\{88,166\}\) and \(\{90,164\}\). Put \(a=2\cdot3547/(197\cdot3548)\) and \(b=2\cdot13003/(197\cdot13004)\). After \(3547\) passes, the exact loss at \(13003\) is \(b/(1-a)>b\). Joint survival is \(1-a-b\).
- **Zero loss after a live repair.** Hold the same ladder, \(v_{286163}(W)=1\) via \(t\equiv62821\bmod143081\cdot286163\), and the complete \(5039^2\) read via \(t\equiv3043\bmod229\cdot5039\). Repairing \(10079\) to even valuation forces \(t\equiv7390\bmod10079\). The later row \(161263\) hits only at \(3013,5656\bmod10079\), so its corrected loss is zero. Before the repair its hit probability was \(2/10079\).

### A summable arithmetic class

Fix \(B\) and a finite list of \(K\) triples \((m,g,\chi)\), with \(g\mid B\) and \(\chi=\pm1\). Use ordinary inert rows \(r\nmid B\) with
\[
d_r=g\ell^k,\qquad r-\chi=m d_r,\qquad
\chi=(250/r),\qquad k\ge1,
\]
where \(\ell\equiv1\bmod4\) is prime, \(\ell\nmid B\), and \(\ell>16K+1\). The positive control lies in this class with triples \((18,1,+1),(66,1,+1)\).

After anchoring, the group labeled by \(\ell\) uses only its \(\ell\)-adic phase and its own inert-prime lift coordinates. Different groups have disjoint coordinates, so CRT gives exact independence **across groups**. Within a group, no independence is assumed. The degree-eight Pell polynomial gives at most eight hit phases, so the raw odd probability \(\delta_r\le8/\ell^k\). For each \((\ell,k)\) there are at most \(K\) candidate rows. The group’s total raw cost \(A_\ell\) is at most \(8K/(\ell-1)<1/2\). Hence each corrected loss is at most \(\delta_r/(1-A_\ell)\), whatever earlier rows in that group have passed.

The \(k\ge2\) cost is summable by comparison with \(\sum_\ell\ell^{-2}\). For \(k=1\), each triple requires the two linear forms \(\ell\) and \(mg\ell+\chi\) to be prime. The Selberg upper-bound sieve gives \(O_{m,g}(X/\log^2 X)\) candidates, so their reciprocal sum converges by dyadic summation. Thus the corrected losses are summable, with tail \(O(1/\log Y)\) for labels \(\ell\ge Y\). This proves a positive limit of the finite-panel densities on the anchor. It leaves the integer intersection of the infinite panel and the tenth witness open. [Bordignon–Lee, Theorem 3.4](https://arxiv.org/pdf/2211.11012)


Run `python3 -I -B check.py` for an independent standalone arithmetic replay.
