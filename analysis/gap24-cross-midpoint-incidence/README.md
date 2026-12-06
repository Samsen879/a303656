# Cross-midpoint incidence in the original Gap-24 triangle

The original Gap‑24 triangle has a new summable sector at ordinary anchor gaps. It comes from a cross-incidence of the **midpoint \(m+12\)** of one row with the other row’s true anchor. The two rows can have disjoint true-hit sets. The native replay verifies such a pair at anchors \(41,73\), beyond the previous short-gap cutoff.

### Summable range

For an ordered pair of live labels \(i,j\) in the same phase, let \(q_i\ne q_j\) be their original anchors. The two midpoint conditions are
\[
q_j\mid m_i+12,\qquad q_i\mid m_j+12.
\]
Keep the original Brun coefficients, quotient cells and exact supports \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\). The result applies in either phase \(73\) or \(181\bmod216\) under the original macroscopic and start-interval hypotheses.

For a dyadic lag band \(B\le|\ell|<2B\), the charge after the original triangular Cauchy–Schwarz step is
\[
O_\varepsilon\!\left(\mu^2 L X^{-1/36-kb/6+\varepsilon}\sqrt B\right),
\]
with \(k=1\) when at least one midpoint condition holds and \(k=2\) when both hold. Here \(\mu=H/L^2\) and \(L=1+\log X\). Thus the dyadic charges sum to \(o(\mu^2)\) through \(B=X^{1/18+b/4}\) for one direction and through \(B=X^{1/18+b/2}\) for both. The bounds allow any numerical anchor gap, including \(|q_i-q_j|>16X^{b/6}\).

**Partner incidence.** For fixed label \(i\), there are \(O_b(1)\) eligible primes dividing \(m_i+12\). Fix one of them as \(q_j\). In the mutual sector, a partner in the specified lagged cell must pass its own true hit at \(q_j\) and a prescribed midpoint residue at \(q_i\). The two conditions can be charged together.

In fact, for \(D\) the product of one or two specified dyad primes, the cell count with a true-hit or prescribed norm-residue test at each prime is \(O_\varepsilon(X^{5/9+\varepsilon}D^{-1/3})\). At \(p\nmid Q\), write \(A=Q^2+u^2\) and use \(Qw-uz=6\). The norm-residue equation is quadratic in \(z\) with leading coefficient \(A\) after multiplication by \(Q^2\). When \(A=0\bmod p\), its linear coefficient \(12u\) is a unit. Thus each \(u\bmod p\) has at most two \(z\)-classes for a prescribed norm residue and four for the union of the two true hits.

For \(d=(D,Q)\), drop the tests at primes in \(d\) and combine the others by CRT. There are \(O(D/d)\) progression pairs. Dividing both sides of the original box by \(D/d\) preserves the modular hyperbola with unit right side modulo \(Q\). The rectangle bound gains \((D/d)^{-4/3}\) before counting the progression pairs. The pivot census gains \(d^{-1}\), since its interval in the large-\(u\) dyads has length \(\gg X^{1/6}\). The resulting main count has factor \(D^{-1/3}d^{-2/3}\). The additive \(O_\varepsilon(X^\varepsilon D X^{1/2})\) term and the original small-\(u\) count are absorbed because \(D\ll X^{2b}\), \(b<1/87\). [Pinned rectangle and cell geometry](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md)

This gives incoming and outgoing degree \(O_\varepsilon(X^{5/9-kb/3+\varepsilon})\) at each lag. For the one-way graph, the outgoing bound uses the primes dividing the fixed row’s midpoint, and the incoming bound uses the fixed partner anchor as a prescribed residue on candidate rows. Applying \(2w_iw_j\le w_i^2+w_j^2\) with the original signed coefficients bounded in absolute value gives a per-lag mean \(O_\varepsilon(X^{-kb/3}\eta\mu^2)\), where \(\eta=X^{-1/9+\varepsilon}L\). Summing the literal factors \(M-|\ell|\) and using the other-phase cell energy \(O_\varepsilon(\eta\mu^2)\) gives the displayed charge. This is a common-start mean bound. The pairs that miss both midpoint conditions remain untreated by this incidence estimate. [Squared-weight input](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md) · [Original triangular normalization](https://github.com/Samsen879/a303656/blob/fe8d3da8b0c0c4d186862b86743ada939f793f7c/analysis/a303656-gap24-displacement-difference-energy/PROOF.md)

### Pinned replay

The read-only replay passed for both cases at \(X=337^{600}\). Each has \(\lfloor1000\ell/B\rfloor=1500\), large primitive displacement, a negative original signed product, and overlap strictly between \(H/2\) and \(3H/4\). In the positive control the true-hit sets are \(\{41\}\) and \(\{53,73\}\). The matched negative control misses both midpoint conditions while retaining the lag, anchors, phases and physical overlap.

In the one-way incoming count, dropping a candidate row's true-hit restriction costs only O_b(1) labels per underlying row, since every genuine dyad anchor is a divisor of the actual product m(m+24). In the mutual count the partner label is fixed, so both distinct prime tests are retained, one true hit and one prescribed midpoint residue. The absolute degree majorant does not require favorable signs.

## Replay

Stage the two pinned verifiers in their named sibling directories and run `python3 -I -B /path/to/replay.py` from their parent. The other three public pins are the analytic antecedents. The exact projected controls do not settle the complement.

