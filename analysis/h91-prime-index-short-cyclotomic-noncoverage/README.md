**Adaptive cyclotomic tests with indices \(d<a/3\) cannot cover the frozen \(h=17,\ r=457^a\) corridor.** I constructed a prime-indexed family with \(a=3q\) that passes the 30 protected scalar tests and every prime-power test coming from those short cyclotomic factors. This holds for infinitely many pairs in the actual narrow corridor, without scanning frozen indices.

### Why the short tests reduce to six factors

Put \(b=457\), \(a=3q\) for a prime \(q>3\), and \(X=17r^2\). The square test is
\[
F=11X^2+(100Z^2+18)X-4.
\]
For \(d<q\), any cyclotomic factor of \(b^{2a}-1\) has \(d\mid6\). Any cyclotomic factor of \(b^{2a}+1\) has \(d=4\) or \(12\). Their odd parts are the following six moduli. At the native residue \(k=0\), the recorded right-hand side is a **unit square at every prime divisor**, including for the composite moduli.

| \(d\) | Odd modulus | \(r^2\) phase | \(F\) residue |
|---:|---:|---:|---:|
| 1 | 57 | \(+1\) | 4 |
| 2 | 229 | \(+1\) | 46 |
| 3 | 209307 | \(+1\) | 17614 |
| 6 | 208393 | \(+1\) | 78916 |
| 4 | 104425 | \(-1\) | 81294 |
| 12 | 43617695953 | \(-1\) | 40398808485 |

All six readings persist on \(k\equiv0\bmod K\), where \(K=15783986038211813\), because \(\beta^{2MK}\) is the identity modulo each listed modulus. Unit roots lift through every depth. The prime 2 also passes, since \(F\equiv1\bmod8\).

For the 30 protected tests, let
\[
L=1593506301264414461837034206336377125,\qquad J=2L/3.
\]
I verified that \(a_0=100376691\) gives unit squares at all 30 primes and that \(\gcd(a_0,2L)=3\). Consequently, choosing primes
\[
q\equiv33458897\pmod J
\]
preserves every protected scalar test via \(a=3q\equiv a_0\bmod2L\).

### Infinitely many pairs in the actual corridor

Write \(k=Kj\), and let \(W\) be the half-width of the corridor, with \(0<W<MK\). The condition \(|a\log457-\ell|\le W\), where \(\ell=2(R+Mk)\), becomes
\[
\left\|\frac{3q\log457}{2MK}-\frac{R}{MK}\right\|
\le\frac{W}{2MK}.
\]
The coefficient of \(q\) is irrational. Equidistribution along primes, restricted to the reduced progression above by additive characters, therefore gives the exact asymptotic
\[
\#\{\text{these pairs with }q\le Q\}
\sim \frac{W}{MK\,\varphi(J)}\operatorname{Li}(Q).
\]
Each counted prime gives one integer \(j\), nonnegative for sufficiently large \(q\). This applies in particular to \(W=2\cdot10^7\). [Vaughan, *On the distribution of \(\alpha p\) modulo 1*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-distribution-of-p-modulo-1/98751083E04CE57F16D94FCF4D3B94E2)

Thus any adaptive rule that only tests factors with \(d\le a^\theta\), for fixed \(\theta<1\), leaves infinitely many candidates in this family. In fact the same holds for the larger cutoff \(d<a/3\). To reject one of these candidates using a new cyclotomic factor, the index must contain \(q\). For sufficiently large \(q\), any prime factor of an active \(\Phi_{qd_0}(457)\), \(d_0\mid12\), has order \(qd_0\) for base 457 and hence is at least \(q+1\). The possible index primes \(2,3,q\) cannot divide it for large \(q\): in characteristics 2 and 3 the prime-to-characteristic order would still contain \(q\), and modulo \(q\) the polynomial reduces to \(\Phi_{d_0}^{\,q-1}\).

This is a limit on short cyclotomic tests, including all-depth tests on their prime factors. It gives no integer \(+25\) coordinates. I reran the original 9+47 and first-48 verifiers and rechecked the actual \(e=73\) residue. [Pinned 9+47 verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

The arithmetic certificate can be replayed with the pinned `verify_nine.py`:

See `check.py`.

Root independently reproduced all six modulus residues, their factor certificates and unit roots, 30 original scalar gates and e73. The infinity argument uses equidistribution of irrational prime multiples in a fixed reduced progression; the finite replay does not itself certify the analytic prime asymptotic.
