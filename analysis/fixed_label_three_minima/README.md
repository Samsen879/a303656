# Ordinary, realizable and primitive norm minima are distinct

For the original actual label pair \((c,d)=(108254,202023)\) and \((c+1,d+1)\), let \(D=2\cdot3^c+4\cdot5^d\). At \(h=43\), write \(M=9\cdot2^h\), \(S=M/2\), and \(a=-D\bmod M\). In this address \(a=34766974256602\), the three minima are strictly separated:

| Class | First index \(j\) in \(a+jM\) | Norm |
|---|---:|---:|
| Ordinary two-square norm | 6 | 509755997455834 |
| Usable displacement for the fixed labels in the zero-class line | 7 | 588920834655706 |
| Primitive two-square norm | 8 | 668085671855578 |

In the second row the common target may be chosen; it is not fixed in advance.

To see the difference, a squared displacement \(A=u^2+v^2\) gives the common-target condition \(2ux+2vy=D+A\) with \(x,y\) divisible by \(S\). It is soluble exactly when \(2S\gcd(u,v)\mid D+A\). In this address \(A\equiv10\bmod16\) and \(3\nmid A\), so \(\gcd(u,v)\) is coprime to \(2S\); it already divides \(A\). Therefore a representation can be used precisely when its coordinate gcd divides \(D\). This isolates an arithmetic requirement that neither ordinary norm membership nor primitive norm sufficiency describes on its own.

Six initial rows have explicit odd inert valuations. The next three have literal coordinates and respective gcds \(31,7,1\). The inert factor \(31\) is forced into every coordinate pair of the first ordinary norm, but \(31\nmid D\). The forced \(7\) in the next is allowed because \(v_7(D)=1\). The final pair is primitive. The independent C++ two-pointer scan verifies every pair at each of the nine values, without factoring any residual.

Run **python verify_trichotomy.py --native** and compile **g++ -O3 -std=c++17 native_scan.cpp -o native_scan**, then **./native_scan**. The native test also builds two 938,171-bit integers in the original ordinary-height window: one has both actual representations; the other shares the designated lower zero-class but the fixed upper residual has \(v_7=1\). That is a failure at the specified upper label, not a counterexample to the conjecture. At depth 47 the original fixed label pair has all three minima at index zero. Both checkers were rebuilt and run.
