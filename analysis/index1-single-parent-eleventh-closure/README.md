# A cubic transverse carry closes one index-1 parent at layer eleven

**The literal index-1 parent \((a,b)=(5,0)\) has zero roots modulo \(11^{11}\).** The simple and double singular strata both have zero lifts. One original equation gives the obstruction across both strata. On their entire lower-digit locus, the eleventh-layer row-28 carry is \(-r^3\bmod 11\), independent of every higher digit.

### Exact scope and proof

Set \(p=11\), use twist \(1\), gauge \(x_2=1\), and number rows and coordinates from zero. The free coordinates are \(x_{27},\ldots,x_{31}\). The unreduced chart is
\[
h=h_*+p^3u,\qquad h_*=(3139,6292,1009,1001,2585).
\]
Its parent has free coordinates \((477,968,1009,1001,1254)\bmod 1331\). All evaluations below use the original 27-unit-row graph in this chart.

Put \(K=(2,7,1,0,0)\), \(E=(7,4,0,1,0)\), \(W=(1,1,0,0,1)\). The tenth-layer row-29 veto leaves only the first-digit locus
\[
u_0=(6,10,0,0,0)+rK+sE+(3r+7)W\pmod p.
\]
The new coefficient identity, with **unreduced** \(3r+7\), is
\[
\boxed{
(F_{28},F_{29},F_{30},F_{31})
\big|_{u=(6,10,0,0,0)+rK+sE+(3r+7)W+pv}
\equiv p^{10}(-r^3,0,0,0)\pmod{p^{11}} .
}
\]
It holds for arbitrary \(v\). Reducing \(3r+7\) to its canonical digit only changes \(v\) by an integral multiple of \(W\).

The implicit graph has integral Taylor coefficients, since its pivot minor is a unit. At precision \(p^{11}\), the residual packet has degree at most three in \(u\). After substituting \(u=u_0+pv\), all tail polynomial coefficients already have a factor \(p^9\) by the complete cubic Newton packet; terms quadratic in \(v\) therefore carry at least \(p^{11}\). Thus the tail packet modulo \(p^{11}\) has total degree at most three and \(v\)-degree at most one. **Forty Newton nodes** verify the boxed identity, including the actual divided constant. This is the reusable elimination step. Once a tail packet is constant in the higher digits at the required precision, its nonzero value vetoes the entire fibre before any head pivot is needed.

For the ninth-layer transverse quadratic, the discriminant is \(r^2+7\bmod p\). Its simple roots occur at \(r=3,4,7,8\), and its double roots at \(r=2,9\). The row-28 carry is nonzero at all six \(r\)-values. The only zero of that carry is \(r=0\), where the discriminant is the nonsquare \(7\) and the ninth layer already fails. Hence
\[
N_{11,\mathrm{simple}}=0,\qquad N_{11,\mathrm{double}}=0.
\]
Together with the regular veto, this closes the specified mod-\(1331\) parent. The conclusion gives no coverage of the other \(b\)-parents.

### Original-coordinate controls and incremental replay

The previous simple and double sections are verified again as genuine tenth-layer roots. Their original row-28 carries at layer eleven are \(6\) and \(3\), respectively. The replay also checks the complete 33-row next-digit system for each and finds it inconsistent. A third control has \(r=0\), zero eleventh-layer tail packet, and a genuine eighth-layer root with no ninth-layer child.

Run `python3 -B verify.py layer10.py FROZEN_DIR`, with `layer10.py` the [pinned #584 predecessor replay](https://github.com/Samsen879/a303656/blob/edb508f1e11e4068ef462613ed868d26f4b3e0ab/analysis/index1-survivor-tenth-cubic-veto/verify.py). It checks both frozen file digests before the new computation. I ran the incremental version against those frozen inputs. [Pinned evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
