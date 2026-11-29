# Ordered CRT and the smallest witness at the optimal modulus

**\(470{,}365{,}010\) is the least positive CRT representative and the least two-square endpoint witness in the prescribed \(35\bmod81\) panel.** There is also a second physical head at the same optimal modulus. Its \(62\bmod81\) panel starts at the smaller witness **\(354{,}074{,}066\)**, which is therefore the least witness among all certificates of the optimal modulus.

| Head rows | Reserve residues modulo \(49,121,361,529\) | Least positive CRT representative | Two-square coordinates for \(n-2312\) |
|---|---|---:|---:|
| \(82\bmod128,\ 35\bmod81\) | \(45,16,60,428\) | \(470{,}365{,}010\) | \((1983,21597)\) |
| \(82\bmod128,\ 62\bmod81\) | \(17,115,212,83\) | \(354{,}074{,}066\) | \((7455,17277)\) |

The unrestricted minimum over certificates of any modulus remains open here. The second row gives an upper bound of \(354{,}074{,}066\) for that minimum.

### Why these are all the optimal-modulus panels

At the established optimum \(M=11{,}739{,}221{,}923{,}968\), unique factorization fixes the six row moduli to \(128,81,49,121,361,529\). A literal check of the \(65\cdot61=3{,}965\) legal physical head pairs gives 367 distinct residual sets. Exactly one residual admits a physical reserve cover, and exactly two head pairs produce it. On that residual the four rejection masks are forced. Their residue lists have sizes \(5,9,18,21\), giving **17,010 tuples per physical head**.

### Ordered CRT bound and norm check

Write \(n=h+Lt\) with \(L=128\cdot81\) and \(h\) the combined head residue. Each allowed reserve residue \(a\bmod q\) becomes \(t\equiv(a-h)L^{-1}\bmod q\). For a partial branch \(t\equiv r\bmod m\) and a search interval starting at \(t_{\min}\), its first possible integer is
\[
r+m\left\lceil\frac{t_{\min}-r}{m}\right\rceil.
\]
Every descendant lies in the same progression, so this lower bound can only increase. Pruning branches above the proposed witness therefore certifies that no smaller positive representative exists. The replay tests 918 partial joins for the prescribed panel and 808 for the second panel, leaving exactly one representative in each respective search interval.

The coordinates in the table certify the norms directly. A negative control in the prescribed panel is \(n=1{,}865{,}856{,}338\), the positive CRT representative of reserve tuple \((38,38,41,336)\). It satisfies the row conditions, but \(v_{263}(n-2312)=1\). Since \(-1\) is a nonsquare modulo the prime \(263\equiv3\bmod4\), divisibility of a sum of two squares by 263 forces both coordinates divisible by 263. Iteration gives even valuation, so this representative fails the true norm test.

### Replay

Run `python3 verify.py`. The one mask state in #588 corresponds to two physical head rows. This replay distinguishes actual colors/residues and the modulus-optimal witness from the unrestricted least integer.
