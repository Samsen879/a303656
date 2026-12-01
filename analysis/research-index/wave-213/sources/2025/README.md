# Use odd residual factors to classify signed local cubics at 23, 31, 47

**The \(31/47\) sign conflict extends to certain supports with four nonintegral roots at both primes.** The decisive invariant is the product of the residual factors occurring to **odd** multiplicity. At \(31\), every passing completely split cubic has negative sextic sign. At \(47\), a cubic with a repeated linear factor has positive sign whenever it passes. These conditions cannot occur on the same support, even though both are locally realizable.

The replay gives two irreducible rational septics with exactly four nonintegral roots at each of \(23,31,47\), and the same coefficient denominator \(23^6 31^6 47^6\). Both pass the local ordinate and signed component tests at all three primes. One has incompatible sextic signs, while the other has a consistent positive sign. **The original \(T\) and \(C\) remain UNKNOWN.**

### An invariant signed classification

At an inert good prime in this panel, strip the negative Newton slopes and let \(B\) be the monic integral part. The outer factors contribute principal units to the branch ratios. Define
\[
B_{\mathrm{odd}}=\prod_{v_f(\bar B)\text{ odd}} f.
\]
The exact existence of a local ordinate lift with a specified signed word depends only on \(B_{\mathrm{odd}}\).

Indeed, a factor at which \(\bar H\) is a nonsquare unit must have even multiplicity. Conversely, two copies of such a factor can be realized in the unramified quadratic extension of its residue field. Square-unit factors lift directly, and factors at a simple branch can be lifted with ordinate by solving \(H(X)=p^2u^2\). Distinct choices give separable local factors. For the word, the corrected numerator sign at each simple branch \(b\) is
\[
\chi_b\!\left((-1)^{m_b}
 \frac{\bar B/b^{m_b}}{(\bar H/b)^{m_b}}\right),
 \qquad m_b=v_b(\bar B).
\]
This is multiplicative in \(\bar B\), including its derivative correction at \(b\), so every even multiplicity drops out. Dividing by the sign at \(X-\bar t\) in odd residue degree gives the ratio word. The required signs are \((-1)^{\deg b}\) on \(G\) and \(\sigma^{\deg b}\) on \(J(X-t)\), for a **single** sextic sign \(\sigma\in\{+1,-1\}\).

The exact cubic census is below. Entries count the reductions that admit the ordinate and the indicated signed word, in the order **positive / negative**.

| Cubic reduction type | \(23\) | \(31\) | \(47\) |
|---|---:|---:|---:|
| Irreducible cubic | 16 / 9 | 10 / 3 | 529 / 548 |
| Irreducible quadratic and linear | 19 / 17 | 8 / 6 | 560 / 502 |
| Three distinct linears | 3 / 3 | 0 / 1 | 191 / 151 |
| Double linear and a different linear | 0 / 0 | 0 / 30 | 46 / 0 |
| Triple linear | 0 / 0 | 0 / 1 | 1 / 0 |

The complete linear calculation gives no passing residue at \(23\), only \(20\) with sign \(-1\) at \(31\), and only \(37\) with sign \(+1\) at \(47\). The unique passing split cubic with three distinct roots at \(31\) has residues \(5,12,17\).

These facts transfer through arbitrary square padding. A linear \(B_{\mathrm{odd}}\) is excluded at \(23\) in **any** integral degree. At \(31\), either a linear \(B_{\mathrm{odd}}\) or one consisting of three distinct linears forces \(-1\). At \(47\), a linear \(B_{\mathrm{odd}}\) forces \(+1\). This gives the same incompatibility in larger integral degrees whenever those parity patterns occur. The census itself covers cubics, with no claim of a full quintic or septic census.


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. The corrected ordinate and word feasibility is invariant under square padding at these good inert primes. Exact cubic censuses and two same-denominator joint controls replayed. A split passing cubic at 31 conflicts specifically with a repeated-linear passing cubic at 47, not with all four-outer-root patterns. No global T/C solution.
