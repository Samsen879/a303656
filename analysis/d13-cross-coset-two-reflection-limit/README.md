# Cross-coset fibre reflection cannot match more than two of four native residues

**One reflection cannot pair two complete, distinct \(4297\) coset buckets. More sharply, it can match at most two of the four residues of one admissible phase fibre to another fixed fibre.** The bound is attained on the original D=13 \((443713,17)\), state-1 signed projection. Two opposite reflection offsets then give a disjoint pairing of that example, with exactly 2,679 unpaired endpoint addresses. This supplies a decomposition for a future stock product. The decomposition is exact without certifying any new stock exclusion; phase 418 was covered by #3485 and phase 587 remains outside that certificate. [Original signed cuts](https://github.com/Samsen879/a303656/blob/4199cd6cf05ed0efc8c2db3f6cd053f22441fce0/analysis/d13-j1-joined-floor-square/receipt.json), [Exact owner stocks](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json)

### Why three matches are impossible

Write \(T(u)=V/u-Ku\) and \(\rho=V/K=2233\bmod4297\). Each four-element phase fibre has the form \(\{\pm a,\pm\rho/a\}\). Complete coset buckets are invariant under sign. If \(h-A=B\) for two such buckets, then \(A+2h=A\). A nonzero \(h\) would force the nonempty bucket \(A\) to be the entire prime field. At \(h=0\) the bucket is preserved.

For the sharper bound, suppose two distinct fibres have three common residues after translating the first by \(h\ne0\). Among the three, one pair has sum \(2h\) in the translated fibre and another has sum zero in the destination. They share a vertex. Write that vertex as \(a+h\); the other two are \(h-a\) and \(-a-h\). The reciprocal products in the two fibres give
\[
-a^2-2ah=\epsilon\rho,\qquad h^2-a^2=\eta\rho,\qquad \epsilon,\eta\in\{\pm1\}.
\]
Equal signs give \(a=-h/2\) and the same fibre. Opposite signs force
\[
3h^4=4\rho^2,\qquad (2a/h+1)^2=3.
\]
The only offsets are \(h=\pm319,\pm1706\bmod4297\). Substituting the two square roots of \(3\) yields only the unordered phase pairs \(\{1563,1732\}\) and \(\{2734,2903\}\). The original upper square cap rejects phases \(1732\) and \(2903\). Thus the two-match bound holds for every pair of distinct admissible fibres, with no scan of the open fibres. A schedule that sends a source fibre to several destination fibres needs a separate label-level cover. [Pinned receiver reconstruction](https://github.com/Samsen879/a303656/tree/3db32ad09d58e2e614478c3efa588c4c4805144e/analysis/lean-q6c-native-f34-signed-control)

### Sharp native example

The phases \(418\) and \(587=418-4KV\bmod4297\) have coset labels \(1075\) and \(1244\). Choose integer centers congruent to the indicated offset at \(4297\), zero modulo \(53^3\cdot47\), and \(2L\bmod D\). Each center pairs addresses on \([L,U]\cap[\xi-U,\xi-L]\).

| Offset | Source \(u\bmod4297\) | Destination \(u\bmod4297\) | Interior pairs | Unpaired source / destination |
|---:|---|---|---:|---:|
| \(860\) | 3286, 3585 | 1572, 1871 | 1,315,953,450 | 728 / 739 |
| \(-860\) | 712, 1011 | 2426, 2725 | 1,315,953,591 | 619 / 593 |

The two rows are disjoint on both sides. They exhaust the two fibres after adding their clipped fringes. Each center is coprime to the literal stock \(M_{31}\). The exact stock product on the two fibres therefore has a decomposition using both factors \(u(\xi-u)\) on the paired interiors and each of the 2,679 fringe factors once.

At offset \(860\), \(308553166699414361967761\) reflects to phase \(587\), while \(308744816819933303586449\) reflects to phase \(801\). Both sources have phase \(418\). All four addresses pass the directed cuts and checked local square caps, and all four fail literal stock divisibility. This makes the omitted half visible even after the directed and local checks.

## Offline replay

Stage the five public immutable files in `INPUTS.txt` by basename. Run `python3 -I -B verify.py INPUT_DIR`. Expected output: `[(1315953450, 728, 739), (1315953591, 619, 593)]`. No stock products are computed by the script.
