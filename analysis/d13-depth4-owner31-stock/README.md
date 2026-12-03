# D13 owner-31 singleton: close one exact depth-four lift family

**The depth-four branch \(u\equiv3820083\pmod{53^4}\) is closed for the original \((443713,17)\), state-1 owner-31 singleton.** All 26 lift classes that pass both \(53\)-adic square tests have empty intersection with the literal stock. The batch covered \(1,478,333,000\) addresses inside the original signed cuts and returned gcd \(1\) with the exact owner-31 stock. Other depth-four roots and depths zero and two remain outside this certificate. [Pinned state-1 receipt](https://github.com/Samsen879/a303656/blob/4199cd6cf05ed0efc8c2db3f6cd053f22441fce0/analysis/d13-j1-joined-floor-square/receipt.json), [Exact owner stocks](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json)

Keep \(e=Eu\), \(Q=N/E\), and the original signed trace \(T=gQ/u-13HEu\). Set \(C=\sigma+52A\) and
\[
P(u)=Cu^2-(gQ-13HEu^2)^2=u^2(C-T^2).
\]
For \(r=3820083\), the exact lift relation is
\[
P(r+j53^4)/53^4\equiv7+10j\pmod{53}.
\]
On this branch \(\sigma\equiv0\pmod{53}\) and \(T\) is a unit, so the lower radicand is a square unit at \(53\). The upper radicand has exact depth four and is a \(53\)-adic square precisely for the 26 digits with \(7+10j\) a nonzero square. Each digit gives a progression of step \(116706652622496\) after joining to the original state-1 clock. An actual singleton \(u\) must divide \(M_{31}\), so a unit gcd of the clipped progression product excludes every such \(u\). [Pinned receiver reconstruction](https://github.com/Samsen879/a303656/tree/3db32ad09d58e2e614478c3efa588c4c4805144e/analysis/lean-q6c-native-f34-signed-control)

The batch evaluates blocks of 8192 terms by doubling the polynomial \(F_h(X)=\prod_{i<h}(a+b(i+8192X))\) using \(F_{2h}(X)=F_h(X)F_h(X+h/8192)\). The producer's run took 71.6 seconds, with 180,440 bulk block values and 168,520 scalar tail terms. A separate scalar fold of the entire first lift class matched its 56,858,962-term residue. [Pinned GMP product engine](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/fast_progression.cpp)

Two projected controls satisfy the original signed height cuts and the same square checks at \(7,11,17^3,19^2,29,41^2,4297^2\). At \(u=308551510068314958637937\), the leading numerator unit at \(53\) is \(7\), and both square tests pass there. At \(u=308551513228202628699857\), the leading unit is \(27\), and the upper square test fails. Both have \(\gcd(u,M_{31})=1\) and \(Eu\nmid N\).

## Replay

Stage the six immutable upstream inputs from INPUTS.txt by basename. Run `sha256sum -c SHA256SUMS` and `python3 -I -B replay.py STAGED_INPUTS` with g++ and GMP development headers. This offline replay reconstructs the true cut, checks both local-square controls and recomputes all 26 exact progression products. It does not run the producer's extra scalar fold of the first class, and does not close the other roots or the original key.

