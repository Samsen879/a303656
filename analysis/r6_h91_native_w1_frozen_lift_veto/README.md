# H91 literal frozen w1 integer-lift obstruction
**The frozen \(w_1\) integer lift is impossible at every index. The rational Kummer question remains open.** I found neither a rational preimage of \([\Lambda]\) nor a nonzero Cassels–Tate pairing.

### The frozen lift fails at two primes

For \(e=w_1=145136801226917022041956472894336429954\), put \(R=X_nZ_n+e\) and retain \(n=E+S\ell\). At both primes below, \(\beta^S=1\) in the corresponding quadratic ring. These residues therefore hold for every \(\ell\ge0\).

| \(p\) | \((X_n,Z_n)\bmod p\) | \(R\bmod p\) | \(11R^2+(200Z_n^2+36)R-16\bmod p\) |
|---:|---:|---:|---:|
| \(73\) | \((11,23)\) | \(5\) | \(43\), nonsquare |
| \(4259\) | \((149,2754)\) | \(2757\) | \(2986\), nonsquare |

Neither radicand can equal \((10J)^2\). This uses the original \(E,S\) and leaves the protected \(e=73\) condition intact. It is compatible with the quartic having local points at both primes. At \(73\), its chart \(x=0\) has ordinate \(20\bmod73\). At \(4259\), the \(\tau=\sigma=0\) chart has \(q=2014\bmod4259\). Both are smooth lifts in charts away from the frozen point.



Run `python3 verify.py`. The direct replay proves the literal E phase and S period exactly in the original quadratic ring at both primes; Euler's criterion certifies the two nonsquares. The statement uses the original R=X_n Z_n+w1, not a free geometric parameter. It is not a conclusion about the auxiliary rational Kummer image, local solvability of other charts, or full original H91.