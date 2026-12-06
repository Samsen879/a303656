**The exact root condition fails for 426 possible \(B\)-orders at the fixed H91 escape, with no bound on the size of the prime.** This covers every divisor of \(2T\) at most \(6368\), plus 31 larger orders. A separate root argument shows that the two earlier first-lift-zero primes, \(191\) and \(643\), cannot divide \(V\) anywhere on the native Pell torus.

### A certificate for any specified order block

For an even divisor \(N\mid2T\), write \(B^{N/2}=x+y\sqrt{10}\). The common integer content of the two coordinates of \(B^N-1\) is exactly \(2|y|\), because
\[
B^N-1=B^{N/2}(2y\sqrt{10})
\]
and multiplication by the integral norm-one element \(B^{N/2}\) preserves content.

Remove from \(2|y|\) all prime powers supported on \(2T\), giving \(C\). For every remaining prime \(r\), \(r\mid C\) exactly when its order \(m_r\) divides \(N\). Moreover \(v_r(C)=v_r(B^{m_r}-1)=s_r\), since \(r\nmid N/m_r\). This links the exact order block to the genuine exceptional lift depth.

At the actual signed address \((j_*,n_e)\), compute the Pell coordinates modulo \(C\) using \(n_e\bmod N\). With \(b_5=5b\), the cleared formula is \(25V=4b_5^4+36db_5^2+125d^2\). Put
\[
G=\gcd(C,25V),\qquad H=\gcd(G,C/G).
\]
A prime occurs in \(H\) exactly when \(0<v_r(V)<s_r\). Thus \(H=1\) rejects an entire order block without factoring the content. If \(H>1\), factoring only \(H\) and checking the inert class and parity of \(v_r(G)\) gives a terminating decision for the specified block.

**In all 99 tested blocks, even \(G=1\).** The phase never reaches a root for those outside-\(2T\) primes, so their lift depth is immaterial. The blocks come from maximal divisors up through \(6368\), together with \(40320,8\cdot3797,8\cdot4799,8\cdot6367\). The prime-size reach is concrete: the trial-certified inert primes \(91{,}994{,}602{,}703\) and \(368{,}213{,}343{,}287\) have orders \(48\) and \(56\), respectively, and are covered. The full \(2T\) content was not computed.

### Root restrictions independent of the earlier sieve

A root of \(V\bmod r\) requires a root \(z=b^2/d\) of \(100z^2+36z+5\) with **both** \(z\) and \(1+250z\) squares. This strengthens the discriminant test.

| Prime | Candidate \(z\) values | Symbols of \(z,\ 1+250z\) |
|---:|---:|---|
| 191 | \(7,176\) | \((-1,+1),(-1,-1)\) |
| 643 | \(344,633\) | \((+1,-1),(-1,-1)\) |

Thus the earlier bounded simultaneous-survival theorem already works from \(D_*\), without adjoining \(19\cdot107\cdot53\) to freeze those two primes.

The fixed signed phase gives a further restriction. Since \(\gamma=(63+20\sqrt{10})^2\), the factor inside the square has norm \(-31\), \(j_*\) is odd, and \(n_e\) is even, the norm-one square character of the normalized Pell element is \((310/r)\). A candidate \(z\) must admit \(x^2=1+250z\) with \((2(x+1)/r)=(310/r)\). At \(331\), the candidate \(z=104\) passes both coordinate-square tests, but both choices \(x=50,281\) give character \(+1\), whereas \((310/331)=-1\). This rules out the fixed signed phase there independently of its exponent clock.


