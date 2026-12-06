# Reflected exact stock product for the nonidentity 4297 coset

The entire nonidentity coset \(T^{24}\equiv3^{120}\equiv1075\pmod{4297}\) is excluded in the original \((443713,17)\), state-1 owner-31 singleton with \(53\)-depth two and \(47\)-unit square passes. Its six admissible phase fibers contain **15,791,450,389** addresses inside the original cuts. Their product has gcd \(1\) with the literal owner-31 stock. The combined residue has SHA-256 `a3722f94f319125a57c2c122587ead8cd95f7e4818d82ed94e92f8ec6d7ed0ab`, using lowercase hexadecimal without a newline. [Original signed cuts](https://github.com/Samsen879/a303656/blob/4199cd6cf05ed0efc8c2db3f6cd053f22441fce0/analysis/d13-j1-joined-floor-square/receipt.json), [Exact owner stocks](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json)

### Reflection and exact coverage

Write \(T=V/u-Ku\) and \(z=T^2\bmod4297\). The twelve values in \(3^{10}\mu_{12}\) exhaust this coset. The three unit-square tests on \(\sigma-z\), \(\sigma+52A-z\), and \(z+4KV\) leave \(z\in\{418,691,1109,3569,3879,4072\}\). The third test is the discriminant of \(Ku^2+Tu-V=0\). Each surviving value has four distinct nonzero preimages. This constructs the selected coset directly. [Pinned receiver reconstruction](https://github.com/Samsen879/a303656/tree/3db32ad09d58e2e614478c3efa588c4c4805144e/analysis/lean-q6c-native-f34-signed-control)

Set \(\xi=623738833777916262519010\). It is zero modulo \(53^3\cdot47\cdot4297\) and equals \(2L\bmod279072\). On the symmetric interval \([L,\xi-L]\), the reflection \(u\mapsto\xi-u\) preserves the original progression and all three selected prime reads. It pairs the \(53^2\) parents \(2652\leftrightarrow157\) and \(2610\leftrightarrow199\). The remaining right fringe is shorter than one full CRT period and contains exactly **9,321** selected addresses, each checked directly.

The block polynomial now starts with the paired factor \(u(\xi-u)\). Its translated values handle both reflected parents from one table, and the reflection center introduces no interpolation denominator. On the first paired interior, the new product matched the two separate products exactly. It used **65,903** bulk block values instead of **98,854** and took **38.1 s** versus **48.5 s** in the measured runs. All inversions succeeded in the certified replay. [Pinned interpolation routines](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/fast_progression.cpp)

The projected pair \(308552162403644085382289\) and \(315186671374272177136721\) is reflected exactly and has \(T^2\equiv418\bmod4297\) on both sides. The fringe address \(315187324437425709127409\) has phase \(3569\), and its reflection lies below \(L\). These controls fail literal stock divisibility. This reduces the previously tracked open list from 534 to 528 for this precise depth-two and 47-unit subfamily.

## Replay

Place the six immutable files in `INPUTS.txt` by basename into an input directory, and run `python3 -I -B verify.py INPUT_DIR` using g++ and GMP. Expected output is `15791450389 1`. The scripts perform exact arithmetic on the finite projected family and do not establish a global branch closure.
