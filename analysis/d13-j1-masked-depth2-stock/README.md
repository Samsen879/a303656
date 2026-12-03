# Masked stock products in a true D13 depth-two subfamily

**The original \((443713,17)\), state-1 owner-31 singleton now has a closed depth-two subfamily.** If the upper radicand has valuation exactly two at \(53\), any original two-square witness must have an upper radicand that is a unit at \(47\). The joint depth-two classes at \(53\) and \(47\) had unit gcd with the literal owner-31 stock across **14,718,998,334** signed-window addresses. The \(53\)-depth-two, \(47\)-depth-at-least-four classes also had unit gcd across **13,616,096** addresses. Odd depth at \(47\) fails the square condition. The \(47\)-unit branch remains open. [Pinned state-1 receipt](https://github.com/Samsen879/a303656/blob/4199cd6cf05ed0efc8c2db3f6cd053f22441fce0/analysis/d13-j1-joined-floor-square/receipt.json), [Exact owner stocks](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json)

### Joint square filters and stock product

Keep \(e=Eu\), \(Q=N/E\), and \(T=gQ/u-13HEu\). With \(C=\sigma+52A\), use the cleared upper numerator \(P(u)=Cu^2-(gQ-13HEu^2)^2\). The four simple zero lifts modulo \(53^2\) are \(2652,2610,199,157\). Those modulo \(47^2\) are \(1609,858,1351,600\). At every one of these roots the lower radicand is a square unit. At a lift \(r\bmod p^2\), the leading numerator unit on the next digit \(j\) is
\[
P(r)/p^2+P'(r)j\pmod p.
\]
Consequently the upper test keeps 26 digits at \(53\) and 23 at \(47\). A genuine owner-31 singleton must divide \(M_{31}\), so a unit gcd of the product excludes every address in the tested set. [Pinned receiver reconstruction](https://github.com/Samsen879/a303656/tree/3db32ad09d58e2e614478c3efa588c4c4805144e/analysis/lean-q6c-native-f34-signed-control)

For each pair of roots, first join the two parent congruences to the original progression. In its index coordinate, the next-digit tests give a mask \(J\) of \(26\cdot23=598\) positions per period \(w=53\cdot47\). For batch size \(d\), form
\[
F_h(X)=\prod_{0\le i<h}\prod_{j\in J}
       \bigl(a+b(j+w(i+dX))\bigr).
\]
The doubling law \(F_{2h}(X)=F_h(X)F_h(X+h/d)\) evaluates the clipped product with the mask built into the polynomial. The first full root pair gave the same residue at batch sizes 32 and 64. On a matched 16-position control covering 24,613,712 terms, the separate progression products took 4.44 seconds and the masked product took 1.07 seconds, with identical residues. The original run completed all sixteen full root pairs in 66.2 seconds using two workers; replay timings may differ. [Pinned GMP interpolation engine](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/fast_progression.cpp)

The projected controls \(308551513712421138509969\) and \(308551513161751870493393\) pass the signed cuts and the checked square caps at \(7,11,17^3,19^2,29,41^2,4297^2\). Both have leading upper numerator unit \(1\) at depth two at \(53\). Their corresponding units at \(47\) are \(4\) and \(10\), giving a square and a nonsquare, respectively. Both fail literal stock divisibility. After just the \(53\)-depth-two and \(47\)-unit square tests, the open projection has 832 progressions and 2,827,327,591,020 addresses. That is the remaining projection size before other gates or stock checks.

The interpolation is over Z/M31 with only unit denominators. The engine checks factorial inverses before using shift interpolation; an inversion failure is not accepted as a certificate. The factor test is against the exact owner-31 stock, not a square filter on the projection alone.

## Replay

Stage the immutable files in INPUTS.txt by basename. Run `sha256sum -c SHA256SUMS` and `python3 -I -B replay.py STAGED_INPUTS` with g++ and GMP headers. The cold replay recomputes the complete products and their fingerprints and checks the two projected local controls, not the producer's benchmark.

